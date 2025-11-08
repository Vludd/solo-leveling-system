import clsx from "clsx"
import { Button } from "@/components/ui/button"
import { Progress } from "@/components/ui/progress"
import { ChevronRight } from "lucide-react"

import { useAttributeStats } from "@/hooks/useAttributeStats"
import type { Attribute } from "@/types/Attribute"

interface Props {
  attribute: Attribute,
  toDetails: () => void
}

export function AttributeButton({attribute, toDetails}: Props) {
  const { progressPercent, level, isNearLevelUp, isMaxLevel } = useAttributeStats(attribute)

  const progressClass = clsx(
    "w-full transition-all",
    isNearLevelUp && "[&>div]:animate-pulse",
    isMaxLevel && "[&>div]:bg-gradient-to-r [&>div]:from-indigo-500 [&>div]:to-purple-700 [&>div]:animate-pulse"
  )
  
  return (
    <Button 
      variant="ghost" 
      className="flex justify-between h-auto cursor-pointer"
      onClick={toDetails}
    >
      <div className="flex items-center gap-2 w-full">
        <attribute.icon />
        <div className="flex flex-col gap-1 w-full">
          <p>{attribute.title}</p>
          <Progress value={progressPercent} className={progressClass} />
        </div>
        <div className="flex items-center gap-2">
          <p>{isMaxLevel ? "Max Level 🌟" : `Level: ${level}`}</p>
          <ChevronRight />
        </div>
      </div>
    </Button>
  )
}
