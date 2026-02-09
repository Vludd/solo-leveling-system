from enum import Enum


class QuestType(str, Enum):
    base = "base"
    daily = "daily"
    penalty = "penalty"
    endurance = "endurance"
    
class QuestDifficulty(str, Enum):
    trivial = "trivial",
    easy = "easy",
    normal = "normal",
    hard = "hard",
    extreme = "extreme",

class QuestStatus(str, Enum):
    active = "active"
    completed = "completed"
    failed = "failed"
    cancelled = "cancelled"
    
    @property
    def is_final(self) -> bool:
        return self in {self.completed, self.failed, self.cancelled}
