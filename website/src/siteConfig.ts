export const siteConfig = {
  apiUrl: (import.meta.env.VITE_API_URL || 'http://localhost:9090').replace(/\/$/, ''),
  appUrl: import.meta.env.VITE_APP_URL || 'http://localhost:5173',
};
