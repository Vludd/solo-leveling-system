import { PlusIcon } from "lucide-react";
import { Button } from "../ui/button";
import { Input } from "../ui/input";
import { useState } from "react";
import { ButtonGroup } from "../ui/button-group";

interface Props {
  onAdd: (title: string) => void
}

export default function TaskInput({onAdd}: Props) {
  const [value, setValue] = useState("")

  const handleAdd = () => {
    const trimmed = value.trim()
    if (!trimmed) return
    onAdd(trimmed)
    setValue("")
  }
  
  return (
    <ButtonGroup className="flex justify-between w-full">
      <Input 
        type="text"
        value={value}
        onChange={(e) => setValue(e.target.value)}
        placeholder="New task..."
      />
      <Button
        variant="outline"
        onClick={handleAdd}
        className="cursor-pointer"
      >
        <PlusIcon />
      </Button>
    </ButtonGroup>
  )
}