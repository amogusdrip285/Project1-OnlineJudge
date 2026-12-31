
import { Chip } from "@mui/material";
import type { ProblemLevel } from "../api/types";

interface LevelChipProps {
  level: ProblemLevel;
}

const levelConfig = {
  easy: { label: "Easy", color: "success" as const },
  medium: { label: "Medium", color: "warning" as const },
  hard: { label: "Hard", color: "error" as const },
};

export default function LevelChip({ level }: LevelChipProps) {
  const config = levelConfig[level];

  return (
    <Chip
      label={config.label}
      color={config.color}
      size="small"
      variant="outlined"
    />
  );
}
