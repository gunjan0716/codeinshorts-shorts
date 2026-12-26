import { StrictMode, useEffect, useState, type ReactNode } from 'react'
import { createRoot } from 'react-dom/client'
import { Bars } from './Bars'
import { Dots } from './Dots'
import { Flip } from './Flip'
import { Progress } from './Progress'
import { Pulse } from './Pulse'
import { Ring } from './Ring'
import { SaveButton } from './SaveButton'
import { Skeleton } from './Skeleton'
import './page.css'

// A pretend upload, so the ring has a number to show.
function FakeUpload() {
  const [value, setValue] = useState(0)
  useEffect(() => {
    const id = setInterval(() => setValue((v) => (v + 1) % 101), 60)
    return () => clearInterval(id)
  }, [])
  return <Progress value={value} />
}
const fakeSave = () => new Promise<void>((done) => setTimeout(done, 1500))

const loaders: Record<string, [name: string, use: string, view: ReactNode]> = {
  ring: ['Gradient ring', 'Page loads', <Ring />],
  dots: ['Bouncing dots', 'Chat and typing', <Dots />],
  bars: ['Music bars', 'Audio and voice', <Bars />],
  skeleton: ['Skeleton', 'Lists and cards', <Skeleton />],
  pulse: ['Pulse', 'Search and location', <Pulse />],
  flip: ['3D flip', 'Splash screens', <Flip />],
  progress: ['Progress ring', 'Uploads and downloads', <FakeUpload />],
  button: ['Loading button', 'Forms and payments', <SaveButton onSave={fakeSave} />],
}

function App() {
  const [hash, setHash] = useState(location.hash.slice(1))
  useEffect(() => {
    const change = () => setHash(location.hash.slice(1))
    addEventListener('hashchange', change)
    return () => removeEventListener('hashchange', change)
  }, [])

  const one = loaders[hash]
  if (one) return (
    <main className="one">
      <h1>{one[0]}</h1>
      {one[2]}
      <p>Good for: {one[1]}</p>
    </main>
  )
  return (
    <main className="all">
      {Object.entries(loaders).map(([id, [name, , view]]) => (
        <section key={id}><div>{view}</div><a href={`#${id}`}>{name}</a></section>
      ))}
    </main>
  )
}

createRoot(document.getElementById('root')!).render(<StrictMode><App /></StrictMode>)
