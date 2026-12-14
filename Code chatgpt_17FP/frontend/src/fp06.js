import { apiRequest } from "./http.js";

export function editAccount(userId, changes) {
  return apiRequest(`/fp06/account/${userId}`, "PATCH", changes);
}
