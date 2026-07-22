import { z } from "zod";

export const queryInputSchema = z.object({
  question: z.string().trim().min(1, "question is required"),
  sessionId: z.string().trim().min(1).optional(),
  topK: z.number().int().min(1).max(10).optional().default(5)
});

export type QueryInput = z.infer<typeof queryInputSchema>;

export function validateQueryInput(input: unknown):
  | { ok: true; data: QueryInput }
  | { ok: false; errors: string[] } {
  const parsed = queryInputSchema.safeParse(input);

  if (parsed.success) {
    return { ok: true, data: parsed.data };
  }

  return {
    ok: false,
    errors: parsed.error.issues.map((issue) => {
      const path = issue.path.length ? `${issue.path.join(".")}: ` : "";
      return `${path}${issue.message}`;
    })
  };
}

