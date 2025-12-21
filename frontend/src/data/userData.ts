import type { Attribute } from "@/types/Attribute";
import type { UserStats } from "@/types/UserStats";

import { 
  Dna,
  Dumbbell, 
  Gauge, 
  HeartHandshake, 
  MessagesSquare, 
  Paintbrush 
} from "lucide-react";

export const maxAttributeLevel: number = 100;
export const userAttributes: Attribute[] = [
  { id: crypto.randomUUID(), title: "Intelligence", description: "Intelligence", xp: 576, maxLevel: maxAttributeLevel, icon: Dna },
  { id: crypto.randomUUID(), title: "Strength", description: "", xp: 321, maxLevel: maxAttributeLevel, icon: Dumbbell },
  { id: crypto.randomUUID(), title: "Creativity", description: "Creativity", xp: 331, maxLevel: maxAttributeLevel, icon: Paintbrush },
  { id: crypto.randomUUID(), title: "Communication", description: "", xp: 444, maxLevel: maxAttributeLevel, icon: MessagesSquare },
  { id: crypto.randomUUID(), title: "Discipline", description: "Discipline", xp: 890, maxLevel: maxAttributeLevel, icon: Gauge },
  { id: crypto.randomUUID(), title: "Empathy", description: "Empathy", xp: 650, maxLevel: maxAttributeLevel, icon: HeartHandshake },
];

export const userStats: UserStats = {
  rank:"E",
  level: 3,
  xp: 32,
  class: "Hacker",
  skills: userAttributes
}