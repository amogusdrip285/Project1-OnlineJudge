
import { useEffect } from "react";
import {
  Alert,
  Box,
  CircularProgress,
  Container,
  Paper,
  Stack,
  Typography,
} from "@mui/material";

import {
  useQuery,
  useQueryClient,
} from "@tanstack/react-query";

import { useParams } from "react-router-dom";

import { getSubmission } from "../api/endpoints";
import type { SubmissionStatus } from "../api/types";

import StatusChip from "../components/StatusChip";

const PROCESSING_STATUSES: SubmissionStatus[] = [
  "PENDING",
  "JUDGING",
];

function formatDate(value: string) {
  return new Intl.DateTimeFormat("vi-VN", {
    dateStyle: "medium",
    timeStyle: "medium",
  }).format(new Date(value));
}

function isProcessing(status: SubmissionStatus) {
  return PROCESSING_STATUSES.includes(status);
}

function getErrorMessage(error: unknown) {
  if (
    typeof error === "object" &&
    error !== null &&
    "message" in error
  ) {
    return String(error.message);
  }

  return "Không thể tải thông tin submission.";
}

export default function SubmissionPage() {
  const { submissionId } = useParams();

  if (!submissionId) {
    return (
      <Alert severity="error">
        Submission ID không hợp lệ.
      </Alert>
    );
  }

  return (
    <SubmissionPageContent submissionId={submissionId} />
  );
}

function SubmissionPageContent({
  submissionId,
}: {
  submissionId: string;
}) {
  const queryClient = useQueryClient();

  const submissionQuery = useQuery({
    queryKey: ["submission", submissionId],

    queryFn: () => getSubmission(submissionId),

    // Polling mỗi 1.5 giây khi đang chấm.
    refetchInterval: (query) => {
      const status = query.state.data?.status;

      return status && isProcessing(status)
        ? 1500
        : false;
    },

    // Không polling khi tab trình duyệt bị ẩn.
    refetchIntervalInBackground: false,

    // Tải lại khi người dùng quay lại tab.
    refetchOnWindowFocus: true,
  });

  const submission = submissionQuery.data;

  // Khi đã có kết quả cuối cùng, làm mới danh sách Problems
  // để điểm số được cập nhật khi quay lại ContestPage.
  const submissionStatus = submission?.status;
  const submissionContestId = submission?.contest_id;

  useEffect(() => {
    if (
      submissionStatus &&
      submissionContestId !== undefined &&
      !isProcessing(submissionStatus)
    ) {
      void queryClient.invalidateQueries({
        queryKey: ["problems", String(submissionContestId)],
      });
    }
  }, [
    submissionStatus,
    submissionContestId,
    queryClient,
  ]);

  if (submissionQuery.isLoading) {
    return (
      <Box display="flex" justifyContent="center" py={8}>
        <CircularProgress />
      </Box>
    );
  }

  if (submissionQuery.isError) {
    return (
      <Container maxWidth="md" sx={{ py: 4 }}>
        <Alert severity="error">
          {getErrorMessage(submissionQuery.error)}
        </Alert>
      </Container>
    );
  }

  if (!submission) {
    return (
      <Alert severity="warning">
        Không tìm thấy submission.
      </Alert>
    );
  }

  const processing = isProcessing(submission.status);

  return (
    <Container maxWidth="md" sx={{ py: 4 }}>
      <Stack spacing={3}>
        <Box>
          <Typography variant="h4" fontWeight={700}>
            Submission #{submission.id}
          </Typography>

          <Typography color="text.secondary" mt={1}>
            {submission.problem_title}
          </Typography>
        </Box>

        <Paper sx={{ p: 3 }}>
          <Stack spacing={2}>
            <Box
              display="flex"
              justifyContent="space-between"
              alignItems="center"
            >
              <Typography fontWeight={600}>
                Status
              </Typography>

              <StatusChip status={submission.status} />
            </Box>

            {processing && (
              <Alert
                severity="info"
                icon={<CircularProgress size={18} />}
              >
                Your submission is being judged. This page will
                update automatically.
              </Alert>
            )}

            <Box
              display="grid"
              gridTemplateColumns={{
                xs: "1fr",
                sm: "1fr 1fr",
              }}
              gap={2}
            >
              <InfoItem
                label="Score"
                value={`${submission.score} / ${submission.max_points}`}
              />

              <InfoItem
                label="Tests passed"
                value={`${submission.tests_passed} / ${submission.tests_total}`}
              />

              <InfoItem
                label="Language"
                value={submission.language}
              />

              <InfoItem
                label="Submitted at"
                value={formatDate(submission.created_at)}
              />
            </Box>
          </Stack>
        </Paper>

        {submission.status === "CE" && (
          <Paper sx={{ p: 3 }}>
            <Typography variant="h6" fontWeight={700} mb={2}>
              Compilation Output
            </Typography>

            <Box
              component="pre"
              sx={{
                p: 2,
                bgcolor: "grey.900",
                color: "common.white",
                borderRadius: 1,
                overflowX: "auto",
                whiteSpace: "pre-wrap",
                overflowWrap: "anywhere",
                fontFamily: "monospace",
                fontSize: 13,
              }}
            >
              {submission.compile_output ||
                "No compilation output available."}
            </Box>
          </Paper>
        )}
      </Stack>
    </Container>
  );
}

function InfoItem({
  label,
  value,
}: {
  label: string;
  value: string;
}) {
  return (
    <Box>
      <Typography variant="body2" color="text.secondary">
        {label}
      </Typography>

      <Typography fontWeight={600}>
        {value}
      </Typography>
    </Box>
  );
}
