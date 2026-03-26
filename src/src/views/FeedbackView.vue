<template>
  <v-container class="py-6" max-width="700" fluid>
    <v-card>
      <v-card-title>Feedback</v-card-title>
      <v-card-subtitle>
        Please enter your feedback below. We value your input and will use it to improve our services.
      </v-card-subtitle>
      <v-card-text>
        <v-form ref="formRef" v-model="valid" @submit.prevent="onSubmit">
          <v-text-field
            v-model="form.name"
            label="Name"
            :rules="nameRules"
            variant="outlined"
            density="comfortable"
            required
          />
          <v-text-field
            v-model="form.email"
            label="Email"
            :rules="emailRules"
            variant="outlined"
            density="comfortable"
            required
          />
          <v-textarea
            v-model="form.message"
            label="Message"
            :rules="messageRules"
            variant="outlined"
            density="comfortable"
            rows="4"
            required
          />
          <v-text-field
            v-model="form.topic"
            label="Topic (optional)"
            variant="outlined"
            density="comfortable"
          />

          <v-alert
            v-if="serverError"
            type="error"
            class="mt-3"
            density="compact"
          >
            {{ serverError }}
          </v-alert>

          <v-alert
            v-if="serverSuccess"
            type="success"
            class="mt-3"
            density="compact"
          >
            {{ serverSuccess }}
          </v-alert>

          <div class="mt-4 d-flex justify-end">
            <v-btn
              :loading="submitting"
              color="primary"
              type="submit"
              :disabled="!valid || submitting"
            >
              Submit Feedback
            </v-btn>
          </div>
        </v-form>
      </v-card-text>
    </v-card>
  </v-container>
</template>

<script setup>
import { ref } from 'vue'
const form = ref({
  name: '',
  email: '',
  message: '',
  topic: '',
})
const valid = ref(false)
const submitting = ref(false)
const serverError = ref('')
const serverSuccess = ref('')
const nameRules = [
  v => !!v || 'Name is required',
  v => (v && v.length <= 100) || 'Name must be at most 100 characters',
]
const emailRules = [
  v => !!v || 'Email is required',
  v => /.+@.+\..+/.test(v) || 'Email must be valid',
]
const messageRules = [
  v => !!v || 'Message is required',
  v => (v && v.length >= 10) || 'Message must be at least 10 characters',
  v => (v && v.length <= 2000) || 'Message must be at most 2000 characters',
]
const formRef = ref(null)
async function onSubmit() {
  serverError.value = ''
  serverSuccess.value = ''
  const isValid = await formRef.value.validate()
  if (!isValid) {
    return
  }
  submitting.value = true
  try {
    const res = await fetch('/api/feedback', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(form.value),
    })
    const data = await res.json().catch(() => ({}))
    if (!res.ok || !data.success) {
      throw new Error(data.error || 'Failed to send feedback.')
    }
    serverSuccess.value = 'Thank you! Your feedback has been received.'
    // Optionally clear form
    form.value = { name: '', email: '', message: '', topic: '' }
    await formRef.value.resetValidation()
  } catch (err) {
    serverError.value = err.message || 'An error occurred.'
  } finally {
    submitting.value = false
  }
}
</script>
