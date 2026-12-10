<script setup>
import { ref, onMounted } from 'vue'

const API = 'http://127.0.0.1:8000/api'

const tasks = ref([])
const users = ref([])
const error = ref('')

function emptyForm() {
  return { id: null, title: '', notes: '', is_done: false, user: '', assignees: [] }
}
const form = ref(emptyForm())

async function request(path, method = 'GET', body = null) {
  const res = await fetch(API + path, {
    method,
    headers: { 'Content-Type': 'application/json' },
    body: body ? JSON.stringify(body) : null,
  })
  if (!res.ok) {
    const data = await res.json()
    throw new Error(data.title?.[0] || data.detail || `Request failed (${res.status})`)
  }
  return res.status === 204 ? null : res.json()
}

async function loadTasks() {
  tasks.value = await request('/tasks/')
}

async function loadAll() {
  try {
    users.value = await request('/users/')
    await loadTasks()
    reset()
  } catch (requestError) {
    error.value = requestError.message || 'Cannot reach Django. Is it running?'
  }
}

function reset() {
  form.value = emptyForm()
  if (users.value.length) form.value.user = users.value[0].id
}

function edit(task) {
  form.value = { ...task, assignees: [...task.assignees] }
}

async function save() {
  error.value = ''
  const data = {
    title: form.value.title,
    notes: form.value.notes,
    is_done: form.value.is_done,
    user: form.value.user,
    assignees: form.value.assignees,
  }
  try {
    if (form.value.id) {
      await request('/tasks/' + form.value.id + '/', 'PUT', data)
    } else {
      await request('/tasks/', 'POST', data)
    }
    reset()
    await loadTasks()
  } catch (requestError) {
    error.value = requestError.message || 'Could not save the task'
  }
}

async function toggle(task) {
  error.value = ''
  try {
    await request('/tasks/' + task.id + '/toggle/', 'POST')
    await loadTasks()
  } catch (requestError) {
    error.value = requestError.message || 'Could not update the task'
  }
}

async function remove(task) {
  if (!confirm('Delete "' + task.title + '"?')) return
  error.value = ''
  try {
    await request('/tasks/' + task.id + '/', 'DELETE')
    await loadTasks()
  } catch (requestError) {
    error.value = requestError.message || 'Could not delete the task'
  }
}

function userName(id) {
  const u = users.value.find((x) => x.id === id)
  return u ? u.username : id
}

onMounted(loadAll)
</script>

<template>
  <div class="page">
    <h1>Task List</h1>
    <p v-if="error" class="error">{{ error }}</p>

    <form class="box form" @submit.prevent="save">
      <h2>{{ form.id ? 'Edit task' : 'Add task' }}</h2>
      <input v-model="form.title" placeholder="Title" />
      <textarea v-model="form.notes" placeholder="Notes"></textarea>

      <label>
        Owner:
        <select v-model="form.user">
          <option v-for="u in users" :key="u.id" :value="u.id">{{ u.username }}</option>
        </select>
      </label>

      <div>
        Assign to:
        <label v-for="u in users" :key="u.id" class="inline">
          <input v-model="form.assignees" type="checkbox" :value="u.id" />
          {{ u.username }}
        </label>
      </div>

      <label class="inline">
        <input v-model="form.is_done" type="checkbox" />
        Done
      </label>

      <div>
        <button type="submit">{{ form.id ? 'Update' : 'Add' }}</button>
        <button v-if="form.id" type="button" @click="reset">Cancel</button>
      </div>
    </form>

    <table class="box">
      <thead>
        <tr>
          <th>Done</th>
          <th>Task</th>
          <th>Owner</th>
          <th>Assigned to</th>
          <th></th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="t in tasks" :key="t.id">
          <td><input type="checkbox" :checked="t.is_done" @change="toggle(t)" /></td>
          <td>
            <b :class="{ done: t.is_done }">{{ t.title }}</b><br />
            <small>{{ t.notes }}</small>
          </td>
          <td>{{ userName(t.user) }}</td>
          <td>{{ t.assignees.map(userName).join(', ') || '-' }}</td>
          <td>
            <button @click="edit(t)">Edit</button>
            <button @click="remove(t)">Delete</button>
          </td>
        </tr>
        <tr v-if="!tasks.length">
          <td colspan="5">No tasks yet.</td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<style>
* {
  box-sizing: border-box;
}
body {
  font-family: Arial, sans-serif;
  background: #f4f7f6;
  margin: 0;
}
.page {
  max-width: 800px;
  margin: 0 auto;
  padding: 20px;
}
.box {
  background: #fff;
  border: 1px solid #ddd;
  border-radius: 8px;
  padding: 16px;
  margin-bottom: 20px;
  width: 100%;
}
.form {
  display: flex;
  flex-direction: column;
  gap: 10px;
}
input:not([type='checkbox']),
textarea,
select {
  padding: 8px;
  font: inherit;
}
table {
  border-collapse: collapse;
}
th,
td {
  text-align: left;
  vertical-align: top;
  padding: 8px;
  border-bottom: 1px solid #eee;
}
button {
  margin-right: 6px;
  padding: 6px 12px;
  cursor: pointer;
}
.inline {
  margin-right: 12px;
}
.done {
  text-decoration: line-through;
  color: #888;
}
.error {
  color: #b42318;
}
</style>