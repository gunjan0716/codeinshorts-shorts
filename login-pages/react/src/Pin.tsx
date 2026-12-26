import { Delete } from 'lucide-react'
import { useState } from 'react'
import { useLogin, Welcome } from './shared'

const keys = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '', '0', 'del']

export function Pin() {
  const { busy, error, done, login } = useLogin()
  const [pin, setPin] = useState('')

  const press = async (key: string) => {
    if (busy) return
    if (key === 'del') return setPin(pin.slice(0, -1))
    const next = pin + key
    setPin(next)
    if (next.length === 4 && !(await login(next === '2580'))) setPin('')
  }

  if (done) return <Welcome theme="pin" />
  return (
    <main className="page pin">
      <i className="avatar">AS</i>
      <h1>Hi, Asha</h1>
      <p role="alert">{busy ? 'Checking...' : error || 'Enter your PIN'}</p>
      <div className={error ? 'dots shake' : 'dots'}
        role="img" aria-label={`${pin.length} of 4 digits entered`}>
        {[0, 1, 2, 3].map((i) => <i key={i} className={i < pin.length ? 'on' : ''} />)}
      </div>
      <div className="keypad">
        {keys.map((k, i) => k === '' ? <span key={i} /> : (
          <button key={k} onClick={() => press(k)}
            aria-label={k === 'del' ? 'Delete' : k}>
            {k === 'del' ? <Delete /> : k}
          </button>
        ))}
      </div>
    </main>
  )
}
