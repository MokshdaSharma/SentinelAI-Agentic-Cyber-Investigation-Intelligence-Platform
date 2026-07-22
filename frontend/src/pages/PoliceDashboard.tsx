import React, { useState, useEffect } from 'react';
import { ThreatGraph } from '../components/ThreatGraph';
import { Activity, Users, ShieldAlert, FileSearch } from 'lucide-react';
import { motion } from 'framer-motion';

export default function PoliceDashboard() {
  const [graphData, setGraphData] = useState({ nodes: [], links: [] });

  useEffect(() => {
    // Mock data based on the seeded cases and threat intel
    setGraphData({
      nodes: [
        { id: "case_1", name: "Fraudulent Banking Link via SMS", type: "complaint" },
        { id: "case_2", name: "Tech Support Refund Scam", type: "complaint" },
        { id: "cit_1", name: "John Doe", type: "citizen" },
        { id: "phone_1", name: "+91-9876543210", type: "phone" },
        { id: "phone_2", name: "+91-8888888888", type: "phone" },
        { id: "TA0001", name: "Initial Access", type: "tactic" },
        { id: "T1566", name: "Phishing", type: "technique" },
        { id: "G0032", name: "Lazarus Group", type: "threat_actor" },
        { id: "G0087", name: "APT41", type: "threat_actor" }
      ],
      links: [
        { source: "cit_1", target: "case_1", type: "filed" },
        { source: "cit_1", target: "case_2", type: "filed" },
        { source: "case_1", target: "phone_1", type: "contains" },
        { source: "case_2", target: "phone_2", type: "contains" },
        { source: "case_1", target: "TA0001", type: "exhibits_tactic" },
        { source: "case_1", target: "T1566", type: "exhibits_tactic" },
        { source: "case_2", target: "TA0001", type: "exhibits_tactic" },
        { source: "case_2", target: "T1566", type: "exhibits_tactic" },
        { source: "T1566", target: "TA0001", type: "IMPLEMENTS" },
        { source: "G0032", target: "T1566", type: "USES" },
        { source: "G0087", target: "T1566", type: "USES" }
      ]
    });
  }, []);

  return (
    <div className="flex flex-col space-y-6">
      <header className="flex justify-between items-end pb-4 border-b border-slate-800">
        <div>
          <h1 className="text-3xl font-bold text-slate-100">Intelligence Dashboard</h1>
          <p className="text-slate-400 mt-1">Real-time threat monitoring and case correlation</p>
        </div>
        <div className="flex space-x-3">
          <button className="glass-card hover:bg-white/10 text-white px-4 py-2 text-sm font-medium transition-colors">Export Report</button>
          <button className="bg-neon-blue hover:bg-blue-400 text-cyber-900 px-4 py-2 rounded-lg text-sm font-bold transition-colors shadow-[0_0_15px_rgba(0,240,255,0.4)]">New Investigation</button>
        </div>
      </header>
      
      {/* KPI Cards */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        {[
          { label: 'Active Cases', value: '24', icon: FileSearch, color: 'text-neon-blue' },
          { label: 'Threat Actors Tracked', value: '8', icon: ShieldAlert, color: 'text-neon-pink' },
          { label: 'Fraud Rings Detected', value: '2', icon: Activity, color: 'text-neon-purple' },
          { label: 'Citizens Assisted', value: '1,492', icon: Users, color: 'text-emerald-400' }
        ].map((kpi, idx) => (
          <motion.div 
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: idx * 0.1 }}
            key={kpi.label} 
            className="glass-panel p-5 flex items-center justify-between"
          >
            <div>
              <p className="text-slate-400 text-sm font-medium">{kpi.label}</p>
              <h3 className="text-2xl font-bold text-slate-100 mt-1">{kpi.value}</h3>
            </div>
            <div className={`p-3 bg-white/5 rounded-xl ${kpi.color}`}>
              <kpi.icon className="w-6 h-6" />
            </div>
          </motion.div>
        ))}
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6 h-[650px]">
        <div className="lg:col-span-2 h-full flex flex-col">
          <ThreatGraph data={graphData} />
        </div>
        
        <div className="glass-panel p-6 flex flex-col h-full overflow-hidden">
          <h2 className="text-lg font-semibold text-slate-200 mb-4 flex items-center">
            <span className="w-2 h-2 rounded-full bg-neon-pink animate-pulse mr-2"></span>
            High Priority Alerts
          </h2>
          <div className="flex-1 overflow-y-auto pr-2 space-y-4 custom-scrollbar">
            {/* Mock Alerts */}
            <div className="p-4 bg-red-500/10 border border-red-500/20 rounded-xl hover:bg-red-500/20 transition-colors cursor-pointer">
              <div className="flex justify-between items-start">
                <h3 className="text-red-400 font-semibold text-sm">Organized Phishing Ring</h3>
                <span className="text-xs text-slate-500">10m ago</span>
              </div>
              <p className="text-slate-300 text-sm mt-2">AI correlation detected 2 new cases linked to +91-8888888888 (T1566).</p>
            </div>
            
            <div className="p-4 bg-amber-500/10 border border-amber-500/20 rounded-xl hover:bg-amber-500/20 transition-colors cursor-pointer">
              <div className="flex justify-between items-start">
                <h3 className="text-amber-400 font-semibold text-sm">Tech Support Scam Spike</h3>
                <span className="text-xs text-slate-500">1h ago</span>
              </div>
              <p className="text-slate-300 text-sm mt-2">Unusual volume of impersonation scams reported in the last 24 hours.</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
