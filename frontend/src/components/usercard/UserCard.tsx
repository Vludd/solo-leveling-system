import { Card, CardContent, CardHeader, CardTitle } from "../ui/card";
import { Avatar, AvatarFallback, AvatarImage } from "../ui/avatar";
import { Separator } from "../ui/separator";
import { Progress } from "../ui/progress";
import { type LucideIcon } from "lucide-react";
import { maxAttributeLevel, userStats } from "@/data/userData";
import type { HTMLAttributes } from "react";
import { cn } from "@/lib/utils";

const Stat = ({ icon: Icon, label, value }: { icon?: LucideIcon, label: string, value: number }) => {
  return (
    <div className="flex justify-between border-b border-primary/10 pb-1">
      <div className="flex gap-2 items-center min-w-0">
        {Icon && <Icon className="w-4 h-4 text-primary shrink-0" />}
        <span className="truncate">{label}</span>
      </div>
      <span className="font-semibold text-foreground">{value}</span>
    </div>
  )
}

export const UserCard = ({className}: HTMLAttributes<HTMLDivElement>) => {
  const rank = userStats.rank
  const currentXp = userStats.xp
  const level = userStats.level

  const maxXp = level * 100
  const progress = (currentXp / maxXp) * 100

  return (
    <Card 
      className={cn(
        "w-full min-w-0 sm:min-w-[16rem] md:min-w-[20rem] bg-indigo-400/10 border-indigo-200/10 shadow-[0_0_25px_rgba(124,134,251,0.25)]", 
        className
      )}
    >
      <CardHeader>
        <CardTitle className="text-primary tracking-wide pb-2">
          USER STATUS
        </CardTitle>
        <Separator className="w-40 h-px mx-auto bg-gradient-to-r from-transparent via-primary to-transparent" />
      </CardHeader>

      <CardContent className="w-full space-y-6 pt-6">
        {/* TOP BLOCK */}
        <div className="flex items-center gap-6">
          {/* AVATAR + NAME */}
          <div className="flex flex-col items-center gap-2 min-w-[96px]">
            <p className="font-semibold text-center">Rank: {rank}</p>
            <Avatar className="w-20 h-20 shrink-0 border border-primary/40 shadow-[0_0_15px_rgba(147,51,234,0.5)]">
              <AvatarImage src="https://picsum.photos/200/200" />
              <AvatarFallback className="bg-black text-primary">
                UN
              </AvatarFallback>
            </Avatar>

            <span className="text-sm font-semibold tracking-wide text-foreground">
              ShadowUser
            </span>
          </div>

          {/* STATS */}
          <div className="flex flex-col gap-2 text-sm w-full min-w-0">
            {userStats.skills.map(s => (
              <Stat 
                icon={s.icon} 
                label={s.title} 
                value={Math.round(s.xp / maxAttributeLevel)} 
              />
            ))}
          </div>
        </div>

        {/* LEVEL BAR */}
        <div className="space-y-2">
          <Progress
            value={progress}
            className="h-2 bg-primary/10"
          />

          <div className="flex justify-between text-xs text-muted-foreground">
            <span>{currentXp} XP</span>
            <span className="text-primary font-semibold">
              LVL {level}
            </span>
            <span>{maxXp} XP</span>
          </div>
        </div>
      </CardContent>
    </Card>
  )
}