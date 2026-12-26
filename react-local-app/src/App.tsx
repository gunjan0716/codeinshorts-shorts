import { ClipboardList, Heart, Plus, Search as SearchIcon } from 'lucide-react'
import { useEffect, useRef, useState } from 'react'
import { Detail } from './Detail'
import { Activity, AddBusiness, Saved } from './Pages'
import { Search } from './Search'
import { useStore } from './store'

const tabs = [
  { id: 'search', name: 'Search', icon: SearchIcon },
  { id: 'saved', name: 'Saved', icon: Heart },
  { id: 'activity', name: 'Activity', icon: ClipboardList },
  { id: 'add', name: 'Add', icon: Plus },
] as const

export function App() {
  const { businesses } = useStore().state
  const [tab, setTab] = useState<(typeof tabs)[number]['id']>('search')
  const [openId, setOpenId] = useState<string | null>(null)
  const page = useRef<HTMLElement>(null)
  const open = businesses.find((b) => b.id === openId)

  useEffect(() => { page.current?.scrollTo(0, 0) }, [tab, openId])

  return (
    <div className="app">
      <nav className="tabs">
        {tabs.map((t) => (
          <button key={t.id} aria-current={tab === t.id ? 'page' : undefined}
            onClick={() => { setTab(t.id); setOpenId(null) }}>
            <t.icon size={24} /><span>{t.name}</span>
          </button>
        ))}
      </nav>
      <main ref={page}>
        <div hidden={tab !== 'search' || !!open}><Search onOpen={setOpenId} /></div>
        {open && <Detail key={open.id} b={open} onBack={() => setOpenId(null)} />}
        {!open && tab === 'saved' && <Saved onOpen={setOpenId} />}
        {!open && tab === 'activity' && <Activity />}
        {!open && tab === 'add' && <AddBusiness onAdded={setOpenId} />}
      </main>
    </div>
  )
}
