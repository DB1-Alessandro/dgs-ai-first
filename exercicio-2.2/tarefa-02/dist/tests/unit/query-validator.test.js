import { describe, expect, it } from "vitest";
import { validateQueryInput } from "../../src/functions/query/validator.js";
describe("validateQueryInput", () => {
    it("accepts a valid payload and applies default topK", () => {
        const result = validateQueryInput({ question: "Qual o SLA do cliente Gold?" });
        expect(result.ok).toBe(true);
        if (result.ok) {
            expect(result.data.topK).toBe(5);
        }
    });
    it("rejects payload with empty question", () => {
        const result = validateQueryInput({ question: "   " });
        expect(result.ok).toBe(false);
        if (!result.ok) {
            expect(result.errors.join(" ")).toContain("question");
        }
    });
    it("rejects topK below minimum", () => {
        const result = validateQueryInput({ question: "q", topK: 0 });
        expect(result.ok).toBe(false);
        if (!result.ok) {
            expect(result.errors.join(" ")).toContain("topK");
        }
    });
    it("rejects topK above maximum", () => {
        const result = validateQueryInput({ question: "q", topK: 11 });
        expect(result.ok).toBe(false);
        if (!result.ok) {
            expect(result.errors.join(" ")).toContain("topK");
        }
    });
    it("rejects empty sessionId", () => {
        const result = validateQueryInput({ question: "q", sessionId: "   " });
        expect(result.ok).toBe(false);
        if (!result.ok) {
            expect(result.errors.join(" ")).toContain("sessionId");
        }
    });
});
