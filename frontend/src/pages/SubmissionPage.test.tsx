import { describe, it, expect, beforeEach} from "vitest";
import {
  render,
  screen,
  waitFor,
} from "@testing-library/react";
import { MemoryRouter, Route, Routes } from "react-router-dom";
import {
  QueryClient,
  QueryClientProvider,
} from "@tanstack/react-query";
import { http, HttpResponse } from "msw";

import { server } from "../test/server";
import SubmissionPage from "./SubmissionPage";

const API = "*/api";

function renderSubmissionPage(submissionId = "1") {
  const queryClient = new QueryClient({
    defaultOptions: {
      queries: {
        retry: false,
        gcTime: 0,
      },
    },
  });

  return render(
    <QueryClientProvider client={queryClient}>
      <MemoryRouter
        initialEntries={[`/submissions/${submissionId}`]}
      >
        <Routes>
          <Route
            path="/submissions/:submissionId"
            element={<SubmissionPage />}
          />
        </Routes>
      </MemoryRouter>
    </QueryClientProvider>,
  );
}

const baseSubmission = {
  id: 1,
  contest_id: 1,
  problem_id: 1,
  problem_title: "Week 1 - Add Subtract Multiplication Division of A and B",
  language: "cpp",
  status: "AC",
  score: 100,
  max_points: 100,
  tests_passed: 10,
  tests_total: 10,
  compile_output: "",
  created_at: "2026-12-30T10:00:00Z",
};

describe("SubmissionPage", () => {
  beforeEach(() => {
    localStorage.setItem("oj_token", "mock-token:student1");
  });

  it("renders submission details successfully", async () => {
    server.use(
      http.get(`${API}/submissions/1`, () => {
        return HttpResponse.json(baseSubmission);
      }),
    );

    renderSubmissionPage("1");

    expect(
      await screen.findByText("Submission #1"),
    ).toBeInTheDocument();

    expect(
      screen.getByText(baseSubmission.problem_title),
    ).toBeInTheDocument();

    expect(screen.getByText("Accepted")).toBeInTheDocument();
    expect(screen.getByText("100 / 100")).toBeInTheDocument();
    expect(screen.getByText("10 / 10")).toBeInTheDocument();
    expect(screen.getByText("cpp")).toBeInTheDocument();
  });

  it("displays compilation output when submission status is CE", async () => {
    const compileOutput =
      "main.cpp:5:10: error: expected ';' before 'return'";

    server.use(
      http.get(`${API}/submissions/2`, () => {
        return HttpResponse.json({
          ...baseSubmission,
          id: 2,
          status: "CE",
          score: 0,
          tests_passed: 0,
          compile_output: compileOutput,
        });
      }),
    );

    renderSubmissionPage("2");

    expect(
      await screen.findByText("Submission #2"),
    ).toBeInTheDocument();

    expect(
      screen.getByText("Compilation Output"),
    ).toBeInTheDocument();

    expect(
      screen.getByText(compileOutput),
    ).toBeInTheDocument();
  });

  it("polls while judging and stops after AC", async () => {
  let requestCount = 0;

  server.use(
    http.get(`${API}/submissions/3`, () => {
      requestCount += 1;

      if (requestCount === 1) {
        return HttpResponse.json({
          ...baseSubmission,
          id: 3,
          status: "JUDGING",
          score: 0,
          tests_passed: 0,
        });
      }

      return HttpResponse.json({
        ...baseSubmission,
        id: 3,
        status: "AC",
      });
    }),
  );

  renderSubmissionPage("3");

  // Xác nhận submission đang được chấm.
  expect(
    await screen.findByText(
      "Your submission is being judged. This page will update automatically.",
    ),
  ).toBeInTheDocument();

  // Đợi lần polling tiếp theo trả về AC.
  await waitFor(
    () => {
      expect(screen.getByText("Accepted")).toBeInTheDocument();
    },
    { timeout: 4000 },
  );

  // Request đầu tiên: JUDGING.
  // Request thứ hai: AC.
  expect(requestCount).toBe(2);
  });
});