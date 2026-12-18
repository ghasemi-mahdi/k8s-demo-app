
<script setup>
import { onMounted } from 'vue'

import { useApiDashboard } from '@/composables/useApiDashboard'

import ApiStatusCard from '@/components/ApiStatusCard.vue'
import ClickCounter from '@/components/ClickCounter.vue'
import InfoTable from '@/components/InfoTable.vue'

const {
  status,
  info,
  apiDetails,
  loading,
  clicking,
  error,
  clickError,
  checkApi,
  registerClick,
} = useApiDashboard()

onMounted(checkApi)
</script>

<template>
  <main class="min-h-screen bg-gray-50 px-4 py-12">
    <div class="mx-auto max-w-2xl">

      <header class="mb-8">
        <h1 class="text-3xl font-bold tracking-tight text-gray-900">
          K8s Demo Platform
        </h1>

        <p class="mt-2 text-gray-500">
          Simple API monitoring dashboard
        </p>
      </header>

      <ApiStatusCard
        :status="status"
        :loading="loading"
        :error="error"
        @refresh="checkApi"
      />

      <ClickCounter
        :clicks="info?.clicks"
        :loading="clicking"
        :error="clickError"
        @click="registerClick"
      />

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

        <InfoTable v-else-if="apiDetails" :info="apiDetails" />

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
