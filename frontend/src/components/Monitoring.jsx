/**
 * Monitoring Component - Real-time Collection Monitoring
 * Open-source monitoring dashboard with Prometheus metrics
 */

import React, { useState, useEffect } from 'react';
import { 
  Activity, TrendingUp, AlertCircle, Clock, Database, 
  Zap, Globe, BarChart3, RefreshCw, Server
} from 'lucide-react';
import { LineChart, Line, BarChart, Bar, AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import toast from 'react-hot-toast';

const Monitoring = ({ apiKey }) => {
  const [metrics, setMetrics] = useState(null);
  const [prometheusMetrics, setPrometheusMetrics] = useState(null);
  const [loading, setLoading] = useState(true);
  const [autoRefresh, setAutoRefresh] = useState(true);
  const [refreshInterval, setRefreshInterval] = useState(5); // seconds

  useEffect(() => {
    fetchMetrics();
    
    let interval;
    if (autoRefresh) {
      interval = setInterval(fetchMetrics, refreshInterval * 1000);
    }
    
    return () => {
      if (interval) clearInterval(interval);
    };
  }, [autoRefresh, refreshInterval]);

  const fetchMetrics = async () => {
    try {
      const [customRes, prometheusRes] = await Promise.all([
        fetch('http://localhost:8004/api/monitoring/metrics', {
          headers: { 'X-API-Key': apiKey }
        }),
        fetch('http://localhost:8004/metrics', {
          headers: { 'X-API-Key': apiKey }
        })
      ]);

      if (customRes.ok) {
        const data = await customRes.json();
        setMetrics(data);
      }

      if (prometheusRes.ok) {
        const text = await prometheusRes.text();
        setPrometheusMetrics(parsePrometheusMetrics(text));
      }
    } catch (error) {
      console.error('Error fetching metrics:', error);
      toast.error('Failed to fetch metrics');
    } finally {
      setLoading(false);
    }
  };

  const parsePrometheusMetrics = (text) => {
    const lines = text.split('\n');
    const parsed = {};
    
    lines.forEach(line => {
      if (line && !line.startsWith('#')) {
        const parts = line.split(' ');
        if (parts.length >= 2) {
          const metricName = parts[0];
          const value = parseFloat(parts[1]);
          if (!isNaN(value)) {
            parsed[metricName] = value;
          }
        }
      }
    });
    
    return parsed;
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-indigo-600"></div>
      </div>
    );
  }

  const collectionStats = metrics?.collection_stats || {};
  const apiStats = metrics?.api_stats || {};
  const systemStats = metrics?.system_stats || {};

  // Prepare chart data
  const recentActivity = (collectionStats.recent_activity || [])
    .slice(-20)
    .map((activity, index) => ({
      time: new Date(activity.timestamp).toLocaleTimeString(),
      profiles: activity.profiles,
      duration: activity.duration
    }));

  const sourceData = Object.entries(collectionStats.by_source || {})
    .map(([source, stats]) => ({
      source,
      profiles: stats.profiles || 0,
      requests: stats.requests || 0,
      errors: stats.errors || 0
    }))
    .sort((a, b) => b.profiles - a.profiles)
    .slice(0, 10);

  const countryData = Object.entries(collectionStats.by_country || {})
    .map(([country, count]) => ({ country, count }))
    .sort((a, b) => b.count - a.count)
    .slice(0, 10);

  return (
    <div className="space-y-6">
      {/* Competitive Banner */}
      <div className="bg-gradient-to-r from-blue-600 via-indigo-600 to-purple-600 rounded-xl p-6 text-white shadow-lg">
        <div className="flex items-center justify-between">
          <div>
            <h1 className="text-3xl font-bold mb-2">Real-Time Monitoring</h1>
            <p className="text-blue-100">Prometheus metrics • Live updates • Superior to competitors</p>
          </div>
          <div className="text-right bg-white/20 rounded-lg p-4 backdrop-blur">
            <div className="text-4xl font-bold">Live</div>
            <div className="text-sm text-blue-100">Updates</div>
          </div>
        </div>
      </div>

      {/* Header */}
      <div className="flex items-center justify-between">
        <div>
          <h2 className="text-2xl font-bold text-gray-900">Monitoring Dashboard</h2>
          <p className="text-gray-600 mt-1">Real-time collection monitoring with Prometheus metrics</p>
        </div>
        <div className="flex items-center space-x-4">
          <div className="flex items-center space-x-2">
            <input
              type="checkbox"
              checked={autoRefresh}
              onChange={(e) => setAutoRefresh(e.target.checked)}
              className="rounded"
            />
            <label className="text-sm text-gray-700">Auto-refresh</label>
          </div>
          <select
            value={refreshInterval}
            onChange={(e) => setRefreshInterval(parseInt(e.target.value))}
            className="px-3 py-2 border border-gray-300 rounded-lg text-sm"
          >
            <option value="5">5 seconds</option>
            <option value="10">10 seconds</option>
            <option value="30">30 seconds</option>
            <option value="60">1 minute</option>
          </select>
          <button
            onClick={fetchMetrics}
            className="px-4 py-2 bg-indigo-600 text-white rounded-lg hover:bg-indigo-700 flex items-center space-x-2"
          >
            <RefreshCw className="w-4 h-4" />
            <span>Refresh</span>
          </button>
        </div>
      </div>

      {/* System Overview */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-gray-600 text-sm font-medium">Total Profiles</p>
              <p className="text-3xl font-bold text-gray-900 mt-2">
                {collectionStats.total_profiles?.toLocaleString() || '0'}
              </p>
              <p className="text-green-600 text-sm mt-2 flex items-center">
                <TrendingUp className="w-4 h-4 mr-1" />
                {collectionStats.profiles_per_second?.toFixed(2) || '0.00'}/sec
              </p>
            </div>
            <div className="bg-blue-500 p-4 rounded-lg">
              <Database className="w-8 h-8 text-white" />
            </div>
          </div>
        </div>

        <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-gray-600 text-sm font-medium">Total Requests</p>
              <p className="text-3xl font-bold text-gray-900 mt-2">
                {collectionStats.total_requests?.toLocaleString() || '0'}
              </p>
              <p className="text-gray-500 text-sm mt-2">
                {collectionStats.active_collections || 0} active
              </p>
            </div>
            <div className="bg-green-500 p-4 rounded-lg">
              <Activity className="w-8 h-8 text-white" />
            </div>
          </div>
        </div>

        <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-gray-600 text-sm font-medium">API Calls</p>
              <p className="text-3xl font-bold text-gray-900 mt-2">
                {apiStats.total_calls?.toLocaleString() || '0'}
              </p>
              <p className="text-red-600 text-sm mt-2 flex items-center">
                <AlertCircle className="w-4 h-4 mr-1" />
                {apiStats.errors || 0} errors
              </p>
            </div>
            <div className="bg-yellow-500 p-4 rounded-lg">
              <Server className="w-8 h-8 text-white" />
            </div>
          </div>
        </div>

        <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-gray-600 text-sm font-medium">Uptime</p>
              <p className="text-3xl font-bold text-gray-900 mt-2">
                {formatUptime(systemStats.uptime_seconds || 0)}
              </p>
              <p className="text-gray-500 text-sm mt-2">
                Started: {new Date(systemStats.start_time).toLocaleTimeString()}
              </p>
            </div>
            <div className="bg-purple-500 p-4 rounded-lg">
              <Clock className="w-8 h-8 text-white" />
            </div>
          </div>
        </div>
      </div>

      {/* Charts */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Recent Activity */}
        <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
          <h3 className="text-lg font-semibold text-gray-900 mb-4 flex items-center">
            <Zap className="w-5 h-5 mr-2" />
            Recent Activity
          </h3>
          <ResponsiveContainer width="100%" height={300}>
            <AreaChart data={recentActivity}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="time" />
              <YAxis />
              <Tooltip />
              <Area type="monotone" dataKey="profiles" stroke="#3B82F6" fill="#3B82F6" fillOpacity={0.6} />
            </AreaChart>
          </ResponsiveContainer>
        </div>

        {/* Top Sources */}
        <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
          <h3 className="text-lg font-semibold text-gray-900 mb-4 flex items-center">
            <BarChart3 className="w-5 h-5 mr-2" />
            Top Sources
          </h3>
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={sourceData}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="source" angle={-45} textAnchor="end" height={80} />
              <YAxis />
              <Tooltip />
              <Bar dataKey="profiles" fill="#10B981" />
              <Bar dataKey="errors" fill="#EF4444" />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>

      {/* Top Countries */}
      <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
        <h3 className="text-lg font-semibold text-gray-900 mb-4 flex items-center">
          <Globe className="w-5 h-5 mr-2" />
          Top Countries
        </h3>
        <ResponsiveContainer width="100%" height={300}>
          <BarChart data={countryData}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="country" angle={-45} textAnchor="end" height={80} />
            <YAxis />
            <Tooltip />
            <Bar dataKey="count" fill="#8B5CF6" />
          </BarChart>
        </ResponsiveContainer>
      </div>

      {/* Detailed Stats */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Source Statistics */}
        <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
          <h3 className="text-lg font-semibold text-gray-900 mb-4">Source Statistics</h3>
          <div className="space-y-3">
            {sourceData.map((source) => (
              <div key={source.source} className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                <div>
                  <p className="font-medium text-gray-900">{source.source}</p>
                  <p className="text-sm text-gray-500">
                    {source.requests} requests, {source.errors} errors
                  </p>
                </div>
                <div className="text-right">
                  <p className="text-lg font-bold text-gray-900">{source.profiles.toLocaleString()}</p>
                  <p className="text-xs text-gray-500">profiles</p>
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* API Statistics */}
        <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
          <h3 className="text-lg font-semibold text-gray-900 mb-4">API Statistics</h3>
          <div className="space-y-3">
            {Object.entries(apiStats.by_service || {}).map(([service, stats]) => (
              <div key={service} className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                <div>
                  <p className="font-medium text-gray-900">{service}</p>
                  <p className="text-sm text-gray-500">
                    {stats.errors || 0} errors, {stats.rate_limits || 0} rate limits
                  </p>
                </div>
                <div className="text-right">
                  <p className="text-lg font-bold text-gray-900">{stats.calls?.toLocaleString() || '0'}</p>
                  <p className="text-xs text-gray-500">calls</p>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* Prometheus Metrics Info */}
      {prometheusMetrics && (
        <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
          <h3 className="text-lg font-semibold text-gray-900 mb-4">Prometheus Metrics</h3>
          <p className="text-sm text-gray-600 mb-4">
            Prometheus endpoint available at: <code className="bg-gray-100 px-2 py-1 rounded">/metrics</code>
          </p>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            {Object.entries(prometheusMetrics).slice(0, 8).map(([metric, value]) => (
              <div key={metric} className="p-3 bg-gray-50 rounded-lg">
                <p className="text-xs text-gray-500 truncate">{metric}</p>
                <p className="text-lg font-bold text-gray-900">{value.toFixed(2)}</p>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
};

const formatUptime = (seconds) => {
  const days = Math.floor(seconds / 86400);
  const hours = Math.floor((seconds % 86400) / 3600);
  const minutes = Math.floor((seconds % 3600) / 60);
  
  if (days > 0) return `${days}d ${hours}h`;
  if (hours > 0) return `${hours}h ${minutes}m`;
  return `${minutes}m`;
};

export default Monitoring;


