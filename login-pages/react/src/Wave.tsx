import { Fingerprint } from 'lucide-react'
import type { FormEvent } from 'react'
import { EmailAndPassword, isDemoUser, useLogin, Welcome } from './shared'

export function Wave() {
  const { busy, error, done, login } = useLogin()
  const submit = (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault()
    login(isDemoUser(new FormData(e.currentTarget)))
  }
  // Real app: navigator.credentials.get({ publicKey }) with a server challenge
  const passkey = () => login(true)

  if (done) return <Welcome theme="wave" />
  return (
    <main className="page wave">
      <header>
        <h1>Hello!</h1>
        <p>Good to see you again</p>
      </header>
      <form onSubmit={submit}>
        <button type="button" className="passkey" onClick={passkey}>
          <Fingerprint /> Log in with a passkey
        </button>
        <p className="or">or use your password</p>
        <EmailAndPassword />
        <p className="error" role="alert">{error}</p>
        <button className="cta" disabled={busy}>
          {busy ? 'Checking...' : 'Log in'}
        </button>
      </form>
    </main>
  )
}
