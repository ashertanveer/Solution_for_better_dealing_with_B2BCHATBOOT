import { useEffect, useState } from "react";
import axios from "axios";

export default function AdminPage() {
  const [file, setFile] = useState(null);
  const [logs, setLogs] = useState([]);
  const [status, setStatus] = useState("");

  useEffect(() => {
    fetchLogs();
  }, []);

  const fetchLogs = async () => {
    try {
      const response = await axios.get("http://localhost:8000/logs");
      setLogs(response.data);
    } catch (error) {
      setStatus("Could not load chat logs.");
    }
  };

  const handleUpload = async (event) => {
    event.preventDefault();
    if (!file) {
      setStatus("Please select a PDF or DOCX file.");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    setStatus("Uploading...");
    try {
      await axios.post("http://localhost:8000/upload", formData, {
        headers: { "Content-Type": "multipart/form-data" },
      });
      setStatus("File uploaded and indexed successfully.");
      setFile(null);
      fetchLogs();
    } catch (error) {
      setStatus("Upload failed. Please check the file and try again.");
    }
  };

  return (
    <section className="page-section">
      <h2>Admin Panel</h2>
      <form className="upload-form" onSubmit={handleUpload}>
        <label>
          Upload PDF/DOCX
          <input
            type="file"
            accept=".pdf,.docx,.doc"
            onChange={(event) => setFile(event.target.files?.[0] ?? null)}
          />
        </label>
        <button type="submit">Upload Document</button>
      </form>
      {status && <p className="feedback">{status}</p>}

      <div className="log-table">
        <h3>Chat Logs</h3>
        <table>
          <thead>
            <tr>
              <th>Time</th>
              <th>Client</th>
              <th>Question</th>
              <th>Answer</th>
            </tr>
          </thead>
          <tbody>
            {logs.map((log) => (
              <tr key={log.id}>
                <td>{new Date(log.timestamp).toLocaleString()}</td>
                <td>{log.client_name}</td>
                <td>{log.question}</td>
                <td>{log.answer}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </section>
  );
}
