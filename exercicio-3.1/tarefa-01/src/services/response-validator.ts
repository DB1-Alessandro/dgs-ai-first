import { z } from "zod";

export const structuredOutputSchema = z.object({
  answer: z.string().trim().min(1, "answer must not be empty"),
  source_document: z.string().trim().min(1, "source_document must not be empty"),
  confidence_score: z.number().min(0, "confidence_score must be >= 0").max(1, "confidence_score must be <= 1")
});

export type StructuredOutput = z.infer<typeof structuredOutputSchema>;

