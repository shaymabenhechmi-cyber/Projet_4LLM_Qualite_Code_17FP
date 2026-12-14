import { apiRequest } from "./http.js";

export function addFeedback(payload) {
  return apiRequest(`/fp17/feedback`, "POST", payload);
}
