const css = `
.progress { width: 130px; fill: none; stroke-width: 10; }
.progress circle { stroke: #232c4d; }
.progress .value {
  stroke: #4da3ff;
  stroke-linecap: round;
  transition: stroke-dasharray 0.3s;
}
.progress text { fill: #fff; font: 700 26px sans-serif; text-anchor: middle; }`

export const Progress = ({ value }: { value: number }) => (
  <>
    <style href="progress" precedence="low">{css}</style>
    <svg className="progress" viewBox="0 0 120 120" role="progressbar"
      aria-label="Uploading" aria-valuenow={value}>
      <circle cx="60" cy="60" r="54" />
      <circle className="value" cx="60" cy="60" r="54" pathLength={100}
        strokeDasharray={`${value} 101`} transform="rotate(-90 60 60)" />
      <text x="60" y="69">{value}%</text>
    </svg>
  </>
)
