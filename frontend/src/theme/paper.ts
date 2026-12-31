const line = (strength: number, step: number) =>
  ['0deg', '90deg'].map(
    (angle) =>
      `repeating-linear-gradient(${angle}, rgb(255 255 255 / calc(${strength} * var(--paper-lines, 1))) 0 1px, transparent 1px ${step}px)`,
  )
/** Squared paper of a Vietnamese exercise book: small squares, four to a big one. */
export const SQUARED_PAPER = [...line(0.16, 32), ...line(0.07, 8)].join(', ')
