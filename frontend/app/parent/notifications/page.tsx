"use client";

import React from 'react';
import { Bell, ShieldAlert, CheckCircle2 } from 'lucide-react';
import { SyntheticBadge } from '@/components/SyntheticBadge';

export default function ParentNotificationsPage() {
  const notifications = [
    { id: "pnot-01", type: "ALERT", icon: ShieldAlert, color: "text-amber-600", bg: "bg-amber-100", title: "Attendance Drop Notice", message: "STU-104 has missed 3 consecutive days of classes.", time: "Yesterday", unread: true },
    { id: "pnot-02", type: "INFO", icon: Bell, color: "text-blue-600", bg: "bg-blue-100", title: "Term Assessment Results", message: "Mid-term results have been published.", time: "1 week ago", unread: false },
    { id: "pnot-03", type: "SUCCESS", icon: CheckCircle2, color: "text-emerald-600", bg: "bg-emerald-100", title: "Intervention Completed", message: "The scheduled academic check-in with the mentor has been successfully completed.", time: "2 weeks ago", unread: false }
  ];

  return (
    <div className="space-y-8 max-w-4xl mx-auto">
      <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm flex items-center justify-between">
        <div>
          <div className="flex items-center gap-2 mb-1">
            <h1 className="text-2xl font-bold text-slate-900">Parent / Guardian Alerts</h1>
            <SyntheticBadge text="Consent-Verified Active" />
          </div>
          <p className="text-xs text-slate-500">
            Important notices regarding your student's academic standing and attendance.
          </p>
        </div>
      </div>

      <div className="bg-white rounded-2xl border border-slate-200 shadow-sm overflow-hidden">
        <div className="p-4 border-b border-slate-100 bg-slate-50 flex justify-between items-center">
          <span className="text-xs font-bold text-slate-600">Recent Notifications</span>
          <button className="text-[11px] font-bold text-blue-600 hover:text-blue-800">Mark all as read</button>
        </div>
        <div className="divide-y divide-slate-100">
          {notifications.map((notif) => {
            const Icon = notif.icon;
            return (
              <div key={notif.id} className={`p-5 flex gap-4 ${notif.unread ? 'bg-white' : 'bg-slate-50'}`}>
                <div className={`mt-1 w-10 h-10 rounded-full flex items-center justify-center flex-shrink-0 ${notif.bg} ${notif.color}`}>
                  <Icon className="w-5 h-5" />
                </div>
                <div className="flex-grow">
                  <div className="flex justify-between items-start">
                    <h3 className={`text-sm font-bold ${notif.unread ? 'text-slate-900' : 'text-slate-700'}`}>{notif.title}</h3>
                    <span className="text-[10px] text-slate-400 font-medium whitespace-nowrap">{notif.time}</span>
                  </div>
                  <p className={`text-xs mt-1 ${notif.unread ? 'text-slate-700 font-medium' : 'text-slate-500'}`}>
                    {notif.message}
                  </p>
                </div>
                {notif.unread && (
                  <div className="w-2 h-2 bg-amber-500 rounded-full mt-2 flex-shrink-0" />
                )}
              </div>
            );
          })}
        </div>
      </div>
    </div>
  );
}
