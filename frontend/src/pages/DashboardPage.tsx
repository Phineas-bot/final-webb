import { useQuery } from '@tanstack/react-query'
import { opportunitiesAPI } from '../services/api'
import OpportunityCard from '../components/OpportunityCard'
import MainLayout from '../layouts/MainLayout'

export default function DashboardPage() {
  const { data: opportunities, isLoading } = useQuery({
    queryKey: ['featured-opportunities'],
    queryFn: () => opportunitiesAPI.list({ limit: 6 }),
  })

  return (
    <MainLayout>
      <div className="p-8">
        <div className="mb-8">
          <h1 className="text-4xl font-bold text-gray-900">Welcome to YouthConnex GIS</h1>
          <p className="text-gray-600 mt-2">Discover opportunities near you in Cameroon</p>
        </div>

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
    </MainLayout>
  )
}
