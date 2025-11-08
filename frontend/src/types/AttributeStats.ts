const nearLevelPercent = 75;
const xpPerLevel = 100

export interface AttributeStats {
  level: number
  progressPercent: number
  xpToNextLevel: number
  isMaxLevel: boolean
  isNearLevelUp: boolean
}

export function computeAttributeStats(xp: number, maxLevel: number): AttributeStats {
  const level = Math.floor(xp / xpPerLevel)
  const remainder = xp % xpPerLevel
  const isMaxLevel = level >= maxLevel
  const progressPercent = remainder !== 0 ? remainder : isMaxLevel ? xpPerLevel : 0
  const xpToNextLevel = isMaxLevel ? 0 : xpPerLevel - remainder
  const isNearLevelUp = !isMaxLevel && progressPercent >= nearLevelPercent

  return { level, progressPercent, xpToNextLevel, isMaxLevel, isNearLevelUp }
}
