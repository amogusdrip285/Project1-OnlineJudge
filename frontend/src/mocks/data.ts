
/**
 * Mock seed data for frontend development.
 *
 * Lưu ý:
 * Đây là dữ liệu fixture nội bộ, chưa phải JSON response của API.
 * Ở Bước 5, chúng ta sẽ dùng schema API trong MASTER_PLAN §6.2
 * để xây dựng các handler trả về đúng cấu trúc Backend.
 */

export interface MockUser {
  username: string;
  password: string;
  full_name: string;
  role: "admin" | "student";
}

export interface MockContest {
  code: string;
  title: string;
  start_time: string;
  end_time: string;
  is_public: boolean;
}

export interface MockProblem {
  order_index: number;
  code: string;
  title: string;
  level: "easy" | "medium" | "hard";
  time_limit_ms: number;
  memory_limit_mb: number;
  max_points: number;
  test_count: number;
  sample_count: number;
  description: string;
}

export interface MockSubmissionSeed {
  username: string;
  problem_code: string;
  status: "AC" | "PARTIAL" | "CE";
  score: number;
  max_points: number;
  tests_passed: number;
  tests_total: number;
}

// D1: Các tài khoản dùng trong môi trường phát triển.
export const mockUsers: MockUser[] = [
  {
    username: "admin",
    password: "admin123",
    full_name: "Admin",
    role: "admin",
  },
  {
    username: "student1",
    password: "123456",
    full_name: "Nguyen Van A",
    role: "student",
  },
  {
    username: "student2",
    password: "123456",
    full_name: "Tran Thi B",
    role: "student",
  },
  {
    username: "student3",
    password: "123456",
    full_name: "Le Van C",
    role: "student",
  },
];

// D2: Cuộc thi seed.
export const mockContest: MockContest = {
  code: "project120261",
  title: "Project 1 - 2026.1",
  start_time: "2026-09-01T00:00:00Z",
  end_time: "2027-01-15T00:00:00Z",
  is_public: true,
};

// D3: Năm bài tập seed.
// Tất cả đều có level easy, time limit 1000 ms,
// memory limit 256 MB.
export const mockProblems: MockProblem[] = [
  {
    order_index: 1,
    code: "P_ADD_SUB_MUL_DIV",
    title: "Week 1 - Add Subtract Multiplication Division of A and B",
    level: "easy",
    time_limit_ms: 1000,
    memory_limit_mb: 256,
    max_points: 100,
    test_count: 10,
    sample_count: 1,
    description:
      "Read two non-negative integers a and b (b > 0), then output their sum, difference, product and integer quotient.",
  },
  {
    order_index: 2,
    code: "P_HHMMSS_TO_SECONDS",
    title: "Week 1 - Convert hh:mm:ss to seconds",
    level: "easy",
    time_limit_ms: 1000,
    memory_limit_mb: 256,
    max_points: 140,
    test_count: 10,
    sample_count: 1,
    description:
      "Convert a time value in hh:mm:ss format into the total number of seconds.",
  },
  {
    order_index: 3,
    code: "P_UPPERCASE_TEXT",
    title: "Week 1 - Convert a text to uppercase",
    level: "easy",
    time_limit_ms: 1000,
    memory_limit_mb: 256,
    max_points: 100,
    test_count: 8,
    sample_count: 1,
    description:
      "Read lines of text until EOF and output the same lines in uppercase.",
  },
  {
    order_index: 4,
    code: "P_SUM_OF_ARRAY",
    title: "Week 1 - Sum of an array",
    level: "easy",
    time_limit_ms: 1000,
    memory_limit_mb: 256,
    max_points: 120,
    test_count: 10,
    sample_count: 2,
    description:
      "Read n integers and calculate their sum. The input can contain up to 100000 integers.",
  },
  {
    order_index: 5,
    code: "P_MAX_OF_THREE",
    title: "Week 1 - Max of three numbers",
    level: "easy",
    time_limit_ms: 1000,
    memory_limit_mb: 256,
    max_points: 100,
    test_count: 6,
    sample_count: 1,
    description:
      "Read three numbers and output the largest one.",
  },
];

// Ba bài nộp mẫu đã được chấm của student2.
export const mockSubmissionSeeds: MockSubmissionSeed[] = [
  {
    username: "student2",
    problem_code: "P_MAX_OF_THREE",
    status: "AC",
    score: 100,
    max_points: 100,
    tests_passed: 6,
    tests_total: 6,
  },
  {
    username: "student2",
    problem_code: "P_ADD_SUB_MUL_DIV",
    status: "PARTIAL",
    score: 70,
    max_points: 100,
    tests_passed: 7,
    tests_total: 10,
  },
  {
    username: "student2",
    problem_code: "P_HHMMSS_TO_SECONDS",
    status: "CE",
    score: 0,
    max_points: 140,
    tests_passed: 0,
    tests_total: 10,
  },
];

// student1 bắt đầu với 0 điểm, chưa có bài nộp.
export const mockEmptyStudentSubmissions: MockSubmissionSeed[] = [];
