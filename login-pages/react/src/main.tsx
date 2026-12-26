import { StrictMode, useEffect, useState } from 'react'
import { createRoot } from 'react-dom/client'
import { Glass } from './Glass'
import { Neon } from './Neon'
import { Otp } from './Otp'
import { Pin } from './Pin'
import { Wave } from './Wave'
import './styles.css'

const pages = { glass: Glass, otp: Otp, neon: Neon, pin: Pin, wave: Wave }
const names = { glass: 'Glass', otp: 'Phone + OTP', neon: 'Neon', pin: 'PIN keypad', wave: 'Wave + passkey' }
type Name = keyof typeof pages

function App() {
  const [hash, setHash] = useState(location.hash.slice(1))
  useEffect(() => {
    const change = () => setHash(location.hash.slice(1))
    addEventListener('hashchange', change)
    return () => removeEventListener('hashchange', change)
  }, [])

  const Page = pages[hash as Name]
  if (Page) return <Page key={hash} />
  return (
    <main className="page home">
      <h1>5 smart login pages</h1>
      <p>Demo login: demo@app.dev, Demo@123<br />OTP: 4321. PIN: 2580</p>
      {(Object.keys(pages) as Name[]).map((n) => <a key={n} className={n} href={`#${n}`}>{names[n]}</a>)}
    </main>
  )
}

createRoot(document.getElementById('root')!).render(<StrictMode><App /></StrictMode>)
