import { useState } from 'react'
import './App.css'
import IDSStream from './pages/IDSStream'

function App() {
  const [count, setCount] = useState(0)

  return (
    <>
      <IDSStream></IDSStream>
    </>
  )
}

export default App
