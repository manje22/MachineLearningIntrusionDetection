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
      const isAnomaly = (val) => val === 1 || val === "anomaly";
      const predicted = isAnomaly(row.prediction);
      const actual = isAnomaly(row.class_label);

      console.log(`Row: prediction=${row.prediction}, actual=${row.class_label}, predicted=${predicted}, actual_anomaly=${actual}`);

      if (predicted && actual) {
        TP += 1;
      } else if (!predicted && !actual) {
        TN += 1;
      } else if (predicted && !actual) {
        FP += 1;
      } else if (!predicted && actual) {
        FN += 1;
      }
    });

    console.log(`Metrics: TP=${TP}, TN=${TN}, FP=${FP}, FN=${FN}`);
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
      <div className="mt-6 grid grid-cols-2 gap-4">
        <div className="p-3 bg-green-50 rounded">
          <p className="text-sm text-gray-600">True Positives</p>
          <p className="text-2xl font-bold text-green-600">{metrics.TP}</p>
        </div>
        <div className="p-3 bg-blue-50 rounded">
          <p className="text-sm text-gray-600">True Negatives</p>
          <p className="text-2xl font-bold text-blue-600">{metrics.TN}</p>
        </div>
        <div className="p-3 bg-yellow-50 rounded">
          <p className="text-sm text-gray-600">False Positives</p>
          <p className="text-2xl font-bold text-yellow-600">{metrics.FP}</p>
        </div>
        <div className="p-3 bg-red-50 rounded">
          <p className="text-sm text-gray-600">False Negatives</p>
          <p className="text-2xl font-bold text-red-600">{metrics.FN}</p>
        </div>
      </div>
    </div>
  );
}
