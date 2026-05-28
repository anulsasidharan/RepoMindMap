"use client";

const MODES = ["Overview", "Module", "File", "Function", "Flow"] as const;

export default function ModeSelector({
  mode,
  setMode,
}: {
  mode: string;
  setMode: (mode: string) => void;
}) {
  return (
    <div style={{ display: "flex", gap: 8 }}>
      {MODES.map((candidate) => (
        <button key={candidate} onClick={() => setMode(candidate)} disabled={mode === candidate}>
          {candidate}
        </button>
      ))}
    </div>
  );
}
