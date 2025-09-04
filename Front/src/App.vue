
<template>
  <div id="app">
    <h1>Платформа обмена конспектами</h1>
    <AddNoteForm @note-added="fetchNotes" />
    <div style="margin: 24px 0; text-align: center;">
      <label for="subject-filter">Фильтр по предмету: </label>
      <select id="subject-filter" v-model="selectedSubject">
        <option value="">Все предметы</option>
        <option v-for="subject in subjects" :key="subject" :value="subject">{{ subject }}</option>
      </select>
    </div>
    <NoteList :notes="filteredNotes" />
  </div>
</template>

<script>
import { ref, computed, onMounted } from 'vue'
import NoteList from './components/NoteList.vue'
import AddNoteForm from './components/AddNoteForm.vue'

export default {
  name: 'App',
  components: {
    NoteList,
    AddNoteForm
  },
  setup() {
    const notes = ref([])
    const selectedSubject = ref('')
    const subjects = ref(['Математика', 'Физика', 'История', 'Программирование'])
    const API_URL = 'http://localhost:8000/api/notes/'

    const fetchNotes = async () => {
      const response = await fetch(API_URL)
      notes.value = await response.json()
    }

    const filteredNotes = computed(() => {
      if (!selectedSubject.value) return notes.value
      return notes.value.filter(note => note.subject === selectedSubject.value)
    })

    onMounted(() => {
      fetchNotes()
    })

    return {
      notes,
      fetchNotes,
      selectedSubject,
      subjects,
      filteredNotes
    }
  }
}

</script>
<style>

#app {
  font-family: "Mozilla Text", sans-serif;
  font-optical-sizing: auto;
  font-weight: <weight>;
  font-style: normal;
  
}
h1 {
  text-align: center;
}
</style>