import { Link } from 'react-router-dom'
import {
  Map,
  Briefcase,
  TrendingUp,
  Users,
  Settings,
  MapPin,
} from 'lucide-react'

export default function Sidebar() {
  const menuItems = [
    { icon: Map, label: 'Dashboard', path: '/dashboard' },
    { icon: MapPin, label: 'Interactive Map', path: '/map' },
    { icon: Briefcase, label: 'Opportunities', path: '/opportunities' },
    { icon: TrendingUp, label: 'Recommendations', path: '/recommendations' },
    { icon: Users, label: 'Analytics', path: '/analytics' },
    { icon: Settings, label: 'Profile', path: '/profile' },
  ]

  return (
    <aside className="w-64 bg-gray-900 text-white hidden lg:block">
      <div className="p-6 border-b border-gray-800">
        <h2 className="text-2xl font-bold">YouthConnex</h2>
        <p className="text-xs text-gray-400 mt-1">GIS Platform</p>
      </div>

      <nav className="p-4 space-y-2">
        {menuItems.map((item) => (
          <Link
            key={item.path}
            to={item.path}
            className="flex items-center space-x-3 px-4 py-3 rounded-lg text-gray-300 hover:bg-gray-800 hover:text-white transition-colors"
          >
            <item.icon size={20} />
            <span>{item.label}</span>
          </Link>
        ))}
      </nav>

      <div className="p-4 mt-auto border-t border-gray-800">
        <p className="text-xs text-gray-400">
          © 2024 YouthConnex GIS<br />
          A final-year CS project
        </p>
      </div>
    </aside>
  )
}
