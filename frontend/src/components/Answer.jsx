export default function Answer({ text }) {
  if (!text) return null

  return (
    <div className="answer">
      <div className="answer__label">Answer</div>
      <div className="answer__text">{text}</div>
    </div>
  )
}