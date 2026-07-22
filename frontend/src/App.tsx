import React from 'react';
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import Login from './pages/Login';
import CitizenPortal from './pages/CitizenPortal';
import PoliceDashboard from './pages/PoliceDashboard';
import { ProtectedRoute } from './components/ProtectedRoute';
import { DashboardLayout } from './components/DashboardLayout';

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Navigate to="/login" replace />} />
        <Route path="/login" element={<Login />} />
        <Route element={<ProtectedRoute />}>
          <Route path="/citizen" element={<DashboardLayout><CitizenPortal /></DashboardLayout>} />
          <Route path="/police" element={<DashboardLayout><PoliceDashboard /></DashboardLayout>} />
        </Route>
      </Routes>
    </BrowserRouter>
  );
}

export default App;
