import { describe, expect, it } from "vitest";
import { queryHandler } from "../../src/functions/query/handler.js";
function makeRequest(payload) {
    return {
        json: async () => payload
    };
}
function makeInvalidJsonRequest() {
    return {
        json: async () => {
            throw new Error("invalid json");
        }
    };
}
function getContentType(value) {
    if (!value) {
        return "";
    }
    if (typeof Headers !== "undefined" && value instanceof Headers) {
        return value.get("content-type") ?? "";
    }
    if (Array.isArray(value)) {
        const item = value.find(([key]) => key.toLowerCase() === "content-type");
        return item?.[1] ?? "";
    }
    const record = value;
    return record["content-type"] ?? record["Content-Type"] ?? "";
}
describe("queryHandler", () => {
    it("returns 400 when question is missing", async () => {
        const request = makeRequest({});
        const response = await queryHandler(request, {});
        const body = JSON.parse(String(response.body));
        expect(response.status).toBe(400);
        expect(getContentType(response.headers)).toContain("application/json");
        expect(body.error).toBe("validation_error");
        expect(body.message).toBe("Request validation failed.");
        expect(Array.isArray(body.details)).toBe(true);
    });
    it("returns 400 when body is invalid JSON", async () => {
        const request = makeInvalidJsonRequest();
        const response = await queryHandler(request, {});
        const body = JSON.parse(String(response.body));
        expect(response.status).toBe(400);
        expect(getContentType(response.headers)).toContain("application/json");
        expect(body).toEqual({
            error: "invalid_json",
            message: "Request body must be valid JSON."
        });
    });
    it("returns 200 for valid input", async () => {
        const request = makeRequest({ question: "Frete para 600kg para Manaus?" });
        const response = await queryHandler(request, {});
        const body = JSON.parse(String(response.body));
        expect(response.status).toBe(200);
        expect(getContentType(response.headers)).toContain("application/json");
        expect(body.answer).toContain("Endpoint setup completed");
        expect(body.question).toBe("Frete para 600kg para Manaus?");
        expect(body.topK).toBe(5);
        expect(body.sources).toEqual([]);
    });
});
