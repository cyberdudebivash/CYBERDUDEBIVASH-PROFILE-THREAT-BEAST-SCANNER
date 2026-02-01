export default function Badge({ domain, score }) {
  const color =
    score >= 80 ? "text-green-400" :
    score >= 50 ? "text-yellow-400" :
    "text-red-400";

  return (
    <div className="mt-8 p-6 bg-gray-900 border border-gray-700 rounded-xl text-center">
      <h3 className="text-xl text-cyan-400 mb-2">Threat Score Badge</h3>
      <p className={`text-5xl font-bold ${color}`}>{score}/100</p>
      <p className="mt-2 text-gray-400">{domain}</p>

      <div className="mt-4 text-sm bg-black p-2 rounded text-gray-300">
        {`<img src="https://yourdomain.com/badge/${domain}" />`}
      </div>
    </div>
  );
}
