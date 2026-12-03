"use client";

import React from 'react';
import { Bell, MessageSquare, Info, CalendarCheck } from 'lucide-react';
import { SyntheticBadge } from '@/components/SyntheticBadge';

export default function StudentNotificationsPage() {
  const notifications = [
    { id: "not-01", type: "INFO", icon: Info, title: "Mid-Term Grades Published", message: "Your scores for CS301 and CS302 are now available.", time: "4 hours ago", unread: true },
    { id: "not-02", type: "ACTION", icon: CalendarCheck, title: "Mentor Check-in Scheduled", message: "Reminder: Sync with Mentor Smith tomorrow at 10:00 AM.", time: "1 day ago", unread: false },
    { id: "not-03", type: "MESSAGE", icon: MessageSquare, title: "New Message from Lecturer", message: "Prof. Johnson shared supplementary materials for graph theory.", time: "2 days ago", unread: false }
  ];

  return (
    <div className="space-y-8 max-w-4xl mx-auto">
      <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm flex items-center justify-between">
        <div>
          <div className="flex items-center gap-2 mb-1">
            <h1 className="text-2xl font-bold text-slate-900">My Notifications</h1>
            <SyntheticBadge text="Student View Active" />
          </div>
          <p className="text-xs text-slate-500">
            Stay updated on grades, mentor communications, and academic events.
          </p>
        </div>
      </div>

      <div className="bg-white rounded-2xl border border-slate-200 shadow-sm overflow-hidden">
        <div className="divide-y divide-slate-100">
          {notifications.map((notif) => {
            const Icon = notif.icon;
            return (
              <div key={notif.id} className={`p-5 flex gap-4 ${notif.unread ? 'bg-blue-50/50' : 'bg-white hover:bg-slate-50'}`}>
                <div className={`mt-1 w-10 h-10 rounded-full flex items-center justify-center flex-shrink-0 ${notif.unread ? 'bg-blue-100 text-blue-600' : 'bg-slate-100 text-slate-500'}`}>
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
                  <div className="w-2 h-2 bg-blue-600 rounded-full mt-2 flex-shrink-0" />
                )}
              </div>
            );
          })}
        </div>
      </div>
    </div>
  );
}
