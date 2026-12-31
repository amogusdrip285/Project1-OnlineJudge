import { useId } from 'react'

import { balloonColor, problemLetter } from '../lib/balloons'

const BODY = 'M32 2C50 2 61 15 61 33 61 52 45 67 32 73 19 67 3 52 3 33 3 15 14 2 32 2Z'
const TOP = 2
const BOTTOM = 73

interface BalloonProps {
  position: number
  /** 0 = not solved (outline), 1 = full score; in between it fills from the bottom. */
  level?: number
  size?: number
  label?: string
}

export function Balloon({ position, level = 1, size = 32, label }: BalloonProps) {
  const clipId = useId()
  const color = balloonColor(position)
  const letter = label ?? problemLetter(position)
  const filled = level >= 1
  const surface = BOTTOM - (BOTTOM - TOP) * Math.min(1, Math.max(0, level))
  return (
    <svg
      width={size}
      height={(size * 82) / 64}
      viewBox="0 0 64 82"
      aria-hidden="true"
      style={{ display: 'block', flexShrink: 0 }}
    >
      {level > 0 && !filled && (
        <clipPath id={clipId}>
          <rect
            x="0"
            y={surface}
            width="64"
            height={82 - surface}
            style={{ transition: 'y .6s ease-out, height .6s ease-out' }}
          />
        </clipPath>
      )}
      <path
        d="m32 71 6 9H26z"
        fill={level > 0 ? color.shade : color.fill}
        opacity={level > 0 ? 1 : 0.5}
      />
      <path
        d={BODY}
        fill={color.fill}
        fillOpacity={filled ? 1 : 0.16}
        style={{ stroke: `color-mix(in srgb, ${color.fill}, #fff var(--balloon-lift, 0%))` }}
        strokeWidth={filled ? 0 : 3}
      />
      {level > 0 && !filled && <path d={BODY} fill={color.fill} clipPath={`url(#${clipId})`} />}
      {filled && (
        <path
          d="M14 27c1.500-7 5.500-11.500 11-13.500"
          fill="none"
          stroke="#fff"
          strokeOpacity="0.65"
          strokeWidth="4.500"
          strokeLinecap="round"
        />
      )}
      <text
        x="32"
        y="37"
        textAnchor="middle"
        dominantBaseline="central"
        fontFamily="'Anybody Variable', sans-serif"
        fontWeight="800"
        fontSize={letter.length > 1 ? 22 : 29}
        fill={filled ? color.ink : 'var(--mui-palette-text-primary)'}
      >
        {letter}
      </text>
    </svg>
  )
}
