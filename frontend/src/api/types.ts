
export interface ApiErrorResponse {
  code: string;
  message: string;
}

export interface ApiErrorData {
  status: number;
  code: string;
  message: string;
}

export interface PaginatedResponse<T> {
  items: T[];
  total: number;
  page: number;
  size: number;
}
