/**
 * Login Component - World-Class Authentication UI
 * Premium design that stands out from competitors
 */

import React, { useState } from 'react';
import { Key, ArrowRight, Shield, Zap, Globe, Trophy, CheckCircle, Brain } from 'lucide-react';
import toast from 'react-hot-toast';

const Login = ({ onLogin }) => {
  const [apiKey, setApiKey] = useState('');
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!apiKey.trim()) {
      toast.error('Please enter your API key');
      return;
    }

    setLoading(true);
    try {
      const response = await fetch('http://localhost:8004/api/health', {
        headers: {
          'X-API-Key': apiKey
        }
      });

      if (response.ok) {
        const data = await response.json();
        if (data.authenticated === true) {
          toast.success('Login successful!');
          onLogin(apiKey.trim());
        } else {
          toast.error('Invalid API key. Please check your API key and try again.');
        }
      } else {
        const errorData = await response.json().catch(() => ({ detail: 'Server error' }));
        toast.error(`Login failed: ${errorData.detail || 'Server error'}`);
      }
    } catch (error) {
      toast.error('Connection error. Please check if the API server is running.');
    } finally {
      setLoading(false);
    }
  };

  const competitiveAdvantages = [
    { icon: Trophy, text: '200x More Data Than Competitors', color: 'text-yellow-500' },
    { icon: Brain, text: '11 Intelligence Modules', color: 'text-purple-500' },
    { icon: Globe, text: '195 Countries Coverage', color: 'text-blue-500' },
    { icon: Zap, text: 'Real-time Updates', color: 'text-green-500' }
  ];

  return (
    <div className="min-h-screen bg-gradient-to-br from-indigo-50 via-white to-purple-50 flex items-center justify-center p-4 relative overflow-hidden">
      {/* Animated Background Elements */}
      <div className="absolute inset-0 overflow-hidden">
        <div className="absolute top-20 left-20 w-72 h-72 bg-indigo-200 rounded-full mix-blend-multiply filter blur-xl opacity-20 animate-blob"></div>
        <div className="absolute top-40 right-20 w-72 h-72 bg-purple-200 rounded-full mix-blend-multiply filter blur-xl opacity-20 animate-blob animation-delay-2000"></div>
        <div className="absolute bottom-20 left-1/2 w-72 h-72 bg-pink-200 rounded-full mix-blend-multiply filter blur-xl opacity-20 animate-blob animation-delay-4000"></div>
      </div>

      <div className="max-w-6xl w-full relative z-10">
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 items-center">
          {/* Left Side - Branding & Competitive Advantages */}
          <div className="text-center lg:text-left space-y-8">
            {/* Logo */}
            <div className="flex justify-center lg:justify-start">
              <div className="relative">
                <div className="w-24 h-24 bg-gradient-to-br from-indigo-500 via-purple-600 to-pink-500 rounded-3xl flex items-center justify-center shadow-2xl transform hover:scale-105 transition-transform">
                  <Globe className="w-12 h-12 text-white" />
                </div>
                <div className="absolute -top-2 -right-2 w-8 h-8 bg-green-500 rounded-full border-4 border-white flex items-center justify-center shadow-lg">
                  <Trophy className="w-5 h-5 text-white" />
                </div>
              </div>
            </div>

            <div>
              <h1 className="text-6xl font-bold bg-gradient-to-r from-indigo-600 via-purple-600 to-pink-600 bg-clip-text text-transparent mb-4">
                Consensus
              </h1>
              <p className="text-2xl text-gray-700 font-semibold mb-2">
                World-Class Intelligence Platform
              </p>
              <p className="text-lg text-gray-600 mb-6">
                10B Profiles • 359M Companies • 195 Countries
              </p>
            </div>

            {/* Competitive Advantages */}
            <div className="bg-white/80 backdrop-blur-lg rounded-2xl p-6 shadow-xl border border-indigo-100">
              <h3 className="text-lg font-bold text-gray-900 mb-4 flex items-center justify-center lg:justify-start">
                <Trophy className="w-5 h-5 text-yellow-500 mr-2" />
                Why We Dominate
              </h3>
              <div className="space-y-3">
                {competitiveAdvantages.map((advantage, index) => {
                  const Icon = advantage.icon;
                  return (
                    <div key={index} className="flex items-center space-x-3">
                      <div className={`${advantage.color} bg-opacity-10 p-2 rounded-lg`}>
                        <Icon className={`w-5 h-5 ${advantage.color}`} />
                      </div>
                      <span className="text-gray-700 font-medium">{advantage.text}</span>
                    </div>
                  );
                })}
              </div>
            </div>

            {/* Competitive Comparison */}
            <div className="bg-gradient-to-r from-green-500 to-emerald-600 rounded-2xl p-6 text-white shadow-xl">
              <div className="flex items-center justify-between">
                <div>
                  <div className="text-4xl font-bold mb-2">#1</div>
                  <div className="text-sm opacity-90">vs CIA, INTERPOL, NSA, Palantir</div>
                </div>
                <CheckCircle className="w-12 h-12 text-white opacity-80" />
              </div>
            </div>
          </div>

          {/* Right Side - Login Card */}
          <div className="bg-white/90 backdrop-blur-lg rounded-3xl shadow-2xl border-2 border-indigo-100 p-8 lg:p-10">
            <div className="mb-8">
              <h2 className="text-3xl font-bold text-gray-900 mb-2">Welcome Back</h2>
              <p className="text-gray-600">Enter your API key to access the world's best intelligence platform</p>
            </div>

            <form onSubmit={handleSubmit} className="space-y-6">
              <div>
                <label className="block text-sm font-semibold text-gray-700 mb-2">
                  API Key
                </label>
                <div className="relative">
                  <Key className="absolute left-4 top-1/2 transform -translate-y-1/2 w-5 h-5 text-gray-400" />
                  <input
                    type="password"
                    value={apiKey}
                    onChange={(e) => setApiKey(e.target.value)}
                    placeholder="Enter your API key"
                    className="w-full pl-12 pr-4 py-4 border-2 border-gray-200 rounded-xl focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 transition-all text-lg"
                    disabled={loading}
                  />
                </div>
                <p className="text-xs text-gray-500 mt-2">
                  Don't have an API key? <a href="#" className="text-indigo-600 hover:underline font-medium">Get one here</a>
                </p>
              </div>

              <button
                type="submit"
                disabled={loading}
                className="w-full bg-gradient-to-r from-indigo-500 via-purple-600 to-pink-500 text-white py-4 rounded-xl font-semibold hover:from-indigo-600 hover:via-purple-700 hover:to-pink-600 transition-all duration-200 flex items-center justify-center space-x-2 disabled:opacity-50 disabled:cursor-not-allowed shadow-lg hover:shadow-xl transform hover:scale-105"
              >
                {loading ? (
                  <>
                    <div className="animate-spin rounded-full h-5 w-5 border-b-2 border-white"></div>
                    <span>Connecting...</span>
                  </>
                ) : (
                  <>
                    <span>Access Platform</span>
                    <ArrowRight className="w-5 h-5" />
                  </>
                )}
              </button>
            </form>

            {/* Features */}
            <div className="mt-8 pt-6 border-t-2 border-gray-100">
              <div className="grid grid-cols-2 gap-4">
                <div className="flex items-center space-x-2 p-3 bg-indigo-50 rounded-lg">
                  <Shield className="w-5 h-5 text-indigo-600" />
                  <span className="text-sm font-medium text-gray-700">Secure</span>
                </div>
                <div className="flex items-center space-x-2 p-3 bg-purple-50 rounded-lg">
                  <Zap className="w-5 h-5 text-purple-600" />
                  <span className="text-sm font-medium text-gray-700">Fast</span>
                </div>
                <div className="flex items-center space-x-2 p-3 bg-pink-50 rounded-lg">
                  <Globe className="w-5 h-5 text-pink-600" />
                  <span className="text-sm font-medium text-gray-700">Global</span>
                </div>
                <div className="flex items-center space-x-2 p-3 bg-green-50 rounded-lg">
                  <Key className="w-5 h-5 text-green-600" />
                  <span className="text-sm font-medium text-gray-700">API Access</span>
                </div>
              </div>
            </div>

            {/* Demo Note */}
            <div className="mt-6 text-center">
              <p className="text-xs text-gray-500 bg-gray-50 p-3 rounded-lg">
                <strong>Demo:</strong> Use <code className="bg-white px-2 py-1 rounded">demo-api-key-12345</code> for testing
              </p>
            </div>
          </div>
        </div>
      </div>

      <style>{`
        @keyframes blob {
          0% { transform: translate(0px, 0px) scale(1); }
          33% { transform: translate(30px, -50px) scale(1.1); }
          66% { transform: translate(-20px, 20px) scale(0.9); }
          100% { transform: translate(0px, 0px) scale(1); }
        }
        .animate-blob {
          animation: blob 7s infinite;
        }
        .animation-delay-2000 {
          animation-delay: 2s;
        }
        .animation-delay-4000 {
          animation-delay: 4s;
        }
      `}</style>
    </div>
  );
};

export default Login;
