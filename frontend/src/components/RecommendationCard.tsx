import { Recommendation } from '../types'
import { TrendingUp, CheckCircle } from 'lucide-react'
import { getCategoryColor, getCategoryLabel } from '../services/mapService'

interface RecommendationCardProps {
  recommendation: Recommendation
}

export default function RecommendationCard({ recommendation }: RecommendationCardProps) {
  if (!recommendation.opportunity) return null

  return (
    <div className="card bg-gradient-to-r from-blue-50 to-white border-l-4 border-blue-500">
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div className="col-span-2">
          <div className="flex items-start space-x-4">
            <div className="text-3xl font-bold text-blue-600">
              {Math.round(recommendation.match_score)}%
            </div>

            <div className="flex-1">
              <h3 className="text-lg font-bold text-gray-900">
                {recommendation.opportunity.title}
              </h3>
              <p className="text-gray-600 text-sm mt-1">
                {recommendation.opportunity.organization} • {recommendation.opportunity.region}
              </p>

              <div className="mt-3 space-y-1 text-sm">
                {recommendation.recommendation_reason.split('\n').map((reason, idx) => (
                  <div key={idx} className="flex items-center space-x-2 text-green-700">
                    <CheckCircle size={16} />
                    <span>{reason}</span>
                  </div>
                ))}
              </div>
            </div>
          </div>
        </div>

        <div className="col-span-1 bg-white rounded p-4">
          <div className="space-y-3">
            <div>
              <p className="text-xs text-gray-600">Skills Match</p>
              <div className="w-full bg-gray-200 rounded-full h-2 mt-1">
                <div
                  className="bg-blue-600 h-2 rounded-full"
                  style={{ width: `${recommendation.skill_match}%` }}
                />
              </div>
              <p className="text-xs font-bold mt-1">{recommendation.skill_match.toFixed(0)}%</p>
            </div>

            <div>
              <p className="text-xs text-gray-600">Interest Match</p>
              <div className="w-full bg-gray-200 rounded-full h-2 mt-1">
                <div
                  className="bg-green-600 h-2 rounded-full"
                  style={{ width: `${recommendation.interest_match}%` }}
                />
              </div>
              <p className="text-xs font-bold mt-1">{recommendation.interest_match.toFixed(0)}%</p>
            </div>

            <div>
              <p className="text-xs text-gray-600">Location Match</p>
              <div className="w-full bg-gray-200 rounded-full h-2 mt-1">
                <div
                  className="bg-yellow-600 h-2 rounded-full"
                  style={{ width: `${recommendation.location_match}%` }}
                />
              </div>
              <p className="text-xs font-bold mt-1">{recommendation.location_match.toFixed(0)}%</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}
