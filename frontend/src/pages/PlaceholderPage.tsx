
import { Typography, Box } from "@mui/material";

interface PlaceholderPageProps {
  title: string;
}

export default function PlaceholderPage({
  title,
}: PlaceholderPageProps) {
  return (
    <Box>
      <Typography variant="h4" fontWeight={700}>
        {title}
      </Typography>

      <Typography
        color="text.secondary"
        sx={{ mt: 1 }}
      >
        This page is under development.
      </Typography>
    </Box>
  );
}
