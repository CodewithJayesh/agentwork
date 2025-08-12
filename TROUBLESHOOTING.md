# Troubleshooting Guide

## Network Error Solutions

### 1. **Backend Not Running**
**Problem**: "Cannot connect to server" or "Network error"

**Solution**:
1. Make sure your Flask backend is running:
   ```bash
   python app.py
   ```
2. Check if it's running on the correct port (5000)
3. Verify MongoDB is running and accessible

### 2. **CORS Issues**
**Problem**: CORS errors in browser console

**Solution**:
1. Ensure Flask-CORS is installed: `pip install flask-cors`
2. Check that CORS is enabled in your Flask app
3. Verify the frontend URL is allowed in CORS configuration

### 3. **Port Conflicts**
**Problem**: Backend can't start or frontend can't connect

**Solution**:
1. Check if port 5000 is already in use:
   ```bash
   # Windows
   netstat -ano | findstr :5000
   
   # Linux/Mac
   lsof -i :5000
   ```
2. Kill the process using that port or change the port

### 4. **MongoDB Connection Issues**
**Problem**: Backend starts but can't connect to database

**Solution**:
1. Ensure MongoDB is running
2. Check MongoDB connection string in `.env` file
3. Verify MongoDB service is started

### 5. **Environment Variables**
**Problem**: Backend can't find configuration

**Solution**:
1. Copy `env.example` to `.env`
2. Update the `.env` file with your configuration
3. Restart the backend after changing environment variables

## Step-by-Step Setup Verification

### 1. **Test Backend Connection**
Run the test script:
```bash
python test_backend.py
```

### 2. **Check Backend Logs**
Look for these messages when starting the backend:
- "Successfully connected to MongoDB"
- "Running on http://0.0.0.0:5000"

### 3. **Test API Endpoints**
Use curl or Postman to test:
```bash
curl http://localhost:5000/health
```

### 4. **Check Frontend Console**
Open browser developer tools and check:
- Network tab for failed requests
- Console tab for error messages

## Common Error Messages and Solutions

### "ERR_NETWORK"
- Backend is not running
- Wrong URL in API configuration
- Firewall blocking connection

### "ECONNABORTED"
- Backend is slow to respond
- Network timeout
- Backend is overloaded

### "CORS error"
- CORS not configured properly
- Wrong origin in CORS settings
- Missing CORS headers

### "MongoDB connection failed"
- MongoDB service not running
- Wrong connection string
- Network issues with MongoDB

## Debug Mode

Enable debug logging in the browser console:
```javascript
localStorage.setItem('debug', 'true');
```

## Quick Fix Checklist

- [ ] Flask backend is running (`python app.py`)
- [ ] MongoDB is running
- [ ] Environment variables are set (`.env` file)
- [ ] Frontend is running (`npm run dev`)
- [ ] No port conflicts
- [ ] CORS is enabled
- [ ] Network connectivity is working

## Still Having Issues?

1. Check the browser console for specific error messages
2. Check the Flask backend console for error logs
3. Verify all dependencies are installed
4. Try restarting both frontend and backend
5. Clear browser cache and localStorage

