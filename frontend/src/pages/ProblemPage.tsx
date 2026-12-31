
import { useState } from "react";
import {
  Alert,
  Box,
  Button,
  CircularProgress,
  Container,
  FormControl,
  InputLabel,
  MenuItem,
  Paper,
  Select,
  Snackbar,
  Stack,
  Typography,
} from "@mui/material";
import ContentCopyIcon from "@mui/icons-material/ContentCopy";
import SendIcon from "@mui/icons-material/Send";

import Editor, { loader } from "@monaco-editor/react";
import * as monaco from "monaco-editor";

loader.config({ monaco });
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";

import { useMutation, useQuery } from "@tanstack/react-query";
import { useNavigate, useParams } from "react-router-dom";

import {
  getProblem,
  submit,
} from "../api/endpoints";

import type {
  SubmitRequest,
} from "../api/types";

function getErrorMessage(error: unknown): string {
  if (
    typeof error === "object" &&
    error !== null &&
    "message" in error
  ) {
    return String(error.message);
  }

  return "Đã xảy ra lỗi. Vui lòng thử lại.";
}

function getErrorStatus(error: unknown): number | undefined {
  if (
    typeof error === "object" &&
    error !== null &&
    "status" in error
  ) {
    return Number(error.status);
  }

  return undefined;
}

function getEditorLanguage(language: string) {
  const normalized = language.toLowerCase();

  if (normalized.includes("python")) return "python";
  if (normalized.includes("java")) return "java";
  if (normalized.includes("cpp") || normalized.includes("c++")) {
    return "cpp";
  }
  if (normalized === "c") return "c";

  return "plaintext";
}

export default function ProblemPage() {
  const { contestId, problemId } = useParams();

  if (!contestId || !problemId) {
    return <Alert severity="error">Problem URL không hợp lệ.</Alert>;
  }

  return (
    <ProblemPageContent
      contestId={contestId}
      problemId={problemId}
    />
  );
}

function ProblemPageContent({
  contestId,
  problemId,
}: {
  contestId: string;
  problemId: string;
}) {
  const navigate = useNavigate();

  const [language, setLanguage] = useState("");
  const [sourceCode, setSourceCode] = useState(
    "// Write your solution here\n",
  );

  const [snackbar, setSnackbar] = useState({
    open: false,
    message: "",
    severity: "error" as "success" | "error",
  });

  const problemQuery = useQuery({
    queryKey: ["problem", contestId, problemId],
    queryFn: () => getProblem(contestId, problemId),
  });

  const submitMutation = useMutation({
    mutationFn: (payload: SubmitRequest) =>
      submit(contestId, problemId, payload),

    onSuccess: (result) => {
      navigate(`/submissions/${result.submission_id}`);
    },

    onError: (error: unknown) => {
      const status = getErrorStatus(error);

      let message = getErrorMessage(error);

      if (status === 413) {
        message = "Source code is too large (max 64 KB)";
      }

      // Không xóa sourceCode khi submit thất bại.
      setSnackbar({
        open: true,
        message,
        severity: "error",
      });
    },
  });

  const problem = problemQuery.data;

  const selectedLanguage =
    language || problem?.languages[0] || "";

  const handleSubmit = () => {
    if (!selectedLanguage) {
      setSnackbar({
        open: true,
        message: "Vui lòng chọn ngôn ngữ lập trình.",
        severity: "error",
      });
      return;
    }

    if (!sourceCode.trim()) {
      setSnackbar({
        open: true,
        message: "Source code không được để trống.",
        severity: "error",
      });
      return;
    }

    submitMutation.mutate({
      language: selectedLanguage,
      source_code: sourceCode,
    });
  };

  const copyText = async (text: string) => {
    try {
      await navigator.clipboard.writeText(text);

      setSnackbar({
        open: true,
        message: "Đã sao chép vào clipboard.",
        severity: "success",
      });
    } catch {
      setSnackbar({
        open: true,
        message: "Không thể sao chép nội dung.",
        severity: "error",
      });
    }
  };

  if (problemQuery.isLoading) {
    return (
      <Box display="flex" justifyContent="center" py={8}>
        <CircularProgress />
      </Box>
    );
  }

  if (problemQuery.isError) {
    return (
      <Container maxWidth="lg" sx={{ py: 4 }}>
        <Alert severity="error">
          Không thể tải đề bài: {getErrorMessage(problemQuery.error)}
        </Alert>
      </Container>
    );
  }

  if (!problem) {
    return <Alert severity="warning">Không tìm thấy đề bài.</Alert>;
  }

  return (
    <Container maxWidth="lg" sx={{ py: 4 }}>
      <Stack spacing={3}>
        <Box>
          <Typography variant="h4" fontWeight={700}>
            {problem.code}: {problem.title}
          </Typography>

          <Typography color="text.secondary" mt={1}>
            Time limit: {problem.time_limit_ms} ms
            {" | "}
            Memory limit: {problem.memory_limit_mb} MB
          </Typography>

          <Typography color="text.secondary">
            Points: {problem.points_earned} / {problem.max_points}
          </Typography>
        </Box>

        <Paper sx={{ p: 3 }}>
          <Typography variant="h6" fontWeight={700} mb={2}>
            Problem Statement
          </Typography>

          <Box
            sx={{
              "& pre": {
                overflowX: "auto",
                p: 2,
                bgcolor: "grey.100",
                borderRadius: 1,
              },
              "& code": {
                fontFamily: "monospace",
              },
              "& img": {
                maxWidth: "100%",
              },
            }}
          >
            <ReactMarkdown remarkPlugins={[remarkGfm]}>
              {problem.statement_md}
            </ReactMarkdown>
          </Box>
        </Paper>

        <Paper sx={{ p: 3 }}>
          <Typography variant="h6" fontWeight={700} mb={2}>
            Sample Test Cases
          </Typography>

          <Stack spacing={2}>
            {problem.samples.map((sample, index) => (
              <Box key={index}>
                <Typography fontWeight={600} mb={1}>
                  Sample {index + 1}
                </Typography>

                <Box
                  display="grid"
                  gridTemplateColumns={{
                    xs: "1fr",
                    md: "1fr 1fr",
                  }}
                  gap={2}
                >
                  <Box>
                    <Box
                      display="flex"
                      justifyContent="space-between"
                      alignItems="center"
                      mb={1}
                    >
                      <Typography variant="body2">
                        Input
                      </Typography>

                      <Button
                        size="small"
                        startIcon={<ContentCopyIcon />}
                        onClick={() => copyText(sample.input)}
                      >
                        Copy
                      </Button>
                    </Box>

                    <Paper
                      variant="outlined"
                      sx={{
                        p: 2,
                        bgcolor: "grey.50",
                        whiteSpace: "pre-wrap",
                        fontFamily: "monospace",
                      }}
                    >
                      {sample.input}
                    </Paper>
                  </Box>

                  <Box>
                    <Box
                      display="flex"
                      justifyContent="space-between"
                      alignItems="center"
                      mb={1}
                    >
                      <Typography variant="body2">
                        Output
                      </Typography>

                      <Button
                        size="small"
                        startIcon={<ContentCopyIcon />}
                        onClick={() => copyText(sample.output)}
                      >
                        Copy
                      </Button>
                    </Box>

                    <Paper
                      variant="outlined"
                      sx={{
                        p: 2,
                        bgcolor: "grey.50",
                        whiteSpace: "pre-wrap",
                        fontFamily: "monospace",
                      }}
                    >
                      {sample.output}
                    </Paper>
                  </Box>
                </Box>
              </Box>
            ))}
          </Stack>
        </Paper>

        <Paper sx={{ p: 3 }}>
          <Typography variant="h6" fontWeight={700} mb={2}>
            Submit Solution
          </Typography>

          <FormControl fullWidth sx={{ mb: 2 }}>
            <InputLabel id="language-label">
              Programming Language
            </InputLabel>

            <Select
              labelId="language-label"
              value={selectedLanguage}
              label="Programming Language"
              onChange={(event) => setLanguage(event.target.value)}
            >
              {problem.languages.map((item) => (
                <MenuItem key={item} value={item}>
                  {item}
                </MenuItem>
              ))}
            </Select>
          </FormControl>

          <Box
            sx={{
              border: 1,
              borderColor: "divider",
              borderRadius: 1,
              overflow: "hidden",
            }}
          >
            <Editor
              height="450px"
              language={getEditorLanguage(selectedLanguage)}
              value={sourceCode}
              onChange={(value) => setSourceCode(value ?? "")}
              theme="vs-dark"
              options={{
                minimap: { enabled: false },
                fontSize: 14,
                automaticLayout: true,
                scrollBeyondLastLine: false,
                tabSize: 4,
              }}
            />
          </Box>

          <Box display="flex" justifyContent="flex-end" mt={2}>
            <Button
              variant="contained"
              startIcon={
                submitMutation.isPending ? (
                  <CircularProgress size={18} color="inherit" />
                ) : (
                  <SendIcon />
                )
              }
              disabled={submitMutation.isPending}
              onClick={handleSubmit}
            >
              {submitMutation.isPending
                ? "Submitting..."
                : "Submit"}
            </Button>
          </Box>
        </Paper>
      </Stack>

      <Snackbar
        open={snackbar.open}
        autoHideDuration={5000}
        onClose={() =>
          setSnackbar((current) => ({
            ...current,
            open: false,
          }))
        }
        anchorOrigin={{
          vertical: "bottom",
          horizontal: "right",
        }}
      >
        <Alert
          severity={snackbar.severity}
          onClose={() =>
            setSnackbar((current) => ({
              ...current,
              open: false,
            }))
          }
        >
          {snackbar.message}
        </Alert>
      </Snackbar>
    </Container>
  );
}
