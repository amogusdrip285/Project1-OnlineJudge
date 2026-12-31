import { Box, Tooltip, useMediaQuery, useTheme } from '@mui/material'
import { useTranslation } from 'react-i18next'
import { Link } from 'react-router-dom'

import { Balloon } from './Balloon'
import { problemLetter } from '../lib/balloons'
import { useLocalized } from '../lib/localized'

export interface RackProblem {
  id: number
  position: number
  title: string
  title_vi: string
  points_earned: number
  max_points: number
}

interface BalloonRackProps {
  problems: RackProblem[]
  linkTo: (problem: RackProblem) => string
  rise?: number
  size?: number
}

/** Progress in a contest: a balloon per problem. Its height and fill show the points earned. */
export function BalloonRack({ problems, linkTo, rise = 64, size }: BalloonRackProps) {
  const { t } = useTranslation()
  const { pick } = useLocalized()
  const phone = useMediaQuery(useTheme().breakpoints.down('sm'))
  // Few problems get big balloons; long contests still fit without much scrolling.
  const width = size ?? (problems.length > 16 ? 34 : phone || problems.length > 9 ? 46 : 62)
  const height = (width * 82) / 64
  const tether = 14
  return (
    <Box
      component="ul"
      aria-label={t('rack.label')}
      sx={{
        listStyle: 'none',
        m: 0,
        px: 0.5,
        pt: 0.5,
        display: 'flex',
        gap: problems.length > 16 ? 0.75 : { xs: 1.25, sm: width > 50 ? 3.5 : 2 },
        overflowX: 'auto',
        overflowY: 'hidden',
        scrollbarWidth: 'thin',
        borderBottom: '3px solid',
        borderColor: 'sky.deep',
      }}
    >
      {problems.map((problem) => {
        const level = problem.max_points > 0 ? problem.points_earned / problem.max_points : 0
        const lift = Math.round(rise * level)
        const text = t('rack.problem', {
          letter: problemLetter(problem.position),
          title: pick(problem.title, problem.title_vi),
          earned: problem.points_earned,
          max: problem.max_points,
        })
        return (
          <Box component="li" key={problem.id} sx={{ flex: '0 0 auto' }}>
            <Tooltip title={text} disableInteractive>
              <Box
                component={Link}
                to={linkTo(problem)}
                aria-label={text}
                sx={{
                  display: 'flex',
                  alignItems: 'flex-end',
                  width,
                  height: rise + height + tether,
                  borderRadius: 2,
                  '&:focus-visible': { outlineOffset: '-3px' },
                  '&:hover .rack-balloon': { rotate: '4deg' },
                }}
              >
                <Box
                  sx={{
                    display: 'flex',
                    flexDirection: 'column',
                    alignItems: 'center',
                    color: 'text.secondary',
                  }}
                >
                  <Box
                    className="rack-balloon"
                    sx={{ transition: 'rotate .25s ease-out', transformOrigin: '50% 130%' }}
                  >
                    <Balloon position={problem.position} level={level} size={width} />
                  </Box>
                  <Box
                    sx={{
                      width: '1.5px',
                      height: lift + tether,
                      bgcolor: 'currentColor',
                      opacity: 0.55,
                      transition: 'height 1s cubic-bezier(.2,.8,.2,1)',
                      '@starting-style': { height: tether },
                    }}
                  />
                </Box>
              </Box>
            </Tooltip>
          </Box>
        )
      })}
    </Box>
  )
}
