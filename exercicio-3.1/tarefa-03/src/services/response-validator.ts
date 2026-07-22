import { z } from "zod";

export interface ValidatorLogger {
  warn(message: string, meta?: Record<string, unknown>): void;
}

const defaultLogger: ValidatorLogger = {
  warn(message, meta) {
    console.warn(message, meta ?? {});
  }
};

export const FALLBACK_SAFE_RESPONSE = {
  answer:
    "Nao consegui validar esta resposta com seguranca. Consulte a politica oficial da NovaTech ou encaminhe para atendimento humano.",
  source_document: "POL-001-politica-devolucao.md",
  confidence_score: 0
} as const;

// Strict contract: unknown fields are rejected instead of silently ignored.
export const structuredOutputSchema = z
  .object({
    answer: z.string().trim().min(1, "answer must not be empty"),
    source_document: z
      .string()
      .trim()
      .min(1, "source_document must not be empty"),
    confidence_score: z
      .number()
      .min(0, "confidence_score must be >= 0")
      .max(1, "confidence_score must be <= 1")
  })
  .strict();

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
  const answer = normalize(response.answer);

  const mentionsDangerousGoods = /\bcarga\s+perigosa\b/.test(answer);
  const mentionsReturnTopic = /\bdevolu(?:cao|coes|caoes)?\b/.test(answer);

  if (mentionsDangerousGoods && mentionsReturnTopic) {
    const hasExplicitDenial =
      /\bnao\s+(?:e\s+)?(?:permitid|possivel|aceit|autorizad)/.test(answer) ||
      /\bproibid/.test(answer) ||
      /\bvedad/.test(answer) ||
      /\bnao\s+pode\b/.test(answer);

    const hasAffirmativeReturn =
      /\b(?:e\s+)?possivel\s+(?:a\s+)?devolu(?:cao|coes|caoes)\b/.test(answer) ||
      /\bpode(?:m)?\s+devolver\b/.test(answer) ||
      /\bdevolu(?:cao|coes|caoes)\s+(?:e\s+)?permitid/.test(answer) ||
      /\bdevolu(?:cao|coes|caoes)\s+aceit/.test(answer);

    // Guardrail 2: if both topics are present, an explicit denial is mandatory.
    if (!hasExplicitDenial || hasAffirmativeReturn) {
      logger.warn(
        "response blocked: dangerous goods + return topic must deny return possibility",
        {
          guardrail: "dangerous_goods_return_denial_required",
          matched: {
            mentionsDangerousGoods,
            mentionsReturnTopic,
            hasExplicitDenial,
            hasAffirmativeReturn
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

