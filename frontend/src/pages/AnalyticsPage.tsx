import { useQuery } from '@tanstack/react-query'
import { analyticsAPI } from '../services/api'
import MainLayout from '../layouts/MainLayout'

export default function AnalyticsPage() {
  const { data: analytics, isLoading } = useQuery({
    queryKey: ['analytics'],
    queryFn: () => analyticsAPI.summary(),
  })

  if (isLoading) {
    return (
      <MainLayout>
        <div className="p-8 text-center">
          <div className="text-gray-500">Loading analytics...</div>
        </div>
      </MainLayout>
    )
  }

  return (
    <MainLayout>
      <div className="p-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-8">Analytics Dashboard</h1>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
          <div className="bg-white rounded-lg shadow p-6">
            <p className="text-gray-600 text-sm">Total Opportunities</p>
            <p className="text-3xl font-bold text-blue-600 mt-2">
              {analytics?.total_opportunities || 0}
            </p>
          </div>

          <div className="bg-white rounded-lg shadow p-6">
            <p className="text-gray-600 text-sm">Active Regions</p>
            <p className="text-3xl font-bold text-green-600 mt-2">
              {analytics?.opportunities_by_region?.length || 0}
            </p>
          </div>

          <div className="bg-white rounded-lg shadow p-6">
            <p className="text-gray-600 text-sm">Opportunity Types</p>
            <p className="text-3xl font-bold text-purple-600 mt-2">
              {analytics?.opportunities_by_category?.length || 0}
            </p>
          </div>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          {/* By Region */}
          <div className="bg-white rounded-lg shadow p-6">
            <h2 className="text-xl font-bold text-gray-900 mb-4">Opportunities by Region</h2>
            <div className="space-y-2 max-h-80 overflow-auto">
              {analytics?.opportunities_by_region?.map((item: any) => (
                <div key={item.region} className="flex justify-between items-center pb-2 border-b">
                  <span className="text-gray-700">{item.region}</span>
                  <span className="font-bold text-blue-600">{item.count}</span>
                </div>
              ))}
            </div>
          </div>

          {/* By Category */}
          <div className="bg-white rounded-lg shadow p-6">
            <h2 className="text-xl font-bold text-gray-900 mb-4">Opportunities by Category</h2>
            <div className="space-y-2">
              {analytics?.opportunities_by_category?.map((item: any) => (
                <div key={item.category} className="flex justify-between items-center pb-2 border-b">
                  <span className="text-gray-700 capitalize">{item.category}</span>
                  <span className="font-bold text-blue-600">{item.count}</span>
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>
    </MainLayout>
  )
}
