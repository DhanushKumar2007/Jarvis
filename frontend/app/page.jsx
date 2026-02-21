"use client";
import { useState, useEffect } from "react";

export default function JarvisHUD() {
  const [logs, setLogs] = useState([
    { time: "00:00:00", msg: "JARVIS system initialized." },
    { time: "00:00:01", msg: "Hotkey listener active: Ctrl+Alt+J" },
  ]);
  const [vram, setVram] = useState(62);
  const [ram, setRam] = useState(41);
  const [status, setStatus] = useState("STANDBY");

  useEffect(() => {
    const iv = setInterval(() => {
      setVram(Math.floor(55 + Math.random() * 20));
      setRam(Math.floor(38 + Math.random() * 10));
    }, 2000);
    return () => clearInterval(iv);
  }, []);

  return (
    <main className="min-h-screen bg-black text-cyan-400 font-mono p-6 flex flex-col gap-6">
      <div className="text-center">
        <h1 className="text-4xl font-bold tracking-widest text-cyan-300" style={{textShadow:"0 0 20px #06b6d4"}}>
          J.A.R.V.I.S
        </h1>
        <p className="text-xs text-cyan-600 mt-1">Just A Rather Very Intelligent System</p>
      </div>

      <div className="flex gap-4 justify-center">
        <StatusBadge label="STATUS" value={status} color="cyan" />
        <StatusBadge label="VRAM" value={`${vram}%`} color={vram > 85 ? "red" : "cyan"} />
        <StatusBadge label="RAM" value={`${ram}%`} color={ram > 85 ? "red" : "cyan"} />
      </div>

      <div className="grid grid-cols-2 gap-4">
        <Ring label="VRAM Usage" percent={vram} />
        <Ring label="RAM Usage" percent={ram} />
      </div>

      <div className="border border-cyan-800 rounded p-4 bg-cyan-950/20">
        <p className="text-xs text-cyan-600 mb-2 uppercase tracking-wider">System Logs</p>
        <div className="space-y-1 max-h-48 overflow-y-auto">
          {logs.map((l, i) => (
            <div key={i} className="text-xs">
              <span className="text-cyan-700">[{l.time}] </span>
              <span className="text-cyan-300">{l.msg}</span>
            </div>
          ))}
        </div>
      </div>

      <div className="text-center text-xs text-cyan-800">
        Press <span className="text-cyan-500">Ctrl+Alt+J</span> to activate JARVIS
      </div>
    </main>
  );
}

function StatusBadge({ label, value, color }) {
  const c = color === "red" ? "border-red-500 text-red-400" : "border-cyan-500 text-cyan-300";
  return (
    <div className={`border ${c} rounded px-4 py-2 text-center min-w-24`}
      style={{boxShadow: color === "red" ? "0 0 10px #ef4444" : "0 0 10px #06b6d4"}}>
      <p className="text-xs text-cyan-600">{label}</p>
      <p className="font-bold text-lg">{value}</p>
    </div>
  );
}

function Ring({ label, percent }) {
  const r = 40;
  const circ = 2 * Math.PI * r;
  const offset = circ - (percent / 100) * circ;
  const color = percent > 85 ? "#ef4444" : "#06b6d4";
  return (
    <div className="flex flex-col items-center border border-cyan-900 rounded p-4 bg-cyan-950/10">
      <p className="text-xs text-cyan-600 mb-2">{label}</p>
      <svg width="100" height="100" viewBox="0 0 100 100">
        <circle cx="50" cy="50" r={r} fill="none" stroke="#0e2233" strokeWidth="8" />
        <circle cx="50" cy="50" r={r} fill="none" stroke={color} strokeWidth="8"
          strokeDasharray={circ} strokeDashoffset={offset}
          strokeLinecap="round" transform="rotate(-90 50 50)"
          style={{filter:`drop-shadow(0 0 6px ${color})`, transition:"stroke-dashoffset 0.5s"}} />
        <text x="50" y="55" textAnchor="middle" fill={color} fontSize="18" fontWeight="bold">{percent}%</text>
      </svg>
    </div>
  );
}
