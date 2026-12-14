import { apiRequest } from "./http.js";

export function createConversation(userId, title) {
  return apiRequest(`/fp09/users/${userId}/conversations`, "POST", { title });
}
