import axios from 'axios'

const API_BASE_URL = 'http://localhost:8000/api'

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

export const authAPI = {
  login: async (email, password) => {
    const response = await api.post('/login', { email, password })
    return response.data
  },
}

export const chatAPI = {
  sendMessage: async (question, sessionToken) => {
    const response = await api.post('/chat', {
      question,
      session_token: sessionToken,
    })
    return response.data
  },
}

export default api


