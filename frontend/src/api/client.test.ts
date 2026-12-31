import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import {
  apiRequest,
  ApiError,
  setToken,
} from "./client";

describe("API Client", () => {
  beforeEach(() => {
    localStorage.clear();

    // Tránh redirect khi kiểm thử HTTP 401.
    window.history.replaceState(null, "", "/login");

    vi.stubGlobal("fetch", vi.fn());
  });

  afterEach(() => {
    vi.unstubAllGlobals();
    vi.restoreAllMocks();
  });

  it("adds Bearer token to request header", async () => {
    setToken("test-jwt-token");

    vi.mocked(fetch).mockResolvedValue(
      new Response(JSON.stringify({ message: "Success" }), {
        status: 200,
        headers: {
          "Content-Type": "application/json",
        },
      }),
    );

    await apiRequest("/contests");

    const [, options] = vi.mocked(fetch).mock.calls[0];
    const headers = new Headers(options?.headers);

    expect(headers.get("Authorization")).toBe(
      "Bearer test-jwt-token",
    );
  });

  it("parses API error envelope into ApiError", async () => {
    vi.mocked(fetch).mockResolvedValue(
      new Response(
        JSON.stringify({
          error: {
            code: "VALIDATION_ERROR",
            message: "Invalid request",
          },
        }),
        {
          status: 400,
          headers: {
            "Content-Type": "application/json",
          },
        },
      ),
    );

    try {
      await apiRequest("/contests");
      throw new Error("Expected API request to fail");
    } catch (error) {
      expect(error).toBeInstanceOf(ApiError);
      expect(error).toMatchObject({
        status: 400,
        code: "VALIDATION_ERROR",
        message: "Invalid request",
      });
    }
  });

  it("clears token when receiving HTTP 401", async () => {
    setToken("expired-jwt-token");

    vi.mocked(fetch).mockResolvedValue(
      new Response(
        JSON.stringify({
          code: "UNAUTHORIZED",
          message: "Invalid or expired token",
        }),
        {
          status: 401,
          headers: {
            "Content-Type": "application/json",
          },
        },
      ),
    );

    await expect(apiRequest("/auth/me")).rejects.toMatchObject({
      status: 401,
      code: "UNAUTHORIZED",
    });

    expect(localStorage.getItem("oj_token")).toBeNull();
  });
});