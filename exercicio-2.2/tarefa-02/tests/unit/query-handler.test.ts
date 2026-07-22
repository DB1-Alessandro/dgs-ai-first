import { describe, expect, it } from "vitest";
import type { HttpRequest, InvocationContext } from "@azure/functions";
import { queryHandler } from "../../src/functions/query/handler.js";

function makeRequest(payload: unknown): HttpRequest {
  return {
    json: async () => payload
  } as unknown as HttpRequest;
}

function makeInvalidJsonRequest(): HttpRequest {
  return {
    json: async () => {
      throw new Error("invalid json");
    }
  } as unknown as HttpRequest;
}

function getContentType(value: unknown): string {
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

  const record = value as Record<string, string | undefined>;
  return record["content-type"] ?? record["Content-Type"] ?? "";
}

describe("queryHandler", () => {
  it("returns 400 when question is missing", async () => {
    const request = makeRequest({});

    const response = await queryHandler(request, {} as InvocationContext);
    const body = JSON.parse(String(response.body)) as {
      error: string;
      message: string;
      details?: string[];
    };

    expect(response.status).toBe(400);
    expect(getContentType(response.headers)).toContain("application/json");
    expect(body.error).toBe("validation_error");
    expect(body.message).toBe("Request validation failed.");
    expect(Array.isArray(body.details)).toBe(true);
  });

  it("returns 400 when body is invalid JSON", async () => {
    const request = makeInvalidJsonRequest();

    const response = await queryHandler(request, {} as InvocationContext);
    const body = JSON.parse(String(response.body)) as {
      error: string;
      message: string;
    };

    expect(response.status).toBe(400);
    expect(getContentType(response.headers)).toContain("application/json");
    expect(body).toEqual({
      error: "invalid_json",
      message: "Request body must be valid JSON."
    });
  });

  it("returns 200 for valid input", async () => {
    const request = makeRequest({ question: "Frete para 600kg para Manaus?" });

    const response = await queryHandler(request, {} as InvocationContext);
    const body = JSON.parse(String(response.body)) as {
      answer: string;
      question: string;
      topK: number;
      sources: string[];
    };

    expect(response.status).toBe(200);
    expect(getContentType(response.headers)).toContain("application/json");
    expect(body.answer).toContain("Endpoint setup completed");
    expect(body.question).toBe("Frete para 600kg para Manaus?");
    expect(body.topK).toBe(5);
    expect(body.sources).toEqual([]);
  });
});

