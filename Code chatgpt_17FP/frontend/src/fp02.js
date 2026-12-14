import { apiRequest } from "./http.js";

export function loginExternal(payload) {
  return apiRequest(`/fp02/login-external`, "POST", payload);
}
