"use client";

import React from 'react';
import { History, Shield, LogIn, Database, FileText } from 'lucide-react';
import { SyntheticBadge } from '@/components/SyntheticBadge';

export default function AuditLogsPage() {
  const auditLogs = [
    { id: "al-01", timestamp: "2025-08-15 09:30:12", user: "Admin (adm-01)", action: "DATASET_ONBOARDED", resource: "students_v2.csv", ip: "192.168.1.100", status: "SUCCESS" },
    { id: "al-02", timestamp: "2025-08-15 09:35:05", user: "Admin (adm-01)", action: "MODEL_TRAINED", resource: "XGBoost Classifier", ip: "192.168.1.100", status: "SUCCESS" },
    { id: "al-03", timestamp: "2025-08-15 10:15:22", user: "Lecturer (lec-01)", action: "INTERVENTION_CREATED", resource: "STU-104", ip: "10.0.0.55", status: "SUCCESS" },
    { id: "al-04", timestamp: "2025-08-15 11:42:10", user: "System", action: "RISK_PREDICTION_BATCH", resource: "1540 records", ip: "localhost", status: "SUCCESS" },
    { id: "al-05", timestamp: "2025-08-15 14:05:33", user: "Mentor (men-02)", action: "INTERVENTION_UPDATED", resource: "STU-105", ip: "10.0.0.88", status: "SUCCESS" },
  ];

  return (
    <div className="space-y-8 max-w-5xl mx-auto">
      <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm flex items-center justify-between">
        <div>
          <div className="flex items-center gap-2 mb-1">
            <h1 className="text-2xl font-bold text-slate-900">System & Security Audit Logs</h1>
            <SyntheticBadge text="Audit Engine Active" />
          </div>
          <p className="text-xs text-slate-500">
            Immutable log of all user actions, dataset onboarding, model training, and intervention triggers.
          </p>
        </div>
      </div>

      <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
        <h2 className="text-sm font-bold text-slate-800">Recent Activity</h2>

        <div className="border border-slate-200 rounded-xl overflow-hidden text-xs">
          <table className="w-full text-left">
            <thead className="bg-slate-100 text-slate-600 font-semibold border-b border-slate-200">
              <tr>
                <th className="p-3">Timestamp (UTC)</th>
                <th className="p-3">Actor</th>
                <th className="p-3">Action Type</th>
                <th className="p-3">Resource / Target</th>
                <th className="p-3">IP Address</th>
                <th className="p-3">Status</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100 font-medium text-slate-700">
              {auditLogs.map((log) => (
                <tr key={log.id} className="hover:bg-slate-50">
                  <td className="p-3 text-slate-500 font-mono text-[11px]">{log.timestamp}</td>
                  <td className="p-3 font-bold text-slate-900">{log.user}</td>
                  <td className="p-3">
                    <span className="px-2 py-0.5 rounded text-[10px] font-bold bg-slate-100 text-slate-700 border border-slate-200">
                      {log.action}
                    </span>
                  </td>
                  <td className="p-3 text-slate-600 font-mono text-[11px]">{log.resource}</td>
                  <td className="p-3 text-slate-400 font-mono text-[10px]">{log.ip}</td>
                  <td className="p-3">
                     <span className="px-2 py-0.5 rounded text-[10px] font-bold bg-emerald-100 text-emerald-700">
                      {log.status}
                    </span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
