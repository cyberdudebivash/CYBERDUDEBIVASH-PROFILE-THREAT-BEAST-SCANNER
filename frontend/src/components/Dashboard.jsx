import ScanForm from "./ScanForm";
import Report from "./Report";
import { useState } from "react";

export default function Dashboard() {
  const [result, setResult] = useState(null);
  return (
    <div className="p-8 bg-black min-h-screen text-white">
      <h1 className="text-4xl text-cyan-400 mb-6">
        CYBERDUDEBIVASH® PROFILE-THREAT-BEAST
      </h1>
      <ScanForm onResult={setResult} />
      {result && <Report data={result} />}
    </div>
  );
}
