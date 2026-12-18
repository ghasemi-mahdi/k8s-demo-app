
import { getConfig } from '@/config'


async function request(endpoint, options = {}) {
  const API_BASE_URL = getConfig().API_BASE_URL
  
  const response = await fetch(`${API_BASE_URL}${endpoint}`, options)

  if (!response.ok) {
    throw new Error(`Request failed: ${response.status}`)
  }

  return response.json()
}

export const api = {
  checkHealth() {
    return request('/health')
  },

  getInfo() {
    return request('/info')
  },

  registerClick() {
    return request('/click', {
      method: 'POST',
    })
  },
}
