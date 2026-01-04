/**
 * Company Viewer - Premium Company Display
 * World-Class Design with Enhanced Details
 */

import React, { useState, useEffect } from 'react';
import { useParams, Link } from 'react-router-dom';
import { 
  Building2, Globe, Users, DollarSign, MapPin, 
  ExternalLink, ArrowLeft, TrendingUp, Award
} from 'lucide-react';

const CompanyViewer = ({ apiKey }) => {
  const { id } = useParams();
  const [company, setCompany] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchCompany();
  }, [id]);

  const fetchCompany = async () => {
    try {
      const response = await fetch(`http://localhost:8004/api/companies/${id}`, {
        headers: { 'X-API-Key': apiKey }
      });

      if (response.ok) {
        const data = await response.json();
        setCompany(data);
      }
    } catch (error) {
      console.error('Error fetching company:', error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-indigo-600"></div>
      </div>
    );
  }

  if (!company) {
    return (
      <div className="text-center py-12">
        <p className="text-gray-600">Company not found</p>
        <Link to="/companies" className="text-indigo-600 hover:underline mt-4 inline-block">
          Back to Companies
        </Link>
      </div>
    );
  }

  return (
    <div className="max-w-5xl mx-auto space-y-6">
      {/* Back Button */}
      <Link 
        to="/companies" 
        className="inline-flex items-center space-x-2 text-gray-600 hover:text-indigo-600 transition-colors"
      >
        <ArrowLeft className="w-4 h-4" />
        <span>Back to Companies</span>
      </Link>

      {/* Main Company Card */}
      <div className="bg-gradient-to-br from-white to-green-50/30 rounded-2xl shadow-xl border-2 border-green-100 overflow-hidden">
        {/* Header Section */}
        <div className="bg-gradient-to-r from-green-600 via-emerald-600 to-teal-600 p-8 text-white">
          <div className="flex items-start justify-between">
            <div className="flex-1">
              <div className="flex items-center space-x-3 mb-4">
                <div className="w-16 h-16 bg-white/20 backdrop-blur rounded-xl flex items-center justify-center">
                  <Building2 className="w-8 h-8 text-white" />
                </div>
                <div>
                  <h1 className="text-4xl font-bold mb-2">{company.name}</h1>
                  {company.industry && (
                    <p className="text-xl text-green-100">{company.industry}</p>
                  )}
                </div>
              </div>
            </div>
            <div className="bg-white/20 backdrop-blur rounded-lg p-4 text-center">
              <div className="text-3xl font-bold">359M</div>
              <div className="text-xs text-green-100">Companies</div>
            </div>
          </div>
        </div>

        {/* Details Section */}
        <div className="p-8">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            {company.country && (
              <div className="flex items-center space-x-4 p-4 bg-white rounded-xl border border-gray-200 hover:shadow-md transition-shadow">
                <div className="w-12 h-12 bg-blue-100 rounded-lg flex items-center justify-center">
                  <MapPin className="w-6 h-6 text-blue-600" />
                </div>
                <div className="flex-1">
                  <p className="text-sm text-gray-500 font-medium">Country</p>
                  <p className="text-gray-900 font-semibold">{company.country}</p>
                </div>
              </div>
            )}

            {company.website && (
              <div className="flex items-center space-x-4 p-4 bg-white rounded-xl border border-gray-200 hover:shadow-md transition-shadow">
                <div className="w-12 h-12 bg-indigo-100 rounded-lg flex items-center justify-center">
                  <Globe className="w-6 h-6 text-indigo-600" />
                </div>
                <div className="flex-1">
                  <p className="text-sm text-gray-500 font-medium">Website</p>
                  <a 
                    href={company.website.startsWith('http') ? company.website : `https://${company.website}`}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="text-indigo-600 font-semibold hover:underline flex items-center space-x-1"
                  >
                    <span>{company.website}</span>
                    <ExternalLink className="w-4 h-4" />
                  </a>
                </div>
              </div>
            )}

            {company.employees && (
              <div className="flex items-center space-x-4 p-4 bg-white rounded-xl border border-gray-200 hover:shadow-md transition-shadow">
                <div className="w-12 h-12 bg-purple-100 rounded-lg flex items-center justify-center">
                  <Users className="w-6 h-6 text-purple-600" />
                </div>
                <div className="flex-1">
                  <p className="text-sm text-gray-500 font-medium">Employees</p>
                  <p className="text-gray-900 font-semibold">{company.employees.toLocaleString()}</p>
                </div>
              </div>
            )}

            {company.founder_name && (
              <div className="flex items-center space-x-4 p-4 bg-white rounded-xl border border-gray-200 hover:shadow-md transition-shadow">
                <div className="w-12 h-12 bg-yellow-100 rounded-lg flex items-center justify-center">
                  <Award className="w-6 h-6 text-yellow-600" />
                </div>
                <div className="flex-1">
                  <p className="text-sm text-gray-500 font-medium">Founder</p>
                  <p className="text-gray-900 font-semibold">{company.founder_name}</p>
                </div>
              </div>
            )}

            {company.ceo_name && (
              <div className="flex items-center space-x-4 p-4 bg-white rounded-xl border border-gray-200 hover:shadow-md transition-shadow">
                <div className="w-12 h-12 bg-green-100 rounded-lg flex items-center justify-center">
                  <TrendingUp className="w-6 h-6 text-green-600" />
                </div>
                <div className="flex-1">
                  <p className="text-sm text-gray-500 font-medium">CEO</p>
                  <p className="text-gray-900 font-semibold">{company.ceo_name}</p>
                </div>
              </div>
            )}
          </div>
        </div>
      </div>

      {/* Competitive Advantage Note */}
      <div className="bg-gradient-to-r from-green-500 to-emerald-600 rounded-xl p-6 text-white shadow-lg">
        <div className="flex items-center space-x-3">
          <Building2 className="w-6 h-6" />
          <div>
            <p className="font-semibold">359 Million Companies Database</p>
            <p className="text-sm text-green-100">Part of the world's largest company intelligence database</p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default CompanyViewer;
