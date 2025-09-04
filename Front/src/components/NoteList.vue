<template>
  <div class="note-list">
    <h2>Список конспектов</h2>
    
    <div v-if="notes.length === 0">
      Конспектов пока нет. Будьте первым!
    </div>
    
    <div v-else>
      <div v-for="note in notes" :key="note.id">
        <div>
          <span>{{ note.subject }}</span>
          <span>{{ formatDate(note.created_at) }}</span>
        </div>
        <h3>{{ note.title }}</h3>
        <p>{{ note.content }}</p>
      </div>
    </div>
  </div>
</template>

<script>
import { defineProps } from 'vue'

export default {
  name: 'NoteList',
  props: {
    notes: {
      type: Array,
      required: true,
      default: () => []
    }
  },
  setup(props) {
    const formatDate = (dateString) => {
      const date = new Date(dateString)
      return date.toLocaleDateString('ru-RU')
    }

    return {
      formatDate
    }
  }
}
</script>
<style scoped>
.note-list {
  background: #f4f6fb;
  padding: 20px;
  border-radius: 10px;
  box-shadow: 0 1px 4px rgba(0,0,0,0.06);
  width: 80%;
  max-width: 600px;
  margin-left: auto;
  margin-right: auto;
}
.note-list h2 {
  margin-bottom: 16px;
  color: #2c3e50;
  font-size: 1.2rem;
}
.note-list > div > div {
  background: #fff;
  border-radius: 8px;
  margin-bottom: 18px;
  padding: 14px 18px;
  box-shadow: 0 1px 2px rgba(0,0,0,0.04);
}
.note-list span {
  color: #888;
  font-size: 0.95em;
  margin-right: 12px;
}
.note-list h3 {
  margin: 8px 0 6px 0;
  color: #333;
  font-size: 1.1rem;
}
.note-list p {
  margin: 0;
  color: #444;
  font-size: 1rem;
}
</style>