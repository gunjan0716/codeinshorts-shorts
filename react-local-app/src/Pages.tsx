import { useState, type FormEvent } from 'react'
import { categories, type Business } from './data'
import { useStore } from './store'
import { BusinessRow } from './ui'

export function Saved({ onOpen }: { onOpen: (id: string) => void }) {
  const { saved, businesses } = useStore().state
  const list = businesses.filter((b) => saved.includes(b.id))
  return (
    <>
      <h1>Saved</h1>
      <div className="group">
        {list.map((b) => <BusinessRow key={b.id} b={b} onOpen={() => onOpen(b.id)} />)}
        {list.length === 0 && <p className="empty">Tap the heart on a business to save it.</p>}
      </div>
    </>
  )
}

export function Activity() {
  const { state, dispatch } = useStore()
  const [view, setView] = useState<'me' | 'owner'>('me')
  const name = (id: string) => state.businesses.find((b) => b.id === id)?.name
  return (
    <>
      <h1>Activity</h1>
      <div className="segment">
        <button aria-pressed={view === 'me'} onClick={() => setView('me')}>My requests</button>
        <button aria-pressed={view === 'owner'} onClick={() => setView('owner')}>Owner view</button>
      </div>
      <div className="group">
        {state.leads.map((l) => (
          <div className="lead" key={l.id}>
            <span className="grow">
              <b>{view === 'me' ? name(l.businessId) : l.name}</b>
              <small>{l.need}</small>
            </span>
            {view === 'owner' && l.status === 'Sent'
              ? <button className="small"
                  onClick={() => dispatch({ type: 'accept', id: l.id })}>Accept</button>
              : <i className={l.status === 'Accepted' ? 'open' : 'wait'}>{l.status}</i>}
          </div>
        ))}
        {state.leads.length === 0 && <p className="empty">No requests yet.</p>}
      </div>
    </>
  )
}

export function AddBusiness({ onAdded }: { onAdded: (id: string) => void }) {
  const { dispatch } = useStore()
  const submit = (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault()
    const form = new FormData(e.currentTarget)
    const get = (k: string) => String(form.get(k)).trim()
    const business: Business = {
      id: crypto.randomUUID(),
      name: get('name'), category: get('category'), area: get('area'),
      about: get('about'), from: Number(get('from')),
      km: 0.5, opens: 9, closes: 21, reviews: [],
    }
    dispatch({ type: 'add', business })
    onAdded(business.id)
  }
  return (
    <>
      <h1>List your business</h1>
      <form onSubmit={submit}>
        <input name="name" placeholder="Business name" aria-label="Business name" required />
        <select name="category" aria-label="Category">{categories.map((c) => <option key={c.id} value={c.id}>{c.name}</option>)}</select>
        <input name="area" placeholder="Area" aria-label="Area" required />
        <input name="from" type="number" min="1" placeholder="Starting price (₹)" aria-label="Starting price" required />
        <input name="about" placeholder="What do you offer?" aria-label="What do you offer?" required />
        <button className="primary">Publish for free</button>
      </form>
    </>
  )
}
