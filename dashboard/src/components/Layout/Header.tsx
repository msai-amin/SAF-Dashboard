import { AppBar, Toolbar, Typography } from '@mui/material';
import { School } from '@mui/icons-material';

export function Header() {
  return (
    <AppBar position="static" sx={{ backgroundColor: '#2c5f2d' }}>
      <Toolbar>
        <School sx={{ mr: 2 }} />
        <Typography variant="h6" component="div" sx={{ flexGrow: 1 }}>
          SAF AI Dashboard
        </Typography>
        <Typography variant="body2" sx={{ opacity: 0.8 }}>
          Forestry Programs & Research
        </Typography>
      </Toolbar>
    </AppBar>
  );
}

