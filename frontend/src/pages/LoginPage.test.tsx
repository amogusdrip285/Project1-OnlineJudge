import { beforeEach, describe, expect, it, vi } from "vitest";
import { fireEvent, render, screen, waitFor } from "@testing-library/react";
import { MemoryRouter, Route, Routes, useLocation } from "react-router-dom";
import LoginPage from "./LoginPage";

const { mockLogin } = vi.hoisted(() => ({
  mockLogin: vi.fn(),
}));

vi.mock("../auth/useAuth", () => ({
  useAuth: () => ({
    login: mockLogin,
  }),
}));

function LocationDisplay() {
  const location = useLocation();

  return (
    <div data-testid="current-location">
      {location.pathname + location.search}
    </div>
  );
}

function renderLoginPage(initialEntry = "/login") {
  return render(
    <MemoryRouter initialEntries={[initialEntry]}>
      <Routes>
        <Route path="/login" element={<LoginPage />} />
        <Route path="*" element={<div>Destination page</div>} />
      </Routes>
      <LocationDisplay />
    </MemoryRouter>,
  );
}

describe("LoginPage", () => {
  beforeEach(() => {
    mockLogin.mockReset();
  });

  it("shows an error message when login fails", async () => {
    mockLogin.mockRejectedValueOnce(
      new Error("Invalid username or password"),
    );

    renderLoginPage();

    fireEvent.click(
      screen.getByRole("button", { name: "Đăng nhập" }),
    );

    expect(
      await screen.findByRole("alert"),
    ).toHaveTextContent("Invalid username or password");

    expect(mockLogin).toHaveBeenCalledWith({
      username: "student1",
      password: "123456",
    });
  });

  it("redirects to the next URL after successful login", async () => {
    mockLogin.mockResolvedValueOnce(undefined);

    renderLoginPage("/login?next=%2Fcontests%2F42");

    fireEvent.click(
      screen.getByRole("button", { name: "Đăng nhập" }),
    );

    await waitFor(() => {
      expect(screen.getByTestId("current-location")).toHaveTextContent(
        "/contests/42",
      );
    });

    expect(mockLogin).toHaveBeenCalledWith({
      username: "student1",
      password: "123456",
    });
  });
});