import { useState, useEffect } from 'react'
import Login from './components/Login'
import Chat from './components/Chat'

function App() {
  const [user, setUser] = useState(null)
  const [sessionToken, setSessionToken] = useState(null)

  useEffect(() => {
    // Check if user is already logged in (from localStorage)
    const savedUser = localStorage.getItem('user')
    const savedToken = localStorage.getItem('sessionToken')
    
    if (savedUser && savedToken) {
      setUser(JSON.parse(savedUser))
      setSessionToken(savedToken)
    }
  }, [])

  const handleLogin = (userData, token) => {
    setUser(userData)
    setSessionToken(token)
    localStorage.setItem('user', JSON.stringify(userData))
    localStorage.setItem('sessionToken', token)
  }

  const handleLogout = () => {
    setUser(null)
    setSessionToken(null)
    localStorage.removeItem('user')
    localStorage.removeItem('sessionToken')
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      {!user ? (
        <Login onLogin={handleLogin} />
      ) : (
        <Chat user={user} sessionToken={sessionToken} onLogout={handleLogout} />
      )}
    </div>
  )
}

export default App


