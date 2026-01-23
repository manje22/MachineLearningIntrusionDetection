import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer,
} from "recharts";

export default function ConfusionMatrixChart({ results, testData }) {
  // Calculate confusion matrix metrics
  const calculateMetrics = () => {
    if (results.length === 0) {
      return {
        TP: 0,
        TN: 0,
        FP: 0,
        FN: 0,
      };
    }

    let TP = 0; // True Positives (predicted anomaly, actually anomaly)
    let TN = 0; // True Negatives (predicted normal, actually normal)
    let FP = 0; // False Positives (predicted anomaly, actually normal)
    let FN = 0; // False Negatives (predicted normal, actually anomaly)

    results.forEach((row) => {
      // Check if predicted is anomaly
      const predictedIsAnomaly = row.prediction === "anomaly" || row.prediction === 1 || row.prediction === 0;
      // Check if actual is anomaly
      const actualIsAnomaly = row.class_label === "anomaly" || row.class_label === 1 || row.class_label === 0;

      // TP: predicted anomaly, actually anomaly
      if (predictedIsAnomaly && actualIsAnomaly) {
        TP += 1;
      } 
      // TN: predicted normal, actually normal
      else if (!predictedIsAnomaly && !actualIsAnomaly) {
        TN += 1;
      } 
      // FP: predicted anomaly, actually normal
      else if (predictedIsAnomaly && !actualIsAnomaly) {
        FP += 1;
      } 
      // FN: predicted normal, actually anomaly
      else if (!predictedIsAnomaly && actualIsAnomaly) {
        FN += 1;
      }
    });

    return { TP, TN, FP, FN };
  };

  const metrics = calculateMetrics();

  const data = [
    {
      name: "True Positives",
      value: metrics.TP,
      fill: "#10b981",
    },
    {
      name: "True Negatives",
      value: metrics.TN,
      fill: "#3b82f6",
    },
    {
      name: "False Positives",
      value: metrics.FP,
      fill: "#f59e0b",
    },
    {
      name: "False Negatives",
      value: metrics.FN,
      fill: "#ef4444",
    },
  ];

  return (
    <div className="bg-white p-6 rounded-lg border shadow-md">
      <h2 className="text-xl font-bold mb-4">Confusion Matrix</h2>
      {results.length === 0 ? (
        <p className="text-gray-500">No data available yet. Start the stream to see results.</p>
      ) : (
        <ResponsiveContainer width="100%" height={300}>
          <BarChart data={data}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="name" angle={-45} textAnchor="end" height={100} />
            <YAxis />
            <Tooltip />
            <Bar dataKey="value" fill="#8884d8" radius={[8, 8, 0, 0]}>
              {data.map((entry, index) => (
                <Bar key={index} dataKey="value" fill={entry.fill} />
              ))}
            </Bar>
          </BarChart>
        </ResponsiveContainer>
      )}
      <div className="mt-6 flex flex-row">
        <div className="flex-1 p-3 bg-green-50 rounded">
          <p className="text-sm text-gray-600">True Positives</p>
          <p className="text-2xl font-bold text-green-600">{metrics.TP}</p>
        </div>
        <div className="flex-1 p-3 bg-blue-50 rounded">
          <p className="text-sm text-gray-600">True Negatives</p>
          <p className="text-2xl font-bold text-blue-600">{metrics.TN}</p>
        </div>
        <div className="flex-1 p-3 bg-yellow-50 rounded">
          <p className="text-sm text-gray-600">False Positives</p>
          <p className="text-2xl font-bold text-yellow-600">{metrics.FP}</p>
        </div>
        <div className="flex-1 p-3 bg-red-50 rounded">
          <p className="text-sm text-gray-600">False Negatives</p>
          <p className="text-2xl font-bold text-red-600">{metrics.FN}</p>
        </div>
      </div>
    </div>
  );
}
