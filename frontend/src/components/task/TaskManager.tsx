import { useEffect, useState } from "react";
import { Card, CardContent, CardFooter, CardHeader, CardTitle } from "./ui/card";
import type { Task } from "@/types/Task";
import TaskInput from "./task/TaskInput";
import TaskList from "./task/TaskList";
import TaskFilter from "./task/TaskFilter";

export default function TaskManager() {
  const [tasks, setTasks] = useState<Task[]>([
    {id: "0", title: "Ebal tvoy rot", completed: false},
    {id: "1", title: "хуй пососал", completed: false},
    {id: "2", title: "дал в рот", completed: true},
  ])
  
  const [filter, setFilter] = useState<"all" | "active" | "completed">("all")

  useEffect(() => {
    const saved = localStorage.getItem("tasks")
    if (saved) setTasks(JSON.parse(saved))
  }, [])

  useEffect(() => {
    localStorage.setItem("tasks", JSON.stringify(tasks))
  }, [tasks])

  const addTask = (title: string) => {
    const newTask: Task = {
      id: crypto.randomUUID(),
      title,
      completed: false,
    }
    setTasks((prev) => [...prev, newTask])
  }

  const toggleTask = (id: string) => {
    setTasks((prev) => 
      prev.map((t) => (t.id === id ? { ...t, completed: !t.completed } : t))
    )
  }

  const deleteTask = (id: string) => {
    setTasks((prev) => prev.filter((t) => t.id !== id))
  }

  const filtered = tasks.filter((t) => {
    if (filter === "active") return !t.completed
    if (filter === "completed") return t.completed
    return true
  })

  return (
    <div>
      <Card>
        <CardContent>
          <TaskFilter current={filter} onChange={(f) => setFilter(f)}/>
          <TaskList 
            tasks={filtered} 
            toggleTask={toggleTask} 
            deleteTask={deleteTask}
          />
        </CardContent>
        <CardFooter>
          <TaskInput onAdd={addTask}/>
        </CardFooter>
      </Card>
    </div>
  )
}