
import { Box, Drawer, Toolbar } from "@mui/material";
import { Outlet } from "react-router-dom";

import Sidebar from "./Sidebar";
import Topbar from "./Topbar";

const DRAWER_WIDTH = 250;

export default function Layout() {
  return (
    <Box sx={{ display: "flex", minHeight: "100vh" }}>

      {/* Topbar */}
      <Topbar />

      {/* Sidebar */}
      <Drawer
        variant="permanent"
        sx={{
          width: DRAWER_WIDTH,
          flexShrink: 0,

          "& .MuiDrawer-paper": {
            width: DRAWER_WIDTH,
            boxSizing: "border-box",
            backgroundColor: "#F8FAFC",
            borderRight: "1px solid #E2E8F0",
          },
        }}
      >
        <Toolbar />

        <Sidebar />
      </Drawer>

      {/* Main Content */}
      <Box
        component="main"
        sx={{
          flexGrow: 1,
          p: 3,
          backgroundColor: "#F1F5F9",
          minWidth: 0,
        }}
      >
        <Toolbar />

        <Box
          sx={{
            backgroundColor: "#FFFFFF",
            borderRadius: 2,
            minHeight: "calc(100vh - 112px)",
            p: 3,
          }}
        >
          <Outlet />
        </Box>
      </Box>

    </Box>
  );
}
