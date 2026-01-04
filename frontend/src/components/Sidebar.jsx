/**
 * Sidebar Component - Premium Navigation
 * World-Class Design with Enhanced UX
 */

import React from 'react';
import { Link, useLocation } from 'react-router-dom';
import {
  LayoutDashboard, Users, Building2, Search, Settings, 
  BarChart3, Shield, Zap, Activity, Brain, Globe, Trophy
} from 'lucide-react';

const Sidebar = () => {
  const location = useLocation();

  const navItems = [
    { path: '/', icon: LayoutDashboard, label: 'Dashboard', badge: null },
    { path: '/intelligence', icon: Brain, label: 'Intelligence', badge: 'NEW' },
    { path: '/collection', icon: Zap, label: 'Collection', badge: null },
    { path: '/monitoring', icon: Activity, label: 'Monitoring', badge: null },
    { path: '/profiles', icon: Users, label: 'Profiles', badge: '10B' },
    { path: '/companies', icon: Building2, label: 'Companies', badge: '359M' },
    { path: '/search', icon: Search, label: 'Search', badge: null },
    { path: '/admin', icon: Settings, label: 'Admin', badge: null },
  ];

  return (
    <div className="w-72 bg-gradient-to-b from-white to-indigo-50/30 border-r-2 border-indigo-100 flex flex-col shadow-lg">
      {/* Logo Section - Enhanced */}
      <div className="p-6 border-b-2 border-indigo-100 bg-gradient-to-r from-indigo-50 to-purple-50">
        <div className="flex items-center space-x-3 mb-3">
          <div className="relative">
            <div className="w-12 h-12 bg-gradient-to-br from-indigo-500 via-purple-600 to-pink-500 rounded-xl flex items-center justify-center shadow-lg transform hover:scale-105 transition-transform">
              <BarChart3 className="w-7 h-7 text-white" />
            </div>
            <div className="absolute -top-1 -right-1 w-5 h-5 bg-green-500 rounded-full border-2 border-white flex items-center justify-center">
              <span className="text-white text-xs font-bold">✓</span>
            </div>
          </div>
          <div>
            <h1 className="text-2xl font-bold bg-gradient-to-r from-indigo-600 to-purple-600 bg-clip-text text-transparent">
              Consensus
            </h1>
            <p className="text-xs text-gray-500 font-medium">Global Intelligence Platform</p>
          </div>
        </div>
        
        {/* Competitive Stats */}
        <div className="mt-4 p-3 bg-gradient-to-r from-green-500/10 to-emerald-500/10 rounded-lg border border-green-200">
          <div className="flex items-center justify-between text-xs">
            <div className="flex items-center space-x-1 text-green-700">
              <Trophy className="w-3 h-3" />
              <span className="font-semibold">#1 Platform</span>
            </div>
            <div className="text-gray-600">200x Data</div>
          </div>
        </div>
      </div>

      {/* Navigation - Enhanced */}
      <nav className="flex-1 p-4 space-y-1 overflow-y-auto">
        {navItems.map((item) => {
          const Icon = item.icon;
          const isActive = location.pathname === item.path;
          
          return (
            <Link
              key={item.path}
              to={item.path}
              className={`group flex items-center justify-between px-4 py-3 rounded-xl transition-all duration-200 ${
                isActive
                  ? 'bg-gradient-to-r from-indigo-500 to-purple-600 text-white shadow-lg transform scale-105'
                  : 'text-gray-700 hover:bg-indigo-50 hover:text-indigo-600 hover:shadow-md'
              }`}
            >
              <div className="flex items-center space-x-3">
                <Icon className={`w-5 h-5 ${isActive ? 'text-white' : 'text-gray-500 group-hover:text-indigo-600'}`} />
                <span className={`font-medium ${isActive ? 'text-white' : 'text-gray-700 group-hover:text-indigo-600'}`}>
                  {item.label}
                </span>
              </div>
              {item.badge && (
                <span className={`px-2 py-0.5 rounded-full text-xs font-bold ${
                  isActive 
                    ? 'bg-white/20 text-white' 
                    : 'bg-indigo-100 text-indigo-700 group-hover:bg-indigo-200'
                }`}>
                  {item.badge}
                </span>
              )}
            </Link>
          );
        })}
      </nav>

      {/* Footer - Enhanced */}
      <div className="p-4 border-t-2 border-indigo-100 bg-gradient-to-r from-indigo-50/50 to-purple-50/50">
        <div className="space-y-2">
          <div className="flex items-center space-x-2 text-sm text-gray-600">
            <Shield className="w-4 h-4 text-green-500" />
            <span className="font-medium">Secure API</span>
          </div>
          <div className="flex items-center space-x-2 text-xs text-gray-500">
            <Globe className="w-3 h-3" />
            <span>195 Countries • 10B Profiles</span>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Sidebar;
