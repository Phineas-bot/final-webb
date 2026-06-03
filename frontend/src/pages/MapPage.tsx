import { useState } from 'react'
import { MapContainer, TileLayer, Marker, Popup } from 'react-leaflet'
import MainLayout from '../layouts/MainLayout'
import { useOpportunities } from '../hooks/useApi'
import { cameroonCenter, createCategoryIcon, getCategoryLabel } from '../services/mapService'

export default function MapPage() {
  const [category, setCategory] = useState<string>('')
  const [region, setRegion] = useState<string>('')
  const { data: opportunities } = useOpportunities({ category, region, limit: 100 })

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
        <h1 className="text-3xl font-bold text-gray-900 mb-6">Interactive Map</h1>

        <div className="bg-white rounded-lg shadow-lg p-4 mb-6">
          <div className="grid grid-cols-2 gap-4">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">Category</label>
              <select
                value={category}
                onChange={(e) => setCategory(e.target.value)}
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500"
              >
                <option value="">All Categories</option>
                {categories.map(cat => (
                  <option key={cat} value={cat}>{getCategoryLabel(cat)}</option>
                ))}
              </select>
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">Region</label>
              <select
                value={region}
                onChange={(e) => setRegion(e.target.value)}
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500"
              >
                <option value="">All Regions</option>
                {cameroonRegions.map(reg => (
                  <option key={reg} value={reg}>{reg}</option>
                ))}
              </select>
            </div>
          </div>
        </div>

        <div className="bg-white rounded-lg shadow-lg overflow-hidden" style={{ height: '600px' }}>
          <MapContainer
            center={cameroonCenter as any}
            zoom={6}
            style={{ height: '100%', width: '100%' }}
          >
            <TileLayer
              url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
              attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
            />
            {opportunities?.data?.map((opp: any) => (
              <Marker
                key={opp.id}
                position={[opp.latitude, opp.longitude]}
                icon={createCategoryIcon(opp.category)}
              >
                <Popup>
                  <div className="w-48">
                    <h3 className="font-bold text-sm">{opp.title}</h3>
                    <p className="text-xs text-gray-600 mt-1">{opp.region}, {opp.city}</p>
                    <p className="text-xs mt-1">
                      <span className={`inline-block px-2 py-1 rounded text-xs font-medium badge-primary`}>
                        {getCategoryLabel(opp.category)}
                      </span>
                    </p>
                  </div>
                </Popup>
              </Marker>
            ))}
          </MapContainer>
        </div>

        <div className="mt-6">
          <p className="text-gray-600 text-sm">
            Found {opportunities?.total || 0} opportunities
          </p>
        </div>
      </div>
    </MainLayout>
  )
}
