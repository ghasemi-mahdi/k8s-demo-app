
<script setup>
defineProps({
  info: {
    type: Object,
    required: true,
  },
})
</script>

<template>
  <div class="overflow-hidden rounded-xl border border-gray-200">
    <table class="w-full text-sm text-left">
      <tbody>
        <tr
          v-for="(value, key) in info"
          :key="key"
          class="border-b border-gray-100 last:border-0"
        >
          <th class="w-1/3 bg-gray-50 px-4 py-3 font-medium text-gray-600">
            {{ key.replaceAll('_', ' ') }}
          </th>

          <td class="break-all px-4 py-3 text-gray-800">
            {{ value ?? 'N/A' }}
          </td>
        </tr>
      </tbody>
    </table>
  </div>
</template>
