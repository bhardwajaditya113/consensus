/**
 * Collection Control Component - Free Industry Collection
 * Control free industry-based data collection from UI
 */

import React, { useState, useEffect, useRef } from 'react';
import { Play, Square, RefreshCw, Target, TrendingUp, Activity, CheckCircle, DollarSign, Globe, Factory, Terminal } from 'lucide-react';
import toast from 'react-hot-toast';

const CollectionControl = ({ apiKey }) => {
  const [isCollecting, setIsCollecting] = useState(false);
  const [collectionStatus, setCollectionStatus] = useState(null);
  const [maxIndustries, setMaxIndustries] = useState(2);
  const [profilesPerCombo, setProfilesPerCombo] = useState(3);
  const [maxSubindustries, setMaxSubindustries] = useState(5);
  const [maxCountries, setMaxCountries] = useState(3);
  const [processAll, setProcessAll] = useState(false);
  const [autoRefresh, setAutoRefresh] = useState(true);
  const [logs, setLogs] = useState([]);
  const logContainerRef = useRef(null);

  useEffect(() => {
    fetchStatus();
    fetchLogs();
    
    if (autoRefresh) {
      const statusInterval = setInterval(fetchStatus, 5000);
      const logsInterval = setInterval(fetchLogs, 2000); // Faster refresh for logs
      return () => {
        clearInterval(statusInterval);
        clearInterval(logsInterval);
      };
    }
  }, [autoRefresh]);

  // Auto-scroll logs to bottom
  useEffect(() => {
    if (logContainerRef.current) {
      logContainerRef.current.scrollTop = logContainerRef.current.scrollHeight;
    }
  }, [logs]);

  const fetchStatus = async () => {
    try {
      const response = await fetch('http://localhost:8004/api/collection/status', {
        headers: { 'X-API-Key': apiKey }
      });
      
      if (response.ok) {
        const data = await response.json();
        setCollectionStatus(data);
        setIsCollecting(data.is_running);
      }
    } catch (error) {
      console.error('Error fetching status:', error);
    }
  };

  const fetchLogs = async () => {
    try {
      const response = await fetch('http://localhost:8004/api/collection/logs?lines=100', {
        headers: { 'X-API-Key': apiKey }
      });
      
      if (response.ok) {
        const data = await response.json();
        setLogs(data.logs || []);
      }
    } catch (error) {
      console.error('Error fetching logs:', error);
    }
  };

  const startCollection = async () => {
    toast.loading(processAll ? 'Starting FULL collection...' : 'Starting free collection...', { id: 'collection' });
    setLogs([]); // Clear logs on start

    try {
      const response = await fetch('http://localhost:8004/api/collection/start', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'X-API-Key': apiKey
        },
        body: JSON.stringify({
          max_industries: maxIndustries,
          profiles_per_combo: profilesPerCombo,
          max_subindustries: maxSubindustries,
          max_countries: maxCountries,
          process_all: processAll
        })
      });

      const data = await response.json();

      if (data.status === 'started' || data.status === 'already_running') {
        toast.success(data.message, { id: 'collection' });
        setIsCollecting(true);
        fetchStatus();
      } else {
        toast.error(data.message || 'Failed to start collection', { id: 'collection' });
      }
    } catch (error) {
      toast.error('Failed to start collection', { id: 'collection' });
      console.error('Error:', error);
    }
  };

  const stopCollection = async () => {
    toast.loading('Stopping collection...', { id: 'collection' });

    try {
      const response = await fetch('http://localhost:8004/api/collection/stop', {
        method: 'POST',
        headers: {
          'X-API-Key': apiKey
        }
      });

      const data = await response.json();
      toast.success(data.message, { id: 'collection' });
      setIsCollecting(false);
      fetchStatus();
    } catch (error) {
      toast.error('Failed to stop collection', { id: 'collection' });
      console.error('Error:', error);
    }
  };

  return (
    <div className="space-y-6">
      {/* Hero Banner */}
      <div className="bg-gradient-to-r from-green-600 via-emerald-600 to-teal-600 rounded-xl p-6 text-white shadow-lg">
        <div className="flex items-center justify-between">
          <div>
            <h1 className="text-3xl font-bold mb-2">FREE Industry Collection</h1>
            <p className="text-green-100">$0 Cost • No API Keys • No Rate Limits • 100% Legal</p>
          </div>
          <div className="text-right bg-white/20 rounded-lg p-4 backdrop-blur">
            <div className="text-4xl font-bold flex items-center gap-2">
              <DollarSign size={36} />0
            </div>
            <div className="text-sm text-green-100">Forever Free</div>
          </div>
        </div>
      </div>

      {/* Status Cards */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
          <div className="flex items-center justify-between mb-4">
            <h3 className="text-lg font-semibold text-gray-900">Collection Status</h3>
            {isCollecting ? (
              <span className="flex items-center gap-2 text-green-600">
                <Activity className="animate-pulse" size={20} />
                Running
              </span>
            ) : (
              <span className="flex items-center gap-2 text-gray-600">
                <Square size={20} />
                Stopped
              </span>
            )}
          </div>
          {collectionStatus?.pid && (
            <p className="text-sm text-gray-600">PID: {collectionStatus.pid}</p>
          )}
        </div>

        <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
          <div className="flex items-center justify-between mb-2">
            <h3 className="text-lg font-semibold text-gray-900">Total Profiles</h3>
            <Target className="text-blue-600" size={24} />
          </div>
          <p className="text-3xl font-bold text-blue-600">
            {collectionStatus?.database?.total_profiles?.toLocaleString() || '0'}
          </p>
          <p className="text-sm text-gray-600 mt-1">In database</p>
        </div>

        <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
          <div className="flex items-center justify-between mb-2">
            <h3 className="text-lg font-semibold text-gray-900">Last Hour</h3>
            <TrendingUp className="text-green-600" size={24} />
          </div>
          <p className="text-3xl font-bold text-green-600">
            +{collectionStatus?.database?.collected_last_hour?.toLocaleString() || '0'}
          </p>
          <p className="text-sm text-gray-600 mt-1">New profiles</p>
        </div>
      </div>

      {/* Control Panel */}
      <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
        <h3 className="text-xl font-semibold text-gray-900 mb-6">Collection Settings</h3>
        
        {/* Process All Toggle */}
        <div className="mb-6 p-4 bg-gradient-to-r from-green-50 to-emerald-50 border border-green-200 rounded-lg">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3">
              <Globe className="text-green-600" size={24} />
              <div>
                <h4 className="font-semibold text-gray-900">Process ALL Industries</h4>
                <p className="text-sm text-gray-600">27 industries • 500+ subindustries • 12 countries</p>
              </div>
            </div>
            <label className="relative inline-flex items-center cursor-pointer">
              <input
                type="checkbox"
                checked={processAll}
                onChange={(e) => setProcessAll(e.target.checked)}
                disabled={isCollecting}
                className="sr-only peer"
              />
              <div className="w-14 h-7 bg-gray-200 peer-focus:outline-none peer-focus:ring-4 peer-focus:ring-green-300 rounded-full peer peer-checked:after:translate-x-full peer-checked:after:border-white after:content-[''] after:absolute after:top-[2px] after:left-[2px] after:bg-white after:border-gray-300 after:border after:rounded-full after:h-6 after:w-6 after:transition-all peer-checked:bg-green-600"></div>
              <span className="ml-3 text-sm font-medium text-gray-900">{processAll ? 'ON' : 'OFF'}</span>
            </label>
          </div>
          {processAll && (
            <div className="mt-3 text-sm text-green-700 bg-green-100 p-2 rounded">
              ⚠️ Full collection mode! This will process ALL industries and may take several hours.
            </div>
          )}
        </div>
        
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-6">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Industries to Process
            </label>
            <input
              type="number"
              value={maxIndustries}
              onChange={(e) => setMaxIndustries(parseInt(e.target.value))}
              min="1"
              max="27"
              disabled={isCollecting || processAll}
              className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-green-500 disabled:bg-gray-100"
            />
            <p className="text-xs text-gray-500 mt-1">{processAll ? 'All 27' : 'Max: 27'}</p>
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Subindustries per Industry
            </label>
            <input
              type="number"
              value={maxSubindustries}
              onChange={(e) => setMaxSubindustries(parseInt(e.target.value))}
              min="1"
              max="25"
              disabled={isCollecting || processAll}
              className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-green-500 disabled:bg-gray-100"
            />
            <p className="text-xs text-gray-500 mt-1">{processAll ? 'All ~20 each' : 'Max: 25'}</p>
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Countries per Subindustry
            </label>
            <input
              type="number"
              value={maxCountries}
              onChange={(e) => setMaxCountries(parseInt(e.target.value))}
              min="1"
              max="12"
              disabled={isCollecting || processAll}
              className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-green-500 disabled:bg-gray-100"
            />
            <p className="text-xs text-gray-500 mt-1">{processAll ? 'All 12' : 'Max: 12'}</p>
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Profiles per Combination
            </label>
            <input
              type="number"
              value={profilesPerCombo}
              onChange={(e) => setProfilesPerCombo(parseInt(e.target.value))}
              min="1"
              max="10"
              disabled={isCollecting}
              className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-green-500 disabled:bg-gray-100"
            />
            <p className="text-xs text-gray-500 mt-1">Per industry × subindustry × country</p>
          </div>
        </div>

        {/* Control Buttons */}
        <div className="flex items-center gap-4">
          {!isCollecting ? (
            <button
              onClick={startCollection}
              className={`flex-1 flex items-center justify-center gap-2 px-6 py-3 ${processAll ? 'bg-gradient-to-r from-purple-600 to-indigo-600' : 'bg-gradient-to-r from-green-500 to-emerald-500'} text-white rounded-lg hover:shadow-lg transition-all duration-300 font-semibold`}
            >
              <Play size={20} />
              {processAll ? 'Start FULL Collection (All Industries)' : 'Start Collection'}
            </button>
          ) : (
            <button
              onClick={stopCollection}
              className="flex-1 flex items-center justify-center gap-2 px-6 py-3 bg-gradient-to-r from-red-500 to-rose-500 text-white rounded-lg hover:shadow-lg transition-all duration-300 font-semibold"
            >
              <Square size={20} />
              Stop Collection
            </button>
          )}}

          <button
            onClick={fetchStatus}
            className="px-6 py-3 bg-gray-100 text-gray-700 rounded-lg hover:bg-gray-200 transition-all flex items-center gap-2"
          >
            <RefreshCw size={20} />
            Refresh
          </button>
        </div>
      </div>

      {/* Real-Time Log Viewer */}
      <div className="bg-gray-900 rounded-xl shadow-lg border border-gray-700 overflow-hidden">
        <div className="flex items-center justify-between px-4 py-3 bg-gray-800 border-b border-gray-700">
          <div className="flex items-center gap-2">
            <Terminal className="text-green-400" size={20} />
            <h3 className="font-semibold text-white">Collection Progress (Live)</h3>
          </div>
          <div className="flex items-center gap-3">
            {isCollecting && (
              <span className="flex items-center gap-2 text-green-400 text-sm">
                <span className="w-2 h-2 bg-green-400 rounded-full animate-pulse"></span>
                Live
              </span>
            )}
            <button
              onClick={fetchLogs}
              className="text-gray-400 hover:text-white transition-colors"
            >
              <RefreshCw size={16} />
            </button>
          </div>
        </div>
        <div 
          ref={logContainerRef}
          className="h-80 overflow-y-auto p-4 font-mono text-sm"
          style={{ backgroundColor: '#1a1a2e' }}
        >
          {logs.length === 0 ? (
            <div className="text-gray-500 text-center py-8">
              <Terminal className="mx-auto mb-2 opacity-50" size={32} />
              <p>No collection logs yet.</p>
              <p className="text-xs mt-1">Start a collection to see real-time progress</p>
            </div>
          ) : (
            logs.map((log, index) => (
              <div 
                key={index} 
                className={`py-0.5 ${
                  log.includes('✅') || log.includes('💾') ? 'text-green-400' :
                  log.includes('❌') || log.includes('⚠') ? 'text-red-400' :
                  log.includes('🔍') || log.includes('📡') ? 'text-cyan-400' :
                  log.includes('📁') || log.includes('INDUSTRY') ? 'text-yellow-400' :
                  log.includes('===') ? 'text-purple-400 font-bold' :
                  log.includes('🚀') ? 'text-pink-400 font-bold' :
                  'text-gray-300'
                }`}
              >
                {log}
              </div>
            ))
          )}
        </div>
      </div>

      {/* Info Cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div className="bg-gradient-to-br from-blue-50 to-indigo-50 rounded-xl p-6 border border-blue-200">
          <h4 className="font-semibold text-gray-900 mb-3 flex items-center gap-2">
            <CheckCircle className="text-green-600" size={20} />
            How It Works
          </h4>
          <ul className="space-y-2 text-sm text-gray-700">
            <li>✓ Searches DuckDuckGo for industry executives</li>
            <li>✓ Extracts names, titles, and companies</li>
            <li>✓ Saves to database with industry tags</li>
            <li>✓ Respects rate limits (1-2s delays)</li>
            <li>✓ 100% free public sources</li>
          </ul>
        </div>

        <div className="bg-gradient-to-br from-green-50 to-emerald-50 rounded-xl p-6 border border-green-200">
          <h4 className="font-semibold text-gray-900 mb-3 flex items-center gap-2">
            <DollarSign className="text-green-600" size={20} />
            Cost Comparison
          </h4>
          <ul className="space-y-2 text-sm text-gray-700">
            <li>ZoomInfo: <span className="line-through">$15,000/year</span></li>
            <li>Apollo.io: <span className="line-through">$4,800/year</span></li>
            <li>LinkedIn API: <span className="line-through">Partnership required</span></li>
            <li className="font-bold text-green-600">Our System: $0/year ✓</li>
            <li className="font-bold text-green-600">No Rate Limits ✓</li>
          </ul>
        </div>
      </div>

      {/* Expected Results */}
      <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
        <h3 className="text-xl font-semibold text-gray-900 mb-4">Expected Results</h3>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <div className="text-center p-4 bg-blue-50 rounded-lg">
            <p className="text-2xl font-bold text-blue-600">50-100</p>
            <p className="text-sm text-gray-600">Profiles per hour</p>
          </div>
          <div className="text-center p-4 bg-green-50 rounded-lg">
            <p className="text-2xl font-bold text-green-600">1,000+</p>
            <p className="text-sm text-gray-600">Profiles per day</p>
          </div>
          <div className="text-center p-4 bg-purple-50 rounded-lg">
            <p className="text-2xl font-bold text-purple-600">30,000+</p>
            <p className="text-sm text-gray-600">Profiles per month</p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default CollectionControl;

