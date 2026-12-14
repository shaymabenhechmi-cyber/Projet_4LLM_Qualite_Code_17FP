import { apiRequest } from "./http.js";

export function generateResponse(userId, conversationId, prompt) {
  return apiRequest(`/fp13/users/${userId}/conversations/${conversationId}/responses`, "POST", { prompt });
}
