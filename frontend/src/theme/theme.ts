import { createTheme } from '@mui/material/styles'
import type {} from '@mui/material/themeCssVarsAugmentation'

import { dark, darkAccents, light, lightAccents, type Accent, type AccentName } from './palette'

export const DISPLAY_FONT = "'Anybody Variable', 'Be Vietnam Pro', sans-serif"
export const MONO_FONT = "'JetBrains Mono Variable', ui-monospace, Consolas, monospace"

declare module '@mui/material/styles' {
  interface Palette {
    sky: { main: string; deep: string }
    accent: Record<AccentName, Accent>
  }
  interface PaletteOptions {
    sky?: { main: string; deep: string }
    accent?: Record<AccentName, Accent>
  }
}

/** Headings use the wide cut of Anybody: letters that look inflated, like the balloons. */
const display = (size: string, weight = 750, width = 118) => ({
  fontFamily: DISPLAY_FONT,
  fontSize: size,
  fontWeight: weight,
  fontStretch: `${width}%`,
  lineHeight: 1.15,
  letterSpacing: '-0.01em',
  textWrap: 'balance' as const,
})

export const theme = createTheme({
  cssVariables: { colorSchemeSelector: 'data-theme' },
  colorSchemes: {
    light: {
      palette: {
        primary: { main: '#2947d9', dark: '#1c34ab', light: '#dfe6ff', contrastText: '#ffffff' },
        info: { main: '#2947d9' },
        success: { main: '#0f6642' },
        warning: { main: '#93560a' },
        error: { main: '#bd2c36' },
        background: { default: light.page, paper: light.paper },
        text: { primary: light.text, secondary: light.muted },
        divider: light.line,
        sky: { main: '#cbe1ff', deep: '#a5c9fb' },
        accent: lightAccents,
      },
    },
    dark: {
      palette: {
        primary: { main: '#8fb0ff', dark: '#abc4ff', light: '#2d3a60', contrastText: '#12182b' },
        info: { main: darkAccents.blue.main },
        success: { main: darkAccents.green.main },
        warning: { main: darkAccents.yellow.main },
        error: { main: darkAccents.red.main },
        background: { default: dark.page, paper: dark.paper },
        text: { primary: dark.text, secondary: dark.muted },
        divider: dark.line,
        action: { hover: 'rgba(200, 212, 255, 0.07)' },
        sky: { main: '#262d43', deep: '#46527a' },
        accent: darkAccents,
      },
    },
  },
  shape: { borderRadius: 10 },
  typography: {
    fontFamily: "'Be Vietnam Pro', system-ui, sans-serif",
    fontSize: 14,
    h1: display('clamp(1.75rem, 1.4rem + 1.4vw, 2.375rem)'),
    h2: display('1.375rem', 700, 112),
    h3: display('1.0625rem', 700, 106),
    h4: { fontSize: '1rem', fontWeight: 600 },
    body1: { fontSize: '0.9375rem', lineHeight: 1.6 },
    body2: { fontSize: '0.875rem', lineHeight: 1.55 },
    caption: { fontSize: '0.8125rem', lineHeight: 1.45 },
    button: { textTransform: 'none', fontWeight: 600, fontSize: '0.875rem' },
  },
  components: {
    MuiCssBaseline: {
      styleOverrides: {
        'code, pre, kbd': { fontFamily: MONO_FONT },
        ':focus-visible': {
          outline: '3px solid var(--mui-palette-primary-main)',
          outlineOffset: '2px',
        },
        '@media (prefers-reduced-motion: reduce)': {
          '*, *::before, *::after': {
            animationDuration: '0.01ms !important',
            animationIterationCount: '1 !important',
            transitionDuration: '0.01ms !important',
            scrollBehavior: 'auto !important',
          },
        },
      },
    },
    MuiButton: {
      defaultProps: { disableElevation: true },
      styleOverrides: {
        root: {
          borderRadius: 999,
          paddingInline: 18,
          transition: 'background-color .15s, border-color .15s, transform .12s',
          '&:active': { transform: 'scale(.97)' },
        },
        sizeLarge: { fontSize: '1rem', paddingInline: 26, paddingBlock: 10 },
        text: { paddingInline: 12 },
      },
    },
    MuiPaper: {
      styleOverrides: {
        root: ({ theme: t, ownerState }) => ({
          backgroundImage: 'none',
          // In the dark a shadow is invisible: what floats is lighter instead.
          ...(ownerState.elevation && t.applyStyles('dark', { backgroundColor: dark.raised })),
        }),
      },
    },
    MuiTableCell: {
      styleOverrides: {
        root: ({ theme: t }) => ({ borderColor: t.vars.palette.divider, paddingBlock: 12 }),
        head: ({ theme: t }) => ({
          color: t.vars.palette.text.secondary,
          fontWeight: 500,
          fontSize: '0.8125rem',
          paddingBlock: 10,
          whiteSpace: 'nowrap',
        }),
      },
    },
    MuiTab: {
      styleOverrides: { root: { minHeight: 48, paddingInline: 14, fontWeight: 600 } },
    },
    MuiTabs: { styleOverrides: { indicator: { height: 3, borderRadius: 3 } } },
    MuiTooltip: { defaultProps: { arrow: true, enterDelay: 250 } },
    MuiDialog: { styleOverrides: { paper: { borderRadius: 18 } } },
    MuiMenu: {
      styleOverrides: { paper: { borderRadius: 14, marginTop: 6 } },
    },
    MuiOutlinedInput: {
      styleOverrides: {
        notchedOutline: ({ theme: t }) => t.applyStyles('dark', { borderColor: '#5b637a' }),
      },
    },
    MuiTextField: { defaultProps: { size: 'small' } },
    MuiSelect: { defaultProps: { size: 'small' } },
    MuiAlert: { styleOverrides: { root: { borderRadius: 12 } } },
  },
})
