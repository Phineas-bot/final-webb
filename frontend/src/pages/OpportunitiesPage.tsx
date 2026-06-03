import { useState } from 'react'
import { useQuery } from '@tanstack/react-query'
import { opportunitiesAPI } from '../services/api'
import OpportunityCard from '../components/OpportunityCard'
import MainLayout from '../layouts/MainLayout'
import { Search } from 'lucide-react'

export default function OpportunitiesPage() {
  const [filters, setFilters] = useState({
    category: '',
    region: '',
    city: '',
    keyword: '',
  })

  const { data: opportunities, isLoading } = useQuery({
    queryKey: ['opportunities', filters],
    queryFn: () => opportunitiesAPI.list({ ...filters, limit: 50 }),
  })

  const handleFilterChange = (key: string, value: string) => {
    setFilters(prev => ({ ...prev, [key]: value }))
  }

  const cameroonRegions = [
    'Adamawa', 'Centre', 'East', 'Far North', 'Littoral',
    'North', 'Northwest', 'West', 'South', 'Southwest'
  ]

  const categories = [
    'employment', 'training', 'entrepreneurship', 'agriculture', 'public_project'
  ]

  return (
    <MainLayout>
      <div className="p-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-8">Browse Opportunities</h1>

        {/* Filters */}
        <div className="bg-white rounded-lg shadow-lg p-6 mb-8">
          <h2 className="text-lg font-bold text-gray-900 mb-4">Filters</h2>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">Keyword</label>
              <div className="relative">
                <Search className="absolute left-3 top-3 text-gray-400" size={18} />
                <input
                  type="text"
                  value={filters.keyword}
                  onChange={(e) => handleFilterChange('keyword', e.target.value)}
                  placeholder="Search..."
                  className="w-full pl-10 pr-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500"
                />
              </div>
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">Category</label>
              <select
                value={filters.category}
                onChange={(e) => handleFilterChange('category', e.target.value)}
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500"
              >
                <option value="">All Categories</option>
                {categories.map(cat => (
                  <option key={cat} value={cat}>{cat}</option>
                ))}
              </select>
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">Region</label>
              <select
                value={filters.region}
                onChange={(e) => handleFilterChange('region', e.target.value)}
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500"
              >
                <option value="">All Regions</option>
                {cameroonRegions.map(reg => (
                  <option key={reg} value={reg}>{reg}</option>
                ))}
              </select>
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">City</label>
              <input
                type="text"
                value={filters.city}
                onChange={(e) => handleFilterChange('city', e.target.value)}
                placeholder="Filter by city..."
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500"
              />
            </div>
          </div>
        </div>

        {/* Results */}
        <div>
          <p className="text-gray-600 mb-4">
            Found {opportunities?.total || 0} opportunities
          </p>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {isLoading ? (
              <div className="col-span-full text-center py-12">
                <div className="text-gray-500">Loading opportunities...</div>
              </div>
            ) : opportunities?.data && opportunities.data.length > 0 ? (
              opportunities.data.map((opp: any) => (
                <OpportunityCard key={opp.id} opportunity={opp} />
              ))
            ) : (
              <div className="col-span-full text-center py-12">
                <div className="text-gray-500">No opportunities found</div>
              </div>
            )}
          </div>
        </div>
      </div>
    </MainLayout>
  )
}
