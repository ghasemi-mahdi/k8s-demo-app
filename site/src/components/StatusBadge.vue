
<script setup>
import { computed } from 'vue'

const props = defineProps({
  status: {
    type: String,
    default: 'checking',
  },
})

const config = computed(() => {
  const statuses = {
    healthy: {
      label: 'Healthy',
      classes: 'bg-green-100 text-green-700',
      dot: 'bg-green-500',
    },
    unhealthy: {
      label: 'Unhealthy',
      classes: 'bg-red-100 text-red-700',
      dot: 'bg-red-500',
    },
    checking: {
      label: 'Checking...',
      classes: 'bg-yellow-100 text-yellow-700',
      dot: 'bg-yellow-500',
    },
  }

  return statuses[props.status] || statuses.checking
})
</script>

<template>
  <span
    class="inline-flex items-center gap-2 rounded-full px-3 py-1.5 text-sm font-medium"
    :class="config.classes"
  >
    <span
      class="h-2 w-2 rounded-full"
      :class="config.dot"
    ></span>

    {{ config.label }}
  </span>
</template>
