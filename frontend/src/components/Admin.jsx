/**
 * Admin Panel - System management
 */

import React, { useState, useEffect } from 'react';
import { Settings, Key, BarChart3, Shield } from 'lucide-react';

const Admin = ({ apiKey }) => {
  const [usage, setUsage] = useState(null);

  useEffect(() => {
    fetchUsage();
  }, []);

  const fetchUsage = async () => {
    try {
      const response = await fetch('http://localhost:8004/api/usage', {
        headers: { 'X-API-Key': apiKey }
      });

      if (response.ok) {
        const data = await response.json();
        setUsage(data);
      }
    } catch (error) {
      console.error('Error fetching usage:', error);
    }
  };

  return (
    <div className="space-y-6">
      {/* Competitive Banner */}
      <div className="bg-gradient-to-r from-gray-700 via-gray-800 to-gray-900 rounded-xl p-6 text-white shadow-lg">
        <div className="flex items-center justify-between">
          <div>
            <h1 className="text-3xl font-bold mb-2">Admin Panel</h1>
            <p className="text-gray-300">Secure management • API control • System settings</p>
          </div>
          <div className="text-right bg-white/10 rounded-lg p-4 backdrop-blur">
            <div className="text-4xl font-bold">🔒</div>
            <div className="text-sm text-gray-300">Secure</div>
          </div>
        </div>
      </div>

      <div>
        <h2 className="text-2xl font-bold text-gray-900">System Management</h2>
        <p className="text-gray-600 mt-1">Manage your API access and settings</p>
      </div>

      {usage && (
        <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
          <h2 className="text-xl font-semibold mb-4">API Usage</h2>
          <div className="space-y-4">
            <div>
              <p className="text-sm text-gray-600">Requests Today</p>
              <p className="text-2xl font-bold">{usage.requests_today.toLocaleString()}</p>
            </div>
            <div>
              <p className="text-sm text-gray-600">Requests This Month</p>
              <p className="text-2xl font-bold">{usage.requests_month.toLocaleString()} / {usage.limit_month.toLocaleString()}</p>
              <div className="w-full bg-gray-200 rounded-full h-3 mt-2">
                <div
                  className="bg-indigo-600 h-3 rounded-full"
                  style={{ width: `${(usage.requests_month / usage.limit_month) * 100}%` }}
                ></div>
              </div>
            </div>
            <div>
              <p className="text-sm text-gray-600">Remaining</p>
              <p className="text-2xl font-bold text-green-600">{usage.remaining.toLocaleString()}</p>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default Admin;


