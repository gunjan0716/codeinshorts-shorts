import { Check, Eye, EyeOff } from 'lucide-react'
import { useState, type InputHTMLAttributes } from 'react'

const wait = (ms: number) => new Promise((done) => setTimeout(done, ms))

// Demo only. A real app checks these on its server, over HTTPS.
export function useLogin() {
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState('')
  const [done, setDone] = useState(false)

  const login = async (ok: boolean) => {
    setBusy(true)
    setError('')
    await wait(900)
    setBusy(false)
    setDone(ok)
    if (!ok) setError('Wrong details. Please try again.')
    return ok
  }
  return { busy, error, done, login }
}

export const isDemoUser = (f: FormData) =>
  f.get('email') === 'demo@app.dev' && f.get('password') === 'Demo@123'

type FieldProps = InputHTMLAttributes<HTMLInputElement> & { label: string }

export function Field({ label, ...input }: FieldProps) {
  const [show, setShow] = useState(false)
  const secret = input.type === 'password'
  return (
    <label className="field">
      <span>{label}</span>
      <input required {...input} type={secret && show ? 'text' : input.type} />
      {secret && (
        <button type="button" aria-label={show ? 'Hide password' : 'Show password'}
          onClick={() => setShow(!show)}>
          {show ? <EyeOff /> : <Eye />}
        </button>
      )}
    </label>
  )
}

export function EmailAndPassword() {
  return (
    <>
      <Field label="Email" name="email" type="email" autoComplete="username" />
      <Field label="Password" name="password" type="password"
        autoComplete="current-password" />
    </>
  )
}

export function Welcome({ theme }: { theme: string }) {
  return (
    <main className={`page ${theme} welcome`} role="status">
      <i><Check /></i>
      <h1>You're in!</h1>
      <p>Login successful</p>
    </main>
  )
}
