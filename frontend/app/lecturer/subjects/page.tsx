"use client";

import React from 'react';
import { BookOpen, Users, AlertCircle, ArrowUpRight, GraduationCap } from 'lucide-react';
import { SyntheticBadge } from '@/components/SyntheticBadge';
import Link from 'next/link';

export default function LecturerSubjectsPage() {
  const subjects = [
    { code: "CS301", name: "Data Structures & Algorithms", semester: "3", students: 120, avgAttendance: 85.2, atRiskCount: 15 },
    { code: "CS302", name: "Database Management Systems", semester: "3", students: 115, avgAttendance: 88.5, atRiskCount: 8 },
    { code: "CS401", name: "Operating Systems", semester: "4", students: 95, avgAttendance: 92.0, atRiskCount: 4 },
  ];

  return (
    <div className="space-y-8 max-w-5xl mx-auto">
      <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm flex items-center justify-between">
        <div>
          <div className="flex items-center gap-2 mb-1">
            <h1 className="text-2xl font-bold text-slate-900">My Assigned Subjects</h1>
            <SyntheticBadge text="Lecturer View Active" />
          </div>
          <p className="text-xs text-slate-500">
            Overview of the courses you are currently teaching, including attendance metrics and at-risk student counts.
          </p>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {subjects.map((sub, idx) => (
          <div key={idx} className="bg-white rounded-2xl border border-slate-200 shadow-sm overflow-hidden flex flex-col">
            <div className="p-5 border-b border-slate-100 flex-grow">
              <div className="w-10 h-10 bg-blue-50 text-blue-600 rounded-xl flex items-center justify-center mb-4">
                <BookOpen className="w-5 h-5" />
              </div>
              <div className="text-[10px] font-bold text-blue-600 tracking-wider uppercase mb-1">{sub.code} • Sem {sub.semester}</div>
              <h3 className="text-base font-bold text-slate-900 leading-tight mb-4">{sub.name}</h3>
              
              <div className="space-y-3">
                <div className="flex items-center justify-between text-xs">
                  <span className="text-slate-500 flex items-center gap-1.5"><Users className="w-3.5 h-3.5" /> Enrolled Students</span>
                  <span className="font-bold text-slate-900">{sub.students}</span>
                </div>
                <div className="flex items-center justify-between text-xs">
                  <span className="text-slate-500 flex items-center gap-1.5"><GraduationCap className="w-3.5 h-3.5" /> Avg Attendance</span>
                  <span className={`font-bold ${sub.avgAttendance < 75 ? 'text-red-600' : 'text-emerald-600'}`}>{sub.avgAttendance}%</span>
                </div>
                <div className="flex items-center justify-between text-xs">
                  <span className="text-slate-500 flex items-center gap-1.5"><AlertCircle className="w-3.5 h-3.5 text-amber-500" /> At-Risk Students</span>
                  <span className={`font-bold px-2 py-0.5 rounded ${sub.atRiskCount > 10 ? 'bg-red-100 text-red-700' : 'bg-amber-100 text-amber-700'}`}>
                    {sub.atRiskCount}
                  </span>
                </div>
              </div>
            </div>
            <div className="p-3 bg-slate-50">
              <Link href="/lecturer/at-risk" className="w-full py-2 bg-white border border-slate-200 hover:border-blue-300 hover:text-blue-700 rounded-xl text-xs font-semibold text-slate-700 flex items-center justify-center gap-1 transition-colors">
                View At-Risk Students <ArrowUpRight className="w-3 h-3" />
              </Link>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
