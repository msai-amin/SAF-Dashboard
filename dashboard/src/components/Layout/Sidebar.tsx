import { Drawer, List, ListItem, ListItemButton, ListItemIcon, ListItemText, Box } from '@mui/material';
import { Map, AccountTree, BarChart, Search, Home } from '@mui/icons-material';
import { useNavigate, useLocation } from 'react-router-dom';

const drawerWidth = 240;

const menuItems = [
  { text: 'Map View', icon: <Map />, path: '/' },
  { text: 'Overview', icon: <Home />, path: '/overview' },
  { text: 'Network Graph', icon: <AccountTree />, path: '/network' },
  { text: 'Statistics', icon: <BarChart />, path: '/statistics' },
  { text: 'Search', icon: <Search />, path: '/search' },
];

export function Sidebar() {
  const navigate = useNavigate();
  const location = useLocation();

  return (
    <Drawer
      variant="permanent"
      sx={{
        width: drawerWidth,
        flexShrink: 0,
        '& .MuiDrawer-paper': {
          width: drawerWidth,
          boxSizing: 'border-box',
          backgroundColor: '#f5f5f5',
        },
      }}
    >
      <Box sx={{ mt: 8 }}>
        <List>
          {menuItems.map((item) => (
            <ListItem key={item.text} disablePadding>
              <ListItemButton
                selected={location.pathname === item.path}
                onClick={() => navigate(item.path)}
                sx={{
                  '&.Mui-selected': {
                    backgroundColor: '#e8f5e9',
                    borderLeft: '4px solid #2c5f2d',
                  },
                }}
              >
                <ListItemIcon sx={{ color: location.pathname === item.path ? '#2c5f2d' : 'inherit' }}>
                  {item.icon}
                </ListItemIcon>
                <ListItemText primary={item.text} />
              </ListItemButton>
            </ListItem>
          ))}
        </List>
      </Box>
    </Drawer>
  );
}

