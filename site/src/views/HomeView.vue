
<script setup>
import { getConfig } from '@/config' 
import { ref, onMounted } from 'vue'
import StatusBadge from '../components/StatusBadge.vue'
import InfoTable from '../components/InfoTable.vue'

const API_BASE_URL = getConfig().API_BASE_URL

const status = ref('checking')
const info = ref(null)
const error = ref('')
const loading = ref(false)

async function checkApi() {
  loading.value = true
  status.value = 'checking'
  info.value = null
  error.value = ''

  try {
    // Check API health first
    const healthResponse = await fetch(`${API_BASE_URL}/health`)

    if (!healthResponse.ok) {
      throw new Error(`Health check failed: ${healthResponse.status}`)
    }

    status.value = 'healthy'

    // Fetch API information only if healthy
    const infoResponse = await fetch(`${API_BASE_URL}/info`)

    if (!infoResponse.ok) {
      throw new Error(`Info request failed: ${infoResponse.status}`)
    }

    info.value = await infoResponse.json()

  } catch (err) {
    status.value = 'unhealthy'
    error.value = err.message
  } finally {
    loading.value = false
  }
}

onMounted(checkApi)
</script>

<template>
  <main class="min-h-screen bg-gray-50 px-4 py-12">
    <div class="mx-auto max-w-2xl">

      <!-- Header -->
      <header class="mb-8">
        <h1 class="text-3xl font-bold tracking-tight text-gray-900">
          K8s Demo Platform
        </h1>

        <p class="mt-2 text-gray-500">
          Simple API monitoring dashboard
        </p>
      </header>

      <!-- API Status -->
      <section class="mb-6 rounded-xl border border-gray-200 bg-white p-6 shadow-sm">
        <div class="flex items-center justify-between">
          <div>
            <h2 class="font-semibold text-gray-900">API Status</h2>
            <p class="mt-1 text-sm text-gray-500">
              Health check endpoint
            </p>
          </div>

          <StatusBadge :status="status" />
        </div>

        <div class="mt-5 flex items-center justify-between">
          <span class="text-sm text-gray-500">
            GET /health
          </span>

          <button
            @click="checkApi"
            :disabled="loading"
            class="rounded-lg bg-gray-900 px-4 py-2 text-sm font-medium text-white hover:bg-gray-700 disabled:cursor-not-allowed disabled:opacity-50"
          >
            {{ loading ? 'Checking...' : 'Refresh' }}
          </button>
        </div>

        <p v-if="error" class="mt-4 text-sm text-red-600">
          {{ error }}
        </p>
      </section>

      <!-- API Information -->
      <section class="rounded-xl border border-gray-200 bg-white p-6 shadow-sm">
        <div class="mb-5">
          <h2 class="font-semibold text-gray-900">
            API Information
          </h2>

          <p class="mt-1 text-sm text-gray-500">
            GET /info
          </p>
        </div>

        <div v-if="loading && !info" class="py-8 text-center text-sm text-gray-500">
          Loading information...
        </div>

        <div v-else-if="info">
          <InfoTable :info="info" />
        </div>

        <div v-else class="py-8 text-center text-sm text-gray-400">
          Information is unavailable.
        </div>
      </section>

      <footer class="mt-8 text-center text-xs text-gray-400">
        K8s Demo Platform
      </footer>

    </div>
  </main>
</template>
