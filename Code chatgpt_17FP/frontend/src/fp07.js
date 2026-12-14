import { apiRequest } from "./http.js";

export function deleteAccount(userId, password) {
  return apiRequest(`/fp07/account/${userId}`, "DELETE", { password });
}
