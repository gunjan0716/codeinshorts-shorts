const css = `
.skeleton {
  width: 270px;
  display: grid;
  gap: 14px;
  mask: linear-gradient(100deg, #000 40%, #0005 50%, #000 60%);
  mask-size: 300%;
  animation: skeleton 1.5s linear infinite;
}
.skeleton i { height: 16px; border-radius: 8px; background: #3a4670; }
.skeleton i:first-child { height: 80px; }
.skeleton i:last-child { width: 60%; }
@keyframes skeleton {
  from { mask-position: 100%; }
  to { mask-position: 0%; }
}`

export const Skeleton = () => (
  <>
    <style href="skeleton" precedence="low">{css}</style>
    <div className="skeleton" role="status" aria-label="Loading">
      <i /><i /><i />
    </div>
  </>
)
