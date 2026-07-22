import React from 'react';
import { AIChatAssistant } from '../components/AIChatAssistant';
import { motion } from 'framer-motion';
import { UploadCloud, FileText, CheckCircle } from 'lucide-react';

export default function CitizenPortal() {
  return (
    <div className="flex flex-col h-full">
      <header className="mb-6 pb-4 border-b border-slate-800">
        <h1 className="text-3xl font-bold text-slate-100">Citizen Complaint Portal</h1>
        <p className="text-slate-400 mt-1">Report incidents securely. Our AI will guide you through the process.</p>
      </header>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 h-[calc(100vh-180px)]">
        {/* Left Side: Form & Status */}
        <div className="flex flex-col space-y-6 overflow-y-auto pr-2 custom-scrollbar">
          
          <motion.div 
            initial={{ opacity: 0, x: -20 }}
            animate={{ opacity: 1, x: 0 }}
            className="glass-panel p-6"
          >
            <h2 className="text-xl font-semibold mb-6 text-slate-100 flex items-center">
              <FileText className="w-5 h-5 mr-2 text-neon-blue" />
              File a New Complaint
            </h2>
            <form className="space-y-5">
              <div>
                <label className="block text-slate-300 font-medium mb-2 text-sm">Incident Title</label>
                <input 
                  type="text" 
                  className="w-full bg-cyber-900 border border-slate-700 rounded-xl p-3 text-slate-200 focus:outline-none focus:border-neon-blue focus:ring-1 focus:ring-neon-blue transition-all" 
                  placeholder="e.g., Fraudulent Bank Transfer via Phishing SMS" 
                />
              </div>
              
              <div>
                <label className="block text-slate-300 font-medium mb-2 text-sm">Detailed Description</label>
                <textarea 
                  className="w-full bg-cyber-900 border border-slate-700 rounded-xl p-3 h-32 text-slate-200 focus:outline-none focus:border-neon-blue focus:ring-1 focus:ring-neon-blue transition-all resize-none" 
                  placeholder="Please provide all details, including timelines, amounts lost, and how they contacted you..."
                ></textarea>
              </div>
              
              <div>
                <label className="block text-slate-300 font-medium mb-2 text-sm">Upload Evidence (Images, Audio, PDFs)</label>
                <div className="border-2 border-dashed border-slate-700 rounded-xl p-6 text-center hover:bg-white/5 transition-colors cursor-pointer bg-cyber-900/50">
                  <UploadCloud className="w-8 h-8 text-slate-400 mx-auto mb-2" />
                  <p className="text-sm text-slate-400">Drag & drop files here, or <span className="text-neon-blue">browse</span></p>
                  <p className="text-xs text-slate-500 mt-1">Supports JPG, PNG, MP3, PDF up to 50MB</p>
                </div>
              </div>
              
              <button 
                type="button" 
                className="w-full bg-neon-blue hover:bg-blue-400 text-cyber-900 font-bold py-3 px-6 rounded-xl transition-all shadow-[0_0_15px_rgba(0,240,255,0.4)] flex justify-center items-center mt-4"
              >
                Submit Investigation Request
              </button>
            </form>
          </motion.div>
          
          <motion.div 
            initial={{ opacity: 0, x: -20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ delay: 0.2 }}
            className="glass-panel p-6"
          >
            <h2 className="text-xl font-semibold mb-4 text-slate-100 flex items-center">
              <CheckCircle className="w-5 h-5 mr-2 text-neon-purple" />
              My Active Complaints
            </h2>
            <div className="bg-cyber-900/50 border border-slate-800 rounded-xl p-4 flex justify-between items-center">
              <div>
                <h4 className="font-semibold text-slate-200">Tech Support Scam</h4>
                <p className="text-xs text-slate-400">Filed: Oct 14, 2023</p>
              </div>
              <span className="px-3 py-1 rounded-full bg-amber-500/10 text-amber-400 border border-amber-500/20 text-xs font-bold">Investigating</span>
            </div>
          </motion.div>
          
        </div>

        {/* Right Side: AI Assistant */}
        <motion.div 
          initial={{ opacity: 0, x: 20 }}
          animate={{ opacity: 1, x: 0 }}
          className="h-full pb-4"
        >
          <AIChatAssistant />
        </motion.div>
      </div>
    </div>
  );
}
