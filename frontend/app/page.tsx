"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";

import { parseRepo } from "../lib/api";

export default function HomePage() {
  const router = useRouter();
  const [repoUrl, setRepoUrl] = useState("");
  const [loading, setLoading] = useState(false);

  const onParse = async () => {
    setLoading(true);
    try {
      const result = await parseRepo(repoUrl);
      router.push(`/map/${result.repoId}`);
    } finally {
      setLoading(false);
    }
  };

  return (
    <main style={{ padding: 20 }}>
      <h1>RepoMindMap</h1>
      <p>Enter a public GitHub repo URL and generate a connectivity graph.</p>
      <input
        value={repoUrl}
        onChange={(event) => setRepoUrl(event.target.value)}
        placeholder="https://github.com/org/repo"
        style={{ width: 420, marginRight: 8 }}
      />
      <button onClick={onParse} disabled={loading || repoUrl.length < 8}>
        {loading ? "Parsing..." : "Parse"}
      </button>
    </main>
  );
}
