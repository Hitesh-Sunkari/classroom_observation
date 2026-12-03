"use client";

import React, { useState, useEffect } from 'react';
import Link from 'next/link';
import { Search, Filter, Download, UserCheck, ArrowUpRight, Sparkles } from 'lucide-react';
import { SyntheticBadge } from '@/components/SyntheticBadge';
import { apiClient } from '@/lib/api';

export default function AllStudentsDirectory() {
  const [students, setStudents] = useState<any[]>([
    { id: "STU-101", student_code: "STU-101", full_name: "Student A (High Performer)", email: "studenta@institution.edu", academic_year: "2025-2026", current_semester: 3, cgpa: 3.85, current_risk_level: "LOW", current_risk_score: 15.0, department_name: "Computer Science & Engineering" },
    { id: "STU-102", student_code: "STU-102", full_name: "Student B (Average Performer)", email: "studentb@institution.edu", academic_year: "2025-2026", current_semester: 3, cgpa: 3.20, current_risk_level: "LOW", current_risk_score: 25.0, department_name: "Computer Science & Engineering" },
    { id: "STU-103", student_code: "STU-103", full_name: "Student C (Declining Demo)", email: "studentc@institution.edu", academic_year: "2025-2026", current_semester: 3, cgpa: 2.70, current_risk_level: "MODERATE", current_risk_score: 55.0, department_name: "Information Technology" },
    { id: "STU-104", student_code: "STU-104", full_name: "Student D (High Risk Demo)", email: "studentd@institution.edu", academic_year: "2025-2026", current_semester: 3, cgpa: 2.10, current_risk_level: "HIGH", current_risk_score: 85.0, department_name: "Computer Science & Engineering" },
    { id: "STU-105", student_code: "STU-105", full_name: "Student E (Sudden Drop)", email: "studente@institution.edu", academic_year: "2025-2026", current_semester: 3, cgpa: 3.40, current_risk_level: "HIGH", current_risk_score: 78.0, department_name: "Electronics & Communication" },
    { id: "STU-106", student_code: "STU-106", full_name: "Student F (Post-Intervention)", email: "studentf@institution.edu", academic_year: "2025-2026", current_semester: 3, cgpa: 2.90, current_risk_level: "LOW", current_risk_score: 30.0, department_name: "Computer Science & Engineering" }
  ]);

  const [searchTerm, setSearchTerm] = useState("");
  const [riskFilter, setRiskFilter] = useState("ALL");

  useEffect(() => {
    async function fetchStudents() {
      try {
        const res = await apiClient.get('/students');
        if (res.data && res.data.length > 0) {
          setStudents(res.data);
        }
      } catch (err) {
        console.log("Using seed student dataset.");
      }
    }
    fetchStudents();
  }, []);

  const filteredStudents = students.filter(s => {
    const matchesSearch = s.full_name.toLowerCase().includes(searchTerm.toLowerCase()) || s.student_code.toLowerCase().includes(searchTerm.toLowerCase());
    const matchesRisk = riskFilter === "ALL" || s.current_risk_level === riskFilter;
    return matchesSearch && matchesRisk;
  });

  return (
    <div className="space-y-8">
      {/* Header Banner */}
      <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm flex items-center justify-between">
        <div>
          <div className="flex items-center gap-2 mb-1">
            <h1 className="text-2xl font-bold text-slate-900">Institutional Student Directory</h1>
            <SyntheticBadge text="Directory Active" />
          </div>
          <p className="text-xs text-slate-500">
            Global search, risk filter, enrollment status, and direct access to Student 360 profiles.
          </p>
        </div>

        <a
          href="http://localhost:8000/api/v1/reports/at-risk/csv"
          download
          className="px-4 py-2 bg-slate-900 hover:bg-slate-800 text-white rounded-xl text-xs font-semibold shadow-md flex items-center gap-2"
        >
          <Download className="w-4 h-4" />
          <span>Export CSV Report</span>
        </a>
      </div>

      {/* Filter & Search Toolbar */}
      <div className="bg-white p-4 rounded-2xl border border-slate-200 shadow-sm flex flex-col sm:flex-row items-center justify-between gap-4">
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
            value={riskFilter}
            onChange={(e) => setRiskFilter(e.target.value)}
            className="px-3 py-2 bg-slate-50 border border-slate-200 rounded-xl text-xs font-semibold text-slate-700"
          >
            <option value="ALL">All Risk Levels</option>
            <option value="HIGH">High Risk</option>
            <option value="MODERATE">Moderate Risk</option>
            <option value="LOW">Low Risk</option>
          </select>
        </div>
      </div>

      {/* Student Table */}
      <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
        <div className="border border-slate-200 rounded-xl overflow-hidden text-xs">
          <table className="w-full text-left">
            <thead className="bg-slate-100 text-slate-600 font-semibold border-b border-slate-200">
              <tr>
                <th className="p-3">Student Name / Code</th>
                <th className="p-3">Department</th>
                <th className="p-3">Semester</th>
                <th className="p-3">CGPA</th>
                <th className="p-3">Observed Risk</th>
                <th className="p-3">Actions</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100 font-medium text-slate-700">
              {filteredStudents.map((s) => (
                <tr key={s.id} className="hover:bg-slate-50">
                  <td className="p-3 font-bold text-slate-900">
                    <div>{s.full_name}</div>
                    <div className="text-[10px] text-slate-400 font-mono">{s.student_code}</div>
                  </td>
                  <td className="p-3 text-slate-600">{s.department_name}</td>
                  <td className="p-3 text-slate-600">Semester {s.current_semester}</td>
                  <td className="p-3 font-bold text-slate-800">{s.cgpa} / 4.0</td>
                  <td className="p-3">
                    <span className={`px-2.5 py-0.5 rounded text-[10px] font-bold ${
                      s.current_risk_level === 'HIGH' ? 'bg-red-100 text-red-700' :
                      s.current_risk_level === 'MODERATE' ? 'bg-amber-100 text-amber-700' : 'bg-emerald-100 text-emerald-700'
                    }`}>
                      {s.current_risk_level} ({s.current_risk_score}%)
                    </span>
                  </td>
                  <td className="p-3">
                    <Link
                      href={`/student/${s.student_code}/360`}
                      className="px-3 py-1.5 bg-blue-50 hover:bg-blue-100 text-blue-700 rounded-lg text-[11px] font-bold inline-flex items-center gap-1"
                    >
                      <span>Student 360</span>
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
