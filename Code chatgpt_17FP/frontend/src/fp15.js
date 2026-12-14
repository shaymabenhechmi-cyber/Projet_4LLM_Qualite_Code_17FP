import { apiRequest } from "./http.js";

export function shareConversation(userId, conversationId) {
  return apiRequest(`/fp15/users/${userId}/conversations/${conversationId}/share`, "POST", {});
}
