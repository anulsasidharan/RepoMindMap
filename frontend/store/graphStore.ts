"use client";

import { create } from "zustand";

type GraphNode = {
  id: string;
  label: string;
  type: string;
  connectionCount: number;
};

type GraphEdge = {
  id: string;
  source: string;
  target: string;
  type: string;
};

type GraphState = {
  nodes: GraphNode[];
  edges: GraphEdge[];
  focusedNodeId: string | null;
  setGraph: (nodes: GraphNode[], edges: GraphEdge[]) => void;
  setFocusedNode: (nodeId: string | null) => void;
};

export const useGraphStore = create<GraphState>((set) => ({
  nodes: [],
  edges: [],
  focusedNodeId: null,
  setGraph: (nodes, edges) => set({ nodes, edges }),
  setFocusedNode: (nodeId) => set({ focusedNodeId: nodeId }),
}));
