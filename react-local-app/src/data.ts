import { AirVent, BookOpen, Dumbbell, Hammer, Scissors, Stethoscope, Utensils, Zap } from 'lucide-react'

export const categories = [
  { id: 'electrician', name: 'Electrician', icon: Zap, color: '#ff9500' },
  { id: 'plumber', name: 'Plumber', icon: Hammer, color: '#007aff' },
  { id: 'ac', name: 'AC repair', icon: AirVent, color: '#32ade6' },
  { id: 'food', name: 'Food', icon: Utensils, color: '#ff3b30' },
  { id: 'doctor', name: 'Doctor', icon: Stethoscope, color: '#34c759' },
  { id: 'salon', name: 'Salon', icon: Scissors, color: '#ff2d55' },
  { id: 'gym', name: 'Gym', icon: Dumbbell, color: '#5856d6' },
  { id: 'tutor', name: 'Tutor', icon: BookOpen, color: '#a2845e' },
]

export type Review = { name: string; stars: number; text: string }
export type Business = {
  id: string; name: string; category: string; area: string
  km: number; opens: number; closes: number; from: number
  about: string; reviews: Review[]
}

const r = (name: string, stars: number, text: string): Review => ({ name, stars, text })

// Every business, person and review here is made up for the demo.
export const seed: Business[] = [
  { id: 'spark', name: 'Spark Electric Works', category: 'electrician', area: 'Malviya Nagar', km: 1.2, opens: 9, closes: 21, from: 199, about: 'Wiring, fans, switchboards and inverter setup.', reviews: [r('Asha', 5, 'Fixed our fuse in 20 minutes.'), r('Ravi', 4, 'Good work, came a bit late.')] },
  { id: 'volt', name: 'Volt Brothers', category: 'electrician', area: 'Vaishali Nagar', km: 3.4, opens: 8, closes: 20, from: 149, about: 'Home and shop electrical repairs.', reviews: [r('Meera', 4, 'Fair price.')] },
  { id: 'glow', name: 'Glow Lights and Repair', category: 'electrician', area: 'C-Scheme', km: 5.1, opens: 18, closes: 23, from: 249, about: 'Evening visits and party lighting.', reviews: [r('Kabir', 3, 'Okay service.')] },
  { id: 'pipe', name: 'PipeRight Plumbing', category: 'plumber', area: 'Malviya Nagar', km: 0.8, opens: 8, closes: 20, from: 179, about: 'Leaks, taps, tanks and bathroom fitting.', reviews: [r('Sara', 5, 'Leak is gone. Very neat work.')] },
  { id: 'aqua', name: 'Aqua Fix', category: 'plumber', area: 'Mansarovar', km: 4.2, opens: 9, closes: 19, from: 149, about: 'Plumbing for homes and offices.', reviews: [r('Rohan', 4, 'Quick reply on chat.')] },
  { id: 'cool', name: 'CoolBreeze AC Care', category: 'ac', area: 'Raja Park', km: 2.3, opens: 9, closes: 21, from: 399, about: 'AC service, gas refill and installation.', reviews: [r('Asha', 5, 'Cooling is like new.'), r('Dev', 5, 'Clear bill, no surprise.')] },
  { id: 'thali', name: 'Thali Junction', category: 'food', area: 'C-Scheme', km: 1.9, opens: 11, closes: 23, from: 220, about: 'Rajasthani thali, dal baati and sweets.', reviews: [r('Ravi', 5, 'Best baati nearby.')] },
  { id: 'care', name: 'CarePoint Clinic', category: 'doctor', area: 'Raja Park', km: 2.7, opens: 10, closes: 18, from: 300, about: 'Family doctor with same-day visits.', reviews: [r('Meera', 5, 'Listens patiently.')] },
  { id: 'trim', name: 'Trim and Tonic', category: 'salon', area: 'Vaishali Nagar', km: 3.1, opens: 10, closes: 21, from: 250, about: 'Haircut, colour and grooming.', reviews: [r('Kabir', 4, 'Nice haircut.')] },
  { id: 'iron', name: 'Iron Yard Gym', category: 'gym', area: 'Mansarovar', km: 4.8, opens: 5, closes: 22, from: 999, about: 'Weights, cardio and personal training.', reviews: [r('Dev', 4, 'Clean and never too crowded.')] },
  { id: 'maths', name: 'Maths with Neha', category: 'tutor', area: 'Malviya Nagar', km: 1.5, opens: 15, closes: 20, from: 500, about: 'Class 6 to 12 maths, home or online.', reviews: [r('Sara', 5, 'My son enjoys maths now.')] },
]

export const rating = (b: Business) =>
  b.reviews.length ? b.reviews.reduce((sum, x) => sum + x.stars, 0) / b.reviews.length : 0

export const isOpen = (b: Business, now = new Date()) =>
  now.getHours() >= b.opens && now.getHours() < b.closes

export const hour = (h: number) => `${h % 12 || 12} ${h < 12 ? 'AM' : 'PM'}`

export type Filters = { query: string; category: string; open: boolean; top: boolean; sort: 'near' | 'rating' }

export function search(all: Business[], f: Filters) {
  const words = f.query.toLowerCase().split(/\s+/).filter(Boolean)
  return all
    .filter((b) => !f.category || b.category === f.category)
    .filter((b) => {
      const text = `${b.name} ${b.category} ${b.area} ${b.about}`.toLowerCase()
      return words.every((w) => text.includes(w))
    })
    .filter((b) => !f.open || isOpen(b))
    .filter((b) => !f.top || rating(b) >= 4.5)
    .sort((a, b) => (f.sort === 'near' ? a.km - b.km : rating(b) - rating(a)))
}
