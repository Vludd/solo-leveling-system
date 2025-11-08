import { Button } from "../ui/button"
import { ButtonGroup } from "../ui/button-group"

interface Props {
  current: "all" | "active" | "completed"
  onChange: (f: "all" | "active" | "completed") => void
}

export default function TaskFilter({current, onChange}: Props) {
  const filters = ["all", "active", "completed"] as const

  return (
    <div className="flex justify-end">
      <ButtonGroup>
        {filters.map((f) => (
          <Button
            key={f}
            onClick={() => onChange(f)}
            disabled={current === f}
            variant="outline"
            className="cursor-pointer"
          >
            {f}
          </Button>
        ))}
      </ButtonGroup>
    </div>
  )
}