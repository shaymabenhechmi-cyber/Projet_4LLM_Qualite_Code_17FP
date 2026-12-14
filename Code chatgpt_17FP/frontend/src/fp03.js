import { apiRequest } from "./http.js";

export function registerEmail(payload) {
  return apiRequest(`/fp03/register-email`, "POST", payload);
}
