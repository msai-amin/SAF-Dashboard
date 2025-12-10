import { useState } from 'react';
import { Menu, MenuItem, IconButton, ListItemIcon, ListItemText, Paper } from '@mui/material';
import { Menu as MenuIcon, Map, Home, AccountTree, BarChart, Search } from '@mui/icons-material';
import { useNavigate } from 'react-router-dom';

export function MapNavigationMenu() {
  const [anchorEl, setAnchorEl] = useState<null | HTMLElement>(null);
  const navigate = useNavigate();
  const open = Boolean(anchorEl);

  const handleClick = (event: React.MouseEvent<HTMLElement>) => {
    setAnchorEl(event.currentTarget);
  };

  const handleClose = () => {
    setAnchorEl(null);
  };

  const handleNavigate = (path: string) => {
    navigate(path);
    handleClose();
  };

  const menuItems = [
    { text: 'Overview', icon: <Home />, path: '/overview' },
    { text: 'Network Graph', icon: <AccountTree />, path: '/network' },
    { text: 'Statistics', icon: <BarChart />, path: '/statistics' },
    { text: 'Search', icon: <Search />, path: '/search' },
  ];

  return (
    <>
      <IconButton
        sx={{
          position: 'absolute',
          top: 70,
          right: 16,
          zIndex: 1000,
          backgroundColor: 'rgba(255, 255, 255, 0.95)',
          '&:hover': {
            backgroundColor: 'rgba(255, 255, 255, 1)',
          },
        }}
        onClick={handleClick}
      >
        <MenuIcon />
      </IconButton>
      <Menu
        anchorEl={anchorEl}
        open={open}
        onClose={handleClose}
        PaperProps={{
          sx: { minWidth: 200 },
        }}
      >
        {menuItems.map((item) => (
          <MenuItem key={item.path} onClick={() => handleNavigate(item.path)}>
            <ListItemIcon>{item.icon}</ListItemIcon>
            <ListItemText>{item.text}</ListItemText>
          </MenuItem>
        ))}
      </Menu>
    </>
  );
}

