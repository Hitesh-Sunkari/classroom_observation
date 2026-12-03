"use client";

import React from 'react';
import { UserCheck, ShieldCheck, HeartPulse, Bell, Calendar } from 'lucide-react';
import { SyntheticBadge } from '@/components/SyntheticBadge';

export default function ParentDashboard() {
  return (
    <div className="space-y-8 max-w-5xl mx-auto">
      <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm flex items-center justify-between">
        <div>
          <div className="flex items-center gap-2 mb-1">
            <h1 className="text-2xl font-bold text-slate-900">Parent & Guardian Portal</h1>
            <SyntheticBadge text="Consent-Verified Access" />
          </div>
          <p className="text-xs text-slate-500">
            View authorized student attendance summaries, overall academic progress, and institutional notifications.
          </p>
        </div>

        <div className="flex items-center gap-1.5 px-3 py-1 bg-emerald-50 text-emerald-700 text-xs font-bold rounded-lg border border-emerald-200">
          <ShieldCheck className="w-4 h-4 text-emerald-600" />
          <span>Student Consent Verified</span>
        </div>
      </div>

      <div className="grid grid-cols-1 sm:grid-cols-3 gap-5">
        <div className="bg-white p-5 rounded-2xl border border-slate-200 shadow-sm space-y-2">
          <span className="text-xs font-semibold text-slate-500 uppercase">Linked Student</span>
          <div className="text-lg font-extrabold text-slate-900">Student D (STU-104)</div>
          <div className="text-[11px] text-slate-500">B.Tech Computer Science</div>
        </div>
        <div className="bg-white p-5 rounded-2xl border border-slate-200 shadow-sm space-y-2">
          <span className="text-xs font-semibold text-slate-500 uppercase">Overall Attendance</span>
          <div className="text-2xl font-extrabold text-amber-500">58.0%</div>
          <div className="text-[11px] text-red-600 font-medium">Requires attendance improvement</div>
        </div>
        <div className="bg-white p-5 rounded-2xl border border-slate-200 shadow-sm space-y-2">
          <span className="text-xs font-semibold text-slate-500 uppercase">Academic Status</span>
          <div className="text-lg font-extrabold text-slate-900">Under Mentorship Plan</div>
          <div className="text-[11px] text-emerald-600 font-medium">Mentor: Dr. Elena Rostova</div>
        </div>
      </div>

      <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
        <h2 className="text-sm font-bold text-slate-800">Authorized Progress Updates & Alerts</h2>
        <div className="space-y-3">
          <div className="p-4 bg-slate-50 border border-slate-200 rounded-xl space-y-1">
            <div className="flex items-center justify-between">
              <span className="text-xs font-bold text-slate-900">Academic Mentorship Plan Started</span>
              <span className="text-[10px] text-slate-400 font-mono">2026-08-01</span>
            </div>
            <p className="text-xs text-slate-600">
              An academic counseling plan was initiated to support attendance recovery and quiz preparation.
            </p>
          </div>
        </div>
      </div>
    </div>
  );
}
