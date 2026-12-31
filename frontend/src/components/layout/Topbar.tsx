
import { useState } from "react";

import {
  AppBar,
  Toolbar,
  Typography,
  Box,
  Button,
  Avatar,
  Menu,
  MenuItem,
  Divider,
} from "@mui/material";

import {
  Code,
  KeyboardArrowDown,
} from "@mui/icons-material";

import { useNavigate } from "react-router-dom";
import { useAuth } from "../../auth/useAuth";

export default function Topbar() {
  const [anchorEl, setAnchorEl] =
    useState<null | HTMLElement>(null);

  const open = Boolean(anchorEl);

  const { user, logout } = useAuth();
  const navigate = useNavigate();

  const handleOpen = (
    event: React.MouseEvent<HTMLElement>,
  ) => {
    setAnchorEl(event.currentTarget);
  };

  const handleClose = () => {
    setAnchorEl(null);
  };

  const handleLogout = () => {
    handleClose();
    logout();
    navigate("/login", { replace: true });
  };

  return (
    <AppBar
      position="fixed"
      elevation={1}
      sx={{
        width: { sm: "calc(100% - 250px)" },
        ml: { sm: "250px" },
        backgroundColor: "#FFFFFF",
        color: "text.primary",
      }}
    >
      <Toolbar sx={{ justifyContent: "space-between" }}>
        {/* Logo */}
        <Box display="flex" alignItems="center" gap={1}>
          <Code color="primary" />

          <Typography variant="h6" fontWeight={700}>
            Online Judge
          </Typography>
        </Box>

        {/* Right actions */}
        <Box display="flex" alignItems="center" gap={2}>
          <Button
            color="inherit"
            size="small"
            endIcon={<KeyboardArrowDown />}
          >
            VI / EN
          </Button>

          {/* Account menu */}
          <Button
            color="inherit"
            onClick={handleOpen}
            startIcon={
              <Avatar sx={{ width: 30, height: 30 }}>
                {(user?.full_name || user?.username || "S")
                  .charAt(0)
                  .toUpperCase()}
              </Avatar>
            }
            endIcon={<KeyboardArrowDown />}
          >
            {user?.full_name || user?.username || "Student"}
          </Button>

          <Menu
            anchorEl={anchorEl}
            open={open}
            onClose={handleClose}
          >
            <MenuItem disabled>
              {user?.username || "Student Account"}
            </MenuItem>

            <Divider />

            {/* Logout */}
            <MenuItem onClick={handleLogout}>
              Đăng xuất
            </MenuItem>
          </Menu>
        </Box>
      </Toolbar>
    </AppBar>
  );
}
