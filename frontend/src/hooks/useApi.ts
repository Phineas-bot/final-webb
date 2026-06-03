/**
 * Custom hooks
 */
import { useQuery } from '@tanstack/react-query'
import { opportunitiesAPI, recommendationsAPI } from '../services/api'

export const useOpportunities = (filters?: any) => {
  return useQuery({
    queryKey: ['opportunities', filters],
    queryFn: () => opportunitiesAPI.list(filters),
  })
}

export const useOpportunity = (id: number) => {
  return useQuery({
    queryKey: ['opportunity', id],
    queryFn: () => opportunitiesAPI.getById(id),
    enabled: !!id,
  })
}

export const useNearbyOpportunities = (latitude?: number, longitude?: number, radius?: number) => {
  return useQuery({
    queryKey: ['nearby-opportunities', latitude, longitude, radius],
    queryFn: () =>
      latitude && longitude
        ? opportunitiesAPI.nearby(latitude, longitude, radius || 50)
        : Promise.resolve(null),
    enabled: !!latitude && !!longitude,
  })
}

export const useRecommendations = () => {
  return useQuery({
    queryKey: ['recommendations'],
    queryFn: () => recommendationsAPI.getRecommendations(10),
  })
}
