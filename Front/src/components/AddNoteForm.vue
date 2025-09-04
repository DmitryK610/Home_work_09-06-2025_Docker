<template>
  <div class="add-note-form">
    <h2>Добавить новый конспект</h2>
    <form @submit.prevent="submitForm">
      <div>
        <label for="subject">Предмет:</label>
        <select 
          id="subject" 
          v-model="formData.subject" 
          required
        >
          <option value="" disabled selected>Выберите предмет</option>
          <option v-for="subject in subjects" :key="subject" :value="subject">
            {{ subject }}
          </option>
        </select>
      </div>

      <div>
        <label for="title">Заголовок:</label>
        <input 
          id="title" 
          type="text" 
          v-model="formData.title" 
          required
          placeholder="Введите заголовок конспекта"
        >
      </div>

      <div>
        <label for="content">Содержание:</label>
        <textarea 
          id="content" 
          v-model="formData.content" 
          required
          rows="4"
          placeholder="Введите содержание конспекта"
        ></textarea>
      </div>

      <button type="submit">
        Добавить конспект
      </button>
    </form>
  </div>
</template>

<script>
import { ref, reactive } from 'vue'

export default {
  name: 'AddNoteForm',
  emits: ['note-added'],
  setup(props, { emit }) {
    const formData = reactive({
      subject: '',
      title: '',
      content: ''
    })

    const subjects = ref(['Математика', 'Физика', 'История', 'Программирование'])

    const API_URL = 'http://localhost:8000/api/notes/'

    const submitForm = async () => {
      await fetch(API_URL, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(formData)
      })

      formData.subject = ''
      formData.title = ''
      formData.content = ''
      
      emit('note-added')
    }

    return {
      formData,
      subjects,
      submitForm
    }
  }
}
</script>
<style scoped>
.add-note-form {
  background: #f8f9fa;
  padding: 20px;
  border-radius: 10px;
  box-shadow: 0 1px 4px rgba(0,0,0,0.06);
  margin-bottom: 32px;
  width: 80%;
  max-width: 600px;
  margin-left: auto;
  margin-right: auto;
}
.add-note-form h2 {
  margin-bottom: 16px;
  color: #2c3e50;
  font-size: 1.2rem;
}
.add-note-form label {
  display: block;
  margin-bottom: 4px;
  color: #555;
}
.add-note-form input,
.add-note-form select,
.add-note-form textarea {
  width: 100%;
  padding: 8px;
  margin-bottom: 12px;
  border: 1px solid #ccc;
  border-radius: 6px;
  font-size: 1rem;
}
.add-note-form button {
  background: #42b983;
  color: #fff;
  border: none;
  padding: 10px 20px;
  border-radius: 6px;
  cursor: pointer;
  font-size: 1rem;
  transition: background 0.2s;
}
.add-note-form button:hover {
  background: #369870;
}
</style>