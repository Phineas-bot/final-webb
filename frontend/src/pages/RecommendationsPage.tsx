import { useQuery } from '@tanstack/react-query'
import { recommendationsAPI } from '../services/api'
import RecommendationCard from '../components/RecommendationCard'
import MainLayout from '../layouts/MainLayout'

export default function RecommendationsPage() {
  const { data: recommendations, isLoading } = useQuery({
    queryKey: ['recommendations'],
    queryFn: () => recommendationsAPI.getRecommendations(20),
  })

  return (
    <MainLayout>
      <div className="p-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-2">Personalized Recommendations</h1>
        <p className="text-gray-600 mb-8">Based on your profile, skills, and interests</p>

        <div className="space-y-4">
          {isLoading ? (
            <div className="text-center py-12">
              <div className="text-gray-500">Loading recommendations...</div>
            </div>
          ) : recommendations?.data && recommendations.data.length > 0 ? (
            recommendations.data.map((rec: any) => (
              <RecommendationCard key={rec.id} recommendation={rec} />
            ))
          ) : (
            <div className="bg-blue-50 border border-blue-200 rounded-lg p-6 text-center">
              <p className="text-blue-900">
                Complete your profile to receive personalized recommendations
              </p>
            </div>
          )}
        </div>
      </div>
    </MainLayout>
  )
}
