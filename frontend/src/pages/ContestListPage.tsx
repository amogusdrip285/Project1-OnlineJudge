
import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";

import {
  Alert,
  Box,
  Card,
  CardContent,
  CircularProgress,
  Grid,
  Typography,
} from "@mui/material";

import { listContests } from "../api/endpoints";
import type { Contest } from "../api/types";

export default function ContestListPage() {
  const navigate = useNavigate();

  const [contests, setContests] = useState<Contest[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    let active = true;

    async function fetchContests() {
      try {
        setLoading(true);
        setError("");

        const response = await listContests({
          page: 1,
          size: 5,
        });

        if (active) {
          setContests(response.items);
        }
      } catch (err) {
        if (active) {
          setError(
            err instanceof Error
              ? err.message
              : "Cannot load contests.",
          );
        }
      } finally {
        if (active) {
          setLoading(false);
        }
      }
    }

    void fetchContests();

    return () => {
      active = false;
    };
  }, []);

  if (loading) {
    return (
      <Box display="flex" justifyContent="center" mt={5}>
        <CircularProgress />
      </Box>
    );
  }

  if (error) {
    return <Alert severity="error">{error}</Alert>;
  }

  return (
    <Box>
      <Typography variant="h4" fontWeight={700} mb={3}>
        Contest List
      </Typography>

      {contests.length === 0 ? (
        <Alert severity="info">
          No contests available.
        </Alert>
      ) : (
        <Grid container spacing={3}>
          {contests.map((contest) => (
            <Grid item xs={12} md={6} key={contest.id}>
              <Card
                sx={{
                  cursor: "pointer",
                  "&:hover": {
                    boxShadow: 6,
                  },
                }}
                onClick={() =>
                  navigate(`/contests/${contest.id}`)
                }
              >
                <CardContent>
                  <Typography
                    variant="h6"
                    fontWeight={700}
                  >
                    {contest.title}
                  </Typography>

                  <Typography color="text.secondary">
                    Code: {contest.code}
                  </Typography>

                  <Typography>
                    Problems: {contest.problem_count}
                  </Typography>

                  <Typography variant="body2" mt={1}>
                    Start: {new Date(
                      contest.start_time,
                    ).toLocaleString()}
                  </Typography>

                  <Typography variant="body2">
                    End: {new Date(
                      contest.end_time,
                    ).toLocaleString()}
                  </Typography>
                </CardContent>
              </Card>
            </Grid>
          ))}
        </Grid>
      )}
    </Box>
  );
}
