const css = `
.ring {
  width: 120px;
  aspect-ratio: 1;
  border-radius: 50%;
  background: conic-gradient(#0000 10%, #22e6ff);
  mask: radial-gradient(closest-side, #0000 81%, #000 83%);
  animation: ring 1s linear infinite;
}
@keyframes ring {
  to { rotate: 1turn; }
}`

export const Ring = () => (
  <>
    <style href="ring" precedence="low">{css}</style>
    <div className="ring" role="status" aria-label="Loading" />
  </>
)
