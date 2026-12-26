const css = `
.bars { display: flex; gap: 10px; }
.bars i {
  width: 14px;
  height: 90px;
  border-radius: 7px;
  background: linear-gradient(#ffd166, #ff7a3d);
  animation: bars 1s ease-in-out infinite;
}
@keyframes bars {
  50% { scale: 1 0.3; }
}`

export const Bars = () => (
  <>
    <style href="bars" precedence="low">{css}</style>
    <div className="bars" role="status" aria-label="Loading">
      {[0, 1, 2, 3, 4].map((n) => (
        <i key={n} style={{ animationDelay: `${n * 0.12 - 1}s` }} />
      ))}
    </div>
  </>
)
