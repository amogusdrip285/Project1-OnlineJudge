import { Box } from '@mui/material'
import ReactMarkdown from 'react-markdown'
import remarkGfm from 'remark-gfm'

/** Safe by default: react-markdown never renders raw HTML from the source. */
export function Markdown({ children }: { children: string }) {
  return (
    <Box
      sx={{
        typography: 'body1',
        lineHeight: 1.7,
        maxWidth: '76ch',
        overflowWrap: 'anywhere',
        '& > *': { my: 0 },
        '& > * + *': { mt: 1.25 },
        '& h1, & h2, & h3, & h4': { typography: 'h3' },
        '& > * + :is(h1, h2, h3, h4)': { mt: 3 },
        '& > :is(h1, h2, h3, h4) + *': { mt: 0.75 },
        '& ul, & ol': { pl: 3 },
        '& li > p': { my: 0 },
        '& a': { color: 'primary.main' },
        '& img': { maxWidth: '100%', borderRadius: 1 },
        '& code': {
          fontSize: '0.88em',
          bgcolor: 'primary.light',
          borderRadius: 0.5,
          px: '0.35em',
          py: '0.1em',
        },
        '& pre': {
          bgcolor: 'background.default',
          border: '1px solid',
          borderColor: 'divider',
          borderRadius: 1,
          p: 1.5,
          overflowX: 'auto',
          lineHeight: 1.5,
        },
        '& pre code': { bgcolor: 'transparent', p: 0 },
        '& blockquote': {
          mx: 0,
          px: 2,
          py: 1,
          bgcolor: 'sky.main',
          borderRadius: 1.5,
          '& p': { my: 0 },
        },
        '& table': { borderCollapse: 'collapse', display: 'block', overflowX: 'auto' },
        '& th, & td': { border: '1px solid', borderColor: 'divider', px: 1.5, py: 0.75 },
      }}
    >
      <ReactMarkdown
        remarkPlugins={[remarkGfm]}
        components={{
          // The page title is the only h1; authors usually start at ###.
          h1: 'h2',
          h3: 'h2',
          h4: 'h3',
          a: ({ href, children: text }) => (
            <a href={href} target="_blank" rel="noopener noreferrer">
              {text}
            </a>
          ),
        }}
      >
        {children}
      </ReactMarkdown>
    </Box>
  )
}
