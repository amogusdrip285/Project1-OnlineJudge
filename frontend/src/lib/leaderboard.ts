type CellState = 'full' | 'partial' | 'zero' | 'none'

export function cellState(score: number, attempts: number, max: number): CellState {
  if (attempts === 0) return 'none'
  if (score >= max) return 'full'
  return score > 0 ? 'partial' : 'zero'
}
