import AttributesCard from "@/components/dashboard/Stats/AttributesCard";
import type { Attribute } from "@/types/Attribute";

import { 
  Dna,
  Dumbbell, 
  Gauge, 
  HeartHandshake, 
  MessagesSquare, 
  Paintbrush 
} from "lucide-react";

const maxAttributeLevel: number = 100;
const userAttributes: Attribute[] = [
  { id: crypto.randomUUID(), title: "Intelligence", description: "Intelligence", xp: 76, maxLevel: maxAttributeLevel, icon: Dna },
  { id: crypto.randomUUID(), title: "Strength", description: "", xp: 321, maxLevel: maxAttributeLevel, icon: Dumbbell },
  { id: crypto.randomUUID(), title: "Creativity", description: "Creativity", xp: 331, maxLevel: maxAttributeLevel, icon: Paintbrush },
  { id: crypto.randomUUID(), title: "Communication", description: "", xp: 444, maxLevel: maxAttributeLevel, icon: MessagesSquare },
  { id: crypto.randomUUID(), title: "Discipline", description: "Discipline", xp: 9990, maxLevel: maxAttributeLevel, icon: Gauge },
  { id: crypto.randomUUID(), title: "Empathy", description: "Empathy", xp: 10000, maxLevel: maxAttributeLevel, icon: HeartHandshake },
];

export default function Dashboard() {

  return(
    <div>
      <h2 className="text-2xl font-bold mb-4">Dashboard</h2>
      
      <div className="flex flex-wrap gap-2">
        <AttributesCard attributes={userAttributes} />
      </div>
    </div>
  )
}
