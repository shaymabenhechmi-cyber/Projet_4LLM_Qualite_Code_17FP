const API_BASE = import.meta.env.VITE_API_BASE || "http://127.0.0.1:5000";

export async function apiRequest(path, method = "GET", body) {
  const options = { method, headers: { "Content-Type": "application/json" } };
  if (body !== undefined) options.body = JSON.stringify(body);
  const response = await fetch(`${API_BASE}${path}`, options);
  const result = await response.json();
  if (!response.ok || result.ok === false) throw new Error(result.error || "Request failed");
  return result;
}
