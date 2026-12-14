import { apiRequest } from "./http.js";

export function viewHistory(userId) {
  return apiRequest(`/fp08/users/${userId}/conversations`, "GET");
}
