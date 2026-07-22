import React from 'react';

export default function PoliceDashboard() {
  return (
    <div className="min-h-screen bg-dark-900 text-slate-300 p-8">
      <header className="mb-8 border-b border-dark-800 pb-4 flex justify-between items-center">
        <h1 className="text-3xl font-bold text-white">Investigation Dashboard</h1>
        <div className="flex space-x-4">
          <button className="bg-dark-800 hover:bg-dark-700 text-white px-4 py-2 rounded-lg transition-colors">Active Cases</button>
          <button className="bg-primary-600 hover:bg-primary-500 text-white px-4 py-2 rounded-lg transition-colors">Graph Intelligence</button>
        </div>
      </header>
      
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        <div className="lg:col-span-2 space-y-6">
          <div className="bg-dark-800 rounded-xl p-6 border border-dark-700 shadow-xl">
            <h2 className="text-xl font-semibold text-white mb-4">Case Timeline & AI Insights</h2>
            <div className="h-64 flex items-center justify-center bg-dark-900 rounded-lg border border-dark-700 border-dashed">
              <span className="text-slate-500">Select a case to view AI summary</span>
            </div>
          </div>
          
          <div className="bg-dark-800 rounded-xl p-6 border border-dark-700 shadow-xl">
            <h2 className="text-xl font-semibold text-white mb-4">Graph Intelligence (Fraud Rings)</h2>
            <div className="h-80 flex items-center justify-center bg-dark-900 rounded-lg border border-dark-700 border-dashed">
              <span className="text-slate-500">NetworkX Graph Visualization</span>
            </div>
          </div>
        </div>
        
        <div className="bg-dark-800 rounded-xl p-6 border border-dark-700 shadow-xl">
          <h2 className="text-xl font-semibold text-white mb-4">Pending Cases</h2>
          <div className="space-y-4">
            <div className="bg-dark-900 p-4 rounded-lg cursor-pointer hover:border-primary-500 border border-transparent transition-colors">
              <h3 className="text-white font-medium">Financial Fraud - Phishing</h3>
              <p className="text-sm text-slate-400 mt-1">Status: Open</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
