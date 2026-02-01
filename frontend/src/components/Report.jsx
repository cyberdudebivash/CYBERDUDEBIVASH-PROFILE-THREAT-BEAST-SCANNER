export default function Report({ data }) {
  return (
    <div className="mt-10 bg-gray-900 border border-gray-700 rounded-xl p-6">
      <h2 className="text-2xl text-cyan-400 mb-4">Scan Report</h2>

      <p className="mb-4">
        <strong>Target:</strong> {data.target}
      </p>

      <p className="mb-6">
        <strong>Threat Score:</strong>{" "}
        <span className="text-cyan-400">{data.score}/100</span>
      </p>

      <h3 className="text-xl mb-3">Findings</h3>
      <ul className="space-y-3">
        {data.findings.map((f, i) => (
          <li key={i} className="p-3 bg-black rounded">
            <strong>{f.category}</strong> – {f.severity}
            <br />
            <span className="text-gray-400">{f.description}</span>
          </li>
        ))}
      </ul>

      <h3 className="text-xl mt-6 mb-3">Remediation</h3>
      <ul className="list-disc list-inside text-gray-300">
        {data.remediation.map((r, i) => (
          <li key={i}>{r}</li>
        ))}
      </ul>
    </div>
  );
}
