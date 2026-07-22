import type { HttpRequest, HttpResponseInit, InvocationContext } from "@azure/functions";
import type { ErrorResponseBody, QueryResponseBody } from "./types.js";
import { validateQueryInput } from "./validator.js";

function jsonResponse(status: number, body: QueryResponseBody | ErrorResponseBody): HttpResponseInit {
  return {
    status,
    headers: {
      "content-type": "application/json; charset=utf-8"
    },
    body: JSON.stringify(body)
  };
}

export async function queryHandler(
  request: HttpRequest,
  _context: InvocationContext
): Promise<HttpResponseInit> {
  let payload: unknown;

  try {
    payload = await request.json();
  } catch {
    return jsonResponse(400, {
      error: "invalid_json",
      message: "Request body must be valid JSON."
    });
  }

  const validation = validateQueryInput(payload);
  if (!validation.ok) {
    return jsonResponse(400, {
      error: "validation_error",
      message: "Request validation failed.",
      details: validation.errors
    });
  }

  return jsonResponse(200, {
    answer: "Endpoint setup completed. Retrieval/completion steps will be implemented in next tasks.",
    question: validation.data.question,
    topK: validation.data.topK,
    sources: []
  });
}

