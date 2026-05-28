"use client";

import { useEffect } from "react";
import { useParams } from "next/navigation";

import FileTree from "../../../components/FileExplorer/FileTree";
import GraphCanvas from "../../../components/MindMap/GraphCanvas";
import { fetchGraph } from "../../../lib/api";
import { useGraphStore } from "../../../store/graphStore";

export default function MapPage() {
  const params = useParams<{ repoId: string }>();
  const { nodes, edges, setGraph, setFocusedNode } = useGraphStore();

  useEffect(() => {
    fetchGraph(params.repoId).then((graph) => {
      setGraph(graph.nodes, graph.edges);
    });
  }, [params.repoId, setGraph]);

  return (
    <main style={{ display: "grid", gridTemplateColumns: "320px 1fr", height: "100vh" }}>
      <aside style={{ borderRight: "1px solid #ddd" }}>
        <FileTree nodes={nodes} onSelect={setFocusedNode} />
      </aside>
      <section>
        <header style={{ padding: "10px 12px", borderBottom: "1px solid #ddd" }}>
          Nodes: {nodes.length} | Edges: {edges.length}
        </header>
        <div style={{ height: "calc(100vh - 42px)" }}>
          <GraphCanvas />
        </div>
      </section>
    </main>
  );
}
