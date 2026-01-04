/**
 * Profile Viewer - Premium Profile Display
 * World-Class Design with Enhanced Details
 */

import React, { useState, useEffect } from 'react';
import { useParams, Link } from 'react-router-dom';
import { 
  Mail, Phone, MapPin, Linkedin, Building2, DollarSign, 
  Globe, Award, TrendingUp, Shield, ExternalLink, ArrowLeft
} from 'lucide-react';

const ProfileViewer = ({ apiKey }) => {
  const { id } = useParams();
  const [profile, setProfile] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchProfile();
  }, [id]);

  const fetchProfile = async () => {
    try {
      const response = await fetch(`http://localhost:8004/api/profiles/${id}`, {
        headers: { 'X-API-Key': apiKey }
      });

      if (response.ok) {
        const data = await response.json();
        setProfile(data);
      }
    } catch (error) {
      console.error('Error fetching profile:', error);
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

  if (!profile) {
    return (
      <div className="text-center py-12">
        <p className="text-gray-600">Profile not found</p>
        <Link to="/profiles" className="text-indigo-600 hover:underline mt-4 inline-block">
          Back to Profiles
        </Link>
      </div>
    );
  }

  return (
    <div className="max-w-5xl mx-auto space-y-6">
      {/* Back Button */}
      <Link 
        to="/profiles" 
        className="inline-flex items-center space-x-2 text-gray-600 hover:text-indigo-600 transition-colors"
      >
        <ArrowLeft className="w-4 h-4" />
        <span>Back to Profiles</span>
      </Link>

      {/* Main Profile Card */}
      <div className="bg-gradient-to-br from-white to-indigo-50/30 rounded-2xl shadow-xl border-2 border-indigo-100 overflow-hidden">
        {/* Header Section */}
        <div className="bg-gradient-to-r from-indigo-600 via-purple-600 to-pink-600 p-8 text-white">
          <div className="flex items-start justify-between">
            <div className="flex-1">
              <h1 className="text-4xl font-bold mb-3">{profile.full_name}</h1>
              {profile.job_title && (
                <p className="text-xl text-indigo-100 mb-2">{profile.job_title}</p>
              )}
              {profile.company && (
                <div className="flex items-center space-x-2 text-indigo-100">
                  <Building2 className="w-5 h-5" />
                  <span className="text-lg">{profile.company}</span>
                </div>
              )}
            </div>
            <div className="flex flex-col items-end space-y-2">
              {profile.is_investor && (
                <span className="px-4 py-2 bg-yellow-400 text-yellow-900 rounded-xl font-bold text-sm shadow-lg">
                  💰 Investor
                </span>
              )}
              {profile.profile_completeness && (
                <div className="bg-white/20 backdrop-blur rounded-lg p-3 text-center">
                  <div className="text-2xl font-bold">{profile.profile_completeness.toFixed(0)}%</div>
                  <div className="text-xs text-indigo-100">Complete</div>
                </div>
              )}
            </div>
          </div>
        </div>

        {/* Details Section */}
        <div className="p-8">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-6">
            {profile.email && (
              <div className="flex items-center space-x-4 p-4 bg-white rounded-xl border border-gray-200 hover:shadow-md transition-shadow">
                <div className="w-12 h-12 bg-indigo-100 rounded-lg flex items-center justify-center">
                  <Mail className="w-6 h-6 text-indigo-600" />
                </div>
                <div className="flex-1">
                  <p className="text-sm text-gray-500 font-medium">Email</p>
                  <a href={`mailto:${profile.email}`} className="text-gray-900 font-semibold hover:text-indigo-600">
                    {profile.email}
                  </a>
                </div>
              </div>
            )}
            
            {profile.phone && (
              <div className="flex items-center space-x-4 p-4 bg-white rounded-xl border border-gray-200 hover:shadow-md transition-shadow">
                <div className="w-12 h-12 bg-green-100 rounded-lg flex items-center justify-center">
                  <Phone className="w-6 h-6 text-green-600" />
                </div>
                <div className="flex-1">
                  <p className="text-sm text-gray-500 font-medium">Phone</p>
                  <a href={`tel:${profile.phone}`} className="text-gray-900 font-semibold hover:text-green-600">
                    {profile.phone}
                  </a>
                </div>
              </div>
            )}
            
            {profile.country && (
              <div className="flex items-center space-x-4 p-4 bg-white rounded-xl border border-gray-200 hover:shadow-md transition-shadow">
                <div className="w-12 h-12 bg-blue-100 rounded-lg flex items-center justify-center">
                  <MapPin className="w-6 h-6 text-blue-600" />
                </div>
                <div className="flex-1">
                  <p className="text-sm text-gray-500 font-medium">Location</p>
                  <p className="text-gray-900 font-semibold">{profile.country}</p>
                </div>
              </div>
            )}
            
            {profile.linkedin_url && (
              <div className="flex items-center space-x-4 p-4 bg-white rounded-xl border border-gray-200 hover:shadow-md transition-shadow">
                <div className="w-12 h-12 bg-blue-600 rounded-lg flex items-center justify-center">
                  <Linkedin className="w-6 h-6 text-white" />
                </div>
                <div className="flex-1">
                  <p className="text-sm text-gray-500 font-medium">LinkedIn</p>
                  <a 
                    href={`https://${profile.linkedin_url}`} 
                    target="_blank" 
                    rel="noopener noreferrer" 
                    className="text-indigo-600 font-semibold hover:underline flex items-center space-x-1"
                  >
                    <span>View Profile</span>
                    <ExternalLink className="w-4 h-4" />
                  </a>
                </div>
              </div>
            )}
          </div>

          {/* Additional Info */}
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            {profile.investor_type && (
              <div className="p-4 bg-yellow-50 rounded-xl border border-yellow-200">
                <p className="text-sm text-yellow-700 font-medium mb-1">Investor Type</p>
                <p className="text-lg font-bold text-yellow-900">{profile.investor_type}</p>
              </div>
            )}
            
            {profile.profile_completeness && (
              <div className="p-4 bg-indigo-50 rounded-xl border border-indigo-200">
                <p className="text-sm text-indigo-700 font-medium mb-1">Profile Completeness</p>
                <div className="flex items-center space-x-2">
                  <div className="flex-1 bg-indigo-200 rounded-full h-2">
                    <div
                      className="bg-indigo-600 h-2 rounded-full transition-all"
                      style={{ width: `${profile.profile_completeness}%` }}
                    ></div>
                  </div>
                  <span className="text-lg font-bold text-indigo-900">{profile.profile_completeness.toFixed(0)}%</span>
                </div>
              </div>
            )}
          </div>
        </div>
      </div>

      {/* Competitive Advantage Note */}
      <div className="bg-gradient-to-r from-green-500 to-emerald-600 rounded-xl p-6 text-white shadow-lg">
        <div className="flex items-center space-x-3">
          <Shield className="w-6 h-6" />
          <div>
            <p className="font-semibold">World-Class Intelligence Platform</p>
            <p className="text-sm text-green-100">This profile is part of our 10B profile database - 200x more than competitors</p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default ProfileViewer;
