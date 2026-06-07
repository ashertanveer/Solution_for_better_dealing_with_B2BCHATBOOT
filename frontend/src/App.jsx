import { BrowserRouter as Router, Link, Route, Routes } from "react-router-dom";
import ChatPage from "./ChatPage";
import AdminPage from "./AdminPage";

export default function App() {
  return (
    <Router>
      <div className="app-shell">
        <header className="app-header">
          <h1>SPSL Logistics Chatbot</h1>
          <nav>
            <Link to="/">Chat</Link>
            <Link to="/admin">Admin</Link>
          </nav>
        </header>
        <main>
          <Routes>
            <Route path="/" element={<ChatPage />} />
            <Route path="/admin" element={<AdminPage />} />
          </Routes>
        </main>
      </div>
    </Router>
  );
}
