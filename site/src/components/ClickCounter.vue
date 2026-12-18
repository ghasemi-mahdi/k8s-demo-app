
<script setup>
defineProps({
  clicks: {
    type: Object,
    default: () => ({
      today: 0,
      yesterday: 0,
      month: 0,
    }),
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

defineEmits(['click'])
</script>

<template>
  <section class="mb-6 rounded-xl border border-gray-200 bg-white p-6 shadow-sm">
    <div class="flex items-center justify-between">
      <h2 class="font-semibold text-gray-900">Click Counter</h2>

      <button
        @click="$emit('click')"
        :disabled="loading"
        class="rounded-lg bg-blue-600 px-5 py-2 text-sm font-medium text-white hover:bg-blue-700 disabled:cursor-not-allowed disabled:opacity-50"
      >
        {{ loading ? 'Registering...' : 'Click me!' }}
      </button>
    </div>

    <p v-if="error" class="mt-3 text-sm text-red-600">
      {{ error }}
    </p>

    <div class="mt-6 grid grid-cols-3 gap-4 text-center">
      <div>
        <p class="text-2xl font-bold text-gray-900">
          {{ clicks.today ?? 0 }}
        </p>
        <p class="text-sm text-gray-500">Today</p>
      </div>

      <div>
        <p class="text-2xl font-bold text-gray-900">
          {{ clicks.yesterday ?? 0 }}
        </p>
        <p class="text-sm text-gray-500">Yesterday</p>
      </div>

      <div>
        <p class="text-2xl font-bold text-gray-900">
          {{ clicks.month ?? 0 }}
        </p>
        <p class="text-sm text-gray-500">This month</p>
      </div>
    </div>
  </section>
</template>
