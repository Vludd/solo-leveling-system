import { cn } from "@/lib/utils";
import type { HTMLAttributes } from "react";
import { ChartContainer, ChartTooltip, ChartTooltipContent, type ChartConfig } from "../ui/chart";
import { Card, CardContent, CardDescription, CardFooter, CardHeader, CardTitle } from "../ui/card";
import { TrendingUp } from "lucide-react";

import { PolarAngleAxis, PolarGrid, Radar, RadarChart } from "recharts"
import { userStats } from "@/data/userData";

const chartConfig = {
  activity: {
    label: "Activity",
    color: "var(--color-purple-600)",
  },
} satisfies ChartConfig

export const UserActivity = ({ className }: HTMLAttributes<HTMLDivElement>) => {
  const skillsActivityData: {skill: string; activity: number}[] = []

  const randMin = 20
  const randMax = 80
  
  userStats.skills.map((s) => {
    const rand = Math.round(randMin + Math.random() * (randMax - randMin))
    skillsActivityData.push({ skill: s.title, activity: rand },)
  })

  return (
    <Card className={cn(
        "w-full min-w-0 sm:min-w-[16rem] md:min-w-[20rem] bg-indigo-400/10 border-indigo-200/10 shadow-[0_0_25px_rgba(124,134,251,0.25)]", 
        className
      )}
    >
      <CardHeader className="items-center pb-4">
        <CardTitle className="text-primary tracking-wide pb-2">
          SKILLS RADAR
        </CardTitle>
        <CardDescription>
          ...
        </CardDescription>
      </CardHeader>
      <CardContent className="pb-0">
        <ChartContainer
          config={chartConfig}
          className="mx-auto aspect-square max-h-[250px] min-w-xs"
        >
          <RadarChart data={skillsActivityData}>
            <ChartTooltip cursor={false} content={<ChartTooltipContent />} />
            <PolarAngleAxis dataKey="skill" />
            <PolarGrid />
            <Radar
              dataKey="activity"
              fill="var(--color-activity)"
              fillOpacity={0.6}
            />
          </RadarChart>
        </ChartContainer>
      </CardContent>
      <CardFooter className="flex-col gap-2 text-sm">
        <div className="flex items-center gap-2 leading-none font-medium">
          Trending up by 5.2% this month <TrendingUp className="h-4 w-4" />
        </div>
        <div className="text-muted-foreground flex items-center gap-2 leading-none">
          January - June 2024
        </div>
      </CardFooter>
    </Card>
  )
}