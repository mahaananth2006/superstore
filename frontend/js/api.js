/**
 * Centralized API client for communicating with the Flask backend.
 */
const API_BASE_URL = window.SUPERSTORE_API_BASE || "http://127.0.0.1:5000/api";

function buildQueryString(filters = {}) {
  const params = new URLSearchParams();
  Object.entries(filters).forEach(([key, value]) => {
    if (value && value !== "all") {
      params.append(key, value);
    }
  });
  const qs = params.toString();
  return qs ? `?${qs}` : "";
}

async function fetchJson(endpoint, filters = {}) {
  const url = `${API_BASE_URL}${endpoint}${buildQueryString(filters)}`;
  const response = await fetch(url, {
    method: "GET",
    headers: { Accept: "application/json" },
  });

  let payload;
  try {
    payload = await response.json();
  } catch (err) {
    throw new Error(`Invalid JSON response from ${endpoint} (HTTP ${response.status})`);
  }

  if (!response.ok || payload.status === "error") {
    throw new Error(payload.message || `API request failed with status ${response.status}`);
  }
  return payload;
}

export const SuperstoreApi = {
  getHealth: () => fetchJson("/health"),
  getFilterOptions: () => fetchJson("/filters"),
  getOverview: (filters) => fetchJson("/analysis/overview", filters),
  getKpis: (filters) => fetchJson("/kpis", filters),
};

