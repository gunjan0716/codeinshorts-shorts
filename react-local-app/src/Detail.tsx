import { ChevronLeft, Heart, MapPin, MessageCircle, Phone, Star } from 'lucide-react'
import { useState, type FormEvent } from 'react'
import { hour, isOpen, rating, type Business } from './data'
import { useStore } from './store'
import { Sheet, Tile } from './ui'

export function Detail({ b, onBack }: { b: Business; onBack: () => void }) {
  const { state, dispatch } = useStore()
  const [sheet, setSheet] = useState<'quote' | 'review' | null>(null)
  const [note, setNote] = useState('')
  const saved = state.saved.includes(b.id)
  const demo = (what: string) => setNote(`${what} is turned off in this demo`)

  return (
    <>
      <nav className="bar">
        <button className="link" onClick={onBack}><ChevronLeft size={22} />Back</button>
        <button className="link" aria-label="Save" aria-pressed={saved} onClick={() => dispatch({ type: 'save', id: b.id })}>
          <Heart size={24} fill={saved ? '#ff2d55' : 'none'} color={saved ? '#ff2d55' : 'currentColor'} />
        </button>
      </nav>

      <div className="hero"><Tile category={b.category} size={92} />
        <h1>{b.name}</h1>
        <p><Star size={16} className="star" /> {rating(b) ? rating(b).toFixed(1) : 'New'} ({b.reviews.length}) · {b.area}, {b.km} km</p>
        <p className={isOpen(b) ? 'open' : 'closed'}>{isOpen(b) ? 'Open now' : 'Closed'} · {hour(b.opens)} to {hour(b.closes)}</p>
      </div>

      <div className="actions">
        <button onClick={() => demo('Calling')}><Phone />Call</button>
        <button onClick={() => demo('Chat')}><MessageCircle />Chat</button>
        <button onClick={() => demo('Maps')}><MapPin />Map</button>
      </div>
      {note && <p className="note" role="status">{note}</p>}

      <div className="group pad">
        <p>{b.about}</p>
        <p>Starts from <b>₹{b.from}</b></p>
      </div>
      <button className="primary" onClick={() => setSheet('quote')}>
        Get best price
      </button>

      <h2>Reviews <button className="link" onClick={() => setSheet('review')}>Write one</button></h2>
      <div className="group">
        {b.reviews.map((r, i) => (
          <div className="review" key={b.reviews.length - i}>
            <b>{r.name}</b><span className="star">{'★'.repeat(r.stars)}</span><p>{r.text}</p>
          </div>
        ))}
        {b.reviews.length === 0 && <p className="empty">No reviews yet. Be the first.</p>}
      </div>

      {sheet === 'quote' && <Quote b={b} onClose={() => setSheet(null)} />}
      {sheet === 'review' && <WriteReview b={b} onClose={() => setSheet(null)} />}
    </>
  )
}

function Quote({ b, onClose }: { b: Business; onClose: () => void }) {
  const { dispatch } = useStore()
  const [sent, setSent] = useState(false)
  const submit = (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault()
    const form = new FormData(e.currentTarget)
    const get = (k: string) => String(form.get(k)).trim()
    dispatch({ type: 'lead', lead: {
      businessId: b.id, name: get('name'), phone: get('phone'), need: get('need'),
    } })
    setSent(true)
  }
  if (sent) return (
    <Sheet title="Request sent" onClose={onClose}>
      <p className="done">✓</p><p className="center">{b.name} will reply soon. See it in Activity.</p>
      <button className="primary" onClick={onClose}>Done</button>
    </Sheet>
  )
  return (
    <Sheet title="Get best price" onClose={onClose}>
      <form onSubmit={submit}>
        <input name="name" placeholder="Your name" aria-label="Your name" required />
        <input name="phone" placeholder="10-digit mobile" aria-label="Mobile" inputMode="numeric" pattern="[6-9][0-9]{9}" title="Enter a 10-digit mobile number" required />
        <input name="need" placeholder="What do you need?" aria-label="What do you need?" required />
        <button className="primary">Send request</button>
      </form>
    </Sheet>
  )
}

function WriteReview({ b, onClose }: { b: Business; onClose: () => void }) {
  const { dispatch } = useStore()
  const [stars, setStars] = useState(5)
  const submit = (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault()
    const text = String(new FormData(e.currentTarget).get('text')).trim()
    dispatch({
      type: 'review', id: b.id, review: { name: 'You', stars, text },
    })
    onClose()
  }
  return (
    <Sheet title="Write a review" onClose={onClose}>
      <form onSubmit={submit}>
        <div className="stars">
          {[1, 2, 3, 4, 5].map((n) => (
            <button type="button" key={n} aria-label={`${n} stars`} onClick={() => setStars(n)}>{n <= stars ? '★' : '☆'}</button>
          ))}
        </div>
        <input name="text" placeholder="How was it?" aria-label="How was it?" required />
        <button className="primary">Post review</button>
      </form>
    </Sheet>
  )
}
