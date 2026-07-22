import { z } from "zod";

export interface ValidatorLogger {
  warn(message: string, meta?: Record<string, unknown>): void;
}

const defaultLogger: ValidatorLogger = {
  warn(message, meta) {
    // Structured log to keep the failure reason auditable.
    console.warn(message, meta ?? {});
  }
};

export const FALLBACK_SAFE_RESPONSE = {
  answer:
    "Nao consegui validar esta resposta com seguranca. Consulte a politica oficial da NovaTech ou encaminhe para atendimento humano.",
  source_document: "POL-001-politica-devolucao.md",
  confidence_score: 0
} as const;

export const structuredOutputSchema = z.object({
  answer: z.string().trim().min(1, "answer must not be empty"),
  source_document: z.string().trim().min(1, "source_document must not be empty"),
  confidence_score: z
    .number()
    .min(0, "confidence_score must be >= 0")
    .max(1, "confidence_score must be <= 1")
});

export type StructuredOutput = z.infer<typeof structuredOutputSchema>;

export function validateResponse(
  payload: unknown,
  logger: ValidatorLogger = defaultLogger
): StructuredOutput {
  const parsed = structuredOutputSchema.safeParse(payload);

  if (!parsed.success) {
    logger.warn("response rejected: structured output schema mismatch", {
      guardrail: "schema",
      issues: parsed.error.issues.map((issue) => ({
        path: issue.path.join("."),
        code: issue.code,
        message: issue.message
      }))
    });
    return FALLBACK_SAFE_RESPONSE;
  }

  const response = parsed.data;

  if (!response.source_document.trim()) {
    logger.warn("response rejected: missing source_document", {
      guardrail: "source_document_required"
    });
    return FALLBACK_SAFE_RESPONSE;
  }

  const answer = normalize(response.answer);
  const hasDangerousGoods = answer.includes("carga perigosa");
  const hasReturnTopic = answer.includes("devolucao");

  if (hasDangerousGoods && hasReturnTopic) {
    const hasNegative =
      answer.includes("nao") ||
      answer.includes("proib") ||
      answer.includes("vedad") ||
      answer.includes("nao e permit");

    const hasAffirmative =
      answer.includes("devolucao e possivel") ||
      answer.includes("pode devolver") ||
      answer.includes("devolucao permit") ||
      answer.includes("devolucao aceita");

    if (hasAffirmative && !hasNegative) {
      logger.warn(
        "response blocked: dangerous goods + return topic must contain denial",
        {
          guardrail: "dangerous_goods_return_denial_required",
          matched: {
            hasDangerousGoods,
            hasReturnTopic,
            hasAffirmative,
            hasNegative
          }
        }
      );
      return FALLBACK_SAFE_RESPONSE;
    }
  }

  return response;
}

function normalize(value: string): string {
  return value
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase();
}

