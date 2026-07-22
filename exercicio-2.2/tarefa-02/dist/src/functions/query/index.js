import { app } from "@azure/functions";
import { queryHandler } from "./handler.js";
app.http("query-endpoint", {
    methods: ["POST"],
    authLevel: "function",
    route: "query",
    handler: queryHandler
});
