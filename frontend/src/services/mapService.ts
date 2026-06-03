/**
 * Map service utilities
 */
import L from 'leaflet'

// Fix marker icons for Leaflet
const iconRetinaUrl =
  'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/images/marker-icon-2x.png'
const iconUrl =
  'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/images/marker-icon.png'
const shadowUrl =
  'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/images/marker-shadow.png'

L.Icon.Default.mergeOptions({
  iconRetinaUrl,
  iconUrl,
  shadowUrl,
})

export const createCategoryIcon = (category: string): L.DivIcon => {
  const colors: { [key: string]: string } = {
    employment: '#3b82f6',
    training: '#10b981',
    entrepreneurship: '#f59e0b',
    agriculture: '#6366f1',
    public_project: '#ef4444',
  }

  const color = colors[category] || '#6b7280'

  return L.divIcon({
    html: `<div style="background-color: ${color}; width: 32px; height: 32px; border-radius: 50%; border: 3px solid white; box-shadow: 0 2px 4px rgba(0,0,0,0.3);"></div>`,
    iconSize: [32, 32],
    className: 'custom-icon',
  })
}

export const getCategoryColor = (category: string): string => {
  const colors: { [key: string]: string } = {
    employment: 'bg-blue-100 text-blue-800',
    training: 'bg-green-100 text-green-800',
    entrepreneurship: 'bg-yellow-100 text-yellow-800',
    agriculture: 'bg-indigo-100 text-indigo-800',
    public_project: 'bg-red-100 text-red-800',
  }
  return colors[category] || 'bg-gray-100 text-gray-800'
}

export const getCategoryLabel = (category: string): string => {
  const labels: { [key: string]: string } = {
    employment: 'Employment',
    training: 'Training',
    entrepreneurship: 'Entrepreneurship',
    agriculture: 'Agriculture',
    public_project: 'Public Project',
  }
  return labels[category] || category
}

export const cameroonBounds: L.LatLngBoundsExpression = [
  [1.0, 8.5],
  [13.0, 16.0],
]

export const cameroonCenter: L.LatLngExpression = [7.3, 12.35]
