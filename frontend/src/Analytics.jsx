
import { useEffect, useState } from "react";
import Plot from "react-plotly.js";
import { getAnalytics } from "./api";

function Analytics() {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    const fetchAnalytics = async () => {
      try {
        const response = await getAnalytics();
        setData(response.data);
      } catch (err) {
        console.error("Analytics loading failed:", err);
        setError("Unable to load analytics. Please check the backend.");
      } finally {
        setLoading(false);
      }
    };

    fetchAnalytics();
  }, []);

  if (loading) return <p>Loading analytics...</p>;
  if (error) return <p>{error}</p>;
  if (!data) return null;

  const dates = Object.keys(data.daily_predictions || {}).sort();
  const dailyCounts = dates.map(
    (date) => data.daily_predictions[date]
  );

  const formattedDates = dates.map((date) =>
    new Date(date + "T00:00:00").toLocaleDateString("en-IN", {
      day: "2-digit",
      month: "short",
      year: "numeric",
    })
  );

  return (
    <section className="analytics-section">
      <h2>Waste Classification Analytics</h2>

      <div className="analytics-cards">
        <div className="analytics-card">
          <h3>Total Predictions</h3>
          <p>{data.total_predictions}</p>
        </div>

        <div className="analytics-card">
          <h3>Organic</h3>
          <p>{data.organic}</p>
        </div>

        <div className="analytics-card">
          <h3>Recyclable</h3>
          <p>{data.recyclable}</p>
        </div>

        <div className="analytics-card">
          <h3>Average Confidence</h3>
          <p>{data.average_confidence}%</p>
        </div>

        <div className="analytics-card">
          <h3>Highest Confidence</h3>
          <p>{data.highest_confidence}%</p>
        </div>

        <div className="analytics-card">
          <h3>Lowest Confidence</h3>
          <p>{data.lowest_confidence}%</p>
        </div>
      </div>

      <div className="analytics-chart">
        <h3>Organic vs Recyclable Predictions</h3>

        <Plot
          data={[
            {
              labels: ["Organic", "Recyclable"],
              values: [data.organic, data.recyclable],
              type: "pie",
              hole: 0.4,
              textinfo: "label+percent",
            },
          ]}
          layout={{
            autosize: true,
            height: 350,
            margin: { t: 20, b: 20, l: 20, r: 20 },
          }}
          config={{ responsive: true }}
          style={{ width: "100%" }}
        />
      </div>

      <div className="analytics-chart">
        <h3>Daily Prediction Trend</h3>

        <Plot
          data={[
            {
              x: formattedDates,
              y: dailyCounts,
              type: "bar",
              marker: { color: "#16a085" },
              text: dailyCounts,
              textposition: "auto",
            },
          ]}
          layout={{
            autosize: true,
            height: 350,
            xaxis: {
              title: "Date",
              type: "category",
            },
            yaxis: {
              title: "Number of Predictions",
              rangemode: "tozero",
              dtick: 5,
            },
            margin: { t: 30, b: 60, l: 50, r: 20 },
          }}
          config={{ responsive: true }}
          style={{ width: "100%" }}
        />
      </div>
    </section>
  );
}

export default Analytics;
