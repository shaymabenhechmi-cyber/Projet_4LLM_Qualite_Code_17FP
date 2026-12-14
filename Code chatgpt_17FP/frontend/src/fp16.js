import { apiRequest } from "./http.js";

export function getSharedConversation(linkOrId) {
  return apiRequest(`/fp16/shared/${encodeURIComponent(linkOrId)}`, "GET");
}
