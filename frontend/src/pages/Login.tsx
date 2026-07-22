import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useDispatch } from 'react-redux';
import { setCredentials } from '../store/authSlice';
import { api } from '../lib/api';

export default function Login() {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  
  const navigate = useNavigate();
  const dispatch = useDispatch();

  const handleLogin = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');
    setIsLoading(true);

    try {
      // 1. Get token
      const tokenResponse = await api.post('/auth/login', {
        email,
        password,
      });
      const token = tokenResponse.data.access_token;

      // 2. Set token in localStorage temporarily so api client picks it up for the /me request
      localStorage.setItem('token', token);

      // 3. Get user details
      const userResponse = await api.get('/auth/me');
      const user = userResponse.data;

      // 4. Save to Redux
      dispatch(setCredentials({ token, user }));

      // 5. Redirect based on role
      if (user.role === 'citizen') {
        navigate('/citizen');
      } else if (user.role === 'police' || user.role === 'admin') {
        navigate('/police');
      } else {
        navigate('/');
      }
    } catch (err: any) {
      let errorMsg = 'Invalid email or password';
      const detail = err.response?.data?.detail;
      
      if (typeof detail === 'string') {
        errorMsg = detail;
      } else if (Array.isArray(detail) && detail.length > 0) {
        errorMsg = detail[0].msg || errorMsg;
      }
      
      setError(errorMsg);
      localStorage.removeItem('token');
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-dark-900">
      <div className="bg-dark-800 p-8 rounded-xl shadow-2xl border border-dark-700 w-full max-w-md">
        <h1 className="text-3xl font-bold text-white mb-6 text-center">Sentinel<span className="text-primary-500">AI</span></h1>
        
        {error && (
          <div className="bg-red-500/10 border border-red-500/50 text-red-500 px-4 py-3 rounded-lg mb-6">
            {error}
          </div>
        )}

        <form className="space-y-4" onSubmit={handleLogin}>
          <div>
            <label className="block text-slate-300 mb-2">Email</label>
            <input 
              type="email" 
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              className="w-full bg-dark-900 text-white border border-dark-700 rounded-lg p-3 focus:outline-none focus:border-primary-500 transition-colors" 
              placeholder="user@example.com" 
              required
            />
          </div>
          <div>
            <label className="block text-slate-300 mb-2">Password</label>
            <input 
              type="password" 
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              className="w-full bg-dark-900 text-white border border-dark-700 rounded-lg p-3 focus:outline-none focus:border-primary-500 transition-colors" 
              placeholder="••••••••" 
              required
            />
          </div>
          <button 
            type="submit" 
            disabled={isLoading}
            className="w-full bg-primary-600 hover:bg-primary-500 text-white font-semibold py-3 rounded-lg transition-colors disabled:opacity-50"
          >
            {isLoading ? 'Signing in...' : 'Sign In'}
          </button>
        </form>
      </div>
    </div>
  );
}
