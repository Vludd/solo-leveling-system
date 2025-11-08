import type { Attribute } from "@/types/Attribute"
import { computeAttributeStats } from "@/types/AttributeStats"
import { useMemo } from "react"

export function useAttributeStats(attribute: Attribute) {
  return useMemo(() => computeAttributeStats(
    attribute.xp, attribute.maxLevel
  ), [attribute.xp, attribute.maxLevel])
}
