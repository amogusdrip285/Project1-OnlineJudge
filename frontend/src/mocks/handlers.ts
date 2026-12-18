import { http, HttpResponse } from "msw";
import { mockUsers } from "./data";

export const handlers = [
  http.post(
    "*/api/auth/login",
    async ({ request }) => {
      const body = await request.json() as {
        username: string;
        password: string;
      };

      const user = mockUsers.find(
        (u) =>
          u.username === body.username &&
          u.password === body.password
      );

      if (!user) {
        return HttpResponse.json(
          {
            // Error envelope theo MASTER_PLAN
          },
          { status: 401 }
        );
      }

      return HttpResponse.json({
        // Login response theo MASTER_PLAN
      });
    },
  ),
];