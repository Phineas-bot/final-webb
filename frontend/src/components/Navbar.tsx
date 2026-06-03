import { Link } from 'react-router-dom'
import { useAuthStore } from '../services/store'
import { Menu, LogOut, User } from 'lucide-react'
import { useState } from 'react'

export default function Navbar() {
  const user = useAuthStore(s => s.user)
  const logout = useAuthStore(s => s.logout)
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false)

  const handleLogout = () => {
    logout()
    window.location.href = '/login'
  }

  return (
    <nav className="bg-white shadow-md">
      <div className="px-6 py-4 flex justify-between items-center">
        <Link to="/dashboard" className="text-xl font-bold text-blue-600">
          YouthConnex GIS
        </Link>

        <div className="hidden md:flex items-center space-x-4">
          <span className="text-gray-700 text-sm">
            Welcome, <strong>{user?.full_name || user?.username}</strong>
          </span>
          <button
            onClick={handleLogout}
            className="flex items-center space-x-2 text-gray-600 hover:text-gray-900 px-3 py-2"
          >
            <LogOut size={18} />
            <span>Logout</span>
          </button>
        </div>

        <button
          onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
          className="md:hidden"
        >
          <Menu size={24} />
        </button>
      </div>

      {mobileMenuOpen && (
        <div className="md:hidden border-t px-6 py-4 space-y-3">
          <p className="text-gray-700 text-sm">
            Welcome, <strong>{user?.full_name || user?.username}</strong>
          </p>
          <button
            onClick={handleLogout}
            className="w-full flex items-center space-x-2 text-gray-600 hover:text-gray-900 px-3 py-2 bg-gray-50 rounded"
          >
            <LogOut size={18} />
            <span>Logout</span>
          </button>
        </div>
      )}
    </nav>
  )
}
