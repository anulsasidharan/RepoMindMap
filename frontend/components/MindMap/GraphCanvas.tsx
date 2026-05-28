"use client";

import { useEffect, useRef } from "react";
import cytoscape from "cytoscape";

import { useGraphStore } from "../../store/graphStore";

export default function GraphCanvas() {
  const containerRef = useRef<HTMLDivElement | null>(null);
  const { nodes, edges, focusedNodeId } = useGraphStore();

  useEffect(() => {
    if (!containerRef.current) {
      return;
    }

    const cy = cytoscape({
      container: containerRef.current,
      elements: [
        ...nodes.map((node) => ({ data: { id: node.id, label: node.label } })),
        ...edges.map((edge) => ({
          data: { id: edge.id, source: edge.source, target: edge.target },
        })),
      ],
      style: [
        { selector: "node", style: { label: "data(label)", "font-size": 11 } },
        { selector: "edge", style: { width: 1, "line-color": "#999", "target-arrow-shape": "triangle" } },
        { selector: ".dimmed", style: { opacity: 0.15 } },
      ],
      layout: { name: "cose" },
    });

    if (focusedNodeId) {
      cy.elements().addClass("dimmed");
      const focused = cy.$id(focusedNodeId).closedNeighborhood();
      focused.removeClass("dimmed");
    }

    return () => {
      cy.destroy();
    };
  }, [nodes, edges, focusedNodeId]);

  return <div ref={containerRef} style={{ width: "100%", height: "100%" }} />;
}
