<script setup>
import { computed, onMounted, ref } from 'vue'

const API = 'http://127.0.0.1:8000/api'

const tasks = ref([])
const users = ref([])
const error = ref('')
const loading = ref(true)
const saving = ref(false)

function emptyForm() {
  return { id: null, title: '', notes: '', is_done: false, user: '', assignees: [] }
}
const form = ref(emptyForm())

const doneCount = computed(() => tasks.value.filter((t) => t.is_done).length)
const isEditing = computed(() => form.value.id !== null)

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
  loading.value = true
  error.value = ''
  try {
    users.value = await request('/users/')
    await loadTasks()
    reset()
<<<<<<< HEAD
  } catch (requestError) {
    error.value = requestError.message || 'Cannot reach Django. Is it running?'
=======
  } catch {
    error.value = 'Cannot reach the API. Make sure Django is running on http://127.0.0.1:8000.'
  } finally {
    loading.value = false
>>>>>>> 56f40c06ec40bbe4af640b5a166b654b0267be48
  }
}

function reset() {
  form.value = emptyForm()
  if (users.value.length) form.value.user = users.value[0].id
}

function edit(task) {
  form.value = { ...task, assignees: [...task.assignees] }
  window.scrollTo({ top: 0, behavior: 'smooth' })
}

async function save() {
  error.value = ''
<<<<<<< HEAD
=======
  if (!form.value.title.trim()) {
    error.value = 'Title is required.'
    return
  }
  if (!form.value.user) {
    error.value = 'Please select an owner.'
    return
  }
>>>>>>> 56f40c06ec40bbe4af640b5a166b654b0267be48
  const data = {
    title: form.value.title.trim(),
    notes: form.value.notes.trim(),
    is_done: form.value.is_done,
    user: form.value.user,
    assignees: form.value.assignees,
  }
  saving.value = true
  try {
    if (form.value.id) {
      await request('/tasks/' + form.value.id + '/', 'PUT', data)
    } else {
      await request('/tasks/', 'POST', data)
    }
    reset()
    await loadTasks()
<<<<<<< HEAD
  } catch (requestError) {
    error.value = requestError.message || 'Could not save the task'
=======
  } catch {
    error.value = 'Could not save the task. Please try again.'
  } finally {
    saving.value = false
>>>>>>> 56f40c06ec40bbe4af640b5a166b654b0267be48
  }
}

async function toggle(task) {
<<<<<<< HEAD
  error.value = ''
  try {
    await request('/tasks/' + task.id + '/toggle/', 'POST')
    await loadTasks()
  } catch (requestError) {
    error.value = requestError.message || 'Could not update the task'
=======
  try {
    await request('/tasks/' + task.id + '/', 'PATCH', { is_done: !task.is_done })
    await loadTasks()
  } catch {
    error.value = 'Could not update the task.'
>>>>>>> 56f40c06ec40bbe4af640b5a166b654b0267be48
  }
}

async function remove(task) {
  if (!confirm('Delete "' + task.title + '"?')) return
<<<<<<< HEAD
  error.value = ''
  try {
    await request('/tasks/' + task.id + '/', 'DELETE')
    await loadTasks()
  } catch (requestError) {
    error.value = requestError.message || 'Could not delete the task'
=======
  try {
    await request('/tasks/' + task.id + '/', 'DELETE')
    if (form.value.id === task.id) reset()
    await loadTasks()
  } catch {
    error.value = 'Could not delete the task.'
>>>>>>> 56f40c06ec40bbe4af640b5a166b654b0267be48
  }
}

function userName(id) {
  const u = users.value.find((x) => x.id === id)
  return u ? u.username : String(id)
}

onMounted(loadAll)
</script>

<template>
  <div class="page">
    <header class="header">
      <div>
        <p class="eyebrow">Workspace</p>
        <h1>Task List</h1>
        <p class="subtitle">Keep track of what needs to get done.</p>
      </div>
      <div class="stats" aria-label="Task summary">
        <div class="stat">
          <span class="stat-value">{{ tasks.length }}</span>
          <span class="stat-label">Total</span>
        </div>
        <div class="stat">
          <span class="stat-value">{{ doneCount }}</span>
          <span class="stat-label">Done</span>
        </div>
        <div class="stat">
          <span class="stat-value">{{ tasks.length - doneCount }}</span>
          <span class="stat-label">Open</span>
        </div>
      </div>
    </header>

    <p v-if="error" class="alert" role="alert">{{ error }}</p>

    <div class="layout">
      <section class="panel">
        <div class="panel-head">
          <h2>{{ isEditing ? 'Edit task' : 'Add a task' }}</h2>
          <p class="muted">{{ isEditing ? 'Update the details below.' : 'Create a new task for your list.' }}</p>
        </div>

        <form class="form" @submit.prevent="save">
          <label class="field">
            <span>Title <span class="req">*</span></span>
            <input v-model="form.title" type="text" placeholder="What needs to be done?" maxlength="200" />
          </label>

          <label class="field">
            <span>Notes</span>
            <textarea v-model="form.notes" rows="4" placeholder="Add a few details (optional)"></textarea>
          </label>

          <label class="field">
            <span>Owner <span class="req">*</span></span>
            <select v-model="form.user">
              <option disabled value="">Select an owner</option>
              <option v-for="u in users" :key="u.id" :value="u.id">{{ u.username }}</option>
            </select>
          </label>

          <fieldset class="field">
            <span>Assign to</span>
            <div class="chips">
              <label v-for="u in users" :key="u.id" class="chip" :class="{ selected: form.assignees.includes(u.id) }">
                <input v-model="form.assignees" type="checkbox" :value="u.id" />
                <span>{{ u.username }}</span>
              </label>
              <span v-if="!users.length" class="muted">No users available.</span>
            </div>
          </fieldset>

          <label class="check-row">
            <input v-model="form.is_done" type="checkbox" />
            <span>Mark as done</span>
          </label>

          <div class="actions">
            <button type="submit" class="btn primary" :disabled="saving">
              {{ saving ? 'Saving…' : isEditing ? 'Update task' : 'Add task' }}
            </button>
            <button v-if="isEditing" type="button" class="btn ghost" @click="reset">Cancel</button>
          </div>
        </form>
      </section>

      <section class="panel">
        <div class="panel-head row">
          <div>
            <h2>Tasks</h2>
            <p class="muted">{{ tasks.length ? 'Click a checkbox to mark a task done.' : 'Your tasks will appear here.' }}</p>
          </div>
          <button type="button" class="btn ghost small" @click="loadAll" :disabled="loading">
            {{ loading ? 'Loading…' : 'Refresh' }}
          </button>
        </div>

        <div v-if="loading" class="empty">
          <p class="empty-title">Loading tasks…</p>
          <p class="muted">Fetching data from the API.</p>
        </div>

        <div v-else-if="!tasks.length" class="empty">
          <div class="empty-icon" aria-hidden="true">✓</div>
          <p class="empty-title">No tasks yet</p>
          <p class="muted">Add your first task using the form.</p>
        </div>

        <ul v-else class="task-list">
          <li v-for="t in tasks" :key="t.id" class="task" :class="{ 'is-done': t.is_done, 'is-editing': form.id === t.id }">
            <label class="task-check" :title="t.is_done ? 'Mark as not done' : 'Mark as done'">
              <input type="checkbox" :checked="t.is_done" @change="toggle(t)" />
              <span class="sr-only">Mark {{ t.title }} as {{ t.is_done ? 'not done' : 'done' }}</span>
            </label>

            <div class="task-body">
              <div class="task-top">
                <h3 class="task-title">{{ t.title }}</h3>
                <span class="badge" :class="t.is_done ? 'badge-done' : 'badge-open'">
                  {{ t.is_done ? 'Done' : 'Open' }}
                </span>
              </div>
              <p v-if="t.notes" class="task-notes">{{ t.notes }}</p>
              <div class="meta">
                <span class="meta-item"><span class="meta-label">Owner</span> {{ userName(t.user) }}</span>
                <span class="meta-item">
                  <span class="meta-label">Assigned</span>
                  <span v-if="t.assignees && t.assignees.length" class="assignees">
                    <span v-for="id in t.assignees" :key="id" class="pill">{{ userName(id) }}</span>
                  </span>
                  <span v-else class="muted">None</span>
                </span>
              </div>
            </div>

            <div class="task-actions">
              <button type="button" class="btn ghost small" @click="edit(t)">Edit</button>
              <button type="button" class="btn danger small" @click="remove(t)">Delete</button>
            </div>
          </li>
        </ul>
      </section>
    </div>
  </div>
</template>

<style>
:root {
  --bg: #f5f7fb;
  --surface: #ffffff;
  --surface-alt: #fbfcfe;
  --text: #1f2937;
  --muted: #6b7280;
  --border: #e5e7eb;
  --accent: #2563eb;
  --accent-soft: #eff6ff;
  --danger: #dc2626;
  --danger-soft: #fef2f2;
  --success: #16a34a;
  --success-soft: #f0fdf4;
  --radius: 14px;
  --shadow: 0 1px 2px rgba(15, 23, 42, 0.04), 0 6px 16px rgba(15, 23, 42, 0.04);
}

* {
  box-sizing: border-box;
}

body {
  margin: 0;
  font-family: Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
  background: linear-gradient(180deg, #eef3fb 0%, var(--bg) 220px);
  color: var(--text);
  line-height: 1.4;
}

.page {
  max-width: 1180px;
  margin: 0 auto;
  padding: 32px 20px 48px;
}

.header {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 24px;
  margin-bottom: 24px;
  flex-wrap: wrap;
}

.eyebrow {
  margin: 0 0 6px;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--accent);
}

h1 {
  margin: 0;
  font-size: 32px;
  line-height: 1.15;
  letter-spacing: -0.02em;
}

.subtitle {
  margin: 8px 0 0;
  color: var(--muted);
  font-size: 15px;
}

.stats {
  display: flex;
  gap: 12px;
  flex-wrap: wrap;
}

.stat {
  min-width: 88px;
  padding: 14px 16px;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 12px;
  box-shadow: var(--shadow);
}

.stat-value {
  display: block;
  font-size: 22px;
  font-weight: 700;
  color: var(--text);
}

.stat-label {
  display: block;
  margin-top: 2px;
  font-size: 12px;
  color: var(--muted);
  text-transform: uppercase;
  letter-spacing: 0.04em;
}

.alert {
  margin: 0 0 20px;
  padding: 14px 16px;
  border-radius: 10px;
  border: 1px solid #fecaca;
  background: #fef2f2;
  color: #b91c1c;
  font-size: 14px;
}

.layout {
  display: grid;
  grid-template-columns: minmax(0, 380px) minmax(0, 1fr);
  gap: 24px;
  align-items: start;
}

.panel {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  box-shadow: var(--shadow);
  padding: 24px;
  min-width: 0;
}

.panel-head {
  margin-bottom: 20px;
}

.panel-head.row {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 16px;
}

.panel-head h2 {
  margin: 0;
  font-size: 20px;
  line-height: 1.2;
}

.muted {
  color: var(--muted);
}

.panel-head .muted {
  margin: 6px 0 0;
  font-size: 14px;
}

.form {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.field {
  display: flex;
  flex-direction: column;
  gap: 6px;
  margin: 0;
  padding: 0;
  border: 0;
  min-width: 0;
}

.field > span,
.check-row span {
  font-size: 14px;
  font-weight: 600;
  color: #374151;
}

.req {
  color: #dc2626;
}

input[type='text'],
textarea,
select {
  width: 100%;
  padding: 10px 12px;
  font: inherit;
  font-size: 14px;
  color: var(--text);
  background: #fff;
  border: 1px solid #d1d5db;
  border-radius: 10px;
  transition: border-color 0.15s, box-shadow 0.15s;
}

input[type='text']:focus,
textarea:focus,
select:focus {
  outline: none;
  border-color: #93c5fd;
  box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.1);
}

textarea {
  resize: vertical;
  min-height: 96px;
}

.chips {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  padding-top: 4px;
}

.chip {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 8px 12px;
  border: 1px solid #d1d5db;
  border-radius: 999px;
  background: #fff;
  font-size: 14px;
  color: #374151;
  cursor: pointer;
  user-select: none;
}

.chip input {
  margin: 0;
  width: 16px;
  height: 16px;
  accent-color: var(--accent);
}

.chip.selected {
  background: var(--accent-soft);
  border-color: #93c5fd;
  color: #1d4ed8;
}

.check-row {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  font-size: 14px;
  color: #374151;
  cursor: pointer;
  width: fit-content;
}

.check-row input {
  width: 16px;
  height: 16px;
  margin: 0;
  accent-color: var(--accent);
}

.actions {
  display: flex;
  gap: 10px;
  padding-top: 4px;
  flex-wrap: wrap;
}

.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  padding: 10px 16px;
  font: inherit;
  font-size: 14px;
  font-weight: 600;
  border-radius: 10px;
  border: 1px solid transparent;
  cursor: pointer;
  transition: background-color 0.15s, border-color 0.15s, color 0.15s;
  white-space: nowrap;
}

.btn:disabled {
  opacity: 0.65;
  cursor: default;
}

.btn.primary {
  background: var(--accent);
  color: #fff;
}

.btn.primary:hover:not(:disabled) {
  background: #1d4ed8;
}

.btn.ghost {
  background: #fff;
  color: #374151;
  border-color: #d1d5db;
}

.btn.ghost:hover:not(:disabled) {
  background: #f9fafb;
  border-color: #9ca3af;
}

.btn.danger {
  background: var(--danger-soft);
  color: #b91c1c;
  border-color: #fecaca;
}

.btn.danger:hover:not(:disabled) {
  background: #fee2e2;
}

.btn.small {
  padding: 7px 12px;
  font-size: 13px;
}

.empty {
  padding: 40px 20px;
  text-align: center;
  border: 1px dashed #d1d5db;
  border-radius: 12px;
  background: var(--surface-alt);
}

.empty-icon {
  width: 44px;
  height: 44px;
  margin: 0 auto 12px;
  border-radius: 12px;
  background: #ecfdf5;
  color: #16a34a;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 22px;
  font-weight: 700;
}

.empty-title {
  margin: 0;
  font-size: 16px;
  font-weight: 600;
  color: #374151;
}

.empty .muted {
  margin: 6px 0 0;
  font-size: 14px;
}

.task-list {
  list-style: none;
  margin: 0;
  padding: 0;
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.task {
  display: flex;
  gap: 14px;
  padding: 16px;
  border: 1px solid var(--border);
  border-radius: 12px;
  background: #fff;
  align-items: flex-start;
}

.task.is-done {
  background: #fafafa;
}

.task.is-editing {
  border-color: #93c5fd;
  box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.08);
}

.task-check {
  padding-top: 2px;
  flex: 0 0 auto;
}

.task-check input {
  width: 18px;
  height: 18px;
  margin: 0;
  accent-color: var(--accent);
  cursor: pointer;
}

.task-body {
  flex: 1 1 auto;
  min-width: 0;
}

.task-top {
  display: flex;
  align-items: flex-start;
  gap: 10px;
  justify-content: space-between;
}

.task-title {
  margin: 0;
  font-size: 16px;
  font-weight: 600;
  line-height: 1.35;
  color: #111827;
  word-break: break-word;
}

.task.is-done .task-title {
  color: #6b7280;
  text-decoration: line-through;
  text-decoration-color: #9ca3af;
}

.badge {
  flex: 0 0 auto;
  padding: 4px 10px;
  border-radius: 999px;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.01em;
}

.badge-open {
  color: #1d4ed8;
  background: #eff6ff;
}

.badge-done {
  color: #15803d;
  background: #f0fdf4;
}

.task-notes {
  margin: 6px 0 0;
  font-size: 14px;
  color: #4b5563;
  white-space: pre-wrap;
  word-break: break-word;
}

.task.is-done .task-notes {
  color: #9ca3af;
}

.meta {
  display: flex;
  flex-wrap: wrap;
  gap: 6px 16px;
  margin-top: 12px;
  font-size: 13px;
  color: #4b5563;
}

.meta-item {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  flex-wrap: wrap;
  min-width: 0;
}

.meta-label {
  color: #6b7280;
  font-weight: 600;
}

.assignees {
  display: inline-flex;
  flex-wrap: wrap;
  gap: 6px;
}

.pill {
  display: inline-block;
  padding: 2px 8px;
  border-radius: 999px;
  background: #f3f4f6;
  color: #374151;
  font-size: 12px;
  font-weight: 500;
}

.task-actions {
  display: flex;
  gap: 8px;
  flex: 0 0 auto;
  margin-left: auto;
  flex-wrap: wrap;
}

.sr-only {
  position: absolute;
  width: 1px;
  height: 1px;
  padding: 0;
  margin: -1px;
  overflow: hidden;
  clip: rect(1px, 1px, 1px, 1px);
  white-space: nowrap;
  border: 0;
}

@media (max-width: 980px) {
  .layout {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 700px) {
  .page {
    padding: 20px 14px 32px;
  }

  .panel {
    padding: 18px;
  }

  .header {
    flex-direction: column;
    align-items: stretch;
  }

  .stat {
    flex: 1 1 0;
    min-width: 0;
  }

  .task {
    flex-wrap: wrap;
  }

  .task-actions {
    width: 100%;
    margin-left: 32px;
  }

  .task-top {
    flex-direction: column;
    align-items: flex-start;
  }
}
</style>