/**
 * Search Component - Advanced search interface
 */

import React, { useState } from 'react';
import { Search as SearchIcon, Filter, X } from 'lucide-react';

const Search = ({ apiKey }) => {
  const [query, setQuery] = useState('');
  const [results, setResults] = useState([]);
  const [loading, setLoading] = useState(false);
  const [filters, setFilters] = useState({
    country: '',
    is_investor: null,
    industry: ''
  });

  const handleSearch = async () => {
    if (!query.trim()) return;
    
    setLoading(true);
    try {
      const response = await fetch('http://localhost:8004/api/profiles/search', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'X-API-Key': apiKey
        },
        body: JSON.stringify({
          query: query,
          filters: filters,
          limit: 50
        })
      });

      if (response.ok) {
        const data = await response.json();
        setResults(data);
      }
    } catch (error) {
      console.error('Search error:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-6">
      {/* Competitive Banner */}
      <div className="bg-gradient-to-r from-purple-600 via-pink-600 to-rose-600 rounded-xl p-6 text-white shadow-lg">
        <div className="flex items-center justify-between">
          <div>
            <h1 className="text-3xl font-bold mb-2">Advanced Search</h1>
            <p className="text-purple-100">10B Profiles • 359M Companies • AI-Powered • Instant Results</p>
          </div>
          <div className="text-right bg-white/20 rounded-lg p-4 backdrop-blur">
            <div className="text-4xl font-bold">AI</div>
            <div className="text-sm text-purple-100">Powered</div>
          </div>
        </div>
      </div>

      <div>
        <h2 className="text-2xl font-bold text-gray-900">Search Intelligence</h2>
        <p className="text-gray-600 mt-1">Search across 10B profiles and 359M companies</p>
      </div>

      <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6 space-y-4">
        <div className="relative">
          <SearchIcon className="absolute left-3 top-1/2 transform -translate-y-1/2 w-5 h-5 text-gray-400" />
          <input
            type="text"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            onKeyPress={(e) => e.key === 'Enter' && handleSearch()}
            placeholder="Search profiles, companies, investors..."
            className="w-full pl-10 pr-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500"
          />
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <select
            value={filters.country}
            onChange={(e) => setFilters({...filters, country: e.target.value})}
            className="px-4 py-2 border border-gray-300 rounded-lg"
          >
            <option value="">All Countries</option>
            <option value="United States">United States</option>
            <option value="China">China</option>
            <option value="United Kingdom">United Kingdom</option>
          </select>

          <select
            value={filters.is_investor === null ? '' : filters.is_investor}
            onChange={(e) => setFilters({...filters, is_investor: e.target.value === '' ? null : e.target.value === 'true'})}
            className="px-4 py-2 border border-gray-300 rounded-lg"
          >
            <option value="">All Types</option>
            <option value="true">Investors Only</option>
            <option value="false">Non-Investors</option>
          </select>

          <input
            type="text"
            value={filters.industry}
            onChange={(e) => setFilters({...filters, industry: e.target.value})}
            placeholder="Industry filter"
            className="px-4 py-2 border border-gray-300 rounded-lg"
          />
        </div>

        <button
          onClick={handleSearch}
          disabled={loading}
          className="w-full bg-indigo-600 text-white py-3 rounded-lg font-medium hover:bg-indigo-700 disabled:opacity-50"
        >
          {loading ? 'Searching...' : 'Search'}
        </button>
      </div>

      {results.length > 0 && (
        <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
          <h2 className="text-xl font-semibold mb-4">Results ({results.length})</h2>
          <div className="space-y-4">
            {results.map((result) => (
              <div key={result.profile_id} className="p-4 border border-gray-200 rounded-lg hover:bg-gray-50">
                <h3 className="font-semibold text-gray-900">{result.full_name}</h3>
                <p className="text-sm text-gray-600">{result.company} • {result.country}</p>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
};

export default Search;


