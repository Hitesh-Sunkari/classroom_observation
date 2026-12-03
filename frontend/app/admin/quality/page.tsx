"use client";

import React from 'react';
import { ShieldAlert, CheckCircle2, AlertTriangle, Database, Info } from 'lucide-react';
import { SyntheticBadge } from '@/components/SyntheticBadge';

export default function DataQualityDashboard() {
  const qualitySummary = {
    quality_score: 96.4,
    total_records_checked: 1540,
    missing_values_pct: 0.8,
    duplicate_records: 0,
    out_of_range_issues: 2,
    orphan_ids: 0
  };

  const detectedIssues = [
    { id: "iss-101", dataset: "Onboarded Institutional CSV v1.0", type: "OUT_OF_RANGE", field: "attendance_pct", affected: 2, severity: "WARNING", details: "Attendance percentage values exceeding 100% threshold automatically clipped." },
    { id: "iss-102", dataset: "Semester 3 Quiz Records", type: "MISSING_VALUE", field: "quiz_score", affected: 5, severity: "INFO", details: "5 student quiz submissions pending grading - imputed with dataset average prior to training." }
  ];

  return (
    <div className="space-y-8 max-w-5xl mx-auto">
      <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm flex items-center justify-between">
        <div>
          <div className="flex items-center gap-2 mb-1">
            <h1 className="text-2xl font-bold text-slate-900">Data Quality & Integrity Engine</h1>
            <SyntheticBadge text="Quality Checks Active" />
          </div>
          <p className="text-xs text-slate-500">
            Real-time validation of missing values, duplicate records, orphan student IDs, out-of-range scores, and inconsistent dates.
          </p>
        </div>
      </div>

      <div className="grid grid-cols-1 sm:grid-cols-4 gap-5">
        <div className="bg-white p-5 rounded-2xl border border-slate-200 shadow-sm">
          <span className="text-xs font-semibold text-slate-500 uppercase block">Dataset Quality Index</span>
          <div className="text-3xl font-extrabold text-emerald-600 mt-1">{qualitySummary.quality_score} / 100</div>
        </div>
        <div className="bg-white p-5 rounded-2xl border border-slate-200 shadow-sm">
          <span className="text-xs font-semibold text-slate-500 uppercase block">Missing Values Rate</span>
          <div className="text-3xl font-extrabold text-slate-900 mt-1">{qualitySummary.missing_values_pct}%</div>
        </div>
        <div className="bg-white p-5 rounded-2xl border border-slate-200 shadow-sm">
          <span className="text-xs font-semibold text-slate-500 uppercase block">Duplicate Rows</span>
          <div className="text-3xl font-extrabold text-slate-900 mt-1">{qualitySummary.duplicate_records}</div>
        </div>
        <div className="bg-white p-5 rounded-2xl border border-slate-200 shadow-sm">
          <span className="text-xs font-semibold text-slate-500 uppercase block">Out-of-Range Flags</span>
          <div className="text-3xl font-extrabold text-amber-500 mt-1">{qualitySummary.out_of_range_issues}</div>
        </div>
      </div>

      <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
        <h2 className="text-sm font-bold text-slate-800">Data Quality Issues Audit Log</h2>

        <div className="border border-slate-200 rounded-xl overflow-hidden text-xs">
          <table className="w-full text-left">
            <thead className="bg-slate-100 text-slate-600 font-semibold border-b border-slate-200">
              <tr>
                <th className="p-3">Issue Type</th>
                <th className="p-3">Field Name</th>
                <th className="p-3">Dataset Source</th>
                <th className="p-3">Affected Rows</th>
                <th className="p-3">Severity</th>
                <th className="p-3">Resolution Summary</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100 font-medium text-slate-700">
              {detectedIssues.map((iss) => (
                <tr key={iss.id} className="hover:bg-slate-50">
                  <td className="p-3 font-bold text-slate-900">{iss.type}</td>
                  <td className="p-3 text-slate-600 font-mono text-[11px]">{iss.field}</td>
                  <td className="p-3 text-slate-500">{iss.dataset}</td>
                  <td className="p-3 font-bold text-slate-900">{iss.affected}</td>
                  <td className="p-3">
                    <span className={`px-2 py-0.5 rounded text-[10px] font-bold ${
                      iss.severity === 'WARNING' ? 'bg-amber-100 text-amber-800' : 'bg-blue-100 text-blue-800'
                    }`}>
                      {iss.severity}
                    </span>
                  </td>
                  <td className="p-3 text-slate-600">{iss.details}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
