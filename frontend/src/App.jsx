/**
 * Consensus Platform - World-Class UI/UX
 * Main App Component with Enhanced Premium Design
 */

import React, { useState, useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { Toaster } from 'react-hot-toast';
import EnhancedDashboard from './components/EnhancedDashboard';
import Dashboard from './components/Dashboard';
import IntelligenceDashboard from './components/IntelligenceDashboard';
import Profiles from './components/Profiles';
import Companies from './components/Companies';
import Search from './components/Search';
import ProfileViewer from './components/ProfileViewer';
import CompanyViewer from './components/CompanyViewer';
import Admin from './components/Admin';
import CollectionControl from './components/CollectionControl';
import Monitoring from './components/Monitoring';
import Sidebar from './components/Sidebar';
import Header from './components/Header';
import EnhancedSidebar from './components/EnhancedSidebar';
import EnhancedHeader from './components/EnhancedHeader';
import EnhancedLogin from './components/EnhancedLogin';
import Login from './components/Login';
import './App.css';

function App() {
  const [isAuthenticated, setIsAuthenticated] = useState(false);
  const [apiKey, setApiKey] = useState(localStorage.getItem('apiKey') || '');
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // Check if API key is valid
    if (apiKey) {
      validateApiKey(apiKey);
    } else {
      setLoading(false);
    }
  }, []);

  const validateApiKey = async (key) => {
    try {
      console.log('Validating API key...');
      const response = await fetch('http://localhost:8004/api/health', {
        headers: {
          'X-API-Key': key
        }
      });
      console.log('Response status:', response.status);
      if (response.ok) {
        const data = await response.json();
        console.log('Response data:', data);
        if (data.authenticated) {
          setIsAuthenticated(true);
          localStorage.setItem('apiKey', key);
          console.log('Authentication successful!');
        } else {
          setIsAuthenticated(false);
          localStorage.removeItem('apiKey');
          console.log('Authentication failed - not authenticated');
        }
      } else {
        setIsAuthenticated(false);
        localStorage.removeItem('apiKey');
        console.log('Authentication failed - response not ok');
      }
    } catch (error) {
      console.error('Authentication error:', error);
      setIsAuthenticated(false);
    } finally {
      setLoading(false);
      console.log('Loading set to false, isAuthenticated:', isAuthenticated);
    }
  };

  const handleLogin = async (key) => {
    setApiKey(key);
    setLoading(true);
    await validateApiKey(key);
  };

  const handleLogout = () => {
    setApiKey('');
    setIsAuthenticated(false);
    localStorage.removeItem('apiKey');
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
        <div className="text-center">
          <div className="animate-spin rounded-full h-16 w-16 border-b-2 border-indigo-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Loading...</p>
        </div>
      </div>
    );
  }

  if (!isAuthenticated) {
    return <EnhancedLogin onLogin={handleLogin} />;
  }

  return (
    <Router future={{ v7_startTransition: true, v7_relativeSplatPath: true }}>
      <div className="flex h-screen bg-gradient-to-br from-gray-50 via-indigo-50/30 to-purple-50/20">
        <Toaster position="top-right" />
        <EnhancedSidebar />
        <div className="flex-1 flex flex-col overflow-hidden ml-64">
          <EnhancedHeader apiKey={apiKey} onLogout={handleLogout} />
          <main className="flex-1 overflow-x-hidden overflow-y-auto p-6">
            <Routes>
              <Route path="/" element={<EnhancedDashboard apiKey={apiKey} />} />
              <Route path="/dashboard" element={<Dashboard apiKey={apiKey} />} />
              <Route path="/intelligence" element={<IntelligenceDashboard apiKey={apiKey} />} />
              <Route path="/collection" element={<CollectionControl apiKey={apiKey} />} />
              <Route path="/monitoring" element={<Monitoring apiKey={apiKey} />} />
              <Route path="/profiles" element={<Profiles apiKey={apiKey} />} />
              <Route path="/companies" element={<Companies apiKey={apiKey} />} />
              <Route path="/search" element={<Search apiKey={apiKey} />} />
              <Route path="/profile/:id" element={<ProfileViewer apiKey={apiKey} />} />
              <Route path="/company/:id" element={<CompanyViewer apiKey={apiKey} />} />
              <Route path="/admin" element={<Admin apiKey={apiKey} />} />
              <Route path="*" element={<Navigate to="/" replace />} />
            </Routes>
          </main>
        </div>
      </div>
    </Router>
  );
}

export default App;

