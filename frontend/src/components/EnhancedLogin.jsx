/**
 * Enhanced Login Component - World-Class UI/UX
 * Premium design with animations and glassmorphism
 */

import React, { useState } from 'react';
import { 
  Lock, Mail, Eye, EyeOff, Shield, Sparkles, 
  Check, Globe, TrendingUp, Award, Zap 
} from 'lucide-react';

const EnhancedLogin = ({ onLogin }) => {
  const [apiKey, setApiKey] = useState('');
  const [showKey, setShowKey] = useState(false);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    setIsLoading(true);

    if (apiKey.trim()) {
      await onLogin(apiKey);
      setIsLoading(false);
    } else {
      setError('Please enter a valid API key');
      setIsLoading(false);
    }
  };

  const features = [
    { icon: Globe, text: '10 Billion Profiles', color: 'text-blue-600' },
    { icon: TrendingUp, text: '200x More Data', color: 'text-green-600' },
    { icon: Award, text: '#1 Intelligence Platform', color: 'text-purple-600' },
    { icon: Shield, text: '100% Legal & Secure', color: 'text-indigo-600' }
  ];

  return (
    <div className="min-h-screen bg-gradient-to-br from-indigo-50 via-white to-purple-50 flex items-center justify-center p-4">
      {/* Animated Background Elements */}
      <div className="fixed inset-0 overflow-hidden pointer-events-none">
        <div className="absolute top-1/4 left-1/4 w-96 h-96 bg-indigo-300 rounded-full mix-blend-multiply filter blur-3xl opacity-20 animate-blob"></div>
        <div className="absolute top-1/3 right-1/4 w-96 h-96 bg-purple-300 rounded-full mix-blend-multiply filter blur-3xl opacity-20 animate-blob animation-delay-2000"></div>
        <div className="absolute bottom-1/4 left-1/2 w-96 h-96 bg-pink-300 rounded-full mix-blend-multiply filter blur-3xl opacity-20 animate-blob animation-delay-4000"></div>
      </div>

      <div className="relative z-10 w-full max-w-6xl">
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 items-center">
          {/* Left Side - Branding & Features */}
          <div className="space-y-8 animate-slide-up">
            {/* Logo & Title */}
            <div className="space-y-4">
              <div className="flex items-center space-x-4">
                <div className="relative">
                  <div className="w-16 h-16 bg-gradient-to-br from-indigo-500 via-purple-600 to-pink-500 rounded-2xl flex items-center justify-center shadow-2xl animate-pulse-glow">
                    <Sparkles className="w-8 h-8 text-white" />
                  </div>
                  <div className="absolute -top-2 -right-2 w-6 h-6 bg-green-500 rounded-full border-4 border-white flex items-center justify-center">
                    <Check className="w-3 h-3 text-white" />
                  </div>
                </div>
                <div>
                  <h1 className="text-5xl font-bold gradient-text">Consensus</h1>
                  <p className="text-gray-600 text-lg mt-1">Global Intelligence Platform</p>
                </div>
              </div>

              <div className="p-6 glass rounded-2xl border-2 border-white/50 shadow-xl">
                <h2 className="text-2xl font-bold text-gray-900 mb-2">
                  World's #1 Intelligence Platform
                </h2>
                <p className="text-gray-600">
                  Access 10 billion profiles and 359 million companies with cutting-edge AI-powered intelligence.
                </p>
              </div>
            </div>

            {/* Feature Grid */}
            <div className="grid grid-cols-2 gap-4">
              {features.map((feature, index) => {
                const Icon = feature.icon;
                return (
                  <div
                    key={index}
                    className="p-6 glass rounded-2xl hover-lift animate-scale-in"
                    style={{ animationDelay: `${index * 0.1}s` }}
                  >
                    <Icon className={`w-8 h-8 ${feature.color} mb-3`} />
                    <p className="font-semibold text-gray-900 text-sm">{feature.text}</p>
                  </div>
                );
              })}
            </div>

            {/* Stats */}
            <div className="grid grid-cols-3 gap-4">
              <div className="text-center p-4 bg-white/60 backdrop-blur-xl rounded-xl">
                <div className="text-3xl font-bold gradient-text-blue">10B</div>
                <div className="text-xs text-gray-600 mt-1">Profiles</div>
              </div>
              <div className="text-center p-4 bg-white/60 backdrop-blur-xl rounded-xl">
                <div className="text-3xl font-bold gradient-text-green">359M</div>
                <div className="text-xs text-gray-600 mt-1">Companies</div>
              </div>
              <div className="text-center p-4 bg-white/60 backdrop-blur-xl rounded-xl">
                <div className="text-3xl font-bold gradient-text">195</div>
                <div className="text-xs text-gray-600 mt-1">Countries</div>
              </div>
            </div>

            {/* Testimonial */}
            <div className="p-6 bg-gradient-to-r from-indigo-500 to-purple-600 rounded-2xl text-white shadow-2xl">
              <div className="flex items-start space-x-4">
                <div className="p-3 bg-white/20 backdrop-blur-xl rounded-xl">
                  <Award className="w-6 h-6" />
                </div>
                <div>
                  <p className="text-sm mb-2">
                    "Consensus provides 200x more data than competitors at a fraction of the cost. It's transformed our intelligence operations."
                  </p>
                  <p className="text-xs text-indigo-200">— Global Intelligence Agency</p>
                </div>
              </div>
            </div>
          </div>

          {/* Right Side - Login Form */}
          <div className="animate-slide-up" style={{ animationDelay: '0.2s' }}>
            <div className="glass rounded-3xl p-8 shadow-2xl border-2 border-white/50">
              <div className="text-center mb-8">
                <div className="inline-flex items-center justify-center p-4 bg-gradient-to-br from-indigo-500 to-purple-600 rounded-2xl mb-4 animate-pulse-glow">
                  <Lock className="w-8 h-8 text-white" />
                </div>
                <h2 className="text-3xl font-bold text-gray-900 mb-2">Welcome Back</h2>
                <p className="text-gray-600">Enter your API key to access the platform</p>
              </div>

              <form onSubmit={handleSubmit} className="space-y-6">
                <div className="space-y-2">
                  <label className="block text-sm font-semibold text-gray-700">
                    API Key
                  </label>
                  <div className="relative">
                    <div className="absolute inset-y-0 left-0 pl-4 flex items-center pointer-events-none">
                      <Mail className="w-5 h-5 text-gray-400" />
                    </div>
                    <input
                      type={showKey ? 'text' : 'password'}
                      value={apiKey}
                      onChange={(e) => setApiKey(e.target.value)}
                      placeholder="Enter your API key"
                      className="w-full pl-12 pr-12 py-4 bg-white border-2 border-gray-200 rounded-xl focus:border-indigo-500 focus:ring-4 focus:ring-indigo-100 outline-none transition-all text-gray-900"
                      required
                    />
                    <button
                      type="button"
                      onClick={() => setShowKey(!showKey)}
                      className="absolute inset-y-0 right-0 pr-4 flex items-center"
                    >
                      {showKey ? (
                        <EyeOff className="w-5 h-5 text-gray-400 hover:text-gray-600" />
                      ) : (
                        <Eye className="w-5 h-5 text-gray-400 hover:text-gray-600" />
                      )}
                    </button>
                  </div>
                  {error && (
                    <p className="text-sm text-red-600 flex items-center space-x-1">
                      <span>⚠️</span>
                      <span>{error}</span>
                    </p>
                  )}
                </div>

                <button
                  type="submit"
                  disabled={isLoading}
                  className="w-full btn-premium py-4 rounded-xl font-bold text-lg flex items-center justify-center space-x-2 disabled:opacity-50 disabled:cursor-not-allowed"
                >
                  {isLoading ? (
                    <>
                      <div className="w-5 h-5 border-2 border-white border-t-transparent rounded-full animate-spin"></div>
                      <span>Authenticating...</span>
                    </>
                  ) : (
                    <>
                      <Zap className="w-5 h-5" />
                      <span>Access Platform</span>
                    </>
                  )}
                </button>

                {/* Quick Access Demo Keys */}
                <div className="space-y-3">
                  <p className="text-xs text-center text-gray-500">Demo Access</p>
                  <div className="grid grid-cols-2 gap-3">
                    <button
                      type="button"
                      onClick={async () => {
                        setApiKey('demo-api-key-12345');
                        setIsLoading(true);
                        await onLogin('demo-api-key-12345');
                      }}
                      className="px-4 py-2 bg-indigo-50 hover:bg-indigo-100 text-indigo-700 rounded-lg text-sm font-medium transition-all"
                    >
                      Demo Key
                    </button>
                    <button
                      type="button"
                      onClick={async () => {
                        setApiKey('test-api-key-12345');
                        setIsLoading(true);
                        await onLogin('test-api-key-12345');
                      }}
                      className="px-4 py-2 bg-purple-50 hover:bg-purple-100 text-purple-700 rounded-lg text-sm font-medium transition-all"
                    >
                      Test Key
                    </button>
                  </div>
                </div>
              </form>

              {/* Security Badge */}
              <div className="mt-8 pt-6 border-t-2 border-gray-100">
                <div className="flex items-center justify-center space-x-4 text-sm text-gray-600">
                  <div className="flex items-center space-x-2">
                    <Shield className="w-4 h-4 text-green-600" />
                    <span>Encrypted</span>
                  </div>
                  <div className="w-1 h-1 bg-gray-300 rounded-full"></div>
                  <div className="flex items-center space-x-2">
                    <Check className="w-4 h-4 text-green-600" />
                    <span>SOC 2 Compliant</span>
                  </div>
                </div>
              </div>
            </div>

            {/* Additional Info */}
            <div className="mt-6 text-center">
              <p className="text-sm text-gray-600">
                Need an API key? Contact your administrator or{' '}
                <a href="#" className="text-indigo-600 hover:text-indigo-700 font-semibold">
                  request access
                </a>
              </p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default EnhancedLogin;
