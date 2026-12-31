/** Every problem has a letter and a balloon colour, like at an ICPC contest. The letter carries
 *  the identity; the colour repeats after ten problems. */
const COLORS = [
  { fill: '#e0444c', shade: '#b8313a', ink: '#ffffff' }, // red
  { fill: '#f6bd37', shade: '#d99a12', ink: '#17214a' }, // yellow
  { fill: '#3a5cf0', shade: '#2742c4', ink: '#ffffff' }, // blue
  { fill: '#1c8f5c', shade: '#127046', ink: '#ffffff' }, // green
  { fill: '#f388b8', shade: '#db5f98', ink: '#17214a' }, // pink
  { fill: '#7a4fe0', shade: '#5d35bd', ink: '#ffffff' }, // purple
  { fill: '#f78d3c', shade: '#dc6d18', ink: '#17214a' }, // orange
  { fill: '#35b5c4', shade: '#1b93a2', ink: '#17214a' }, // teal
  { fill: '#acd047', shade: '#8bad27', ink: '#17214a' }, // lime
  { fill: '#8d5b3d', shade: '#6d422a', ink: '#ffffff' }, // brown
] as const

export function balloonColor(position: number) {
  return COLORS[(Math.max(1, position) - 1) % COLORS.length]
}

/** 1 → A, 26 → Z, 27 → AA (contests here can have 50+ problems). */
export function problemLetter(position: number): string {
  let rest = Math.max(1, Math.floor(position))
  let letters = ''
  while (rest > 0) {
    rest -= 1
    letters = String.fromCharCode(65 + (rest % 26)) + letters
    rest = Math.floor(rest / 26)
  }
  return letters
}
