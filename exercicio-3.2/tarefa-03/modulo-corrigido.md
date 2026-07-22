# Modulo corrigido - `feedback` (AGENTS.md compliant)

Base: `spec3.2.md`, `exercicio-3.2/tarefa-01/revisao.md` e `exercicio-3.2/tarefa-02/revisao-geral.md`.

## Objetivo

Reescrever o modulo removendo os problemas mapeados:
- sem `as any`
- validacao deterministica com Zod
- `pino` no lugar de `console.log`
- sem log de PII (`attendantEmail`)
- import estatico (sem `require` dinamico)
- tratamento de erro e respostas HTTP adequadas
- validacao de configuracao (`COSMOS_CONNECTION_STRING`)

## Codigo final proposto (`/src/functions/feedback/handler.ts`)

```typescript
import { app, HttpRequest, HttpResponseInit } from "@azure/functions";
import { CosmosClient } from "@azure/cosmos";
import pino from "pino";
import { z } from "zod";

const logger = pino({ name: "feedback-handler" });

const feedbackInputSchema = z.object({
  queryId: z.string().trim().min(1),
  rating: z.number().int().min(1).max(5),
  comment: z.string().trim().min(1).max(2000),
  attendantEmail: z.string().email()
});

type FeedbackInput = z.infer<typeof feedbackInputSchema>;

type FeedbackRecord = FeedbackInput & {
  timestamp: string;
};

const cosmosConnectionString = process.env.COSMOS_CONNECTION_STRING;
if (!cosmosConnectionString) {
  throw new Error("Missing required env var: COSMOS_CONNECTION_STRING");
}

const cosmosClient = new CosmosClient(cosmosConnectionString);
const feedbackContainer = cosmosClient
  .database("novatech")
  .container("feedbacks");

export async function feedbackHandler(
  request: HttpRequest
): Promise<HttpResponseInit> {
  if (request.method !== "POST") {
    return {
      status: 405,
      jsonBody: { error: "method_not_allowed" }
    };
  }

  let rawBody: unknown;
  try {
    rawBody = await request.json();
  } catch {
    logger.warn({ event: "feedback_invalid_json" }, "Invalid JSON payload");
    return {
      status: 400,
      jsonBody: { error: "invalid_json", message: "Invalid JSON body." }
    };
  }

  const parsed = feedbackInputSchema.safeParse(rawBody);
  if (!parsed.success) {
    logger.warn(
      {
        event: "feedback_validation_failed",
        issues: parsed.error.issues.map((issue) => ({
          path: issue.path.join("."),
          code: issue.code,
          message: issue.message
        }))
      },
      "Feedback input validation failed"
    );

    return {
      status: 422,
      jsonBody: {
        error: "invalid_input",
        message: "Payload does not match feedback contract."
      }
    };
  }

  const input: FeedbackInput = parsed.data;
  const feedbackRecord: FeedbackRecord = {
    ...input,
    timestamp: new Date().toISOString()
  };

  try {
    await feedbackContainer.items.create(feedbackRecord);
  } catch (error) {
    logger.error(
      {
        event: "feedback_persist_failed",
        queryId: input.queryId,
        err: error
      },
      "Failed to persist feedback"
    );

    return {
      status: 500,
      jsonBody: { error: "internal_error", message: "Could not store feedback." }
    };
  }

  logger.info(
    {
      event: "feedback_stored",
      queryId: input.queryId,
      rating: input.rating,
      hasComment: input.comment.length > 0
    },
    "Feedback stored successfully"
  );

  return {
    status: 201,
    jsonBody: {
      status: "accepted",
      queryId: input.queryId,
      recordedAt: feedbackRecord.timestamp
    }
  };
}

app.http("feedback", {
  methods: ["POST"],
  authLevel: "function",
  handler: feedbackHandler
});
```

## Aderencia ao AGENTS.md (check rapido)

- TypeScript strict-friendly: sem `any` em cast de entrada.
- Zod: contrato de entrada validado com `safeParse`.
- Logging: `pino` com eventos estruturados.
- PII: `attendantEmail` nao aparece nos logs.
- Imports: todos estaticos no topo; sem `require` dinamico.

