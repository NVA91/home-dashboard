<template>
  <q-page class="q-pa-md bg-grey-10 text-white">
    <div class="text-h4 q-mb-xl text-center text-weight-bold text-primary">
      <q-icon name="dashboard" class="q-mr-sm" />
      Home Control
    </div>
    
    <div class="row q-col-gutter-lg justify-center">
      <div 
        v-for="cmd in commands" 
        :key="cmd.id" 
        class="col-xs-12 col-sm-6 col-md-4"
      >
        <!-- Display Type -->
        <q-card v-if="cmd.type === 'display'" class="bg-grey-9 border-primary shadow-5">
          <q-card-section class="text-center">
            <div class="text-overline text-primary">{{ cmd.title }}</div>
            <div class="text-h5 text-mono">{{ displayData[cmd.id] || '...' }}</div>
          </q-card-section>
        </q-card>

        <!-- Button Types -->
        <q-card v-else class="bg-grey-9 hover-effect shadow-10">
          <q-card-section class="text-center">
            <q-icon :name="cmd.icon" size="3rem" :color="cmd.color" />
            <div class="text-h6 q-mt-md">{{ cmd.title }}</div>
            <div class="text-caption text-grey-5">{{ cmd.description }}</div>
          </q-card-section>

          <q-card-actions align="center" class="q-pb-md">
            <q-btn 
              :color="cmd.color" 
              :label="cmd.type === 'confirm_button' ? 'Ausführen...' : 'Starten'" 
              @click="handleAction(cmd)" 
              :loading="loading[cmd.id]"
              class="full-width q-mx-md"
              rounded
              unelevated
            />
          </q-card-actions>
        </q-card>
      </div>
    </div>

    <!-- Log Section -->
    <div class="q-mt-xl">
      <div class="row items-center q-mb-sm">
        <div class="text-h6">System Logs</div>
        <q-space />
        <q-btn flat round icon="refresh" @click="fetchLogs" size="sm" />
      </div>
      <div class="log-container q-pa-md rounded-borders font-mono">
        {{ logs }}
      </div>
    </div>

    <!-- Confirm Dialog -->
    <q-dialog v-model="confirmDialog.show" persistent>
      <q-card class="bg-grey-9 text-white" style="min-width: 300px">
        <q-card-section class="row items-center">
          <q-avatar icon="warning" color="negative" text-color="white" />
          <span class="q-ml-sm text-h6">Sicherheitsabfrage</span>
        </q-card-section>

        <q-card-section class="q-pt-none">
          Möchtest du "{{ confirmDialog.cmd?.title }}" wirklich ausführen?
        </q-card-section>

        <q-card-actions align="right">
          <q-btn flat label="Abbrechen" color="white" v-close-popup />
          <q-btn flat label="Ja, Ausführen" color="negative" @click="execute(confirmDialog.cmd.id)" v-close-popup />
        </q-card-actions>
      </q-card>
    </q-dialog>
  </q-page>
</template>

<script setup>
import { ref, onMounted, onBeforeUnmount } from 'vue'
import axios from 'axios'
import { useQuasar } from 'quasar'

const $q = useQuasar()
const commands = ref([])
const loading = ref({})
const displayData = ref({})
const logs = ref('Initialisiere...')
const intervals = []

const confirmDialog = ref({
  show: false,
  cmd: null
})

// API Konfiguration (In Produktion würde dies über .env kommen)
const API_URL = '' 
const API_KEY = 'DeinGeheimesSuperPasswort123' // Muss mit .env übereinstimmen

const api = axios.create({
  baseURL: API_URL,
  headers: { 'X-API-Key': API_KEY }
})

const fetchCommands = async () => {
  try {
    const response = await api.get('/api/config/commands')
    commands.value = response.data
    setupIntervals()
  } catch (error) {
    $q.notify({ color: 'negative', message: 'Fehler beim Laden der Konfiguration' })
  }
}

const setupIntervals = () => {
  commands.value.forEach(cmd => {
    if (cmd.type === 'display' && cmd.interval) {
      updateDisplay(cmd)
      const int = setInterval(() => updateDisplay(cmd), cmd.interval * 1000)
      intervals.push(int)
    }
  })
}

const updateDisplay = async (cmd) => {
  try {
    const response = await api.post(`/api/execute/${cmd.id}`)
    displayData.value[cmd.id] = response.data.output
  } catch (e) {
    displayData.value[cmd.id] = 'Error'
  }
}

const handleAction = (cmd) => {
  if (cmd.type === 'confirm_button') {
    confirmDialog.value.cmd = cmd
    confirmDialog.value.show = true
  } else {
    execute(cmd.id)
  }
}

const execute = async (id) => {
  loading.value[id] = true
  try {
    const response = await api.post(`/api/execute/${id}`)
    $q.notify({ color: 'positive', message: 'Erfolgreich ausgeführt', icon: 'check' })
    fetchLogs()
  } catch (error) {
    $q.notify({ color: 'negative', message: 'Fehler: ' + (error.response?.data?.detail || error.message) })
  } finally {
    loading.value[id] = false
  }
}

const fetchLogs = async () => {
  try {
    const response = await api.get('/api/logs/scripts')
    logs.value = response.data.content
  } catch (error) {
    logs.value = 'Logs konnten nicht geladen werden.'
  }
}

onMounted(() => {
  fetchCommands()
  fetchLogs()
})

onBeforeUnmount(() => {
  intervals.forEach(clearInterval)
})
</script>

<style scoped>
.hover-effect {
  transition: all 0.3s ease;
  border: 1px solid transparent;
}
.hover-effect:hover {
  transform: translateY(-8px);
  border-color: var(--q-primary);
}
.log-container {
  background: #000;
  color: #00ff00;
  height: 250px;
  overflow-y: auto;
  white-space: pre-wrap;
  font-family: 'Courier New', Courier, monospace;
  border: 1px solid #333;
}
.font-mono {
  font-family: monospace;
}
.border-primary {
  border: 1px solid var(--q-primary);
}
</style>
