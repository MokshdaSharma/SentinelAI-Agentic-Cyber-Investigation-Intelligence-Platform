import { useEffect, useRef, useState, useCallback } from 'react';
import ForceGraph2D from 'react-force-graph-2d';
import { motion } from 'framer-motion';
import { Maximize2, Minimize2, ZoomIn, ZoomOut } from 'lucide-react';

interface ThreatGraphProps {
  data: {
    nodes: any[];
    links: any[];
  };
}

export const ThreatGraph = ({ data }: ThreatGraphProps) => {
  const fgRef = useRef<any>();
  const containerRef = useRef<HTMLDivElement>(null);
  const [dimensions, setDimensions] = useState({ width: 800, height: 600 });
  const [isFullscreen, setIsFullscreen] = useState(false);

  useEffect(() => {
    const updateDimensions = () => {
      if (containerRef.current) {
        setDimensions({
          width: containerRef.current.clientWidth,
          height: containerRef.current.clientHeight
        });
      }
    };
    
    updateDimensions();
    window.addEventListener('resize', updateDimensions);
    return () => window.removeEventListener('resize', updateDimensions);
  }, [isFullscreen]);

  const toggleFullscreen = () => setIsFullscreen(!isFullscreen);
  const zoomIn = () => fgRef.current?.zoom(fgRef.current.zoom() * 1.2, 400);
  const zoomOut = () => fgRef.current?.zoom(fgRef.current.zoom() / 1.2, 400);

  const paintNode = useCallback((node: any, ctx: CanvasRenderingContext2D, globalScale: number) => {
    const label = node.name || node.title || node.id;
    const fontSize = 12 / globalScale;
    ctx.font = `${fontSize}px Sans-Serif`;
    
    // Set color based on node type
    let color = '#3b82f6'; // default blue
    let radius = 5;
    
    if (node.type === 'complaint') { color = '#ec4899'; radius = 6; } // pink
    if (node.type === 'threat_actor') { color = '#ef4444'; radius = 8; } // red
    if (node.type === 'cve') { color = '#f59e0b'; radius = 5; } // amber
    if (node.type === 'tactic' || node.type === 'technique') { color = '#8b5cf6'; radius = 4; } // purple
    if (node.type === 'phone' || node.type === 'citizen') { color = '#10b981'; radius = 4; } // emerald
    
    // Draw node circle with glow
    ctx.beginPath();
    ctx.arc(node.x, node.y, radius, 0, 2 * Math.PI, false);
    ctx.fillStyle = color;
    ctx.shadowColor = color;
    ctx.shadowBlur = 10;
    ctx.fill();
    
    // Draw label
    ctx.shadowBlur = 0;
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillStyle = '#e2e8f0';
    ctx.fillText(label, node.x, node.y + radius + (4 / globalScale));
  }, []);

  return (
    <motion.div 
      initial={{ opacity: 0, scale: 0.95 }}
      animate={{ opacity: 1, scale: 1 }}
      className={`glass-panel overflow-hidden relative flex flex-col ${isFullscreen ? 'fixed inset-4 z-50' : 'h-[600px] w-full'}`}
    >
      {/* Header controls */}
      <div className="absolute top-0 left-0 right-0 z-10 p-4 flex justify-between items-center pointer-events-none">
        <h3 className="text-xl font-bold text-slate-200 pointer-events-auto bg-cyber-900/50 px-4 py-2 rounded-lg backdrop-blur-sm border border-white/5">
          Global Intelligence Graph
        </h3>
        
        <div className="flex space-x-2 pointer-events-auto bg-cyber-900/50 p-1.5 rounded-lg backdrop-blur-sm border border-white/5">
          <button onClick={zoomIn} className="p-2 hover:bg-white/10 rounded-md text-slate-300 transition-colors">
            <ZoomIn className="w-5 h-5" />
          </button>
          <button onClick={zoomOut} className="p-2 hover:bg-white/10 rounded-md text-slate-300 transition-colors">
            <ZoomOut className="w-5 h-5" />
          </button>
          <button onClick={toggleFullscreen} className="p-2 hover:bg-white/10 rounded-md text-slate-300 transition-colors">
            {isFullscreen ? <Minimize2 className="w-5 h-5" /> : <Maximize2 className="w-5 h-5" />}
          </button>
        </div>
      </div>

      {/* Graph Container */}
      <div ref={containerRef} className="flex-1 w-full bg-cyber-900/30">
        {data && data.nodes.length > 0 ? (
          <ForceGraph2D
            ref={fgRef}
            width={dimensions.width}
            height={dimensions.height}
            graphData={data}
            nodeCanvasObject={paintNode}
            nodeLabel="id"
            linkColor={() => 'rgba(255,255,255,0.15)'}
            linkWidth={1}
            linkDirectionalParticles={2}
            linkDirectionalParticleSpeed={d => 0.005}
            backgroundColor="transparent"
            cooldownTicks={100}
            onEngineStop={() => fgRef.current?.zoomToFit(400, 50)}
          />
        ) : (
          <div className="flex h-full items-center justify-center text-slate-500">
            No intelligence data available
          </div>
        )}
      </div>
      
      {/* Legend */}
      <div className="absolute bottom-4 left-4 z-10 pointer-events-auto bg-cyber-900/50 p-3 rounded-lg backdrop-blur-sm border border-white/5 text-xs">
        <div className="font-semibold mb-2 text-slate-300">Entity Legend</div>
        <div className="grid grid-cols-2 gap-x-4 gap-y-2">
          <div className="flex items-center space-x-2"><span className="w-3 h-3 rounded-full bg-pink-500 shadow-[0_0_8px_#ec4899]"></span><span>Complaint</span></div>
          <div className="flex items-center space-x-2"><span className="w-3 h-3 rounded-full bg-red-500 shadow-[0_0_8px_#ef4444]"></span><span>Threat Actor</span></div>
          <div className="flex items-center space-x-2"><span className="w-3 h-3 rounded-full bg-purple-500 shadow-[0_0_8px_#8b5cf6]"></span><span>MITRE Tactic</span></div>
          <div className="flex items-center space-x-2"><span className="w-3 h-3 rounded-full bg-amber-500 shadow-[0_0_8px_#f59e0b]"></span><span>Vulnerability</span></div>
          <div className="flex items-center space-x-2"><span className="w-3 h-3 rounded-full bg-emerald-500 shadow-[0_0_8px_#10b981]"></span><span>Citizen/Phone</span></div>
        </div>
      </div>
    </motion.div>
  );
};
