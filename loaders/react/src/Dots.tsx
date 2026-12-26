const css = `
.dots { display: flex; gap: 14px; }
.dots i {
  width: 24px;
  height: 24px;
  border-radius: 50%;
  background: #ff5fa2;
  animation: dots 1.2s ease-in-out infinite;
}
@keyframes dots {
  0%, 60%, 100% { translate: 0 0; }
  30% { translate: 0 -36px; }
}`

export const Dots = () => (
  <>
    <style href="dots" precedence="low">{css}</style>
    <div className="dots" role="status" aria-label="Loading">
      {[0, 1, 2].map((n) => (
        <i key={n} style={{ animationDelay: `${n * 0.15 - 1.2}s` }} />
      ))}
    </div>
  </>
)
