export type Attribute =
  | "intelligence"
  | "strength"
  | "creativity"
  | "communication"
  | "discipline"
  | "empathy"

export const ATTRIBUTES: Record<Attribute, { label: string; icon: string; color: string }> = {
  intelligence: { label: "Intelligence", icon: "🧠", color: "#4A90E2" },
  strength: { label: "Strength", icon: "💪", color: "#E94E77" },
  creativity: { label: "Creativity", icon: "🎨", color: "#F5A623" },
  communication: { label: "Communication", icon: "💬", color: "#50E3C2" },
  discipline: { label: "Discipline", icon: "🧘", color: "#7B61FF" },
  empathy: { label: "Empathy", icon: "❤️", color: "#D0021B" },
}