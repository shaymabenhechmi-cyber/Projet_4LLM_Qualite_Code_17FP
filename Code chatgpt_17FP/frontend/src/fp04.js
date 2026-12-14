import { apiRequest } from "./http.js";

export function registerExternal(payload) {
  return apiRequest(`/fp04/register-external`, "POST", payload);
}
