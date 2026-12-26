import { createContext, useContext, useEffect, useReducer, type Dispatch, type ReactNode } from 'react'
import { seed, type Business, type Review } from './data'

export type Lead = { id: number; businessId: string; name: string; phone: string; need: string; status: 'Sent' | 'Accepted' }
type State = { businesses: Business[]; saved: string[]; leads: Lead[] }
type Action =
  | { type: 'save'; id: string }
  | { type: 'review'; id: string; review: Review }
  | { type: 'lead'; lead: Omit<Lead, 'id' | 'status'> }
  | { type: 'accept'; id: number }
  | { type: 'add'; business: Business }

export function reducer(s: State, a: Action): State {
  switch (a.type) {
    case 'save': {
      const on = s.saved.includes(a.id)
      return { ...s, saved: on ? s.saved.filter((x) => x !== a.id) : [a.id, ...s.saved] }
    }
    case 'review':
      return { ...s, businesses: s.businesses.map((b) =>
        b.id === a.id ? { ...b, reviews: [a.review, ...b.reviews] } : b) }
    case 'lead':
      return { ...s, leads: [
        { ...a.lead, id: s.leads.length + 1, status: 'Sent' }, ...s.leads] }
    case 'accept':
      return { ...s, leads: s.leads.map((l) =>
        l.id === a.id ? { ...l, status: 'Accepted' } : l) }
    case 'add':
      return { ...s, businesses: [a.business, ...s.businesses] }
  }
}

const KEY = 'aaspaas-v1'
const first: State = { businesses: seed, saved: [], leads: [] }

function load(): State {
  try {
    return JSON.parse(localStorage.getItem(KEY) ?? '') as State
  } catch {
    return first
  }
}

type Value = { state: State; dispatch: Dispatch<Action> }
const Store = createContext<Value | null>(null)

export function StoreProvider({ children }: { children: ReactNode }) {
  const [state, dispatch] = useReducer(reducer, null, load)
  useEffect(() => {
    try {
      localStorage.setItem(KEY, JSON.stringify(state))
    } catch {
      // Storage full or blocked: the app still works.
    }
  }, [state])
  return <Store.Provider value={{ state, dispatch }}>{children}</Store.Provider>
}

export const useStore = () => useContext(Store)!
