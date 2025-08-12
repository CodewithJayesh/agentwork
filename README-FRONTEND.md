# React Frontend for Flask JWT Authentication API

A modern React frontend built with Vite, Tailwind CSS, and React Router for the Flask JWT Authentication API.

## Features

- 🔐 **JWT Authentication** - Secure login/register with token management
- 📱 **Responsive Design** - Mobile-first design with Tailwind CSS
- 🛡️ **Protected Routes** - Automatic authentication checks and redirects
- ⚡ **Fast Development** - Built with Vite for quick development experience
- 🎨 **Modern UI** - Clean, professional interface with custom components
- 🔄 **Real-time Validation** - Form validation and error handling
- 📦 **Component-based** - Reusable components for maintainability

## Project Structure

```
src/
├── components/           # Reusable UI components
│   ├── Alert.jsx        # Alert/notification component
│   ├── LoadingSpinner.jsx # Loading spinner component
│   └── ProtectedRoute.jsx # Route protection component
├── pages/               # Page components
│   ├── Register.jsx     # User registration page
│   ├── Login.jsx        # User login page
│   └── Dashboard.jsx    # Protected dashboard page
├── services/            # API services
│   └── api.js          # Axios configuration and API calls
├── App.jsx             # Main app component with routing
├── main.jsx            # App entry point
└── index.css           # Global styles and Tailwind imports
```

## Prerequisites

Before running this frontend, make sure you have:

1. **Node.js** (version 16 or higher)
2. **npm** or **yarn** package manager
3. **Flask Backend** running on `http://localhost:5000`

## Installation & Setup

### 1. Install Dependencies

```bash
npm install
```

### 2. Start Development Server

```bash
npm run dev
```

The frontend will be available at `http://localhost:3000`

### 3. Build for Production

```bash
npm run build
```

### 4. Preview Production Build

```bash
npm run preview
```

## Configuration

### API Base URL

The frontend is configured to connect to the Flask backend at `http://localhost:5000`. If your backend is running on a different URL, update the `API_BASE_URL` in `src/services/api.js`:

```javascript
const API_BASE_URL = 'http://your-backend-url:port';
```

### Environment Variables

Create a `.env` file in the root directory for environment-specific configuration:

```env
VITE_API_BASE_URL=http://localhost:5000
```

## Usage

### Authentication Flow

1. **Register**: Navigate to `/register` to create a new account
2. **Login**: Navigate to `/login` to sign in with existing credentials
3. **Dashboard**: Access protected content at `/dashboard` (requires authentication)

### Features

#### Register Page (`/register`)
- User registration form with email, password, and name
- Form validation and error handling
- Automatic redirect to dashboard on success
- Link to login page for existing users

#### Login Page (`/login`)
- User login form with email and password
- Form validation and error handling
- Automatic redirect to dashboard on success
- Link to register page for new users

#### Dashboard Page (`/dashboard`)
- Protected route requiring authentication
- Displays user information from API
- Logout functionality
- Automatic redirect to login if token is invalid

### Components

#### Alert Component
Displays success, error, warning, or info messages with icons and close functionality.

```jsx
<Alert 
  type="success" 
  message="Operation completed successfully!" 
  onClose={() => setAlert({ type: '', message: '' })} 
/>
```

#### LoadingSpinner Component
Shows loading state with customizable size and text.

```jsx
<LoadingSpinner size="lg" text="Loading data..." />
```

#### ProtectedRoute Component
Wraps components that require authentication, automatically redirecting to login if not authenticated.

```jsx
<ProtectedRoute>
  <Dashboard />
</ProtectedRoute>
```

## API Integration

The frontend integrates with the Flask backend through the `api.js` service:

### Authentication Endpoints

- `POST /api/auth/register` - User registration
- `POST /api/auth/login` - User login
- `GET /api/auth/user` - Get current user (protected)
- `POST /api/auth/verify` - Verify JWT token

### Token Management

- JWT tokens are stored in `localStorage`
- Automatic token inclusion in API requests
- Automatic token removal on 401 errors
- Automatic redirect to login on authentication failure

## Styling

The project uses **Tailwind CSS** for styling with custom component classes:

### Custom Classes

- `.btn-primary` - Primary button styling
- `.btn-secondary` - Secondary button styling
- `.input-field` - Form input styling
- `.card` - Card container styling

### Color Scheme

The project uses a custom primary color palette:
- Primary: Blue shades (`primary-50` to `primary-900`)
- Success: Green
- Error: Red
- Warning: Yellow
- Info: Blue

## Development

### Available Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run preview` - Preview production build
- `npm run lint` - Run ESLint

### Code Structure

- **Components**: Reusable UI components in `src/components/`
- **Pages**: Route-specific components in `src/pages/`
- **Services**: API integration in `src/services/`
- **Styles**: Global styles and Tailwind config

### Best Practices

1. **Component Organization**: Keep components small and focused
2. **State Management**: Use React hooks for local state
3. **Error Handling**: Comprehensive error handling with user feedback
4. **Loading States**: Show loading indicators for async operations
5. **Form Validation**: Client-side validation with server-side fallback

## Troubleshooting

### Common Issues

1. **CORS Errors**: Ensure Flask backend has CORS enabled
2. **API Connection**: Verify backend is running on correct port
3. **Token Issues**: Check localStorage for valid JWT token
4. **Build Errors**: Clear node_modules and reinstall dependencies

### Debug Mode

Enable debug logging by adding to browser console:

```javascript
localStorage.setItem('debug', 'true');
```

## Production Deployment

### Build Process

1. Run `npm run build`
2. Deploy the `dist/` folder to your web server
3. Configure your server to handle client-side routing

### Environment Configuration

Set production environment variables:

```env
VITE_API_BASE_URL=https://your-production-api.com
```

### Security Considerations

- HTTPS required for production
- Secure token storage (consider httpOnly cookies for enhanced security)
- CORS configuration for production domains
- Input validation and sanitization

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is open source and available under the MIT License.
