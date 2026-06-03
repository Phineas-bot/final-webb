/**
 * Type definitions
 */

export interface User {
  id: number
  username: string
  email: string
  full_name?: string
  bio?: string
  is_active: boolean
  is_admin: boolean
  created_at: string
  updated_at: string
}

export interface UserProfile {
  education_level?: string
  preferred_sectors?: string
  skills?: string
  interests?: string
  preferred_region?: string
  preferred_distance_radius?: number
}

export interface Opportunity {
  id: number
  title: string
  description: string
  category: 'employment' | 'training' | 'entrepreneurship' | 'agriculture' | 'public_project'
  region: string
  city: string
  address?: string
  latitude: number
  longitude: number
  contact_email?: string
  contact_phone?: string
  contact_name?: string
  start_date?: string
  end_date?: string
  required_skills?: string
  organization?: string
  salary_range?: string
  is_active: boolean
  created_at: string
  updated_at: string
}

export interface Recommendation {
  id: number
  opportunity_id: number
  match_score: number
  skill_match: number
  interest_match: number
  location_match: number
  education_match: number
  recommendation_reason: string
  created_at: string
  opportunity?: Opportunity
}

export interface SavedOpportunity {
  id: number
  opportunity_id: number
  saved_at: string
  opportunity: Opportunity
}

export interface AnalyticsData {
  total_opportunities: number
  total_users: number
  opportunities_by_region: Array<{ region: string; count: number }>
  opportunities_by_category: Array<{ category: string; count: number }>
  date: string
}
