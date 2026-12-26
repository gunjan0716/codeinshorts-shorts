import { MessageSquareText } from 'lucide-react'
import { useState, type FormEvent } from 'react'
import { useLogin, Welcome } from './shared'

export function Otp() {
  const { busy, error, done, login } = useLogin()
  const [phone, setPhone] = useState('')
  const [sent, setSent] = useState(false)
  const [code, setCode] = useState('')

  const send = (e: FormEvent) => {
    e.preventDefault()
    setSent(true)
  }
  const type = async (value: string) => {
    const digits = value.replace(/\D/g, '').slice(0, 4)
    setCode(digits)
    if (digits.length === 4 && !(await login(digits === '4321'))) setCode('')
  }

  if (done) return <Welcome theme="otp" />
  return (
    <main className="page otp">
      <i className="badge"><MessageSquareText /></i>
      {!sent ? (
        <form onSubmit={send}>
          <h1>What's your number?</h1>
          <p>We'll text you a 4-digit code</p>
          <label className="phone">
            <span>+91</span>
            <input type="tel" autoComplete="tel-national" pattern="[6-9][0-9]{9}"
              aria-label="Mobile number" placeholder="98765 43210" required
              value={phone} onChange={(e) => setPhone(e.target.value)} />
          </label>
          <button className="cta">Send code</button>
        </form>
      ) : (
        <section>
          <h1>Enter the code</h1>
          <p>Sent to +91 {phone}</p>
          <label className="boxes">
            <input inputMode="numeric" autoComplete="one-time-code" autoFocus
              aria-label="4-digit code" disabled={busy}
              value={code} onChange={(e) => type(e.target.value)} />
            {[0, 1, 2, 3].map((i) => (
              <b key={i} className={i === code.length ? 'on' : ''}>{code[i]}</b>
            ))}
          </label>
          <p className="error" role="alert">{busy ? 'Checking...' : error}</p>
        </section>
      )}
    </main>
  )
}
