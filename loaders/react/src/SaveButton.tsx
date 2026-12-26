import { useState } from 'react'
import { Ring } from './Ring'

const css = `
.save {
  width: 220px;
  height: 60px;
  display: grid;
  place-items: center;
  border: 0;
  border-radius: 30px;
  background: #34e5a1;
  color: #06251a;
  font: 700 20px sans-serif;
  white-space: nowrap;
  transition: width 0.3s;
}
.save.busy { width: 60px; background: #232c4d; }
.save .ring { width: 34px; }`

export function SaveButton({ onSave }: { onSave: () => Promise<void> }) {
  const [step, setStep] = useState<'idle' | 'busy' | 'done'>('idle')

  const save = async () => {
    setStep('busy')
    await onSave()
    setStep('done')
  }

  return (
    <button className={`save ${step}`} disabled={step !== 'idle'} onClick={save}>
      <style href="save" precedence="low">{css}</style>
      {step === 'idle' && 'Save'}
      {step === 'busy' && <Ring />}
      {step === 'done' && '✓ Saved'}
    </button>
  )
}
