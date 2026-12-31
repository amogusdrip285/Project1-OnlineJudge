import { describe, it, expect, beforeEach } from "vitest";
import { render, screen, waitFor, fireEvent, within } from "@testing-library/react";
import { MemoryRouter, Route, Routes, useLocation } from "react-router-dom";
import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import ContestPage from "./ContestPage";

// Render ContestPage với môi trường Router và React Query.
function renderContestPage(initialEntry = "/contests/1") {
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
      <MemoryRouter initialEntries={[initialEntry]}>
        <Routes>
          <Route
            path="/contests/:contestId"
            element={<ContestPage />}
          />
          <Route
            path="/contests/:contestId/problems/:problemId"
            element={<div>Problem detail page</div>}
          />
        </Routes>
      </MemoryRouter>
    </QueryClientProvider>,
  );
}

describe("ContestPage", () => {
  beforeEach(() => {
    // student1 chưa có bài nộp trong mock seed.
    localStorage.setItem("oj_token", "mock-token:student1");
  });

  it("renders the contest and all five problems", async () => {
    renderContestPage();

    expect(
      await screen.findByText("Project 1 - 2026.1"),
    ).toBeInTheDocument();

    expect(
      await screen.findByText(
        "Week 1 - Add Subtract Multiplication Division of A and B",
      ),
    ).toBeInTheDocument();

    expect(
      screen.getByText("Week 1 - Convert hh:mm:ss to seconds"),
    ).toBeInTheDocument();

    expect(
      screen.getByText("Week 1 - Convert a text to uppercase"),
    ).toBeInTheDocument();

    expect(
      screen.getByText("Week 1 - Sum of an array"),
    ).toBeInTheDocument();

    expect(
      screen.getByText("Week 1 - Max of three numbers"),
    ).toBeInTheDocument();
  });

  it("displays Easy level for all five problems", async () => {
    renderContestPage();

    const easyLabels = await screen.findAllByText("Easy");

    expect(easyLabels).toHaveLength(5);
  });

  it("shows incomplete status for student1", async () => {
    renderContestPage();

    await screen.findByText(
      "Week 1 - Add Subtract Multiplication Division of A and B",
    );

    const table = screen.getByRole("table");
    const rows = within(table).getAllByRole("row");

    // Row đầu tiên là header.
    expect(rows).toHaveLength(6);

    for (const row of rows.slice(1)) {
      expect(within(row).getByText("—")).toBeInTheDocument();
      expect(within(row).queryByText("✓")).not.toBeInTheDocument();
    }
  });

  it("updates the URL when searching for a problem", async () => {
    render(
      <QueryClientProvider
        client={
          new QueryClient({
            defaultOptions: {
              queries: {
                retry: false,
                gcTime: 0,
              },
            },
          })
        }
      >
        <MemoryRouter initialEntries={["/contests/1"]}>
          <Routes>
            <Route
              path="/contests/:contestId"
              element={
                <>
                  <ContestPage />
                  <LocationDisplay />
                </>
              }
            />
          </Routes>
        </MemoryRouter>
      </QueryClientProvider>,
    );

    await screen.findByText(
      "Week 1 - Add Subtract Multiplication Division of A and B",
    );

    const searchInput = screen.getByLabelText("Search problems");

    fireEvent.change(searchInput, {
      target: { value: "uppercase" },
    });

    await waitFor(
      () => {
        expect(
          screen.getByTestId("current-location"),
        ).toHaveTextContent("search=uppercase");
      },
      { timeout: 2000 },
    );

    expect(
      await screen.findByText("Week 1 - Convert a text to uppercase"),
    ).toBeInTheDocument();

    expect(
      screen.queryByText("Week 1 - Sum of an array"),
    ).not.toBeInTheDocument();
  });
});

function LocationDisplay() {
  const location = useLocation();

  return (
    <div data-testid="current-location">
      {location.pathname + location.search}
    </div>
  );
}