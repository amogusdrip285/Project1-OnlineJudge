import { useEffect, useState } from "react";
import type { SyntheticEvent } from "react";
import {
  Alert,
  Box,
  CircularProgress,
  Container,
  Paper,
  Tab,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Tabs,
  TextField,
  Typography,
} from "@mui/material";
import { useNavigate, useParams, useSearchParams } from "react-router-dom";
import { useQuery } from "@tanstack/react-query";

import {
  getContest,
  listProblems,
  listSubmissions,
} from "../api/endpoints";

import type {
  Problem,
  Submission,
} from "../api/types";

import LevelChip from "../components/LevelChip";
import StatusChip from "../components/StatusChip";

const PAGE_SIZES = [5, 10, 25];

type ContestTab = "problems" | "submissions";

function getPositiveNumber(value: string | null, fallback: number) {
  const parsed = Number(value);
  return Number.isInteger(parsed) && parsed > 0 ? parsed : fallback;
}

function formatDate(value: string) {
  return new Intl.DateTimeFormat("vi-VN", {
    dateStyle: "short",
    timeStyle: "short",
  }).format(new Date(value));
}

export default function ContestPage() {
  const { contestId } = useParams();
  const [searchParams] = useSearchParams();

  if (!contestId) {
    return <Alert severity="error">Contest ID không hợp lệ.</Alert>;
  }

  const searchFromUrl = searchParams.get("search") ?? "";

  return (<ContestPageContent key={`${contestId}-${searchFromUrl}`} contestId={contestId} />);
}

function ContestPageContent({ contestId }: { contestId: string }) {
  const navigate = useNavigate();
  const [searchParams, setSearchParams] = useSearchParams();

  const tabParam = searchParams.get("tab");
  const activeTab: ContestTab =
    tabParam === "submissions" ? "submissions" : "problems";

  const page = getPositiveNumber(searchParams.get("page"), 1);
  const sizeFromUrl = getPositiveNumber(searchParams.get("size"), 10);
  const pageSize = PAGE_SIZES.includes(sizeFromUrl) ? sizeFromUrl : 10;

  const searchFromUrl = searchParams.get("search") ?? "";

  const [searchInput, setSearchInput] = useState(searchFromUrl);

  const [debouncedSearch, setDebouncedSearch] =
    useState(searchFromUrl);

  // Debounce tìm kiếm 300 ms.
  useEffect(() => {
    const timer = window.setTimeout(() => {
      const normalizedSearch = searchInput.trim();

      setDebouncedSearch(normalizedSearch);
    }, 300);

    return () => window.clearTimeout(timer);
  }, [searchInput]);

  // Cập nhật URL sau khi debounce hoàn tất.
  useEffect(() => {
    if (debouncedSearch === searchFromUrl) return;

    const next = new URLSearchParams(searchParams);

    if (debouncedSearch) {
      next.set("search", debouncedSearch);
    } else {
      next.delete("search");
    }

    next.set("page", "1");

    setSearchParams(next, { replace: true });
  }, [
    debouncedSearch,
    searchFromUrl,
    searchParams,
    setSearchParams,
  ]);

  const updateUrl = (
    updates: Record<string, string | null>,
  ) => {
    const next = new URLSearchParams(searchParams);

    Object.entries(updates).forEach(([key, value]) => {
      if (value === null || value === "") {
        next.delete(key);
      } else {
        next.set(key, value);
      }
    });

    setSearchParams(next);
  };

  const contestQuery = useQuery({
    queryKey: ["contest", contestId],
    queryFn: () => getContest(contestId),
  });

  const problemsQuery = useQuery({
    queryKey: [
      "problems",
      contestId,
      page,
      pageSize,
      searchFromUrl,
    ],
    queryFn: () =>
      listProblems(contestId, {
        page,
        size: pageSize,
        search: searchFromUrl || undefined,
      }),
    enabled: activeTab === "problems",
  });

  const submissionsQuery = useQuery({
    queryKey: [
      "submissions",
      contestId,
      page,
      pageSize,
    ],
    queryFn: () =>
      listSubmissions(contestId, {
        page,
        size: pageSize,
      }),
    enabled: activeTab === "submissions",
  });

  const contest = contestQuery.data;
  const problems = problemsQuery.data;
  const submissions = submissionsQuery.data;

  const handleTabChange = (
    _: SyntheticEvent,
    newTab: ContestTab,
  ) => {
    updateUrl({
      tab: newTab === "problems" ? null : newTab,
      page: "1",
    });
  };

  const handlePageChange = (newPage: number) => {
    updateUrl({ page: String(newPage) });
  };

  const handlePageSizeChange = (newSize: number) => {
    updateUrl({
      size: String(newSize),
      page: "1",
    });
  };

  const loading =
    contestQuery.isLoading ||
    (activeTab === "problems" && problemsQuery.isLoading) ||
    (activeTab === "submissions" && submissionsQuery.isLoading);

  const error =
    contestQuery.error ||
    (activeTab === "problems" ? problemsQuery.error : submissionsQuery.error);

  if (loading) {
    return (
      <Box display="flex" justifyContent="center" py={8}>
        <CircularProgress />
      </Box>
    );
  }

  if (error) {
    return (
      <Container maxWidth="lg" sx={{ py: 4 }}>
        <Alert severity="error">
          Không thể tải dữ liệu cuộc thi. Vui lòng thử lại.
        </Alert>
      </Container>
    );
  }

  if (!contest) {
    return (
      <Alert severity="warning">
        Không tìm thấy cuộc thi.
      </Alert>
    );
  }

  return (
    <Container maxWidth="lg" sx={{ py: 4 }}>
      <Box mb={3}>
        <Typography variant="h4" fontWeight={700}>
          {contest.title}
        </Typography>

        <Typography color="text.secondary" mt={1}>
          Mã cuộc thi: {contest.code}
        </Typography>

        <Typography color="text.secondary">
          {formatDate(contest.start_time)} -{" "}
          {formatDate(contest.end_time)}
        </Typography>
      </Box>

      {problems && (
        <Paper sx={{ p: 2, mb: 3 }}>
          <Typography variant="h6">
            Points earned: {problems.total_points_earned} / Max
            points: {problems.total_max_points}
          </Typography>
        </Paper>
      )}

      <Paper>
        <Tabs
          value={activeTab}
          onChange={handleTabChange}
          aria-label="Contest tabs"
        >
          <Tab label="Problems" value="problems" />
          <Tab label="Submissions" value="submissions" />
        </Tabs>

        {activeTab === "problems" && (
          <Box p={2}>
            <TextField
              fullWidth
              size="small"
              label="Search problems"
              placeholder="Search by code or title..."
              value={searchInput}
              onChange={(event) => setSearchInput(event.target.value)}
              sx={{ mb: 2 }}
            />

            <ProblemsTable
              problems={problems?.items ?? []}
              onSelect={(problemId) =>
                navigate(
                  `/contests/${contestId}/problems/${problemId}`,
                )
              }
            />

            <PaginationBar
              page={page}
              size={pageSize}
              total={problems?.total ?? 0}
              onPageChange={handlePageChange}
              onSizeChange={handlePageSizeChange}
            />
          </Box>
        )}

        {activeTab === "submissions" && (
          <Box p={2}>
            <SubmissionsTable
              submissions={submissions?.items ?? []}
              onSelect={(submissionId) =>
                navigate(`/submissions/${submissionId}`)
              }
            />

            <PaginationBar
              page={page}
              size={pageSize}
              total={submissions?.total ?? 0}
              onPageChange={handlePageChange}
              onSizeChange={handlePageSizeChange}
            />
          </Box>
        )}
      </Paper>
    </Container>
  );
}

function ProblemsTable({
  problems,
  onSelect,
}: {
  problems: Problem[];
  onSelect: (id: number) => void;
}) {
  return (
    <TableContainer>
      <Table>
        <TableHead>
          <TableRow>
            <TableCell>Problem</TableCell>
            <TableCell>Code</TableCell>
            <TableCell>Level</TableCell>
            <TableCell align="right">Points earned</TableCell>
            <TableCell align="right">Max points</TableCell>
            <TableCell align="center">Complete</TableCell>
          </TableRow>
        </TableHead>

        <TableBody>
          {problems.length === 0 ? (
            <TableRow>
              <TableCell colSpan={6} align="center">
                No problems found.
              </TableCell>
            </TableRow>
          ) : (
            problems.map((problem) => (
              <TableRow
                key={problem.id}
                hover
                sx={{ cursor: "pointer" }}
                onClick={() => onSelect(problem.id)}
              >
                <TableCell>
                  <Typography color="primary" fontWeight={600}>
                    {problem.title}
                  </Typography>
                </TableCell>

                <TableCell>{problem.code}</TableCell>

                <TableCell>
                  <LevelChip level={problem.level} />
                </TableCell>

                <TableCell align="right">
                  {problem.points_earned}
                </TableCell>

                <TableCell align="right">
                  {problem.max_points}
                </TableCell>

                <TableCell align="center">
                  {problem.is_complete ? "✓" : "—"}
                </TableCell>
              </TableRow>
            ))
          )}
        </TableBody>
      </Table>
    </TableContainer>
  );
}

function SubmissionsTable({
  submissions,
  onSelect,
}: {
  submissions: Submission[];
  onSelect: (id: number) => void;
}) {
  return (
    <TableContainer>
      <Table>
        <TableHead>
          <TableRow>
            <TableCell>Time</TableCell>
            <TableCell>Problem</TableCell>
            <TableCell>Language</TableCell>
            <TableCell>Status</TableCell>
            <TableCell align="right">Score</TableCell>
          </TableRow>
        </TableHead>

        <TableBody>
          {submissions.length === 0 ? (
            <TableRow>
              <TableCell colSpan={5} align="center">
                No submissions found.
              </TableCell>
            </TableRow>
          ) : (
            submissions.map((submission) => (
              <TableRow
                key={submission.id}
                hover
                sx={{ cursor: "pointer" }}
                onClick={() => onSelect(submission.id)}
              >
                <TableCell>
                  {formatDate(submission.created_at)}
                </TableCell>

                <TableCell>{submission.problem_title}</TableCell>

                <TableCell>{submission.language}</TableCell>

                <TableCell>
                  <StatusChip status={submission.status} />
                </TableCell>

                <TableCell align="right">
                  {submission.score} / {submission.max_points}
                </TableCell>
              </TableRow>
            ))
          )}
        </TableBody>
      </Table>
    </TableContainer>
  );
}

function PaginationBar({
  page,
  size,
  total,
  onPageChange,
  onSizeChange,
}: {
  page: number;
  size: number;
  total: number;
  onPageChange: (page: number) => void;
  onSizeChange: (size: number) => void;
}) {
  const totalPages = Math.max(1, Math.ceil(total / size));

  return (
    <Box
      display="flex"
      alignItems="center"
      justifyContent="space-between"
      flexWrap="wrap"
      gap={2}
      mt={2}
    >
      <Box display="flex" alignItems="center" gap={1}>
        <Typography variant="body2">Rows per page:</Typography>

        <TextField
          select
          size="small"
          value={size}
          onChange={(event) =>
            onSizeChange(Number(event.target.value))
          }
          SelectProps={{ native: true }}
          sx={{ width: 85 }}
        >
          {PAGE_SIZES.map((value) => (
            <option key={value} value={value}>
              {value}
            </option>
          ))}
        </TextField>
      </Box>

      <Box display="flex" alignItems="center" gap={2}>
        <Typography variant="body2">
          Page {page} / {totalPages}
        </Typography>

        <button
          type="button"
          disabled={page <= 1}
          onClick={() => onPageChange(page - 1)}
        >
          Previous
        </button>

        <button
          type="button"
          disabled={page >= totalPages}
          onClick={() => onPageChange(page + 1)}
        >
          Next
        </button>
      </Box>
    </Box>
  );
}
