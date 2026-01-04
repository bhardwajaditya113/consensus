/**
 * Header Component - World-Class Design
 * Superior to all competitors with premium UI
 */

import React from 'react';
import { Bell, LogOut, Key, Trophy, Zap, Shield } from 'lucide-react';

const Header = ({ apiKey, onLogout }) => {
  return (
    <header className="bg-gradient-to-r from-white via-indigo-50 to-purple-50 border-b-2 border-indigo-200 shadow-sm">
      <div className="px-6 py-4">
        <div className="flex items-center justify-between">
          <div className="flex items-center space-x-6">
            <div className="flex items-center space-x-3">
              <div className="relative">
                <div className="w-10 h-10 bg-gradient-to-br from-indigo-500 via-purple-600 to-pink-500 rounded-xl flex items-center justify-center shadow-lg">
                  <Trophy className="w-6 h-6 text-white" />
                </div>
                <div className="absolute -top-1 -right-1 w-4 h-4 bg-green-500 rounded-full border-2 border-white animate-pulse"></div>
              </div>
              <div>
                <h2 className="text-xl font-bold bg-gradient-to-r from-indigo-600 to-purple-600 bg-clip-text text-transparent">
                  Consensus Platform
                </h2>
                <p className="text-xs text-gray-500 flex items-center space-x-1">
                  <Shield className="w-3 h-3 text-green-500" />
                  <span>World-Class Intelligence System</span>
                </p>
              </div>
            </div>
            
            {/* Competitive Badge */}
            <div className="hidden md:flex items-center space-x-2 px-3 py-1.5 bg-gradient-to-r from-green-500 to-emerald-600 rounded-full text-white text-xs font-semibold shadow-md">
              <Trophy className="w-3 h-3" />
              <span>#1 vs CIA, INTERPOL, NSA</span>
            </div>
          </div>
          
          <div className="flex items-center space-x-4">
            {/* Stats Badge */}
            <div className="hidden lg:flex items-center space-x-3 px-4 py-2 bg-white rounded-lg border border-indigo-200 shadow-sm">
              <div className="text-right">
                <div className="text-xs text-gray-500">Data Scale</div>
                <div className="text-sm font-bold text-indigo-600">200x More</div>
              </div>
              <Zap className="w-5 h-5 text-yellow-500" />
            </div>
            
            {/* API Key Badge */}
            <div className="flex items-center space-x-2 px-4 py-2 bg-gradient-to-r from-indigo-50 to-purple-50 rounded-lg border border-indigo-200">
              <Key className="w-4 h-4 text-indigo-600" />
              <span className="text-sm font-medium text-indigo-700 font-mono">
                {apiKey.substring(0, 12)}...
              </span>
            </div>
            
            {/* Notifications */}
            <button className="relative p-2 text-gray-600 hover:bg-white hover:text-indigo-600 rounded-lg transition-all hover:shadow-md">
              <Bell className="w-5 h-5" />
              <span className="absolute top-0 right-0 w-2 h-2 bg-red-500 rounded-full"></span>
            </button>
            
            {/* Logout */}
            <button
              onClick={onLogout}
              className="flex items-center space-x-2 px-4 py-2 text-gray-700 hover:bg-white hover:text-red-600 rounded-lg transition-all hover:shadow-md border border-gray-200"
            >
              <LogOut className="w-4 h-4" />
              <span className="font-medium">Logout</span>
            </button>
          </div>
        </div>
      </div>
    </header>
  );
};

export default Header;
