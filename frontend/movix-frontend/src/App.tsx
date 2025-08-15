import { useState } from 'react'
import reactLogo from './assets/react.svg'
import viteLogo from '/vite.svg'
import './index.css' // Keep this for Tailwind imports

function App() {
  const [count, setCount] = useState(0)

  return (
    <div className="flex flex-col items-center justify-center min-h-screen bg-gray-900 text-white dark:bg-white dark:text-gray-800">
      {/* Logos */}
      <div className="flex gap-4 mb-6">
        <a href="https://vite.dev" target="_blank">
          <img src={viteLogo} className="w-20 h-20" alt="Vite logo" />
        </a>
        <a href="https://react.dev" target="_blank">
          <img src={reactLogo} className="w-20 h-20" alt="React logo" />
        </a>
      </div>

      {/* Tailwind test div */}
      <div className="bg-blue-500 text-white p-4 mb-4 rounded">
        Tailwind is working!
      </div>

      {/* Title */}
      <h1 className="text-4xl font-bold mb-4">Vite + React</h1>

      {/* Counter card */}
      <div className="flex flex-col items-center gap-4 p-6 bg-gray-800 rounded-lg shadow-md dark:bg-gray-100">
        <button
          className="px-6 py-2 bg-blue-600 rounded-lg font-medium hover:bg-blue-700 focus:outline-none focus:ring-4 focus:ring-blue-400"
          onClick={() => setCount((count) => count + 1)}
        >
          count is {count}
        </button>
        <p>
          Edit{' '}
          <code className="bg-gray-700 text-white px-1 rounded dark:bg-gray-200 dark:text-black">
            src/App.tsx
          </code>{' '}
          and save to test HMR
        </p>
      </div>

      {/* Footer */}
      <p className="mt-6 text-blue-400">
        Click on the Vite and React logos to learn more
      </p>
    </div>
  )
}

export default App
