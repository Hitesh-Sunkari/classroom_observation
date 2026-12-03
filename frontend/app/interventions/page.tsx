"use client";

import React, { useState } from 'react';
import { ClipboardList, PlusCircle, CheckCircle2, Clock, MessageSquare, ArrowRight } from 'lucide-react';
import { SyntheticBadge } from '@/components/SyntheticBadge';
import { apiClient } from '@/lib/api';

export default function InterventionsPage() {
  const [interventions, setInterventions] = useState([
    {
      id: "inv-101",
      student_code: "STU-104",
      student_name: "Student D (High Risk)",
      title: "Academic Mentorship & Attendance Plan",
      reason: "High risk alert triggered due to attendance drop below 60%",
      type: "ACADEMIC_COUNSELING",
      status: "IN_PROGRESS",
      initial_risk: "HIGH",
      initial_att: 55.0,
      outcome_risk: null,
      outcome_summary: null
    },
    {
      id: "inv-102",
      student_code: "STU-106",
      student_name: "Student F (Recovered)",
      title: "Peer Tutoring & Quiz Revision",
      reason: "Mid-term score decline",
      type: "TUTORING",
      status: "COMPLETED",
      initial_risk: "HIGH",
      initial_att: 60.0,
      outcome_risk: "LOW",
      outcome_att: 88.0,
      outcome_summary: "Student attended 4 tutoring sessions. Attendance improved from 60% to 88%."
    }
  ]);

  const [showModal, setShowModal] = useState(false);
  const [newTitle, setNewTitle] = useState("");
  const [newReason, setNewReason] = useState("");
  const [studentCode, setStudentCode] = useState("STU-104");

  const handleCreate = async () => {
    if (!newTitle) return;
    const newInv = {
      id: `inv-${Date.now()}`,
      student_code: studentCode,
      student_name: `Student (${studentCode})`,
      title: newTitle,
      reason: newReason || "Academic risk intervention plan",
      type: "ACADEMIC_COUNSELING",
      status: "OPEN",
      initial_risk: "HIGH",
      initial_att: 58.0,
      outcome_risk: null,
      outcome_summary: null
    };
    setInterventions([newInv, ...interventions]);
    setShowModal(false);
    setNewTitle("");
    setNewReason("");
  };

  return (
    <div className="space-y-8 max-w-5xl mx-auto">
      {/* Header */}
      <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm flex items-center justify-between">
        <div>
          <div className="flex items-center gap-2 mb-1">
            <h1 className="text-2xl font-bold text-slate-900">Intervention Management & Outcome Tracker</h1>
            <SyntheticBadge text="Outcome Evaluator Active" />
          </div>
          <p className="text-xs text-slate-500">
            Create, track, and measure academic mentorship interventions and pre vs post outcome metrics.
          </p>
        </div>

        <button
          onClick={() => setShowModal(true)}
          className="px-4 py-2 bg-blue-600 hover:bg-blue-700 text-white rounded-xl text-xs font-semibold shadow-md flex items-center gap-2"
        >
          <PlusCircle className="w-4 h-4" />
          <span>New Intervention</span>
        </button>
      </div>

      {/* Modal */}
      {showModal && (
        <div className="fixed inset-0 bg-slate-900/50 backdrop-blur-sm flex items-center justify-center z-50 p-4">
          <div className="bg-white p-6 rounded-2xl shadow-2xl border border-slate-200 w-full max-w-md space-y-4">
            <h2 className="text-base font-bold text-slate-900">Create Academic Intervention</h2>
            <div className="space-y-3 text-xs">
              <div>
                <label className="block font-bold text-slate-700 mb-1">Target Student Code</label>
                <input
                  type="text"
                  value={studentCode}
                  onChange={(e) => setStudentCode(e.target.value)}
                  className="w-full p-2 border border-slate-300 rounded-lg"
                />
              </div>
              <div>
                <label className="block font-bold text-slate-700 mb-1">Intervention Title</label>
                <input
                  type="text"
                  placeholder="e.g. Attendance Counseling Plan"
                  value={newTitle}
                  onChange={(e) => setNewTitle(e.target.value)}
                  className="w-full p-2 border border-slate-300 rounded-lg"
                />
              </div>
              <div>
                <label className="block font-bold text-slate-700 mb-1">Reason / Trigger</label>
                <textarea
                  placeholder="High risk alert triggered..."
                  value={newReason}
                  onChange={(e) => setNewReason(e.target.value)}
                  className="w-full p-2 border border-slate-300 rounded-lg h-20"
                />
              </div>
            </div>

            <div className="flex justify-end gap-2 pt-2">
              <button onClick={() => setShowModal(false)} className="px-3 py-1.5 text-xs text-slate-600 hover:bg-slate-100 rounded-lg">Cancel</button>
              <button onClick={handleCreate} className="px-4 py-1.5 bg-blue-600 text-white font-bold rounded-lg text-xs">Create Plan</button>
            </div>
          </div>
        </div>
      )}

      {/* Interventions List */}
      <div className="space-y-4">
        {interventions.map((inv) => (
          <div key={inv.id} className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-3">
            <div className="flex items-center justify-between">
              <div>
                <span className="text-xs font-mono text-slate-400 font-semibold">{inv.student_code}</span>
                <h3 className="text-sm font-bold text-slate-900">{inv.title}</h3>
              </div>
              <span className={`px-2.5 py-1 text-[11px] font-bold rounded ${
                inv.status === 'COMPLETED' ? 'bg-emerald-100 text-emerald-800' : 'bg-blue-100 text-blue-800'
              }`}>
                {inv.status}
              </span>
            </div>

            <p className="text-xs text-slate-600">{inv.reason}</p>

            {/* Pre vs Post Outcome comparison */}
            <div className="grid grid-cols-2 gap-4 p-3 bg-slate-50 border border-slate-200 rounded-xl text-xs">
              <div>
                <span className="text-[10px] text-slate-400 font-bold uppercase block">Pre-Intervention Baseline</span>
                <span className="font-bold text-red-600">{inv.initial_risk} RISK</span> ({inv.initial_att}% Attendance)
              </div>
              <div>
                <span className="text-[10px] text-slate-400 font-bold uppercase block">Post-Intervention Outcome</span>
                {inv.outcome_risk ? (
                  <span className="font-bold text-emerald-600">{inv.outcome_risk} RISK ({inv.outcome_att}% Attendance)</span>
                ) : (
                  <span className="text-slate-400 italic">Intervention in progress...</span>
                )}
              </div>
            </div>

            {inv.outcome_summary && (
              <div className="text-xs p-3 bg-emerald-50 text-emerald-900 rounded-xl border border-emerald-200 font-medium">
                <span className="font-bold">Outcome Assessment: </span>
                {inv.outcome_summary}
              </div>
            )}
          </div>
        ))}
      </div>
    </div>
  );
}
