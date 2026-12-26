import { ChevronRight, Star } from 'lucide-react'
import { useEffect, type ReactNode } from 'react'
import { categories, isOpen, rating, type Business } from './data'

export function Tile({ category, size = 56 }: { category: string; size?: number }) {
  const c = categories.find((x) => x.id === category)!
  return (
    <span className="tile" style={{ width: size, height: size, background: c.color }}>
      <c.icon size={size * 0.5} />
    </span>
  )
}

export function BusinessRow({ b, onOpen }: { b: Business; onOpen: () => void }) {
  return (
    <button className="row" onClick={onOpen}>
      <Tile category={b.category} />
      <span className="grow">
        <b>{b.name}</b>
        <small>{b.area} · {b.km} km · from ₹{b.from}</small>
        <small>
          <Star size={13} className="star" /> {rating(b) ? rating(b).toFixed(1) : 'New'}
          <i className={isOpen(b) ? 'open' : 'closed'}>{isOpen(b) ? 'Open now' : 'Closed'}</i>
        </small>
      </span>
      <ChevronRight size={18} className="chev" />
    </button>
  )
}

export function Sheet({ title, onClose, children }: { title: string; onClose: () => void; children: ReactNode }) {
  useEffect(() => {
    const esc = (e: KeyboardEvent) => e.key === 'Escape' && onClose()
    window.addEventListener('keydown', esc)
    return () => window.removeEventListener('keydown', esc)
  }, [onClose])
  return (
    <div className="backdrop" onClick={onClose}>
      <div className="sheet" role="dialog" aria-modal="true" aria-label={title} onClick={(e) => e.stopPropagation()}>
        <header><b>{title}</b><button className="link" onClick={onClose}>Cancel</button></header>
        {children}
      </div>
    </div>
  )
}
