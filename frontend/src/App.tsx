
import {
  Routes,
  Route,
  Navigate,
} from "react-router-dom";

import Layout from "./components/layout/Layout";
import PlaceholderPage from "./pages/PlaceholderPage";
import ContestPage from "./pages/ContestPage";

function App() {
  return (
    <Routes>
      {/* Login */}
      <Route
        path="/login"
        element={<PlaceholderPage title="Login" />}
      />

      {/* Main application layout */}
      <Route element={<Layout />}>
        {/* Contest list */}
        <Route
          path="/contests"
          element={
            <PlaceholderPage title="Programming Contests" />
          }
        />

        {/* Contest details: tabs controlled by query params */}
        <Route
          path="/contests/:contestId"
          element={<ContestPage />}
        />

        {/* Problem details */}
        <Route
          path="/contests/:contestId/problems/:problemId"
          element={
            <PlaceholderPage title="Problem Details" />
          }
        />

        {/* Submission details */}
        <Route
          path="/submissions/:submissionId"
          element={
            <PlaceholderPage title="Submission Details" />
          }
        />
      </Route>

      {/* Default redirect */}
      <Route
        path="/"
        element={<Navigate to="/contests" replace />}
      />

      {/* Unknown routes */}
      <Route
        path="*"
        element={<Navigate to="/contests" replace />}
      />
    </Routes>
  );
}

export default App;
