import { useEffect, useRef, useState } from "react";
import ConfusionMatrixChart from "../components/ConfusionMatrixChart";

export default function IDSStream() {
  const [data, setData] = useState([]);
  const [results, setResults] = useState([]);
  const [index, setIndex] = useState(0);
  const [running, setRunning] = useState(false);
  const [speed, setSpeed] = useState(100);

  const intervalRef = useRef(null);
  const indexRef = useRef(0);
  const bottomRef = useRef(null);

  const API_URL = "http://localhost:8000/predict";

  /* ----------------------------------------
     Load test data once
  ---------------------------------------- */
  useEffect(() => {
    fetch("http://localhost:8000/test-data")
      .then((res) => res.json())
      .then(setData)
      .catch((err) => console.error("Failed to load dataset:", err));
  }, []);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [results]);

  const startStream = () => {
    if (running || data.length === 0) return;
    setRunning(true);

    intervalRef.current = setInterval(async () => {
      if (index >= data.length) {
        stopStream();
        return;
      }

      const row = data[indexRef.current];

      try {
        const res = await fetch(API_URL, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(row),
        });

        const result = await res.json();

        console.log("API Response:", result);
        console.log("Row data:", row);

        setResults((prev) => [
          ...prev,
          {
            ...row,
            prediction: result.prediction,
            class_label: result.actual,
          },
        ]);

        indexRef.current += 1;
        setIndex(indexRef.current);
      } catch (err) {
        console.error("Prediction error:", err);
        stopStream();
      }
    }, speed);
  };

  const stopStream = () => {
    clearInterval(intervalRef.current);
    intervalRef.current = null;
    setRunning(false);
  };

  const resetStream = () => {
    indexRef.current = 0;
    setIndex(0);
    setResults([]);
  };

  const isAttack = (p) =>
    p === 0 || p === "anomaly";

  const attackCount = results.filter((r) => isAttack(r.prediction)).length;
  const normalCount = results.length - attackCount;

  return (
    <div className="max-w-7xl mx-auto p-6">
      <h1 className="text-2xl font-bold mb-4">
        Intrusion Detection System – Real-Time Simulation
      </h1>

      {/* Controls */}
      <div className="flex gap-4 mb-4">
        <button
          onClick={startStream}
          disabled={running}
          className="px-4 py-2 bg-green-600 text-white rounded disabled:opacity-50"
        >
          Start
        </button>

        <button
          onClick={stopStream}
          className="px-4 py-2 bg-yellow-500 text-white rounded"
        >
          Stop
        </button>

        <button
          onClick={resetStream}
          className="px-4 py-2 bg-red-600 text-white rounded"
        >
          Reset
        </button>
      </div>

      {/* Stats */}
      <div className="flex gap-6 mb-4 font-semibold">
        <span className="text-green-700">Normal: {normalCount}</span>
        <span className="text-red-700">Attacks: {attackCount}</span>
        <span>Total: {results.length}</span>
      </div>

      {/* Confusion Matrix Chart */}
      <div className="mb-6">
        <ConfusionMatrixChart results={results} />
      </div>

      {/* Scrollable Table Container */}
      <div style={{ maxHeight: "200px", overflowY: "auto", border: "1px solid #ccc", borderRadius: "0.375rem" }}>
        <table className="w-full table-auto text-sm">
          <thead style={{ position: "sticky", top: 0, backgroundColor: "#f3f4f6" }}>
            <tr>
              <th className="border px-2 py-1">Protocol</th>
              <th className="border px-2 py-1">Service</th>
              <th className="border px-2 py-1">Flag</th>
              <th className="border px-2 py-1">Src Bytes</th>
              <th className="border px-2 py-1">Dst Bytes</th>
              <th className="border px-2 py-1">Prediction</th>
            </tr>
          </thead>
          <tbody>
            {results.map((row, i) => (
              <tr
                key={i}
                className={`transition-colors ${
                  isAttack(row.prediction)
                    ? "bg-red-100"
                    : "bg-green-100"
                }`}
              >
                <td className="border px-2 py-1">
                  {row.protocol_type}
                </td>
                <td className="border px-2 py-1">{row.service}</td>
                <td className="border px-2 py-1">{row.flag}</td>
                <td className="border px-2 py-1">{row.src_bytes}</td>
                <td className="border px-2 py-1">{row.dst_bytes}</td>
                <td className="border px-2 py-1 font-semibold">
                  {isAttack(row.prediction) ? "anomaly" : "normal"}
                </td>
              </tr>
            ))}
            <tr ref={bottomRef} />
          </tbody>
        </table>
      </div>
    </div>
  );
}
