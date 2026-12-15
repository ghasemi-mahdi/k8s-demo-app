let config = { API_BASE_URL: '' }

export async function loadConfig() {
  const res = await fetch('/config.json', { cache: 'no-store' })
  if (!res.ok) throw new Error(`config.json: ${res.status}`)
  config = await res.json()

  return config
}

export function getConfig() {
  return config
}