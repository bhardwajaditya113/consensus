import React, { useState, useEffect } from 'react';
import { ChevronDown, ChevronUp, Filter, X } from 'lucide-react';

const IndustryFilter = ({ onFilterChange }) => {
  const [industries, setIndustries] = useState([]);
  const [selectedIndustry, setSelectedIndustry] = useState('');
  const [selectedSubindustries, setSelectedSubindustries] = useState([]);
  const [isOpen, setIsOpen] = useState(false);
  const [expandedIndustry, setExpandedIndustry] = useState('');

  useEffect(() => {
    fetchIndustries();
  }, []);

  const fetchIndustries = async () => {
    try {
      const apiKey = localStorage.getItem('apiKey');
      const response = await fetch('http://localhost:8004/api/industries', {
        headers: {
          'X-API-Key': apiKey
        }
      });
      const data = await response.json();
      setIndustries(data.industries || []);
    } catch (error) {
      console.error('Failed to fetch industries:', error);
    }
  };

  const handleIndustrySelect = (industryName) => {
    if (selectedIndustry === industryName) {
      // Deselect
      setSelectedIndustry('');
      setSelectedSubindustries([]);
      setExpandedIndustry('');
      onFilterChange({ industry: '', subindustry: '' });
    } else {
      // Select new industry
      setSelectedIndustry(industryName);
      setSelectedSubindustries([]);
      setExpandedIndustry(industryName);
      onFilterChange({ industry: industryName, subindustry: '' });
    }
  };

  const handleSubindustryToggle = (subindustry) => {
    let newSubindustries;
    if (selectedSubindustries.includes(subindustry)) {
      newSubindustries = selectedSubindustries.filter(s => s !== subindustry);
    } else {
      newSubindustries = [...selectedSubindustries, subindustry];
    }
    setSelectedSubindustries(newSubindustries);
    
    // Update parent with industry and subindustries
    onFilterChange({
      industry: selectedIndustry,
      subindustries: newSubindustries
    });
  };

  const clearFilters = () => {
    setSelectedIndustry('');
    setSelectedSubindustries([]);
    setExpandedIndustry('');
    onFilterChange({ industry: '', subindustry: '' });
  };

  const selectedIndustryData = industries.find(ind => ind.name === selectedIndustry);

  return (
    <div className="relative">
      {/* Filter Button */}
      <button
        onClick={() => setIsOpen(!isOpen)}
        className="flex items-center gap-2 px-4 py-2 bg-gradient-to-r from-blue-500 to-purple-500 text-white rounded-lg hover:shadow-lg transition-all duration-300"
      >
        <Filter size={18} />
        <span>Industry Filter</span>
        {(selectedIndustry || selectedSubindustries.length > 0) && (
          <span className="bg-white text-blue-600 rounded-full px-2 py-0.5 text-xs font-bold">
            {selectedSubindustries.length || 1}
          </span>
        )}
        {isOpen ? <ChevronUp size={18} /> : <ChevronDown size={18} />}
      </button>

      {/* Filter Panel */}
      {isOpen && (
        <div className="absolute top-full mt-2 left-0 w-96 max-h-96 overflow-y-auto bg-white dark:bg-gray-800 rounded-xl shadow-2xl border border-gray-200 dark:border-gray-700 z-50">
          {/* Header */}
          <div className="sticky top-0 bg-white dark:bg-gray-800 border-b border-gray-200 dark:border-gray-700 p-4 flex justify-between items-center">
            <h3 className="font-semibold text-gray-900 dark:text-white">
              Filter by Industry
            </h3>
            {(selectedIndustry || selectedSubindustries.length > 0) && (
              <button
                onClick={clearFilters}
                className="text-sm text-red-500 hover:text-red-600 flex items-center gap-1"
              >
                <X size={14} />
                Clear
              </button>
            )}
          </div>

          {/* Industry List */}
          <div className="p-2">
            {industries.map((industry) => (
              <div key={industry.name} className="mb-2">
                {/* Industry Item */}
                <button
                  onClick={() => handleIndustrySelect(industry.name)}
                  className={`w-full text-left px-3 py-2 rounded-lg transition-all duration-200 flex items-center justify-between ${
                    selectedIndustry === industry.name
                      ? 'bg-blue-100 dark:bg-blue-900 text-blue-700 dark:text-blue-300'
                      : 'hover:bg-gray-100 dark:hover:bg-gray-700 text-gray-700 dark:text-gray-300'
                  }`}
                >
                  <span className="font-medium">{industry.name}</span>
                  <span className="text-xs text-gray-500">
                    {industry.subindustries?.length || 0} sub
                  </span>
                </button>

                {/* Subindustries */}
                {selectedIndustry === industry.name && expandedIndustry === industry.name && (
                  <div className="ml-4 mt-2 space-y-1 max-h-48 overflow-y-auto">
                    {industry.subindustries?.map((sub) => (
                      <label
                        key={sub}
                        className="flex items-center gap-2 px-3 py-1.5 rounded hover:bg-gray-50 dark:hover:bg-gray-700 cursor-pointer text-sm"
                      >
                        <input
                          type="checkbox"
                          checked={selectedSubindustries.includes(sub)}
                          onChange={() => handleSubindustryToggle(sub)}
                          className="rounded text-blue-600 focus:ring-blue-500"
                        />
                        <span className="text-gray-600 dark:text-gray-400">{sub}</span>
                      </label>
                    ))}
                  </div>
                )}
              </div>
            ))}
          </div>

          {/* Footer with selected count */}
          {(selectedIndustry || selectedSubindustries.length > 0) && (
            <div className="sticky bottom-0 bg-gradient-to-r from-blue-500 to-purple-500 text-white p-3 text-center text-sm">
              {selectedIndustry && selectedSubindustries.length === 0 && (
                <span>All of <strong>{selectedIndustry}</strong></span>
              )}
              {selectedSubindustries.length > 0 && (
                <span>
                  <strong>{selectedSubindustries.length}</strong> subindustries in {selectedIndustry}
                </span>
              )}
            </div>
          )}
        </div>
      )}
    </div>
  );
};

export default IndustryFilter;
