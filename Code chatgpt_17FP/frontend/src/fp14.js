import { apiRequest } from "./http.js";

export function regenerateResponse(userId, conversationId, messageId, prompt) {
  return apiRequest(`/fp14/users/${userId}/conversations/${conversationId}/responses/${messageId}/regenerate`, "POST", { prompt });
}
