import { apiRequest } from "./http.js";

export function viewAccount(userId) {
  return apiRequest(`/fp05/account/${userId}`, "GET");
}
