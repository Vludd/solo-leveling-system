from enum import Enum

class QuestType(str, Enum):
    base = "Base"
    daily = "Daily"
    penalty = "Penalty"
    endurance = "Endurance"
