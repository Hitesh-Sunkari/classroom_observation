"use client";

import React, { useState } from 'react';
import Link from 'next/link';
import { AlertTriangle, Filter, Search, ArrowUpRight, MessageSquare, PlayCircle } from 'lucide-react';
import { SyntheticBadge } from '@/components/SyntheticBadge';

export default function LecturerAtRiskPage() {
  const [searchTerm, setSearchTerm] = useState("");
  const [courseFilter, setCourseFilter] = useState("ALL");

  const atRiskStudents = [
    { id: "STU-104", name: "Student D (High Risk Demo)", code: "STU-104", course: "CS301", attendance: 65, recentScore: 45, riskLevel: "HIGH", riskScore: 85.0 },
    { id: "STU-105", name: "Student E (Sudden Drop)", code: "STU-105", course: "CS302", attendance: 78, recentScore: 55, riskLevel: "HIGH", riskScore: 78.0 },
    { id: "STU-103", name: "Student C (Declining Demo)", code: "STU-103", course: "CS301", attendance: 82, recentScore: 65, riskLevel: "MODERATE", riskScore: 55.0 }
  ];

  const filteredStudents = atRiskStudents.filter(s => {
    const matchesSearch = s.name.toLowerCase().includes(searchTerm.toLowerCase()) || s.code.toLowerCase().includes(searchTerm.toLowerCase());
    const matchesCourse = courseFilter === "ALL" || s.course === courseFilter;
    return matchesSearch && matchesCourse;
  });

  return (
    <div className="space-y-8 max-w-6xl mx-auto">
      <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm flex items-center justify-between">
        <div>
          <div className="flex items-center gap-2 mb-1">
            <h1 className="text-2xl font-bold text-slate-900">Course At-Risk Students</h1>
            <SyntheticBadge text="Lecturer View Active" />
          </div>
          <p className="text-xs text-slate-500">
            Identify and manage students who are flagged as HIGH or MODERATE risk in your assigned courses.
          </p>
        </div>
        <Link href="/interventions" className="px-4 py-2 bg-blue-600 hover:bg-blue-700 text-white rounded-xl text-xs font-semibold shadow-md flex items-center gap-2">
           <PlayCircle className="w-4 h-4" />
           <span>Manage Interventions</span>
        </Link>
      </div>

      <div className="bg-white p-4 rounded-2xl border border-slate-200 shadow-sm flex flex-col sm:flex-row items-center gap-4">
        <div className="relative w-full sm:w-80">
          <Search className="w-4 h-4 text-slate-400 absolute left-3 top-3" />
          <input
            type="text"
            placeholder="Search by student name or code..."
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
            className="w-full pl-9 pr-4 py-2 bg-slate-50 border border-slate-200 rounded-xl text-xs font-medium focus:outline-none focus:border-blue-500"
          />
        </div>

        <div className="flex items-center gap-3 w-full sm:w-auto">
          <Filter className="w-4 h-4 text-slate-400" />
          <select
            value={courseFilter}
            onChange={(e) => setCourseFilter(e.target.value)}
            className="px-3 py-2 bg-slate-50 border border-slate-200 rounded-xl text-xs font-semibold text-slate-700"
          >
            <option value="ALL">All Assigned Courses</option>
            <option value="CS301">CS301 - Data Structures</option>
            <option value="CS302">CS302 - DBMS</option>
            <option value="CS401">CS401 - Operating Systems</option>
          </select>
        </div>
      </div>

      <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
        <div className="border border-slate-200 rounded-xl overflow-hidden text-xs">
          <table className="w-full text-left">
            <thead className="bg-slate-100 text-slate-600 font-semibold border-b border-slate-200">
              <tr>
                <th className="p-3">Student Name / Code</th>
                <th className="p-3">Course</th>
                <th className="p-3">Attendance</th>
                <th className="p-3">Recent Assessment</th>
                <th className="p-3">Risk Level</th>
                <th className="p-3">Actions</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100 font-medium text-slate-700">
              {filteredStudents.length > 0 ? filteredStudents.map((s) => (
                <tr key={s.id} className="hover:bg-slate-50">
                  <td className="p-3 font-bold text-slate-900">
                    <div>{s.name}</div>
                    <div className="text-[10px] text-slate-400 font-mono">{s.code}</div>
                  </td>
                  <td className="p-3 text-slate-600 font-bold">{s.course}</td>
                  <td className="p-3">
                    <span className={s.attendance < 75 ? 'text-red-600 font-bold' : 'text-slate-600'}>{s.attendance}%</span>
                  </td>
                  <td className="p-3">
                     <span className={s.recentScore < 50 ? 'text-red-600 font-bold' : 'text-slate-600'}>{s.recentScore}%</span>
                  </td>
                  <td className="p-3">
                    <span className={`px-2.5 py-0.5 rounded text-[10px] font-bold inline-flex items-center gap-1 ${
                      s.riskLevel === 'HIGH' ? 'bg-red-100 text-red-700' : 'bg-amber-100 text-amber-700'
                    }`}>
                      {s.riskLevel === 'HIGH' && <AlertTriangle className="w-3 h-3" />}
                      {s.riskLevel} ({s.riskScore}%)
                    </span>
                  </td>
                  <td className="p-3 flex items-center gap-2">
                    <Link
                      href={`/student/${s.code}/360`}
                      className="px-3 py-1.5 bg-blue-50 hover:bg-blue-100 text-blue-700 rounded-lg text-[11px] font-bold inline-flex items-center gap-1"
                    >
                      <span>Profile</span>
                      <ArrowUpRight className="w-3 h-3" />
                    </Link>
                    <button className="px-3 py-1.5 bg-slate-100 hover:bg-slate-200 text-slate-700 rounded-lg text-[11px] font-bold inline-flex items-center gap-1">
                      <MessageSquare className="w-3 h-3" />
                      <span>Message</span>
                    </button>
                  </td>
                </tr>
              )) : (
                <tr>
                   <td colSpan={6} className="p-8 text-center text-slate-500">
                     No at-risk students found matching the current filters.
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
