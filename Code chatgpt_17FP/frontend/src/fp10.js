import { apiRequest } from "./http.js";

export function renameConversation(userId, conversationId, title) {
  return apiRequest(`/fp10/users/${userId}/conversations/${conversationId}`, "PATCH", { title });
}
