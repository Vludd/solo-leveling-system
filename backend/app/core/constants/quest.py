from app.types.quest import QuestType as QT


QUEST_TYPE_MULT: dict[QT, float] = {
    QT.base: 1.0,
    QT.daily: 1.2,
    QT.penalty: 0.7,
    QT.endurance: 2.0,
}
