import React from 'react';

export default function CitizenPortal() {
  return (
    <div className="min-h-screen bg-slate-50 p-8">
      <div className="max-w-4xl mx-auto">
        <h1 className="text-4xl font-bold text-slate-900 mb-8">Citizen Portal</h1>
        
        <div className="bg-white rounded-xl shadow-sm p-6 border border-slate-200 mb-8">
          <h2 className="text-2xl font-semibold mb-4 text-slate-800">File a Cybercrime Complaint</h2>
          <form className="space-y-6">
            <div>
              <label className="block text-slate-700 font-medium mb-2">Title</label>
              <input type="text" className="w-full border border-slate-300 rounded-lg p-3" placeholder="Brief summary of the incident" />
            </div>
            <div>
              <label className="block text-slate-700 font-medium mb-2">Description</label>
              <textarea className="w-full border border-slate-300 rounded-lg p-3 h-32" placeholder="Detailed description..."></textarea>
            </div>
            <div>
              <label className="block text-slate-700 font-medium mb-2">Evidence (Images/Audio)</label>
              <input type="file" multiple className="w-full border border-slate-300 rounded-lg p-3 bg-slate-50" />
            </div>
            <button type="button" className="bg-primary-600 hover:bg-primary-700 text-white font-semibold py-3 px-6 rounded-lg transition-colors">
              Submit Complaint
            </button>
          </form>
        </div>
        
        <div className="bg-white rounded-xl shadow-sm p-6 border border-slate-200">
          <h2 className="text-2xl font-semibold mb-4 text-slate-800">My Complaints</h2>
          <p className="text-slate-500">No complaints filed yet.</p>
        </div>
      </div>
    </div>
  );
}
