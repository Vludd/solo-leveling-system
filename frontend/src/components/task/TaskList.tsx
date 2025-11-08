import type { Task } from "@/types/Task"
import TaskItem from "./TaskItem"

interface Props {
  tasks: Task[]
  toggleTask: (id: string) => void
  deleteTask: (id: string) => void
}

export default function TaskList({tasks, toggleTask, deleteTask}: Props) {
  return (
    <div className="mt-4 space-y-2">
      {tasks.map(task => (
        <TaskItem
          key={task.id}
          task={task}
          onToggle={toggleTask}
          onDelete={deleteTask}
        />
      ))}

      {tasks.length === 0 && (
        <p className="text-muted-foreground text-center py-4">
          No tasks found
        </p>
      )}
    </div>
  )
}