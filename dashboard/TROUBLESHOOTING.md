# Troubleshooting Guide

## Dashboard Shows Blank Page

If the dashboard is showing a blank page, check the following:

### 1. Check Browser Console
Open browser DevTools (F12) and check the Console tab for errors.

### 2. Common Issues

#### Data Loading Errors
- Check if files in `public/DB/` are accessible
- Verify file paths are correct
- Check network tab for 404 errors

#### MUI Theme Issues
- Ensure `ThemeProvider` wraps the app (already added in App.tsx)
- Check that `CssBaseline` is included

#### React Router Issues
- Verify routes are correctly configured
- Check that BrowserRouter is wrapping routes

### 3. Quick Fixes

1. **Clear browser cache** and hard refresh (Ctrl+Shift+R or Cmd+Shift+R)

2. **Check if dev server is running:**
   ```bash
   cd dashboard
   npm run dev
   ```

3. **Verify data files exist:**
   ```bash
   ls -la dashboard/public/DB/
   ```

4. **Check console for specific errors:**
   - Open browser DevTools (F12)
   - Look for red error messages
   - Check Network tab for failed requests

### 4. Expected Console Output

When data loads successfully, you should see:
```
Loading data...
Data loaded, processing... { universities: 51, departments: 558, ... }
Data processed successfully
```

### 5. If Still Blank

1. Check that `#root` element exists in `index.html`
2. Verify React is mounting correctly
3. Check for JavaScript errors in console
4. Try a different browser
5. Check if port 3000 (or assigned port) is accessible

### 6. Manual Data Check

Test if data files are accessible:
```bash
# In browser console, try:
fetch('/DB/universities-with-geolocation..csv')
  .then(r => r.text())
  .then(console.log)
  .catch(console.error)
```

