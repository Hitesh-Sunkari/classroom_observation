"use client";

import React from 'react';
import Link from 'next/link';
import { HeartPulse, BookOpen, Lightbulb, Bell, ArrowRight, ShieldCheck } from 'lucide-react';
import { SyntheticBadge } from '@/components/SyntheticBadge';

export default function StudentDashboard() {
  return (
    <div className="space-y-8 max-w-5xl mx-auto">
      {/* Header */}
      <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm flex items-center justify-between">
        <div>
          <div className="flex items-center gap-2 mb-1">
            <h1 className="text-2xl font-bold text-slate-900">My Academic Success Portal</h1>
            <SyntheticBadge text="Supportive Observation Active" />
          </div>
          <p className="text-xs text-slate-500">
            Personalized insights, academic health tracker, evidence-backed tips, and upcoming assessment deadlines.
          </p>
        </div>

        <Link
          href="/student/STU-104/360"
          className="px-4 py-2 bg-blue-600 hover:bg-blue-700 text-white rounded-xl text-xs font-semibold shadow-md flex items-center gap-2"
        >
          <span>View My Student 360</span>
          <ArrowRight className="w-4 h-4" />
        </Link>
      </div>

      {/* Academic Health Card */}
      <div className="p-6 bg-gradient-to-r from-blue-900 to-indigo-900 text-white rounded-2xl shadow-xl space-y-4">
        <div className="flex items-center justify-between">
          <div className="flex items-center gap-2">
            <HeartPulse className="w-5 h-5 text-emerald-400" />
            <span className="text-xs font-bold uppercase tracking-wider text-blue-200">Academic Health Status</span>
          </div>
          <span className="px-3 py-1 bg-amber-500/20 border border-amber-400/40 text-amber-300 rounded-full text-xs font-bold">
            Improvement Opportunity Detected
          </span>
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-3 gap-4 pt-2 border-t border-blue-800">
          <div>
            <span className="text-[11px] text-blue-300 block uppercase">Current GPA / Marks</span>
            <span className="text-2xl font-extrabold">2.10 CGPA (52.5%)</span>
          </div>
          <div>
            <span className="text-[11px] text-blue-300 block uppercase">Class Attendance</span>
            <span className="text-2xl font-extrabold text-amber-300">58.0%</span>
          </div>
          <div>
            <span className="text-[11px] text-blue-300 block uppercase">Predicted Next Target</span>
            <span className="text-2xl font-extrabold text-emerald-300">72.0% (With Support Plan)</span>
          </div>
        </div>
      </div>

      {/* Supportive Recommendations */}
      <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
        <h2 className="text-sm font-bold text-slate-800 flex items-center gap-2">
          <Lightbulb className="w-4 h-4 text-amber-500" />
          Recommended Actions for Growth
        </h2>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div className="p-4 bg-slate-50 border border-slate-200 rounded-xl space-y-2">
            <span className="px-2 py-0.5 bg-red-100 text-red-700 text-[10px] font-bold rounded">HIGH PRIORITY</span>
            <h3 className="text-xs font-bold text-slate-900">Attendance Booster Target</h3>
            <p className="text-xs text-slate-600">
              Attending the next 6 lectures consecutively will elevate your attendance rate above 70%.
            </p>
          </div>

          <div className="p-4 bg-slate-50 border border-slate-200 rounded-xl space-y-2">
            <span className="px-2 py-0.5 bg-blue-100 text-blue-700 text-[10px] font-bold rounded">SUPPORT</span>
            <h3 className="text-xs font-bold text-slate-900">Data Structures Peer Revision</h3>
            <p className="text-xs text-slate-600">
              Join Dr. Rostova's weekly peer tutoring session on Wednesdays at 4:00 PM.
            </p>
          </div>
        </div>
      </div>
    </div>
  );
}
