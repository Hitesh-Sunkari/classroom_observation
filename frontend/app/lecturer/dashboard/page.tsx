"use client";

import React, { useState } from 'react';
import Link from 'next/link';
import { BookOpen, Users, AlertTriangle, CheckCircle2, ArrowUpRight, PlusCircle } from 'lucide-react';
import { SyntheticBadge } from '@/components/SyntheticBadge';

export default function LecturerDashboard() {
  const [showInterventionModal, setShowInterventionModal] = useState(false);
  const [selectedStudent, setSelectedStudent] = useState<any>(null);

  const atRiskStudents = [
    {
      id: "STU-104",
      name: "Student D (High Risk Demo)",
      code: "STU-104",
      subject: "CS101 Data Structures",
      attendance: 58.0,
      score: 52.5,
      risk_level: "HIGH",
      prob: "85%",
      factor: "Consecutive Absences (3) & Quiz Score Drop",
      action: "Create Tutoring Intervention"
    },
    {
      id: "STU-103",
      name: "Student C (Declining Demo)",
      code: "STU-103",
      subject: "CS204 Database Systems",
      attendance: 76.0,
      score: 65.0,
      risk_level: "MODERATE",
      prob: "55%",
      factor: "Late Assignment Submissions",
      action: "Schedule Revision Meeting"
    }
  ];

  return (
    <div className="space-y-8">
      {/* Header */}
      <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm flex items-center justify-between">
        <div>
          <div className="flex items-center gap-2 mb-1">
            <h1 className="text-2xl font-bold text-slate-900">Lecturer Academic Observation Portal</h1>
            <SyntheticBadge text="Course Observer Active" />
          </div>
          <p className="text-xs text-slate-500">
            Monitor assigned courses, track student assessment trends, and dispatch timely interventions.
          </p>
        </div>
      </div>

      {/* Course Summary Grid */}
      <div className="grid grid-cols-1 sm:grid-cols-3 gap-5">
        <div className="bg-white p-5 rounded-2xl border border-slate-200 shadow-sm space-y-2">
          <span className="text-xs font-semibold text-slate-500 uppercase">Assigned Subjects</span>
          <div className="text-2xl font-extrabold text-slate-900">2 Courses</div>
          <div className="text-[11px] text-slate-500">CS101 (Data Structures), CS204 (Databases)</div>
        </div>
        <div className="bg-white p-5 rounded-2xl border border-slate-200 shadow-sm space-y-2">
          <span className="text-xs font-semibold text-slate-500 uppercase">Total Students</span>
          <div className="text-2xl font-extrabold text-slate-900">120 Students</div>
          <div className="text-[11px] text-emerald-600 font-medium">84.2% Class Average Attendance</div>
        </div>
        <div className="bg-white p-5 rounded-2xl border border-slate-200 shadow-sm space-y-2">
          <span className="text-xs font-semibold text-slate-500 uppercase">Action Required</span>
          <div className="text-2xl font-extrabold text-red-600">2 Students</div>
          <div className="text-[11px] text-slate-500">High / Moderate Risk Alerts</div>
        </div>
      </div>

      {/* Course At-Risk Student Table */}
      <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
        <h2 className="text-sm font-bold text-slate-800">Assigned Courses At-Risk Students</h2>

        <div className="border border-slate-200 rounded-xl overflow-hidden text-xs">
          <table className="w-full text-left">
            <thead className="bg-slate-100 text-slate-600 font-semibold border-b border-slate-200">
              <tr>
                <th className="p-3">Student Name</th>
                <th className="p-3">Course Subject</th>
                <th className="p-3">Attendance</th>
                <th className="p-3">Score</th>
                <th className="p-3">Risk Level</th>
                <th className="p-3">Main Risk Factor</th>
                <th className="p-3">Actions</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100 font-medium text-slate-700">
              {atRiskStudents.map((s) => (
                <tr key={s.id} className="hover:bg-slate-50">
                  <td className="p-3 font-bold text-slate-900">{s.name} ({s.code})</td>
                  <td className="p-3 text-slate-600">{s.subject}</td>
                  <td className={`p-3 font-bold ${s.attendance < 75 ? 'text-red-600' : 'text-slate-700'}`}>{s.attendance}%</td>
                  <td className="p-3 text-slate-700">{s.score}%</td>
                  <td className="p-3">
                    <span className={`px-2 py-0.5 rounded text-[10px] font-bold ${
                      s.risk_level === 'HIGH' ? 'bg-red-100 text-red-700' : 'bg-amber-100 text-amber-700'
                    }`}>
                      {s.risk_level} ({s.prob})
                    </span>
                  </td>
                  <td className="p-3 text-slate-500">{s.factor}</td>
                  <td className="p-3 flex items-center gap-2">
                    <Link
                      href={`/student/${s.code}/360`}
                      className="px-2.5 py-1 bg-slate-100 hover:bg-slate-200 text-slate-700 rounded text-[11px] font-semibold flex items-center gap-1"
                    >
                      <span>360 Profile</span>
                      <ArrowUpRight className="w-3 h-3" />
                    </Link>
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
