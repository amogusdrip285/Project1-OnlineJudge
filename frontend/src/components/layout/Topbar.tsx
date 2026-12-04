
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

export default function Topbar() {
  const [anchorEl, setAnchorEl] =
    useState<null | HTMLElement>(null);

  const open = Boolean(anchorEl);

  const handleOpen = (
    event: React.MouseEvent<HTMLElement>
  ) => {
    setAnchorEl(event.currentTarget);
  };

  const handleClose = () => {
    setAnchorEl(null);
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

          <Button
            color="inherit"
            onClick={handleOpen}
            startIcon={
              <Avatar sx={{ width: 30, height: 30 }}>
                S
              </Avatar>
            }
            endIcon={<KeyboardArrowDown />}
          >
            Student
          </Button>

          <Menu
            anchorEl={anchorEl}
            open={open}
            onClose={handleClose}
          >
            <MenuItem disabled>
              Student Account
            </MenuItem>

            <Divider />

            <MenuItem
              onClick={handleClose}
              disabled
            >
              Logout (coming soon)
            </MenuItem>
          </Menu>
        </Box>
      </Toolbar>
    </AppBar>
  );
}
