import type { FormEvent } from 'react'
import { EmailAndPassword, isDemoUser, useLogin, Welcome } from './shared'

export function Neon() {
  const { busy, error, done, login } = useLogin()
  const submit = (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault()
    login(isDemoUser(new FormData(e.currentTarget)))
  }

  if (done) return <Welcome theme="neon" />
  return (
    <main className="page neon">
      <form className="neon-card" onSubmit={submit}>
        <small>PLAYER LOGIN</small>
        <h1>Ready to play?</h1>
        <EmailAndPassword />
        <p className="error" role="alert">{error}</p>
        <button className="cta" disabled={busy}>
          {busy ? 'Loading...' : 'Enter'}
        </button>
      </form>
    </main>
  )
}
