
import { ref, computed } from 'vue'
import { api } from '@/services/api'

export function useApiDashboard() {
  const status = ref('checking')
  const info = ref(null)

  const loading = ref(false)
  const clicking = ref(false)

  const error = ref('')
  const clickError = ref('')

  // Exclude click statistics from general API information.
  const apiDetails = computed(() => {
    if (!info.value) return null

    const { clicks, ...details } = info.value
    return details
  })

  async function refreshInfo() {
    info.value = await api.getInfo()
  }

  async function checkApi() {
    loading.value = true
    status.value = 'checking'
    error.value = ''

    try {
      await api.checkHealth()
      status.value = 'healthy'

      await refreshInfo()
    } catch (err) {
      status.value = 'unhealthy'
      error.value = err.message
    } finally {
      loading.value = false
    }
  }

  async function registerClick() {
    clicking.value = true
    clickError.value = ''

    try {
      await api.registerClick()

      // Refresh statistics after registering the click.
      await refreshInfo()
    } catch (err) {
      clickError.value = err.message
    } finally {
      clicking.value = false
    }
  }

  return {
    status,
    info,
    apiDetails,
    loading,
    clicking,
    error,
    clickError,
    checkApi,
    registerClick,
  }
}
