import type { Task } from "@/types/Task"
import { Checkbox } from "../ui/checkbox"
import { Button } from "../ui/button"
import { X } from "lucide-react"

interface Props {
  task: Task,
  onToggle: (id: string) => void
  onDelete: (id: string) => void
}

export default function TaskItem ({task, onToggle, onDelete}: Props) {
  return (
    <div className="flex justify-between px-3 py-2 items-center bg-muted rounded-lg">
      <label className="flex items-center gap-2 cursor-pointer">
        <Checkbox 
          checked={task.completed} 
          onCheckedChange={() => onToggle(task.id)}
        />
        <span 
          className={`${task.completed ? "line-through text-muted-foreground" : ""}`}
        >
          {task.title}
        </span>
      </label>

      <Button 
        variant="ghost"
        size="icon"
        onClick={() => onDelete(task.id)}
      >
        <X></X>
      </Button>
    </div>
  )
}