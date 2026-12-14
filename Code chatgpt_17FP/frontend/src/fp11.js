import { apiRequest } from "./http.js";

export function deleteConversation(userId, conversationId) {
  return apiRequest(`/fp11/users/${userId}/conversations/${conversationId}`, "DELETE");
}
