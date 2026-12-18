
import { useSearchParams, useParams } from "react-router-dom";
import { Box, Typography } from "@mui/material";

type ContestTab = "problems" | "submissions";

export default function ContestPage() {
  const { contestId } = useParams();

  const [searchParams] = useSearchParams();

  const rawTab = searchParams.get("tab");

  const tab: ContestTab =
    rawTab === "submissions"
      ? "submissions"
      : "problems";

  const search = searchParams.get("search") ?? "";

  const page = Math.max(
    1,
    Number(searchParams.get("page")) || 1
  );

  const size = [5, 10, 25].includes(
    Number(searchParams.get("size"))
  )
    ? Number(searchParams.get("size"))
    : 10;

  return (
    <Box>
      <Typography variant="h4" fontWeight={700}>
        Contest Details
      </Typography>

      <Typography sx={{ mt: 2 }}>
        Contest ID: {contestId}
      </Typography>

      <Typography>
        Active tab: {tab}
      </Typography>

      <Typography>
        Search: {search}
      </Typography>

      <Typography>
        Page: {page}
      </Typography>

      <Typography>
        Page size: {size}
      </Typography>
    </Box>
  );
}
