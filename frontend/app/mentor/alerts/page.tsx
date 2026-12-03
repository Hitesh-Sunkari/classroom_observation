"use client";

import React from 'react';
import { Bell, AlertTriangle, Clock, CheckCircle2, XCircle } from 'lucide-react';
import { SyntheticBadge } from '@/components/SyntheticBadge';

export default function MentorAlertsPage() {
  const alerts = [
    { id: "alt-01", type: "RISK_ESCALATION", student: "Student D (STU-104)", message: "Risk level escalated to HIGH based on recent predictive model execution.", timestamp: "2 hours ago", status: "UNREAD", priority: "HIGH" },
    { id: "alt-02", type: "ATTENDANCE_DROP", student: "Student E (STU-105)", message: "Consecutive absences detected (3 days). Attendance dropped to 78%.", timestamp: "5 hours ago", status: "UNREAD", priority: "HIGH" },
    { id: "alt-03", type: "INTERVENTION_UPDATE", student: "Student F (STU-106)", message: "Intervention marked as COMPLETED by Lecturer (CS301).", timestamp: "1 day ago", status: "READ", priority: "LOW" },
    { id: "alt-04", type: "SYSTEM", student: "All Cohort", message: "Mid-semester risk batch prediction completed successfully.", timestamp: "2 days ago", status: "READ", priority: "LOW" }
  ];

  return (
    <div className="space-y-8 max-w-4xl mx-auto">
      <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm flex items-center justify-between">
        <div>
          <div className="flex items-center gap-2 mb-1">
            <h1 className="text-2xl font-bold text-slate-900">Risk & Attendance Alerts</h1>
            <SyntheticBadge text="Mentor View Active" />
          </div>
          <p className="text-xs text-slate-500">
            Real-time notifications regarding your mentees' academic shifts and early warning flags.
          </p>
        </div>
      </div>

      <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
        <div className="flex items-center justify-between mb-4">
          <h2 className="text-sm font-bold text-slate-800">Alert Feed</h2>
          <button className="text-[11px] font-bold text-blue-600 hover:text-blue-800 flex items-center gap-1">
            <CheckCircle2 className="w-3.5 h-3.5" />
            Mark all as read
          </button>
        </div>

        <div className="space-y-3">
          {alerts.map((alert) => (
            <div key={alert.id} className={`p-4 rounded-xl border flex gap-4 ${alert.status === 'UNREAD' ? 'bg-blue-50/30 border-blue-100' : 'bg-white border-slate-100'}`}>
              <div className="mt-0.5">
                {alert.priority === 'HIGH' ? (
                   <div className="w-8 h-8 rounded-full bg-red-100 text-red-600 flex items-center justify-center">
                     <AlertTriangle className="w-4 h-4" />
                   </div>
                ) : (
                   <div className="w-8 h-8 rounded-full bg-slate-100 text-slate-500 flex items-center justify-center">
                     <Bell className="w-4 h-4" />
                   </div>
                )}
              </div>
              <div className="flex-grow">
                <div className="flex justify-between items-start">
                  <div>
                    <h3 className={`text-sm font-bold ${alert.status === 'UNREAD' ? 'text-slate-900' : 'text-slate-700'}`}>
                      {alert.student}
                    </h3>
                    <p className={`text-xs mt-1 ${alert.status === 'UNREAD' ? 'text-slate-700 font-medium' : 'text-slate-500'}`}>
                      {alert.message}
                    </p>
                  </div>
                  <div className="flex items-center gap-1 text-[10px] text-slate-400 font-medium whitespace-nowrap">
                    <Clock className="w-3 h-3" />
                    {alert.timestamp}
                  </div>
                </div>
                {alert.status === 'UNREAD' && (
                  <div className="mt-3 flex gap-2">
                    <button className="px-3 py-1.5 bg-blue-600 text-white rounded text-[10px] font-bold shadow-sm hover:bg-blue-700 transition">Take Action</button>
                    <button className="px-3 py-1.5 bg-slate-100 text-slate-700 rounded text-[10px] font-bold hover:bg-slate-200 transition">Dismiss</button>
                  </div>
                )}
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
