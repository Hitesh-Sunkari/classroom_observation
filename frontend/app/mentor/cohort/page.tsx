"use client";

import React, { useState } from 'react';
import Link from 'next/link';
import { Search, ArrowUpRight, Users, UserPlus } from 'lucide-react';
import { SyntheticBadge } from '@/components/SyntheticBadge';

export default function MentorCohortPage() {
  const [searchTerm, setSearchTerm] = useState("");

  const cohortStudents = [
    { id: "STU-101", name: "Student A (High Performer)", code: "STU-101", department: "Computer Science", year: "2025-2026", cgpa: 3.85, riskLevel: "LOW" },
    { id: "STU-102", name: "Student B (Average Performer)", code: "STU-102", department: "Computer Science", year: "2025-2026", cgpa: 3.20, riskLevel: "LOW" },
    { id: "STU-104", name: "Student D (High Risk Demo)", code: "STU-104", department: "Computer Science", year: "2025-2026", cgpa: 2.10, riskLevel: "HIGH" },
    { id: "STU-106", name: "Student F (Post-Intervention)", code: "STU-106", department: "Computer Science", year: "2025-2026", cgpa: 2.90, riskLevel: "LOW" },
  ];

  const filteredCohort = cohortStudents.filter(s => 
    s.name.toLowerCase().includes(searchTerm.toLowerCase()) || 
    s.code.toLowerCase().includes(searchTerm.toLowerCase())
  );

  return (
    <div className="space-y-8 max-w-5xl mx-auto">
      <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm flex items-center justify-between">
        <div>
          <div className="flex items-center gap-2 mb-1">
            <h1 className="text-2xl font-bold text-slate-900">My Student Cohort</h1>
            <SyntheticBadge text="Mentor View Active" />
          </div>
          <p className="text-xs text-slate-500">
            Manage your assigned mentees, track their overall progress, and access their 360 profiles.
          </p>
        </div>
        
        <div className="flex items-center gap-3">
          <div className="text-right mr-2">
            <div className="text-2xl font-extrabold text-blue-600">{cohortStudents.length}</div>
            <div className="text-[10px] font-bold text-slate-500 uppercase tracking-wider">Total Mentees</div>
          </div>
          <button className="p-2.5 bg-slate-100 hover:bg-slate-200 text-slate-700 rounded-xl shadow-sm">
            <UserPlus className="w-5 h-5" />
          </button>
        </div>
      </div>

      <div className="bg-white p-4 rounded-2xl border border-slate-200 shadow-sm">
        <div className="relative w-full max-w-md">
          <Search className="w-4 h-4 text-slate-400 absolute left-3 top-3" />
          <input
            type="text"
            placeholder="Search mentee by name or code..."
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
            className="w-full pl-9 pr-4 py-2 bg-slate-50 border border-slate-200 rounded-xl text-xs font-medium focus:outline-none focus:border-blue-500"
          />
        </div>
      </div>

      <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
        <div className="border border-slate-200 rounded-xl overflow-hidden text-xs">
          <table className="w-full text-left">
            <thead className="bg-slate-100 text-slate-600 font-semibold border-b border-slate-200">
              <tr>
                <th className="p-3">Mentee Name / Code</th>
                <th className="p-3">Department</th>
                <th className="p-3">Academic Year</th>
                <th className="p-3">CGPA</th>
                <th className="p-3">Current Status</th>
                <th className="p-3">Actions</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100 font-medium text-slate-700">
              {filteredCohort.length > 0 ? filteredCohort.map((s) => (
                <tr key={s.id} className="hover:bg-slate-50">
                  <td className="p-3 font-bold text-slate-900">
                    <div className="flex items-center gap-2">
                      <div className="w-6 h-6 rounded-full bg-blue-100 text-blue-700 flex items-center justify-center text-[10px]">
                        {s.name.charAt(0)}
                      </div>
                      <div>
                        <div>{s.name}</div>
                        <div className="text-[10px] text-slate-400 font-mono">{s.code}</div>
                      </div>
                    </div>
                  </td>
                  <td className="p-3 text-slate-600">{s.department}</td>
                  <td className="p-3 text-slate-600">{s.year}</td>
                  <td className="p-3 font-bold text-slate-800">{s.cgpa} / 4.0</td>
                  <td className="p-3">
                    <span className={`px-2.5 py-0.5 rounded text-[10px] font-bold inline-flex items-center gap-1 ${
                      s.riskLevel === 'HIGH' ? 'bg-red-100 text-red-700' : 
                      s.riskLevel === 'MODERATE' ? 'bg-amber-100 text-amber-700' : 'bg-emerald-100 text-emerald-700'
                    }`}>
                      {s.riskLevel} RISK
                    </span>
                  </td>
                  <td className="p-3">
                    <Link
                      href={`/student/${s.code}/360`}
                      className="px-3 py-1.5 bg-blue-50 hover:bg-blue-100 text-blue-700 rounded-lg text-[11px] font-bold inline-flex items-center gap-1"
                    >
                      <span>360 Profile</span>
                      <ArrowUpRight className="w-3 h-3" />
                    </Link>
                  </td>
                </tr>
              )) : (
                 <tr>
                   <td colSpan={6} className="p-8 text-center text-slate-500">
                     No mentees found matching your search.
                   </td>
                </tr>
              )}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
