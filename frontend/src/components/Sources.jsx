export default function Sources({ items }) {
  if (!items || items.length === 0) return null

  return (
    <div className="sources">
      <div className="sources__title">
        Sources · {items.length} passage{items.length > 1 ? 's' : ''} retrieved
      </div>

      <div className="sources__list">
        {items.map((item, index) => (
          <div className="source" key={`${item.page}-${index}`}>
            <div className="source__header">
              <span className="source__page">Page {item.page}</span>
              <span className="source__score">
                Relevance: {(item.score * 100).toFixed(0)}%
              </span>
            </div>
            <div className="source__content">{item.content}</div>
          </div>
        ))}
      </div>
    </div>
  )
}