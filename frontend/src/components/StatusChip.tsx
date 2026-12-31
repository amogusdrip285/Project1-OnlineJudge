
import { Chip } from "@mui/material";
import type { SubmissionStatus } from "../api/types";

interface StatusChipProps {
  status: SubmissionStatus;
}

const statusConfig: Record<
  SubmissionStatus,
  {
    label: string;
    color:
      | "default"
      | "success"
      | "error"
      | "warning"
      | "info";
  }
> = {
  PENDING: { label: "Pending", color: "warning" },
  JUDGING: { label: "Judging", color: "info" },
  AC: { label: "Accepted", color: "success" },
  WA: { label: "Wrong Answer", color: "error" },
  TLE: { label: "Time Limit Exceeded", color: "error" },
  MLE: { label: "Memory Limit Exceeded", color: "error" },
  RE: { label: "Runtime Error", color: "error" },
  CE: { label: "Compilation Error", color: "error" },
  PARTIAL: { label: "Partial", color: "warning" },
  SE: { label: "System Error", color: "error" },
};

export default function StatusChip({ status }: StatusChipProps) {
  const config = statusConfig[status];

  return (
    <Chip
      label={config.label}
      color={config.color}
      size="small"
    />
  );
}
