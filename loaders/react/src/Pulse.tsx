const css = `
.pulse { display: grid; width: 130px; aspect-ratio: 1; }
.pulse i {
  grid-area: 1 / 1;
  border-radius: 50%;
  background: #34e5a1;
  animation: pulse 1.8s ease-out infinite;
}
@keyframes pulse {
  from { scale: 0.1; opacity: 0.9; }
  to { scale: 1; opacity: 0; }
}`

export const Pulse = () => (
  <>
    <style href="pulse" precedence="low">{css}</style>
    <div className="pulse" role="status" aria-label="Loading">
      {[0, 1, 2].map((n) => (
        <i key={n} style={{ animationDelay: `${n * -0.6}s` }} />
      ))}
    </div>
  </>
)
