const css = `
.flip {
  width: 80px;
  aspect-ratio: 1;
  border-radius: 16px;
  background: linear-gradient(90deg, #a78bfa, #5b21d6);
  animation: flip 1.5s ease-in-out infinite;
}
@keyframes flip {
  0% { transform: perspective(200px) rotateX(0) rotateY(0); }
  50% { transform: perspective(200px) rotateX(180deg) rotateY(0); }
  100% { transform: perspective(200px) rotateX(180deg) rotateY(180deg); }
}`

export const Flip = () => (
  <>
    <style href="flip" precedence="low">{css}</style>
    <div className="flip" role="status" aria-label="Loading" />
  </>
)
