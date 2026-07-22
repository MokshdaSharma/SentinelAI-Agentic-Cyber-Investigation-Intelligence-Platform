import { ReactNode } from 'react';
import { useNavigate, useLocation } from 'react-router-dom';
import { useDispatch, useSelector } from 'react-redux';
import { LogOut, LayoutDashboard, FileText, Settings, ShieldAlert } from 'lucide-react';
import { logout } from '../store/authSlice';
import type { RootState } from '../store';
import { motion } from 'framer-motion';

interface DashboardLayoutProps {
  children: ReactNode;
}

export const DashboardLayout = ({ children }: DashboardLayoutProps) => {
  const dispatch = useDispatch();
  const navigate = useNavigate();
  const location = useLocation();
  const user = useSelector((state: RootState) => state.auth.user);

  const handleLogout = () => {
    dispatch(logout());
    navigate('/login');
  };

  const navItems = [
    { name: 'Dashboard', path: user?.role === 'police' || user?.role === 'admin' ? '/police-dashboard' : '/citizen-portal', icon: LayoutDashboard },
    { name: 'Complaints', path: '#', icon: FileText },
    { name: 'Threat Intel', path: '#', icon: ShieldAlert, show: user?.role === 'police' },
    { name: 'Settings', path: '#', icon: Settings },
  ];

  return (
    <div className="flex h-screen overflow-hidden bg-cyber-900 text-slate-200">
      {/* Sidebar */}
      <motion.aside 
        initial={{ x: -250 }}
        animate={{ x: 0 }}
        className="w-64 glass-panel border-r border-slate-800 flex flex-col justify-between m-4 rounded-2xl z-10"
      >
        <div>
          <div className="p-6 flex items-center space-x-3">
            <div className="w-10 h-10 rounded-xl bg-gradient-to-br from-neon-blue to-neon-purple flex items-center justify-center shadow-[0_0_15px_rgba(0,240,255,0.5)]">
              <ShieldAlert className="text-cyber-900 w-6 h-6" />
            </div>
            <span className="text-xl font-bold text-gradient tracking-wider">SentinelAI</span>
          </div>

          <nav className="mt-6 px-4 space-y-2">
            {navItems.filter(item => item.show !== false).map((item) => (
              <button
                key={item.name}
                onClick={() => item.path !== '#' && navigate(item.path)}
                className={`w-full flex items-center space-x-3 px-4 py-3 rounded-xl transition-all duration-300 ${
                  location.pathname === item.path 
                    ? 'bg-neon-blue/10 text-neon-blue border border-neon-blue/20 glow-box' 
                    : 'text-slate-400 hover:text-slate-200 hover:bg-white/5'
                }`}
              >
                <item.icon className="w-5 h-5" />
                <span className="font-medium">{item.name}</span>
              </button>
            ))}
          </nav>
        </div>

        <div className="p-4 border-t border-slate-800">
          <div className="flex items-center space-x-3 mb-4 px-2">
            <div className="w-10 h-10 rounded-full bg-slate-800 flex items-center justify-center border border-slate-700">
              <span className="text-neon-blue font-bold">{user?.full_name?.charAt(0) || 'U'}</span>
            </div>
            <div>
              <p className="text-sm font-semibold text-slate-200">{user?.full_name}</p>
              <p className="text-xs text-slate-500 capitalize">{user?.role}</p>
            </div>
          </div>
          <button
            onClick={handleLogout}
            className="w-full flex items-center justify-center space-x-2 px-4 py-2.5 rounded-xl text-slate-400 hover:text-neon-pink hover:bg-neon-pink/10 transition-colors"
          >
            <LogOut className="w-5 h-5" />
            <span>Logout</span>
          </button>
        </div>
      </motion.aside>

      {/* Main Content Wrapper */}
      <main className="flex-1 overflow-x-hidden overflow-y-auto relative">
        {/* Background glow effects */}
        <div className="absolute top-[-10%] left-[-10%] w-[40%] h-[40%] bg-neon-purple/20 rounded-full blur-[120px] pointer-events-none" />
        <div className="absolute bottom-[-10%] right-[-10%] w-[40%] h-[40%] bg-neon-blue/10 rounded-full blur-[120px] pointer-events-none" />
        
        <div className="p-8 h-full z-10 relative">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.1 }}
            className="h-full"
          >
            {children}
          </motion.div>
        </div>
      </main>
    </div>
  );
};
