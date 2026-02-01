import { useState } from "react";
import api from "../services/api";

export default function ScanForm({ onResult }) {
  const [url, setUrl] = useState("");

  const scan = async () => {
    const res = await api.post("/scan", { url });
    onResult(res.data);
  };

  return (
    <div className="flex gap-4">
      <input className="p-2 bg-gray-900" onChange={e => setUrl(e.target.value)} />
      <button onClick={scan} className="bg-cyan-500 px-4">Scan</button>
    </div>
  );
}
