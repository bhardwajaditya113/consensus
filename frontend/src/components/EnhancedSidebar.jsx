import React, { useState } from 'react';
import { Link, useLocation } from 'react-router-dom';
import {
  LayoutDashboard,
  Users,
  Building2,
  Search,
  Map,
  TrendingUp,
  FileText,
  Settings,
  ChevronLeft,
  ChevronRight,
  Zap,
  Shield,
  Globe,
  Database,
  Activity,
  Download
} from 'lucide-react';

const EnhancedSidebar = () => {
  const location = useLocation();
  const [collapsed, setCollapsed] = useState(false);

  const navItems = [
    {
      section: 'Overview',
      items: [
        { 
          path: '/', 
          icon: LayoutDashboard, 
          label: 'Dashboard',
          badge: 'Live',
          badgeColor: 'bg-green-500'
        },
        { 
          path: '/activity', 
          icon: Activity, 
          label: 'Activity',
          badge: 'New',
          badgeColor: 'bg-blue-500'
        },
      ]
    },
    {
      section: 'Data',
      items: [
        { 
          path: '/profiles', 
          icon: Users, 
          label: 'Profiles',
          count: '10B+',
          gradient: 'from-blue-500 to-cyan-500'
        },
        { 
          path: '/companies', 
          icon: Building2, 
          label: 'Companies',
          count: '359M',
          gradient: 'from-purple-500 to-pink-500'
        },
        { 
          path: '/search', 
          icon: Search, 
          label: 'Search',
          gradient: 'from-green-500 to-emerald-500'
        },
        { 
          path: '/collection', 
          icon: Download, 
          label: 'Collection',
          badge: 'Free',
          badgeColor: 'bg-green-500',
          gradient: 'from-emerald-500 to-teal-500'
        },
      ]
    },
    {
      section: 'Intelligence',
      items: [
        { 
          path: '/intelligence', 
          icon: Shield, 
          label: 'Intelligence',
          gradient: 'from-red-500 to-orange-500'
        },
        { 
          path: '/geospatial', 
          icon: Map, 
          label: 'Geospatial',
          gradient: 'from-teal-500 to-cyan-500'
        },
        { 
          path: '/analytics', 
          icon: TrendingUp, 
          label: 'Analytics',
          gradient: 'from-indigo-500 to-purple-500'
        },
      ]
    },
    {
      section: 'System',
      items: [
        { 
          path: '/reports', 
          icon: FileText, 
          label: 'Reports',
        },
        { 
          path: '/settings', 
          icon: Settings, 
          label: 'Settings',
        },
      ]
    }
  ];

  return (
    <aside 
      className={`
        fixed left-0 top-0 h-screen bg-white border-r border-gray-200 
        transition-all duration-300 ease-in-out z-50
        ${collapsed ? 'w-20' : 'w-64'}
        shadow-xl
      `}
    >
      {/* Logo & Brand */}
      <div className="h-16 border-b border-gray-200 flex items-center justify-between px-4 bg-gradient-to-r from-indigo-600 via-purple-600 to-pink-600">
        {!collapsed && (
          <div className="flex items-center space-x-2 animate-slide-up">
            <div className="p-2 bg-white rounded-lg shadow-lg">
              <Globe className="w-5 h-5 text-indigo-600" />
            </div>
            <div>
              <h1 className="text-white font-bold text-lg tracking-tight">Consensus</h1>
              <p className="text-white/80 text-xs">Intelligence Platform</p>
            </div>
          </div>
        )}
        {collapsed && (
          <div className="p-2 bg-white rounded-lg shadow-lg mx-auto">
            <Globe className="w-5 h-5 text-indigo-600" />
          </div>
        )}
      </div>

      {/* Collapse Toggle */}
      <button
        onClick={() => setCollapsed(!collapsed)}
        className="absolute -right-3 top-20 bg-white border-2 border-gray-200 rounded-full p-1 shadow-lg hover:shadow-xl transition-all hover:scale-110 z-10"
      >
        {collapsed ? (
          <ChevronRight className="w-4 h-4 text-gray-600" />
        ) : (
          <ChevronLeft className="w-4 h-4 text-gray-600" />
        )}
      </button>

      {/* Premium Stats (when expanded) */}
      {!collapsed && (
        <div className="p-4 border-b border-gray-200 bg-gradient-to-br from-indigo-50 to-purple-50">
          <div className="glass p-3 rounded-xl space-y-2">
            <div className="flex items-center justify-between">
              <span className="text-xs text-gray-600">API Status</span>
              <div className="flex items-center space-x-1">
                <div className="w-2 h-2 bg-green-500 rounded-full animate-pulse-glow"></div>
                <span className="text-xs font-semibold text-green-600">Active</span>
              </div>
            </div>
            <div className="flex items-center justify-between">
              <span className="text-xs text-gray-600">Uptime</span>
              <span className="text-xs font-semibold text-gray-900">99.99%</span>
            </div>
            <div className="flex items-center justify-between">
              <span className="text-xs text-gray-600">Data Sources</span>
              <span className="text-xs font-semibold text-gray-900">156</span>
            </div>
          </div>
        </div>
      )}

      {/* Navigation */}
      <nav className="flex-1 overflow-y-auto p-4 space-y-6">
        {navItems.map((section, idx) => (
          <div key={idx} className="space-y-1">
            {!collapsed && (
              <h3 className="text-xs font-semibold text-gray-400 uppercase tracking-wider px-3 mb-2">
                {section.section}
              </h3>
            )}
            {section.items.map((item) => {
              const Icon = item.icon;
              const isActive = location.pathname === item.path;
              
              return (
                <Link
                  key={item.path}
                  to={item.path}
                  className={`
                    group relative flex items-center space-x-3 px-3 py-2.5 rounded-xl
                    transition-all duration-200
                    ${isActive 
                      ? 'bg-gradient-to-r from-indigo-600 to-purple-600 text-white shadow-lg shadow-indigo-500/50' 
                      : 'text-gray-700 hover:bg-gradient-to-r hover:from-indigo-50 hover:to-purple-50'
                    }
                    ${collapsed ? 'justify-center' : ''}
                  `}
                >
                  {/* Icon with gradient background when active */}
                  <div className={`
                    relative flex-shrink-0 p-2 rounded-lg transition-all
                    ${isActive 
                      ? 'bg-white/20' 
                      : `bg-gradient-to-br ${item.gradient || 'from-gray-100 to-gray-200'} group-hover:scale-110`
                    }
                  `}>
                    <Icon className={`
                      w-5 h-5 transition-colors
                      ${isActive ? 'text-white' : 'text-gray-600 group-hover:text-indigo-600'}
                    `} />
                    
                    {/* Pulse ring for active items */}
                    {isActive && (
                      <div className="absolute inset-0 rounded-lg bg-white/30 animate-ping"></div>
                    )}
                  </div>

                  {!collapsed && (
                    <>
                      {/* Label */}
                      <span className={`
                        flex-1 font-medium text-sm
                        ${isActive ? 'text-white' : 'text-gray-700 group-hover:text-indigo-600'}
                      `}>
                        {item.label}
                      </span>

                      {/* Badge or Count */}
                      {item.badge && (
                        <span className={`
                          ${item.badgeColor || 'bg-indigo-500'} 
                          text-white text-xs px-2 py-0.5 rounded-full font-semibold
                          animate-pulse-glow
                        `}>
                          {item.badge}
                        </span>
                      )}
                      {item.count && (
                        <span className={`
                          text-xs font-bold
                          ${isActive ? 'text-white/90' : 'text-gray-500 group-hover:text-indigo-600'}
                        `}>
                          {item.count}
                        </span>
                      )}
                    </>
                  )}

                  {/* Hover effect line */}
                  {!isActive && (
                    <div className="absolute inset-0 rounded-xl bg-gradient-to-r from-indigo-600/0 via-purple-600/0 to-pink-600/0 group-hover:from-indigo-600/10 group-hover:via-purple-600/10 group-hover:to-pink-600/10 transition-all"></div>
                  )}
                </Link>
              );
            })}
          </div>
        ))}
      </nav>

      {/* Premium Badge (when expanded) */}
      {!collapsed && (
        <div className="p-4 border-t border-gray-200">
          <div className="glass p-4 rounded-xl bg-gradient-to-br from-indigo-600 via-purple-600 to-pink-600 text-white">
            <div className="flex items-start space-x-3">
              <div className="p-2 bg-white/20 rounded-lg backdrop-blur">
                <Zap className="w-5 h-5 text-white" />
              </div>
              <div className="flex-1">
                <h4 className="font-bold text-sm mb-1">Premium Plan</h4>
                <p className="text-xs text-white/80 mb-2">
                  Unlimited access to 10B+ profiles
                </p>
                <button className="w-full bg-white text-indigo-600 text-xs font-semibold py-1.5 px-3 rounded-lg hover:bg-white/90 transition-colors">
                  Manage Plan
                </button>
              </div>
            </div>
          </div>
        </div>
      )}

      {/* Tooltip for collapsed state */}
      {collapsed && (
        <style jsx="true">{`
          .group:hover::after {
            content: attr(data-tooltip);
            position: absolute;
            left: 100%;
            margin-left: 10px;
            padding: 8px 12px;
            background: rgba(17, 24, 39, 0.95);
            color: white;
            border-radius: 8px;
            font-size: 12px;
            white-space: nowrap;
            z-index: 1000;
            pointer-events: none;
          }
        `}</style>
      )}
    </aside>
  );
};

export default EnhancedSidebar;
