import { apiRequest } from "./http.js";

export function loginEmail(payload) {
  return apiRequest(`/fp01/login-email`, "POST", payload);
}
