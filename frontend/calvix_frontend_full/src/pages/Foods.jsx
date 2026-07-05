import { useEffect, useState } from 'react'
import { listFoods, searchFoods } from '../api/calvix'
import { getApiError } from '../api/client'

export default function Foods() {
  const [query, setQuery] = useState('banana')
  const [foods, setFoods] = useState([])
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    async function loadFoods() {
      try {
        const data = await listFoods()
        setFoods(data)
      } catch (err) {
        setError(getApiError(err))
      }
    }
    loadFoods()
  }, [])

  async function handleSearch(event) {
    event.preventDefault()
    setError('')
    setLoading(true)
    try {
      const data = await searchFoods(query)
      setFoods(data)
    } catch (err) {
      setError(getApiError(err))
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="page">
      <div className="page-header">
        <div>
          <h1>Food Search</h1>
          <p>Search foods stored in your Calvix nutrition database.</p>
        </div>
      </div>

      <form className="search-bar" onSubmit={handleSearch}>
        <input value={query} onChange={(e) => setQuery(e.target.value)} placeholder="Search banana, rice, milk..." />
        <button className="primary-button" type="submit">{loading ? 'Searching...' : 'Search'}</button>
      </form>

      {error && <div className="error-box">{error}</div>}

      <div className="table-panel">
        <table>
          <thead>
            <tr>
              <th>Food</th>
              <th>Calories</th>
              <th>Protein</th>
              <th>Carbs</th>
              <th>Fat</th>
              <th>Fiber</th>
            </tr>
          </thead>
          <tbody>
            {foods.length === 0 ? (
              <tr><td colSpan="6">No foods found. Import USDA data from the backend first.</td></tr>
            ) : foods.map((food) => (
              <tr key={food.id}>
                <td>{food.name}</td>
                <td>{food.calories ?? '-'}</td>
                <td>{food.protein ?? '-'}</td>
                <td>{food.carbohydrates ?? '-'}</td>
                <td>{food.fat ?? '-'}</td>
                <td>{food.fiber ?? '-'}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  )
}
