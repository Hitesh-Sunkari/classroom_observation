"use client";

import React from 'react';
import Link from 'next/link';
import { Users, AlertTriangle, Clock, CheckCircle2, ArrowUpRight } from 'lucide-react';
import { SyntheticBadge } from '@/components/SyntheticBadge';

export default function MentorDashboard() {
  return (
    <div className="space-y-8">
      <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm flex items-center justify-between">
        <div>
          <div className="flex items-center gap-2 mb-1">
            <h1 className="text-2xl font-bold text-slate-900">Mentor Academic Advising Portal</h1>
            <SyntheticBadge text="Cohort Monitoring" />
          </div>
          <p className="text-xs text-slate-500">
            Track assigned student cohort risk level changes, schedule follow-ups, and manage mentorship intervention plans.
          </p>
        </div>
      </div>

      <div className="grid grid-cols-1 sm:grid-cols-3 gap-5">
        <div className="bg-white p-5 rounded-2xl border border-slate-200 shadow-sm space-y-2">
          <span className="text-xs font-semibold text-slate-500 uppercase">Assigned Mentee Cohort</span>
          <div className="text-2xl font-extrabold text-slate-900">18 Students</div>
          <div className="text-[11px] text-slate-500">B.Tech CS 2nd Year</div>
        </div>
        <div className="bg-white p-5 rounded-2xl border border-slate-200 shadow-sm space-y-2">
          <span className="text-xs font-semibold text-slate-500 uppercase">Risk Level Increased</span>
          <div className="text-2xl font-extrabold text-red-600">1 Student</div>
          <div className="text-[11px] text-red-600 font-medium">Student D (MODERATE ➡️ HIGH)</div>
        </div>
        <div className="bg-white p-5 rounded-2xl border border-slate-200 shadow-sm space-y-2">
          <span className="text-xs font-semibold text-slate-500 uppercase">Pending Follow-ups</span>
          <div className="text-2xl font-extrabold text-amber-500">2 Follow-ups</div>
          <div className="text-[11px] text-slate-500">Scheduled for this week</div>
        </div>
      </div>

      <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
        <h2 className="text-sm font-bold text-slate-800">Assigned Cohort Risk & Intervention Status</h2>
        <div className="border border-slate-200 rounded-xl overflow-hidden text-xs">
          <table className="w-full text-left">
            <thead className="bg-slate-100 text-slate-600 font-semibold border-b border-slate-200">
              <tr>
                <th className="p-3">Student Name</th>
                <th className="p-3">Risk Level</th>
                <th className="p-3">Attendance</th>
                <th className="p-3">Active Intervention</th>
                <th className="p-3">Actions</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100 font-medium text-slate-700">
              <tr className="hover:bg-slate-50">
                <td className="p-3 font-bold text-slate-900">Student D (STU-104)</td>
                <td className="p-3"><span className="px-2 py-0.5 bg-red-100 text-red-700 font-bold rounded text-[10px]">HIGH RISK</span></td>
                <td className="p-3 font-bold text-red-600">58.0%</td>
                <td className="p-3 text-slate-600">Academic Mentorship & Attendance Plan</td>
                <td className="p-3">
                  <Link href="/student/STU-104/360" className="px-2.5 py-1 bg-blue-50 text-blue-700 rounded text-[11px] font-bold">
                    View 360 & Notes
                  </Link>
                </td>
              </tr>
              <tr className="hover:bg-slate-50">
                <td className="p-3 font-bold text-slate-900">Student F (STU-106)</td>
                <td className="p-3"><span className="px-2 py-0.5 bg-emerald-100 text-emerald-700 font-bold rounded text-[10px]">LOW RISK</span></td>
                <td className="p-3 font-bold text-slate-700">88.0%</td>
                <td className="p-3 text-slate-500">Completed Mentorship (Outcome: Improved)</td>
                <td className="p-3">
                  <Link href="/student/STU-106/360" className="px-2.5 py-1 bg-slate-100 text-slate-700 rounded text-[11px] font-medium">
                    View History
                  </Link>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
