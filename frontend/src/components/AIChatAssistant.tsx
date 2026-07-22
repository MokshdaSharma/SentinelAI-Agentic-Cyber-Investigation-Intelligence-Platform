import React, { useState, useRef, useEffect } from 'react';
import { Send, Bot, User, Sparkles } from 'lucide-react';
import { motion, AnimatePresence } from 'framer-motion';

interface Message {
  id: string;
  sender: 'ai' | 'user';
  text: string;
  isTyping?: boolean;
}

export const AIChatAssistant = () => {
  const [messages, setMessages] = useState<Message[]>([
    {
      id: '1',
      sender: 'ai',
      text: 'Hello. I am SentinelAI. How can I assist you with your legal or cybercrime query today?'
    }
  ]);
  const [input, setInput] = useState('');
  const messagesEndRef = useRef<HTMLDivElement>(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSend = (e: React.FormEvent) => {
    e.preventDefault();
    if (!input.trim()) return;

    const userMsg: Message = { id: Date.now().toString(), sender: 'user', text: input };
    setMessages(prev => [...prev, userMsg]);
    setInput('');
    
    // Simulate AI thinking and responding
    const thinkingId = (Date.now() + 1).toString();
    setMessages(prev => [...prev, { id: thinkingId, sender: 'ai', text: '', isTyping: true }]);
    
    setTimeout(() => {
      setMessages(prev => prev.map(msg => 
        msg.id === thinkingId 
          ? { ...msg, text: 'Based on the BNS and IT Act 2000, if you have received a suspicious link that led to financial loss, this falls under Section 66D (Cheating by Personation). Please ensure you include screenshots of the SMS in your complaint.', isTyping: false }
          : msg
      ));
    }, 2000);
  };

  return (
    <div className="flex flex-col h-full bg-cyber-800 rounded-2xl border border-slate-700/50 shadow-2xl overflow-hidden relative">
      {/* Decorative top glow */}
      <div className="absolute top-0 left-0 right-0 h-1 bg-gradient-to-r from-neon-blue to-neon-purple shadow-[0_0_10px_rgba(0,240,255,0.8)]"></div>
      
      <div className="p-4 border-b border-slate-700/50 flex items-center space-x-3 bg-cyber-900/50">
        <div className="w-10 h-10 rounded-full bg-neon-blue/10 flex items-center justify-center border border-neon-blue/30 shadow-[0_0_10px_rgba(0,240,255,0.2)]">
          <Bot className="w-6 h-6 text-neon-blue" />
        </div>
        <div>
          <h3 className="font-bold text-slate-100 flex items-center">
            Legal AI Assistant <Sparkles className="w-4 h-4 text-neon-purple ml-2" />
          </h3>
          <p className="text-xs text-neon-blue animate-pulse">Online & Ready</p>
        </div>
      </div>

      <div className="flex-1 p-4 overflow-y-auto space-y-4 custom-scrollbar">
        <AnimatePresence>
          {messages.map((msg) => (
            <motion.div
              key={msg.id}
              initial={{ opacity: 0, y: 10, scale: 0.95 }}
              animate={{ opacity: 1, y: 0, scale: 1 }}
              className={`flex ${msg.sender === 'user' ? 'justify-end' : 'justify-start'}`}
            >
              <div className={`flex max-w-[85%] ${msg.sender === 'user' ? 'flex-row-reverse' : 'flex-row'}`}>
                <div className={`flex-shrink-0 w-8 h-8 rounded-full flex items-center justify-center mt-1 ${
                  msg.sender === 'user' ? 'bg-neon-purple/20 ml-3' : 'bg-neon-blue/20 mr-3'
                }`}>
                  {msg.sender === 'user' ? <User className="w-4 h-4 text-neon-purple" /> : <Bot className="w-4 h-4 text-neon-blue" />}
                </div>
                
                <div className={`p-3 rounded-2xl ${
                  msg.sender === 'user' 
                    ? 'bg-gradient-to-br from-neon-purple/80 to-purple-600/80 text-white rounded-tr-none'
                    : 'bg-slate-800/80 border border-slate-700 text-slate-200 rounded-tl-none'
                }`}>
                  {msg.isTyping ? (
                    <div className="flex space-x-1 items-center h-5 px-2">
                      <div className="w-2 h-2 bg-neon-blue rounded-full animate-bounce" style={{ animationDelay: '0ms' }} />
                      <div className="w-2 h-2 bg-neon-blue rounded-full animate-bounce" style={{ animationDelay: '150ms' }} />
                      <div className="w-2 h-2 bg-neon-blue rounded-full animate-bounce" style={{ animationDelay: '300ms' }} />
                    </div>
                  ) : (
                    <p className="text-sm leading-relaxed">{msg.text}</p>
                  )}
                </div>
              </div>
            </motion.div>
          ))}
        </AnimatePresence>
        <div ref={messagesEndRef} />
      </div>

      <div className="p-4 bg-cyber-900/80 border-t border-slate-700/50">
        <form onSubmit={handleSend} className="relative flex items-center">
          <input
            type="text"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder="Ask about cyber laws or how to file..."
            className="w-full bg-cyber-800 border border-slate-700 text-slate-200 rounded-full py-3 pl-4 pr-12 focus:outline-none focus:border-neon-blue focus:ring-1 focus:ring-neon-blue transition-all"
          />
          <button
            type="submit"
            disabled={!input.trim()}
            className="absolute right-2 p-2 rounded-full bg-neon-blue hover:bg-blue-400 text-cyber-900 disabled:opacity-50 transition-colors"
          >
            <Send className="w-4 h-4" />
          </button>
        </form>
      </div>
    </div>
  );
};
