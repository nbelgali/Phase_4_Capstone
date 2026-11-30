import { useCallback, useEffect, useState } from 'react'
import type { FormEvent } from 'react'
import './App.css'
import { createItem, deleteItem, listItems, type Item } from './api/items'

function App() {
  const [items, setItems] = useState<Item[]>([])
  const [name, setName] = useState('')
  const [description, setDescription] = useState('')
  const [loading, setLoading] = useState(true)
  const [saving, setSaving] = useState(false)
  const [error, setError] = useState<string | null>(null)

  const loadItems = useCallback(async () => {
    setLoading(true)
    setError(null)
    try {
      setItems(await listItems())
    } catch (requestError) {
      setError(requestError instanceof Error ? requestError.message : 'Could not load items')
    } finally {
      setLoading(false)
    }
  }, [])

  useEffect(() => {
    void loadItems()
  }, [loadItems])

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault()
    setSaving(true)
    setError(null)
    try {
      const created = await createItem({ name: name.trim(), description: description.trim() || undefined })
      setItems((current) => [...current, created])
      setName('')
      setDescription('')
    } catch (requestError) {
      setError(requestError instanceof Error ? requestError.message : 'Could not create item')
    } finally {
      setSaving(false)
    }
  }

  async function handleDelete(itemId: number) {
    setError(null)
    try {
      await deleteItem(itemId)
      setItems((current) => current.filter((item) => item.id !== itemId))
    } catch (requestError) {
      setError(requestError instanceof Error ? requestError.message : 'Could not delete item')
    }
  }

  return (
    <main className="app-shell">
      <header className="topbar">
        <div>
          <p className="eyebrow">FastAPI + React</p>
          <h1>Inventory</h1>
        </div>
        <button className="health-button" type="button" onClick={() => void loadItems()}>
          Refresh
        </button>
      </header>

      <section className="workspace">
        <aside className="create-panel">
          <h2>Add item</h2>
          <form onSubmit={handleSubmit}>
            <label>
              Name
              <input value={name} onChange={(event) => setName(event.target.value)} required maxLength={100} />
            </label>
            <label>
              Description
              <textarea value={description} onChange={(event) => setDescription(event.target.value)} maxLength={500} />
            </label>
            <button className="primary-button" type="submit" disabled={saving || !name.trim()}>
              {saving ? 'Adding...' : 'Add item'}
            </button>
          </form>
        </aside>

        <section className="items-panel">
          <div className="section-heading">
            <h2>Items</h2>
            <span>{items.length} total</span>
          </div>
          {error && <div className="error-state" role="alert">{error}</div>}
          {loading ? (
            <p className="empty-state">Loading items...</p>
          ) : items.length === 0 ? (
            <p className="empty-state">No items yet. Add the first one.</p>
          ) : (
            <div className="item-list">
              {items.map((item) => (
                <article className="item-row" key={item.id}>
                  <div>
                    <h3>{item.name}</h3>
                    <p>{item.description || 'No description'}</p>
                  </div>
                  <button className="delete-button" type="button" onClick={() => void handleDelete(item.id)}>
                    Delete
                  </button>
                </article>
              ))}
            </div>
          )}
        </section>
      </section>
    </main>
  )
}

export default App
