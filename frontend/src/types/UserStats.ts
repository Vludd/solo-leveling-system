import type { Bonus } from "./Bonus"
import type { Attribute } from "./Attribute"

export type Rank = "E" | "D" | "C" | "B" | "A" | "S" | "SS"
export type Class = "Void Caster" | "Demon" | "Hacker" | "Monster" | "King" | "Undead"

export interface UserStats {
  rank: Rank
  level: number
  xp: number
  class: Class
  skills: Attribute[]
  bonuses?: Bonus[]
}