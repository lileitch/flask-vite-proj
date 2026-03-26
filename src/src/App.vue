<template>
  <v-responsive class="border rounded">
    <v-app>
      <v-app-bar class="theme-bg-primary" app>
        <v-app-bar-nav-icon @click="drawer = !drawer">
          <v-icon class="theme-text-white" icon="mdi-menu" />
        </v-app-bar-nav-icon>
        <v-toolbar-title>lelaiv Web-Dev Space</v-toolbar-title>
        <v-spacer></v-spacer> <!-- Pushes items to the right -->
        <v-toolbar-items>
          <v-btn text :to="{ name: 'home' }" class="theme-main-button" exact><v-icon class="theme-text-white" icon="mdi-home" />&nbsp;|&nbsp;Home</v-btn>
          <v-btn text :to="{ name: 'about' }" class="theme-main-button"><v-icon class="theme-text-white" icon="mdi-information" />&nbsp;|&nbsp;About</v-btn>
          <v-btn text :to="{ name: 'contact' }" class="theme-main-button"><v-icon class="theme-text-white" icon="mdi-email" />&nbsp;|&nbsp;Contact</v-btn>
          <v-btn text :to="{ name: 'feedback' }" class="theme-main-button"><v-icon class="theme-text-white" icon="mdi-comment" />&nbsp;|&nbsp;Feedback</v-btn>
        </v-toolbar-items>
      </v-app-bar>
      <v-navigation-drawer v-model="drawer" app temporary>
        <v-list>
          <v-list-item title="Navigation drawer"></v-list-item>
        </v-list>
      </v-navigation-drawer>
      <v-main>
        <router-view></router-view>
      </v-main>
      <!-- v-footer is used for displaying information at the bottom of the page -->
      <v-footer class="text-center d-flex flex-column ga-2" color="surface-light">
        <div class="text-body-small font-weight-regular opacity-60">
          This is meant as a space for Mr Laurie Ivor Leitch to practice a lot of web development ideas and potential solutions in a variety of areas and fields.
        </div>
        <v-divider class="my-2" thickness="2" width="50"></v-divider>
        <v-col class="text-center" cols="12">
          {{ new Date().getFullYear() }} — <strong>lelaiv Web-Dev Space est. 2026</strong>
        </v-col>
      </v-footer>
    </v-app>
  </v-responsive>
</template>

<script setup>
import { ref, onMounted } from 'vue';

const drawer = ref(true);

const icons = [
  'mdi-facebook',
  'mdi-twitter',
  'mdi-linkedin',
  'mdi-instagram',
]
</script>

<style>
</style>
