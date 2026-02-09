from app.types.quest import QuestDifficulty as QD


DIFFICULTY_MULT: dict[QD, float] = {
    QD.trivial: 0.5,
    QD.easy: 1.0,
    QD.normal: 1.5,
    QD.hard: 2.5,
    QD.extreme: 4.0,
}
