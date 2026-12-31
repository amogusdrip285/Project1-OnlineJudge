
import { TablePagination } from "@mui/material";

interface PaginationProps {
  page: number;
  rowsPerPage: number;
  total: number;
  onPageChange: (page: number) => void;
  onRowsPerPageChange: (size: number) => void;
}

export default function Pagination({
  page,
  rowsPerPage,
  total,
  onPageChange,
  onRowsPerPageChange,
}: PaginationProps) {
  return (
    <TablePagination
      component="div"
      count={total}
      page={page - 1}
      rowsPerPage={rowsPerPage}
      rowsPerPageOptions={[5, 10, 25]}
      onPageChange={(_, newPage) => onPageChange(newPage + 1)}
      onRowsPerPageChange={(event) => {
        onRowsPerPageChange(Number(event.target.value));
      }}
    />
  );
}
