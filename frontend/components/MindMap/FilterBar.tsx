"use client";

import { useFilterStore } from "../../store/filterStore";

export default function FilterBar() {
  const { edgeTypes, toggleEdgeType } = useFilterStore();
  return (
    <div style={{ display: "flex", gap: 10 }}>
      {Object.entries(edgeTypes).map(([edgeType, enabled]) => (
        <label key={edgeType}>
          <input type="checkbox" checked={enabled} onChange={() => toggleEdgeType(edgeType)} /> {edgeType}
        </label>
      ))}
    </div>
  );
}
