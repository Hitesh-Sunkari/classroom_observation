"use client";

import React from 'react';
import { Download, FileText, Table, CheckCircle2 } from 'lucide-react';
import { SyntheticBadge } from '@/components/SyntheticBadge';

export default function ReportsExportPage() {
  const reports = [
    { title: "At-Risk Students Academic Report", filename: "at_risk_students_report.csv", endpoint: "http://localhost:8000/api/v1/reports/at-risk/csv", desc: "Export complete student risk scores, attendance percentages, and GPA metrics." },
    { title: "Academic Intervention Outcomes Report", filename: "intervention_outcomes_report.csv", endpoint: "http://localhost:8000/api/v1/reports/interventions/csv", desc: "Export baseline pre- vs post-intervention metrics, outcome risk levels, and notes." }
  ];

  return (
    <div className="space-y-8 max-w-4xl mx-auto">
      <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm flex items-center justify-between">
        <div>
          <div className="flex items-center gap-2 mb-1">
            <h1 className="text-2xl font-bold text-slate-900">Export Institutional Academic Reports</h1>
            <SyntheticBadge text="CSV/Data Exporter Active" />
          </div>
          <p className="text-xs text-slate-500">
            Download institutional reports for academic audits, board reviews, and research evaluations.
          </p>
        </div>
      </div>

      <div className="space-y-4">
        {reports.map((rep, idx) => (
          <div key={idx} className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm flex items-center justify-between gap-4">
            <div className="flex items-center gap-4">
              <div className="w-12 h-12 bg-blue-50 text-blue-600 rounded-xl flex items-center justify-center flex-shrink-0">
                <FileText className="w-6 h-6" />
              </div>
              <div>
                <h2 className="text-sm font-bold text-slate-900">{rep.title}</h2>
                <p className="text-xs text-slate-500 mt-0.5">{rep.desc}</p>
                <span className="text-[10px] text-slate-400 font-mono mt-1 block">Format: CSV • Endpoint: {rep.filename}</span>
              </div>
            </div>

            <a
              href={rep.endpoint}
              download
              className="px-4 py-2.5 bg-blue-600 hover:bg-blue-700 text-white rounded-xl text-xs font-semibold shadow-md flex items-center gap-2 flex-shrink-0 transition"
            >
              <Download className="w-4 h-4" />
              <span>Download CSV</span>
            </a>
          </div>
        ))}
      </div>
    </div>
  );
}
