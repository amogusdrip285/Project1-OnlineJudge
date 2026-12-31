
import { Routes, Route, Navigate } from "react-router-dom";

import LoginPage from "./pages/LoginPage";
import ContestPage from "./pages/ContestPage";
import PlaceholderPage from "./pages/PlaceholderPage";
import ProtectedRoute from "./auth/ProtectedRoute";
import ContestListPage from "./pages/ContestListPage";
import ProblemPage from "./pages/ProblemPage";
import SubmissionPage from "./pages/SubmissionPage";

function App() {
  return (
    <Routes>
      {/* Public page */}
      <Route path="/login" element={<LoginPage />} />

      {/* Protected pages */}
      <Route element={<ProtectedRoute />}>
        <Route
          path="/"
          element={<Navigate to="/contests" replace />}
        />

        {/* Contest list */}
        <Route
          path="/contests"
          element={<ContestListPage />}
        />

        {/* Contest details */}
        <Route
          path="/contests/:contestId"
          element={<ContestPage />}
        />

        {/* Problem details */}
        <Route
          path="/contests/:contestId/problems/:problemId"
          element={<ProblemPage />}
        />

        {/* Submission details */}
        <Route
          path="/submissions/:submissionId"
          element={<SubmissionPage />}
        />
      </Route>

      {/* Not found */}
      <Route
        path="*"
        element={<PlaceholderPage title="Page Not Found" />}
      />
    </Routes>
  );
}

export default App;
