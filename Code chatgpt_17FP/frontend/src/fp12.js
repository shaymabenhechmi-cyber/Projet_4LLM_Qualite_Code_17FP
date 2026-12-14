import { apiRequest } from "./http.js";

export function getConversation(userId, conversationId) {
  return apiRequest(`/fp12/users/${userId}/conversations/${conversationId}`, "GET");
}
