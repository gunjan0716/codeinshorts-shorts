import type { FormEvent } from 'react'
import { EmailAndPassword, isDemoUser, useLogin, Welcome } from './shared'

export function Glass() {
  const { busy, error, done, login } = useLogin()
  const submit = (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault()
    login(isDemoUser(new FormData(e.currentTarget)))
  }

  if (done) return <Welcome theme="glass" />
  return (
    <main className="page glass">
      <i className="blob pink" />
      <i className="blob blue" />
      <form className="glass-card" onSubmit={submit}>
        <h1>Welcome back</h1>
        <p>Log in to continue</p>
        <EmailAndPassword />
        <p className="error" role="alert">{error}</p>
        <button className="cta" disabled={busy}>
          {busy ? 'Checking...' : 'Log in'}
        </button>
      </form>
    </main>
  )
}
