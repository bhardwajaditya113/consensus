/**
 * Profiles Component - Browse and search profiles
 */

import React, { useState, useEffect } from 'react';
import { Search, Filter, Users, Mail, Linkedin, MapPin } from 'lucide-react';
import { Link } from 'react-router-dom';
import IndustryFilter from './IndustryFilter';

const Profiles = ({ apiKey }) => {
  const [profiles, setProfiles] = useState([]);
  const [loading, setLoading] = useState(true);
  const [searchQuery, setSearchQuery] = useState('');
  const [filters, setFilters] = useState({});
  const [page, setPage] = useState(1);
  const limit = 20;

  useEffect(() => {
    fetchProfiles();
    // Auto-refresh every 10 seconds to show new profiles automatically
    const interval = setInterval(fetchProfiles, 10000);
    return () => clearInterval(interval);
  }, [searchQuery, filters, page]);

  const fetchProfiles = async () => {
    setLoading(true);
    try {
      const response = await fetch('http://localhost:8004/api/profiles/search', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'X-API-Key': apiKey
        },
        body: JSON.stringify({
          query: searchQuery,
          filters: filters,
          limit: limit,
          offset: (page - 1) * limit
        })
      });

      if (response.ok) {
        const data = await response.json();
        setProfiles(data);
      }
    } catch (error) {
      console.error('Error fetching profiles:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-6">
      {/* Competitive Banner */}
      <div className="bg-gradient-to-r from-indigo-600 via-purple-600 to-pink-600 rounded-xl p-6 text-white shadow-lg">
        <div className="flex items-center justify-between">
          <div>
            <h1 className="text-3xl font-bold mb-2">10 BILLION Profiles</h1>
            <p className="text-indigo-100">200x more than INTERPOL • Real-time updates • Global coverage</p>
          </div>
          <div className="text-right bg-white/20 rounded-lg p-4 backdrop-blur">
            <div className="text-4xl font-bold">10B</div>
            <div className="text-sm text-indigo-100">Profiles</div>
          </div>
        </div>
      </div>

      <div className="flex items-center justify-between">
        <div>
          <h2 className="text-2xl font-bold text-gray-900">Browse Profiles</h2>
          <p className="text-gray-600 mt-1">Search and explore global profiles</p>
        </div>
      </div>

      {/* Search Bar */}
      <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-4">
        <div className="flex items-center space-x-4">
          <div className="flex-1 relative">
            <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 w-5 h-5 text-gray-400" />
            <input
              type="text"
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              placeholder="Search by name, email, company..."
              className="w-full pl-10 pr-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-transparent"
            />
          </div>
          <IndustryFilter 
            onFilterChange={(industryFilters) => {
              setFilters({
                ...filters,
                industry: industryFilters.industry || undefined,
                subindustries: industryFilters.subindustries || []
              });
            }}
          />
        </div>
      </div>

      {/* Profiles Grid */}
      {loading ? (
        <div className="flex items-center justify-center h-64">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-indigo-600"></div>
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {profiles.map((profile) => (
            <Link
              key={profile.profile_id}
              to={`/profile/${profile.profile_id}`}
              className="bg-white rounded-xl shadow-sm border border-gray-200 p-6 hover:shadow-md transition-all hover:border-indigo-300"
            >
              <div className="flex items-start justify-between mb-4">
                <div>
                  <h3 className="text-lg font-semibold text-gray-900">{profile.full_name}</h3>
                  {profile.job_title && (
                    <p className="text-sm text-gray-600 mt-1">{profile.job_title}</p>
                  )}
                  {profile.company && (
                    <p className="text-sm text-gray-500 mt-1">{profile.company}</p>
                  )}
                </div>
                {profile.is_investor && (
                  <span className="px-2 py-1 bg-yellow-100 text-yellow-800 text-xs font-medium rounded">
                    Investor
                  </span>
                )}
              </div>

              <div className="space-y-2">
                {profile.email && (
                  <div className="flex items-center space-x-2 text-sm text-gray-600">
                    <Mail className="w-4 h-4" />
                    <span className="truncate">{profile.email}</span>
                  </div>
                )}
                {profile.linkedin_url && (
                  <div className="flex items-center space-x-2 text-sm text-indigo-600">
                    <Linkedin className="w-4 h-4" />
                    <span>LinkedIn</span>
                  </div>
                )}
                {profile.country && (
                  <div className="flex items-center space-x-2 text-sm text-gray-600">
                    <MapPin className="w-4 h-4" />
                    <span>{profile.country}</span>
                  </div>
                )}
              </div>

              {profile.profile_completeness && (
                <div className="mt-4">
                  <div className="flex items-center justify-between text-xs text-gray-500 mb-1">
                    <span>Profile Completeness</span>
                    <span>{profile.profile_completeness.toFixed(0)}%</span>
                  </div>
                  <div className="w-full bg-gray-200 rounded-full h-2">
                    <div
                      className="bg-indigo-600 h-2 rounded-full transition-all"
                      style={{ width: `${profile.profile_completeness}%` }}
                    ></div>
                  </div>
                </div>
              )}
            </Link>
          ))}
        </div>
      )}

      {/* Pagination */}
      <div className="flex items-center justify-center space-x-2">
        <button
          onClick={() => setPage(p => Math.max(1, p - 1))}
          disabled={page === 1}
          className="px-4 py-2 border border-gray-300 rounded-lg disabled:opacity-50"
        >
          Previous
        </button>
        <span className="px-4 py-2 text-gray-700">Page {page}</span>
        <button
          onClick={() => setPage(p => p + 1)}
          disabled={profiles.length < limit}
          className="px-4 py-2 border border-gray-300 rounded-lg disabled:opacity-50"
        >
          Next
        </button>
      </div>
    </div>
  );
};

export default Profiles;

