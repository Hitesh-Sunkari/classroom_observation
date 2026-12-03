import React from 'react';
import { AlertTriangle, Database } from 'lucide-react';

interface Props {
  text?: string;
  isModel?: boolean;
}

export const SyntheticBadge: React.FC<Props> = ({ text = "Synthetic Demo Data Active", isModel = false }) => {
  return (
    <div className="inline-flex items-center gap-1.5 px-3 py-1 bg-amber-500/10 border border-amber-500/30 rounded-full text-amber-600 text-xs font-semibold shadow-sm">
      {isModel ? <AlertTriangle className="w-3.5 h-3.5" /> : <Database className="w-3.5 h-3.5" />}
      <span>{isModel ? "Synthetic Demonstration Model" : text}</span>
    </div>
  );
};
