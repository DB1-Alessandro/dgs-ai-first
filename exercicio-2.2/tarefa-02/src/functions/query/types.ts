export interface QueryRequestBody {
  question: string;
  sessionId?: string;
  topK?: number;
}

export interface QueryResponseBody {
  answer: string;
  question: string;
  topK: number;
  sources: string[];
}

export interface ErrorResponseBody {
  error: "invalid_json" | "validation_error";
  message: string;
  details?: string[];
}

