import { useState } from "react";

const operations = [
  { value: "add", label: "Add", symbol: "+" },
  { value: "subtract", label: "Subtract", symbol: "−" },
  { value: "multiply", label: "Multiply", symbol: "×" },
  { value: "divide", label: "Divide", symbol: "÷" },
];

export default function App() {
  const [a, setA] = useState(12);
  const [b, setB] = useState(3);
  const [operation, setOperation] = useState("add");
  const [result, setResult] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function calculate(event) {
    event.preventDefault();
    setLoading(true);
    setError("");
    setResult("");

    try {
      const response = await fetch(`http://localhost:8005/calculate/${operation}`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ a: Number(a), b: Number(b) }),
      });

      const data = await response.json();
      if (!response.ok) {
        throw new Error(typeof data.detail === "string" ? data.detail : "Calculation failed");
      }

      setResult(data.result);
    } catch (requestError) {
      setError(requestError.message || "Could not connect to the main API.");
    } finally {
      setLoading(false);
    }
  }

  const selectedOperation = operations.find((item) => item.value === operation);

  return (
    <main className="page">
      <section className="calculator-card">
        <p className="eyebrow">FastAPI Microservices</p>
        <h1>Calculator</h1>
        <p className="subtitle">Choose an operation and send the numbers to the backend.</p>

        <form onSubmit={calculate}>
          <div className="number-grid">
            <label>
              First number
              <input
                type="number"
                value={a}
                onChange={(event) => setA(event.target.value)}
                required
              />
            </label>

            <label>
              Second number
              <input
                type="number"
                value={b}
                onChange={(event) => setB(event.target.value)}
                required
              />
            </label>
          </div>

          <div className="operation-grid" aria-label="Operation">
            {operations.map((item) => (
              <button
                type="button"
                key={item.value}
                className={operation === item.value ? "operation active" : "operation"}
                onClick={() => setOperation(item.value)}
              >
                <span>{item.symbol}</span>
                {item.label}
              </button>
            ))}
          </div>

          <button className="calculate-button" type="submit" disabled={loading}>
            {loading ? "Calculating..." : `Calculate ${selectedOperation?.symbol}`}
          </button>
        </form>

        {result !== "" && (
          <div className="output success" aria-live="polite">
            <span>Result</span>
            <strong>{result}</strong>
          </div>
        )}

        {error && (
          <div className="output failure" aria-live="polite">
            {error}
          </div>
        )}
      </section>
    </main>
  );
}
