const API_BASE = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";

export type ParseResponse = { repoId: string; status: string };

export async function parseRepo(repoUrl: string): Promise<ParseResponse> {
  const response = await fetch(`${API_BASE}/api/repos/parse`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ repoUrl }),
  });
  if (!response.ok) {
    throw new Error("Failed to parse repository.");
  }
  return response.json();
}

export async function fetchGraph(repoId: string) {
  const response = await fetch(`${API_BASE}/api/repos/${repoId}/graph`);
  if (!response.ok) {
    throw new Error("Failed to fetch graph.");
  }
  return response.json();
}
