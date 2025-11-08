import type { Task } from "./Task"
import type { Difficulty } from "./Difficulty"
// import type { Reward } from "./Reward"

export interface Quest {
  id: string
  title: string
  description?: string
  tasks: Task[]
  difficulty: Difficulty
  tags?: string[]
  deadline?: Date
  startedAt?: Date
  inProgress: boolean
  completedAt?: Date
}
