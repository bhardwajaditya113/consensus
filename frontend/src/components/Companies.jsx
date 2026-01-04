/**
 * Companies Component - Browse companies
 */

import React, { useState, useEffect } from 'react';
import { Building2, Globe, Users, DollarSign, Link as LinkIcon } from 'lucide-react';
import { Link } from 'react-router-dom';
import IndustryFilter from './IndustryFilter';

const Companies = ({ apiKey }) => {
  const [companies, setCompanies] = useState([]);
  const [loading, setLoading] = useState(true);
  const [searchQuery, setSearchQuery] = useState('');
  const [filters, setFilters] = useState({});
  const [page, setPage] = useState(1);
  const limit = 20;

  useEffect(() => {
    fetchCompanies();
  }, [searchQuery, filters, page]);

  const fetchCompanies = async () => {
    setLoading(true);
    try {
      const response = await fetch('http://localhost:8004/api/companies/search', {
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
        setCompanies(data);
      }
    } catch (error) {
      console.error('Error fetching companies:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-6">
      {/* Competitive Banner */}
      <div className="bg-gradient-to-r from-green-600 via-emerald-600 to-teal-600 rounded-xl p-6 text-white shadow-lg">
        <div className="flex items-center justify-between">
          <div>
            <h1 className="text-3xl font-bold mb-2">359 MILLION Companies</h1>
            <p className="text-green-100">Global coverage • Real-time data • Comprehensive intelligence</p>
          </div>
          <div className="text-right bg-white/20 rounded-lg p-4 backdrop-blur">
            <div className="text-4xl font-bold">359M</div>
            <div className="text-sm text-green-100">Companies</div>
          </div>
        </div>
      </div>

      <div>
        <h2 className="text-2xl font-bold text-gray-900">Browse Companies</h2>
        <p className="text-gray-600 mt-1">Explore 359M+ companies across 195 countries</p>
      </div>

      <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-4">
        <div className="flex items-center space-x-4">
          <input
            type="text"
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            placeholder="Search companies..."
            className="flex-1 px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500"
          />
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

      {loading ? (
        <div className="flex items-center justify-center h-64">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-indigo-600"></div>
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {companies.map((company) => (
            <Link
              key={company.company_id}
              to={`/company/${company.company_id}`}
              className="bg-white rounded-xl shadow-sm border border-gray-200 p-6 hover:shadow-md transition-all"
            >
              <div className="flex items-start space-x-4">
                <div className="w-12 h-12 bg-indigo-100 rounded-lg flex items-center justify-center">
                  <Building2 className="w-6 h-6 text-indigo-600" />
                </div>
                <div className="flex-1">
                  <h3 className="text-lg font-semibold text-gray-900">{company.name}</h3>
                  <p className="text-sm text-gray-600 mt-1">{company.industry}</p>
                  <div className="flex items-center space-x-4 mt-3 text-sm text-gray-500">
                    {company.country && (
                      <div className="flex items-center space-x-1">
                        <Globe className="w-4 h-4" />
                        <span>{company.country}</span>
                      </div>
                    )}
                    {company.employees && (
                      <div className="flex items-center space-x-1">
                        <Users className="w-4 h-4" />
                        <span>{company.employees.toLocaleString()}</span>
                      </div>
                    )}
                  </div>
                </div>
              </div>
            </Link>
          ))}
        </div>
      )}
    </div>
  );
};

export default Companies;


