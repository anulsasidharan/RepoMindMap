"use client";

type TreeNode = {
  id: string;
  label: string;
  type: string;
};

export default function FileTree({
  nodes,
  onSelect,
}: {
  nodes: TreeNode[];
  onSelect: (nodeId: string) => void;
}) {
  return (
    <div style={{ padding: 8, overflowY: "auto", height: "100%" }}>
      {nodes.map((node) => (
        <button
          key={node.id}
          onClick={() => onSelect(node.id)}
          style={{ display: "block", width: "100%", textAlign: "left", marginBottom: 6 }}
        >
          {node.type}: {node.label}
        </button>
      ))}
    </div>
  );
}
