<script setup>
import { ref, onMounted } from 'vue';
// Import image from assets
import defEventImg from '@/assets/images/backdrop-splash-general-001.jpeg';

const items = ref([])
const events = ref([])

// Data Fetching Functions
// This function fetches the list of security services from the backend API and updates the `items` state variable. It handles errors gracefully by logging them to the console.
const loadItems = async () => {
  try {
    const res = await fetch('/api/items')
    const data = await res.json()
    items.value = data
  } catch (err) {
    console.error('Error loading items:', err)
  }
}

// This function fetches the list of current events from the backend API and updates the `events` state variable. It also handles errors gracefully by logging them to the console.
const loadEvents = async () => {
  try {
    const res = await fetch('/api/events')
    const data = await res.json()
    events.value = data
  } catch (err) {
    console.error('Error loading events:', err)
  }
}

// Basic Date Formatting
const formatDate = (dateString) => {
  const options = { year: 'numeric', month: 'long', day: 'numeric' }
  return new Date(dateString).toLocaleDateString(undefined, options)
}

onMounted(() => {
  loadItems()
  loadEvents()
})
</script>

<template>
  <v-sheet class="pa-4 pb-8 text-center ma-2" elevation="1" rounded="lg" height="auto" width="auto">
    <v-icon
      class="mb-5"
      color="secondary"
      icon="mdi-shield"
      size="100"
    ></v-icon>
    <h3>Security Services - Overview</h3>
    <v-row density="comfortable" v-if="items.length" gap="8" class="align-start">
      <v-col v-for="item in items" :key="item.id" cols="6" lg="3" md="3" sm="6" xs="12">
        <v-card class="mx-auto my-auto themed-text" elevation="2" variant="flat" hover>
          <v-card-item>
            <v-card-title class="text-h4 card-title-text">
              {{ item.name }}
            </v-card-title>
            <v-card-subtitle>
              {{ item.description }}
            </v-card-subtitle>
          </v-card-item>
        </v-card>
      </v-col>
    </v-row>
    <p v-else>No items loaded yet.</p>
  </v-sheet>
  <v-sheet class="pa-4 text-center ma-2" elevation="1" rounded="lg" height="auto" width="auto">
    <v-icon
      class="mb-5"
      color="secondary"
      icon="mdi-calendar-check"
      size="100"
    ></v-icon>
    <h3>Current Events - Chronological View</h3>
    <v-row density="comfortable" v-if="events.length" gap="8" class="align-start">
      <v-col v-for="event in events" :key="event.id" cols="6" lg="3" md="3" sm="6" xs="12">
        <v-card class="mx-auto my-auto themed-text" elevation="2" variant="flat" hover>
          <v-img :src="defEventImg" height="50px" max-height="50px" cover></v-img>
          <v-card-item>
            <v-card-title class="text-h4 card-title-text">
              {{ event.title }}
            </v-card-title>
            <v-card-subtitle class="primary--text theme-text-muted text-h2 font-weight-bold">
              {{ event.description }}<br/>
              @ {{ event.location }}
              <p>
                Start Time: {{ formatDate(event.start) }}
              </p>
            </v-card-subtitle>
          </v-card-item>
        </v-card>
      </v-col>
    </v-row>
    <p v-else>No events loaded yet.</p>
  </v-sheet>
</template>
