
import {
  Box,
  List,
  ListItemButton,
  ListItemIcon,
  ListItemText,
  Typography,
} from "@mui/material";

import {
  HomeOutlined,
  EmojiEventsOutlined,
  MenuBookOutlined,
} from "@mui/icons-material";

import { NavLink } from "react-router-dom";

const menuItems = [
  {
    label: "Home",
    path: "/",
    icon: <HomeOutlined />,
  },
  {
    label: "Programming Contests",
    path: "/contests",
    icon: <EmojiEventsOutlined />,
  },
  {
    label: "Learning",
    path: null,
    icon: <MenuBookOutlined />,
  },
];

export default function Sidebar() {
  return (
    <Box sx={{ p: 2 }}>
      <Typography
        variant="overline"
        sx={{ color: "text.secondary", px: 2 }}
      >
        MENU
      </Typography>

      <List>
        {menuItems.map((item) => (
          <ListItemButton
            key={item.label}
            component={item.path ? NavLink : "div"}
            to={item.path ?? undefined}
            disabled={!item.path}
            sx={{
              borderRadius: 2,
              mb: 0.5,
              color: "text.primary",
              "&.active": {
                backgroundColor: "primary.light",
                color: "primary.dark",
              },
            }}
          >
            <ListItemIcon sx={{ color: "inherit", minWidth: 40 }}>
              {item.icon}
            </ListItemIcon>

            <ListItemText
              primary={item.label}
              primaryTypographyProps={{
                fontSize: 14,
                fontWeight: 500,
              }}
            />
          </ListItemButton>
        ))}
      </List>
    </Box>
  );
}
