"use client";

import { create } from "zustand";

type FilterState = {
  edgeTypes: Record<string, boolean>;
  toggleEdgeType: (edgeType: string) => void;
};

const defaultEdgeTypes = {
  imports: true,
  calls: true,
  extends: true,
  implements: true,
  depends_on: true,
};

export const useFilterStore = create<FilterState>((set) => ({
  edgeTypes: defaultEdgeTypes,
  toggleEdgeType: (edgeType) =>
    set((state) => ({
      edgeTypes: { ...state.edgeTypes, [edgeType]: !state.edgeTypes[edgeType] },
    })),
}));
