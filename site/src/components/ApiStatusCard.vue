
<script setup>
import StatusBadge from './StatusBadge.vue'

defineProps({
  status: {
    type: String,
    required: true,
  },
  loading: {
    type: Boolean,
    default: false,
  },
  error: {
    type: String,
    default: '',
  },
})

defineEmits(['refresh'])
</script>

<template>
  <section class="mb-6 rounded-xl border border-gray-200 bg-white p-6 shadow-sm">
    <div class="flex items-center justify-between">
      <div>
        <h2 class="font-semibold text-gray-900">API Status</h2>
        <p class="mt-1 text-sm text-gray-500">Health check endpoint</p>
      </div>

      <StatusBadge :status="status" />
    </div>

    <div class="mt-5 flex items-center justify-between">
      <span class="text-sm text-gray-500">GET /health</span>

      <button
        @click="$emit('refresh')"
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
</template>
