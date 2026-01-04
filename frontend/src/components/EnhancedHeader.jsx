import React, { useState, useEffect } from 'react';
import {
  Bell,
  Search,
  User,
  Settings,
  LogOut,
  ChevronDown,
  Crown,
  Activity,
  Zap,
  Shield,
  Globe,
  TrendingUp
} from 'lucide-react';

const EnhancedHeader = ({ apiKey, onLogout }) => {
  const [showUserMenu, setShowUserMenu] = useState(false);
  const [showNotifications, setShowNotifications] = useState(false);
  const [currentTime, setCurrentTime] = useState(new Date());
  const [notifications] = useState([
    { id: 1, type: 'success', message: 'Data collection completed', time: '2m ago', icon: Activity },
    { id: 2, type: 'info', message: 'New profiles added: 1.2M', time: '15m ago', icon: TrendingUp },
    { id: 3, type: 'warning', message: 'API rate limit: 85% used', time: '1h ago', icon: Zap },
  ]);

  useEffect(() => {
    const timer = setInterval(() => setCurrentTime(new Date()), 1000);
    return () => clearInterval(timer);
  }, []);

  const formatTime = (date) => {
    return date.toLocaleTimeString('en-US', { 
      hour: '2-digit', 
      minute: '2-digit',
      second: '2-digit',
      hour12: false 
    });
  };

  return (
    <header className="sticky top-0 z-40 h-16 bg-white border-b border-gray-200 shadow-sm backdrop-blur-lg bg-white/95">
      <div className="h-full flex items-center justify-between px-6">
        {/* Left Section - Search */}
        <div className="flex-1 max-w-2xl">
          <div className="relative group">
            <div className="absolute inset-y-0 left-0 pl-4 flex items-center pointer-events-none">
              <Search className="w-5 h-5 text-gray-400 group-focus-within:text-indigo-600 transition-colors" />
            </div>
            <input
              type="text"
              placeholder="Search 10B+ profiles, 359M companies, 195 countries..."
              className="
                w-full pl-12 pr-4 py-2.5 
                bg-gray-50 border border-gray-200 rounded-xl
                focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-transparent
                focus:bg-white transition-all
                text-sm text-gray-900 placeholder-gray-500
                hover:border-gray-300
              "
            />
            {/* Search shortcut hint */}
            <div className="absolute inset-y-0 right-0 pr-4 flex items-center pointer-events-none">
              <kbd className="hidden sm:inline-block px-2 py-1 text-xs font-semibold text-gray-500 bg-gray-100 border border-gray-200 rounded-lg">
                ⌘K
              </kbd>
            </div>
          </div>
        </div>

        {/* Right Section - Actions */}
        <div className="flex items-center space-x-4 ml-6">
          {/* Live Time */}
          <div className="hidden md:flex items-center space-x-2 glass px-3 py-1.5 rounded-lg">
            <div className="w-2 h-2 bg-green-500 rounded-full animate-pulse-glow"></div>
            <span className="text-sm font-mono font-semibold text-gray-700">
              {formatTime(currentTime)}
            </span>
          </div>

          {/* Quick Stats */}
          <div className="hidden lg:flex items-center space-x-3">
            <div className="flex items-center space-x-2 px-3 py-1.5 rounded-lg bg-gradient-to-r from-blue-50 to-cyan-50 border border-blue-100">
              <Globe className="w-4 h-4 text-blue-600" />
              <span className="text-xs font-semibold text-blue-700">195 Countries</span>
            </div>
            <div className="flex items-center space-x-2 px-3 py-1.5 rounded-lg bg-gradient-to-r from-purple-50 to-pink-50 border border-purple-100">
              <Activity className="w-4 h-4 text-purple-600" />
              <span className="text-xs font-semibold text-purple-700">Live</span>
            </div>
          </div>

          {/* Notifications */}
          <div className="relative">
            <button
              onClick={() => {
                setShowNotifications(!showNotifications);
                setShowUserMenu(false);
              }}
              className="
                relative p-2.5 rounded-xl bg-gray-50 hover:bg-gray-100
                transition-all hover:scale-105 border border-gray-200
                hover:border-indigo-300 hover:shadow-lg
              "
            >
              <Bell className="w-5 h-5 text-gray-600" />
              {notifications.length > 0 && (
                <span className="absolute -top-1 -right-1 w-5 h-5 bg-red-500 text-white text-xs font-bold rounded-full flex items-center justify-center animate-pulse-glow">
                  {notifications.length}
                </span>
              )}
            </button>

            {/* Notifications Dropdown */}
            {showNotifications && (
              <div className="absolute right-0 mt-2 w-80 glass rounded-xl shadow-2xl border border-gray-200 animate-slide-up overflow-hidden">
                <div className="p-4 bg-gradient-to-r from-indigo-600 to-purple-600 text-white">
                  <h3 className="font-bold text-sm">Notifications</h3>
                  <p className="text-xs text-white/80 mt-0.5">You have {notifications.length} new notifications</p>
                </div>
                <div className="max-h-96 overflow-y-auto">
                  {notifications.map((notif) => {
                    const Icon = notif.icon;
                    return (
                      <div
                        key={notif.id}
                        className="p-4 hover:bg-gray-50 transition-colors border-b border-gray-100 last:border-0"
                      >
                        <div className="flex items-start space-x-3">
                          <div className={`
                            p-2 rounded-lg
                            ${notif.type === 'success' ? 'bg-green-100 text-green-600' : ''}
                            ${notif.type === 'info' ? 'bg-blue-100 text-blue-600' : ''}
                            ${notif.type === 'warning' ? 'bg-yellow-100 text-yellow-600' : ''}
                          `}>
                            <Icon className="w-4 h-4" />
                          </div>
                          <div className="flex-1">
                            <p className="text-sm text-gray-900 font-medium">{notif.message}</p>
                            <p className="text-xs text-gray-500 mt-1">{notif.time}</p>
                          </div>
                        </div>
                      </div>
                    );
                  })}
                </div>
                <div className="p-3 bg-gray-50 border-t border-gray-200">
                  <button className="w-full text-center text-sm font-semibold text-indigo-600 hover:text-indigo-700 transition-colors">
                    View all notifications
                  </button>
                </div>
              </div>
            )}
          </div>

          {/* User Menu */}
          <div className="relative">
            <button
              onClick={() => {
                setShowUserMenu(!showUserMenu);
                setShowNotifications(false);
              }}
              className="
                flex items-center space-x-3 p-2 pr-3 rounded-xl
                bg-gradient-to-r from-indigo-50 to-purple-50
                hover:from-indigo-100 hover:to-purple-100
                transition-all hover:scale-105 border border-indigo-200
                hover:shadow-lg
              "
            >
              <div className="relative">
                <div className="w-8 h-8 rounded-lg bg-gradient-to-br from-indigo-600 to-purple-600 flex items-center justify-center">
                  <User className="w-5 h-5 text-white" />
                </div>
                <div className="absolute -bottom-0.5 -right-0.5 w-3 h-3 bg-green-500 border-2 border-white rounded-full"></div>
              </div>
              <div className="hidden sm:block text-left">
                <p className="text-sm font-semibold text-gray-900">Premium User</p>
                <p className="text-xs text-gray-500 font-mono truncate max-w-[120px]">{apiKey || 'demo_key_001'}</p>
              </div>
              <ChevronDown className="w-4 h-4 text-gray-600" />
            </button>

            {/* User Dropdown */}
            {showUserMenu && (
              <div className="absolute right-0 mt-2 w-72 glass rounded-xl shadow-2xl border border-gray-200 animate-slide-up overflow-hidden">
                {/* User Info Header */}
                <div className="p-4 bg-gradient-to-r from-indigo-600 via-purple-600 to-pink-600 text-white">
                  <div className="flex items-center space-x-3">
                    <div className="w-12 h-12 rounded-xl bg-white/20 backdrop-blur flex items-center justify-center">
                      <User className="w-7 h-7 text-white" />
                    </div>
                    <div className="flex-1">
                      <div className="flex items-center space-x-2">
                        <h3 className="font-bold text-sm">Premium Account</h3>
                        <Crown className="w-4 h-4 text-yellow-300" />
                      </div>
                      <p className="text-xs text-white/80 font-mono mt-0.5">{apiKey || 'demo_key_001'}</p>
                    </div>
                  </div>
                </div>

                {/* Plan Info */}
                <div className="p-4 bg-gradient-to-br from-indigo-50 to-purple-50 border-b border-gray-200">
                  <div className="flex items-center justify-between mb-2">
                    <span className="text-xs font-semibold text-gray-600">API Usage</span>
                    <span className="text-xs font-bold text-indigo-600">85%</span>
                  </div>
                  <div className="w-full h-2 bg-gray-200 rounded-full overflow-hidden">
                    <div className="h-full w-[85%] bg-gradient-to-r from-indigo-600 to-purple-600 rounded-full"></div>
                  </div>
                  <p className="text-xs text-gray-500 mt-2">8,500 / 10,000 requests</p>
                </div>

                {/* Menu Items */}
                <div className="p-2">
                  <button className="w-full flex items-center space-x-3 px-3 py-2.5 rounded-lg hover:bg-gray-50 transition-colors text-left">
                    <div className="p-2 bg-gradient-to-br from-blue-100 to-cyan-100 rounded-lg">
                      <User className="w-4 h-4 text-blue-600" />
                    </div>
                    <div className="flex-1">
                      <p className="text-sm font-semibold text-gray-900">My Profile</p>
                      <p className="text-xs text-gray-500">Manage your account</p>
                    </div>
                  </button>

                  <button className="w-full flex items-center space-x-3 px-3 py-2.5 rounded-lg hover:bg-gray-50 transition-colors text-left">
                    <div className="p-2 bg-gradient-to-br from-purple-100 to-pink-100 rounded-lg">
                      <Settings className="w-4 h-4 text-purple-600" />
                    </div>
                    <div className="flex-1">
                      <p className="text-sm font-semibold text-gray-900">Settings</p>
                      <p className="text-xs text-gray-500">Preferences & API keys</p>
                    </div>
                  </button>

                  <button className="w-full flex items-center space-x-3 px-3 py-2.5 rounded-lg hover:bg-gray-50 transition-colors text-left">
                    <div className="p-2 bg-gradient-to-br from-green-100 to-emerald-100 rounded-lg">
                      <Shield className="w-4 h-4 text-green-600" />
                    </div>
                    <div className="flex-1">
                      <p className="text-sm font-semibold text-gray-900">Security</p>
                      <p className="text-xs text-gray-500">2FA & access control</p>
                    </div>
                  </button>
                </div>

                {/* Logout */}
                <div className="p-2 border-t border-gray-200 bg-gray-50">
                  <button
                    onClick={onLogout}
                    className="w-full flex items-center justify-center space-x-2 px-4 py-2.5 rounded-lg bg-gradient-to-r from-red-500 to-pink-500 hover:from-red-600 hover:to-pink-600 text-white font-semibold transition-all hover:scale-105 shadow-lg"
                  >
                    <LogOut className="w-4 h-4" />
                    <span className="text-sm">Logout</span>
                  </button>
                </div>
              </div>
            )}
          </div>
        </div>
      </div>
    </header>
  );
};

export default EnhancedHeader;
