import { Search as Icon } from 'lucide-react'
import { useMemo, useState } from 'react'
import { categories, search, type Filters } from './data'
import { useStore } from './store'
import { BusinessRow, Tile } from './ui'

const none: Filters = { query: '', category: '', open: false, top: false, sort: 'near' }

export function Search({ onOpen }: { onOpen: (id: string) => void }) {
  const { businesses } = useStore().state
  const [f, setF] = useState(none)
  const set = (patch: Partial<Filters>) => setF((old) => ({ ...old, ...patch }))
  const results = useMemo(() => search(businesses, f), [businesses, f])

  return (
    <>
      <h1>AasPaas</h1>
      <label className="search">
        <Icon size={18} />
        <input placeholder="Search plumber, food, area..." aria-label="Search"
          value={f.query} onChange={(e) => set({ query: e.target.value })} />
      </label>

      <div className="cats">
        {categories.map((c) => (
          <button key={c.id} aria-pressed={f.category === c.id}
            onClick={() => set({ category: f.category === c.id ? '' : c.id })}>
            <Tile category={c.id} />
            <small>{c.name}</small>
          </button>
        ))}
      </div>

      <div className="chips">
        <button aria-pressed={f.open} onClick={() => set({ open: !f.open })}>Open now</button>
        <button aria-pressed={f.top} onClick={() => set({ top: !f.top })}>Rated 4.5+</button>
        <button onClick={() => set({ sort: f.sort === 'near' ? 'rating' : 'near' })}>
          Sort: {f.sort === 'near' ? 'Nearest' : 'Top rated'}
        </button>
      </div>

      <h2>{results.length} {results.length === 1 ? 'place' : 'places'} near you</h2>
      <div className="group">
        {results.map((b) => <BusinessRow key={b.id} b={b} onOpen={() => onOpen(b.id)} />)}
        {results.length === 0 && (
          <p className="empty">Nothing found. <button className="link" onClick={() => setF(none)}>Clear filters</button></p>
        )}
      </div>
    </>
  )
}
