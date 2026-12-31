import { lazy } from 'react'
import { Route, Routes } from 'react-router-dom'

import { RequireAdmin, RequireAuth } from './auth/guards'
import { AppLayout } from './layout/AppLayout'
import { ContestPage } from './pages/ContestPage'
import { ContestsPage } from './pages/ContestsPage'
import { HistoryPage } from './pages/HistoryPage'
import { HomeGate } from './pages/HomeGate'
import { HomePage } from './pages/HomePage'
import { LoginPage } from './pages/LoginPage'
import { NotFoundPage } from './pages/NotFoundPage'
import { PracticePage } from './pages/PracticePage'
import { ProblemPage } from './pages/ProblemPage'
import { ProfilePage } from './pages/ProfilePage'
import { RegisterPage } from './pages/RegisterPage'
import { RoadmapPage } from './pages/RoadmapPage'
import { SubmissionPage } from './pages/SubmissionPage'

// Students never download the admin pages.
const adminPage = <Name extends string>(
  load: () => Promise<Record<Name, React.ComponentType>>,
  name: Name,
) => lazy(() => load().then((module) => ({ default: module[name] })))

const contestPages = () => import('./pages/admin/AdminContestPage')
const problemPages = () => import('./pages/admin/AdminProblemPage')
const AdminContestsPage = adminPage(
  () => import('./pages/admin/AdminContestsPage'),
  'AdminContestsPage',
)
const NewContestPage = adminPage(contestPages, 'NewContestPage')
const AdminContestPage = adminPage(contestPages, 'AdminContestPage')
const AdminProblemsPage = adminPage(
  () => import('./pages/admin/AdminProblemsPage'),
  'AdminProblemsPage',
)
const NewProblemPage = adminPage(problemPages, 'NewProblemPage')
const AdminProblemPage = adminPage(problemPages, 'AdminProblemPage')
const AdminUsersPage = adminPage(() => import('./pages/admin/AdminUsersPage'), 'AdminUsersPage')
const PlagiarismPage = adminPage(() => import('./pages/admin/PlagiarismPage'), 'PlagiarismPage')

export default function App() {
  return (
    <Routes>
      <Route path="/login" element={<LoginPage />} />
      <Route path="/register" element={<RegisterPage />} />
      <Route element={<HomeGate />}>
        <Route element={<RequireAuth />}>
          <Route element={<AppLayout />}>
            <Route index element={<HomePage />} />
          </Route>
        </Route>
      </Route>
      <Route element={<RequireAuth />}>
        <Route element={<AppLayout />}>
          <Route path="/contests" element={<ContestsPage />} />
          <Route path="/contests/:contestId" element={<ContestPage />} />
          <Route path="/contests/:contestId/problems/:problemId" element={<ProblemPage />} />
          <Route path="/submissions" element={<HistoryPage />} />
          <Route path="/submissions/:submissionId" element={<SubmissionPage />} />
          <Route path="/roadmap" element={<RoadmapPage />} />
          <Route path="/practice" element={<PracticePage />} />
          <Route path="/profile" element={<ProfilePage />} />
          <Route element={<RequireAdmin />}>
            <Route path="/admin/contests" element={<AdminContestsPage />} />
            <Route path="/admin/contests/new" element={<NewContestPage />} />
            <Route path="/admin/contests/:contestId" element={<AdminContestPage />} />
            <Route path="/admin/problems" element={<AdminProblemsPage />} />
            <Route path="/admin/problems/new" element={<NewProblemPage />} />
            <Route path="/admin/problems/:problemId" element={<AdminProblemPage />} />
            <Route path="/admin/users" element={<AdminUsersPage />} />
            <Route path="/admin/plagiarism/:jobId" element={<PlagiarismPage />} />
          </Route>
          <Route path="*" element={<NotFoundPage />} />
        </Route>
      </Route>
    </Routes>
  )
}
