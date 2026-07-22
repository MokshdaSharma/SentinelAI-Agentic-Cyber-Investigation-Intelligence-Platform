import React from 'react';
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import Login from './pages/Login';
import CitizenPortal from './pages/CitizenPortal';
import PoliceDashboard from './pages/PoliceDashboard';
import { ProtectedRoute } from './components/ProtectedRoute';

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Navigate to="/login" replace />} />
        <Route path="/login" element={<Login />} />
        <Route element={<ProtectedRoute />}>
          <Route path="/citizen" element={<CitizenPortal />} />
          <Route path="/police" element={<PoliceDashboard />} />
        </Route>
      </Routes>
    </BrowserRouter>
  );
}

export default App;
