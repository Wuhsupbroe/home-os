import { useState, useEffect } from 'react'
import './index.css'

function App() {
  const [activePage, setActivePage] = useState(0)
  const [time, setTime] = useState(new Date().toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'}))
  const [socket, setSocket] = useState(null)
  const [lights, setLights] = useState({ desk: false, fan: false })

  useEffect(() => {
    // Update time locally
    const timer = setInterval(() => {
      setTime(new Date().toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'}))
    }, 1000)

    // Connect to WebSocket Server (Assuming Pi IP or localhost for testing)
    const ws = new WebSocket('ws://localhost:8000/ws')
    ws.onmessage = (event) => {
      const data = JSON.parse(event.data)
      console.log("WebSocket data:", data)
      // Update local state based on WS data
    }
    setSocket(ws)

    return () => {
      clearInterval(timer)
      ws.close()
    }
  }, [])

  const toggleLight = (device) => {
    setLights(prev => ({...prev, [device]: !prev[device]}))
    if(socket && socket.readyState === WebSocket.OPEN) {
      socket.send(JSON.stringify({action: 'toggle_light', entity_id: device}))
    }
  }

  return (
    <div className="dashboard">
      <div className="page-container" style={{
        // Simple page transition wrapper
      }}>
        {activePage === 0 && (
          <div className="page" id="main-page">
            <div className="glass-panel" style={{ textAlign: 'center' }}>
              <p className="stat-label">Sunny · 72°</p>
              <h1 className="stat-value">{time}</h1>
            </div>
            
            <div className="grid-2">
              <div className="glass-panel">
                <p className="stat-label">Water</p>
                <h2 style={{color: 'var(--accent-blue)'}}>4 Glasses</h2>
              </div>
              <div className="glass-panel">
                <p className="stat-label">Sleep</p>
                <h2 style={{color: 'var(--accent-blue)'}}>7h 12m</h2>
              </div>
            </div>

            <div className="glass-panel">
              <p className="stat-label">To-Do Today</p>
              <ul style={{listStyle: 'none', padding: 0, margin: '10px 0 0 0'}}>
                <li style={{padding: '10px 0', borderBottom: '1px solid rgba(255,255,255,0.1)'}}>✅ Finish code project</li>
                <li style={{padding: '10px 0', borderBottom: '1px solid rgba(255,255,255,0.1)'}}>⬜ Go to gym</li>
                <li style={{padding: '10px 0'}}>⬜ Edit YouTube video</li>
              </ul>
            </div>
          </div>
        )}

        {activePage === 1 && (
          <div className="page" id="control-page">
            <h2 style={{color: 'var(--accent-orange)'}}>Smart Home</h2>
            <div className="grid-2">
              <div className={`chip ${lights.desk ? 'on' : ''}`} onClick={() => toggleLight('desk')}>
                <span>Desk Lamp</span>
                <span>{lights.desk ? 'On' : 'Off'}</span>
              </div>
              <div className={`chip ${lights.fan ? 'on' : ''}`} onClick={() => toggleLight('fan')}>
                <span>Fan</span>
                <span>{lights.fan ? 'On' : 'Off'}</span>
              </div>
            </div>

            <div className="glass-panel" style={{marginTop: 15}}>
              <p className="stat-label">Spotify</p>
              <h3>Lo-Fi Beats</h3>
              <p className="stat-label">Playing on Desktop</p>
            </div>
          </div>
        )}

        {activePage === 2 && (
          <div className="page" id="health-page">
            <h2 style={{color: 'var(--accent-green)'}}>Health Stats</h2>
            <div className="glass-panel">
              <p className="stat-label">Steps Today</p>
              <h1 className="stat-value">6,240</h1>
            </div>
          </div>
        )}

        {activePage === 3 && (
          <div className="page" id="ai-page">
            <h2 style={{color: 'var(--accent-purple)'}}>Home AI</h2>
            <div className="glass-panel" style={{height: '300px', display: 'flex', flexDirection: 'column', justifyContent: 'flex-end'}}>
              <div style={{background: 'rgba(168, 85, 247, 0.2)', padding: '10px 15px', borderRadius: '15px 15px 15px 0', alignSelf: 'flex-start', marginBottom: 10}}>
                Hello! How can I help you today?
              </div>
            </div>
          </div>
        )}
      </div>

      <div className="nav-dots">
        {[0, 1, 2, 3].map(i => (
          <div 
            key={i} 
            className={`dot ${activePage === i ? 'active' : ''}`}
            onClick={() => setActivePage(i)}
          />
        ))}
      </div>

      <button className="mic-btn">🎙</button>
    </div>
  )
}

export default App
