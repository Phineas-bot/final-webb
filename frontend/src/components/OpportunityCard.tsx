import { Link } from 'react-router-dom'
import { Calendar, MapPin, Building, Briefcase } from 'lucide-react'
import { getCategoryColor, getCategoryLabel } from '../services/mapService'
import { Opportunity } from '../types'

interface OpportunityCardProps {
  opportunity: Opportunity
}

export default function OpportunityCard({ opportunity }: OpportunityCardProps) {
  return (
    <Link to={`/opportunities/${opportunity.id}`}>
      <div className="card hover:shadow-lg transition-shadow">
        <div className="flex justify-between items-start mb-3">
          <h3 className="text-lg font-bold text-gray-900 flex-1">{opportunity.title}</h3>
          <span className={`badge ${getCategoryColor(opportunity.category)}`}>
            {getCategoryLabel(opportunity.category)}
          </span>
        </div>

        <p className="text-gray-600 text-sm mb-4 line-clamp-2">
          {opportunity.description}
        </p>

        <div className="space-y-2 text-sm text-gray-600 mb-4">
          <div className="flex items-center space-x-2">
            <MapPin size={16} />
            <span>{opportunity.city}, {opportunity.region}</span>
          </div>

          {opportunity.organization && (
            <div className="flex items-center space-x-2">
              <Building size={16} />
              <span>{opportunity.organization}</span>
            </div>
          )}

          {opportunity.start_date && (
            <div className="flex items-center space-x-2">
              <Calendar size={16} />
              <span>{new Date(opportunity.start_date).toLocaleDateString()}</span>
            </div>
          )}

          {opportunity.salary_range && (
            <div className="flex items-center space-x-2">
              <Briefcase size={16} />
              <span>{opportunity.salary_range}</span>
            </div>
          )}
        </div>

        {opportunity.required_skills && (
          <div className="flex flex-wrap gap-2">
            {opportunity.required_skills.split(',').slice(0, 3).map((skill, idx) => (
              <span key={idx} className="inline-block bg-gray-100 text-gray-700 px-2 py-1 rounded text-xs">
                {skill.trim()}
              </span>
            ))}
            {opportunity.required_skills.split(',').length > 3 && (
              <span className="inline-block text-gray-500 text-xs">
                +{opportunity.required_skills.split(',').length - 3} more
              </span>
            )}
          </div>
        )}
      </div>
    </Link>
  )
}
