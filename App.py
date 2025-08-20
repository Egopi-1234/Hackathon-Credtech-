import React, { useState } from "react";
import ScoreCard from "./components/ScoreCard";
import "./App.css";

function App() {
  const [issuer, setIssuer] = useState("");
  const [data, setData] = useState(null);

  const fetchScore = async () => {
    const res = await fetch(`http://localhost:8000/score/${issuer}`);
    const json = await res.json();
    setData(json);
  };

  return (
    <div className="App">
      <h1>Eleven-CredTech Dashboard</h1>
      <input
        type="text"
        placeholder="Issuer ID"
        value={issuer}
        onChange={(e) => setIssuer(e.target.value)}
      />
      <button onClick={fetchScore}>Get Score</button>
      {data && <ScoreCard data={data} />}
    </div>
  );
}

export default App;
