"use client";

import React, { useState, useEffect } from 'react';
import { useParams } from 'next/navigation';
import {
  User, Calendar, BookOpen, AlertTriangle, TrendingUp, CheckCircle,
  HelpCircle, Lightbulb, Clock, ShieldAlert, Sparkles, MessageSquare
} from 'lucide-react';
import { ResponsiveContainer, LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, BarChart, Bar, Cell } from 'recharts';
import { SyntheticBadge } from '@/components/SyntheticBadge';
import { MOCK_STUDENT_360, apiClient } from '@/lib/api';

export default function Student360Profile() {
  const params = useParams();
  const [data, setData] = useState<any>(MOCK_STUDENT_360);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    async function fetchStudent360() {
      try {
        const studentId = params?.id || 'STU-104';
        const res = await apiClient.get(`/students/${studentId}/360`);
        if (res.data) setData(res.data);
      } catch (err) {
        console.log("Using mock Student 360 data.");
      }
    }
    fetchStudent360();
  }, [params]);

  const { student_info, features, prediction, recommendations, interventions, timeline } = data;

  const shapChartData = prediction.explanation?.top_negative_factors.concat(prediction.explanation?.top_positive_factors).map((f: any) => ({
    feature: f.feature.replace(/_/g, ' ').toUpperCase(),
    impact: f.impact,
    color: f.impact >= 0 ? '#10B981' : '#EF4444'
  })) || [];

  return (
    <div className="space-y-8 max-w-6xl mx-auto">
      {/* Overview Banner */}
      <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm flex flex-col md:flex-row items-start md:items-center justify-between gap-4">
        <div className="flex items-center gap-4">
          <div className="w-16 h-16 rounded-2xl bg-blue-600 text-white font-extrabold flex items-center justify-center text-xl shadow-md">
            {student_info.full_name[0]}
          </div>
          <div>
            <div className="flex items-center gap-2">
              <h1 className="text-xl font-bold text-slate-900">{student_info.full_name}</h1>
              <span className="text-xs font-mono px-2 py-0.5 bg-slate-100 border border-slate-200 text-slate-600 rounded">
                {student_info.student_code}
              </span>
              <SyntheticBadge />
            </div>
            <div className="text-xs text-slate-500 mt-1 flex items-center gap-4">
              <span>B.Tech Computer Science</span>
              <span>•</span>
              <span>Semester {student_info.current_semester}</span>
              <span>•</span>
              <span>Year {student_info.academic_year}</span>
            </div>
          </div>
        </div>

        {/* Risk Badge */}
        <div className="flex items-center gap-4 border-l border-slate-200 pl-6">
          <div className="text-right">
            <div className="text-[10px] uppercase font-bold text-slate-400">Observed Risk Level</div>
            <div className={`text-lg font-black ${
              student_info.current_risk_level === 'HIGH' ? 'text-red-600' :
              student_info.current_risk_level === 'MODERATE' ? 'text-amber-500' : 'text-emerald-600'
            }`}>
              {student_info.current_risk_level} RISK ({student_info.current_risk_score}%)
            </div>
          </div>
        </div>
      </div>

      {/* KPI Cards */}
      <div className="grid grid-cols-1 sm:grid-cols-4 gap-5">
        <div className="bg-white p-5 rounded-2xl border border-slate-200 shadow-sm">
          <span className="text-xs font-semibold text-slate-500 uppercase block">Current CGPA</span>
          <div className="text-2xl font-extrabold text-slate-900 mt-1">{student_info.cgpa} / 4.0</div>
        </div>
        <div className="bg-white p-5 rounded-2xl border border-slate-200 shadow-sm">
          <span className="text-xs font-semibold text-slate-500 uppercase block">Attendance</span>
          <div className={`text-2xl font-extrabold mt-1 ${features.attendance_percentage < 75 ? 'text-red-600' : 'text-slate-900'}`}>
            {features.attendance_percentage}%
          </div>
        </div>
        <div className="bg-white p-5 rounded-2xl border border-slate-200 shadow-sm">
          <span className="text-xs font-semibold text-slate-500 uppercase block">Predicted Score</span>
          <div className="text-2xl font-extrabold text-blue-600 mt-1">{prediction.predicted_score}%</div>
        </div>
        <div className="bg-white p-5 rounded-2xl border border-slate-200 shadow-sm">
          <span className="text-xs font-semibold text-slate-500 uppercase block">Internal Test Avg</span>
          <div className="text-2xl font-extrabold text-slate-900 mt-1">{features.internal_assessment_score}%</div>
        </div>
      </div>

      {/* Timeline & SHAP XAI Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Academic Timeline Chart */}
        <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
          <h2 className="text-sm font-bold text-slate-800">Academic Progression & Attendance Trend</h2>
          <div className="h-60">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={timeline}>
                <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#E2E8F0" />
                <XAxis dataKey="period" tick={{ fontSize: 11 }} />
                <YAxis tick={{ fontSize: 11 }} />
                <Tooltip />
                <Line type="monotone" dataKey="score" stroke="#2563EB" strokeWidth={2} name="Academic Score %" />
                <Line type="monotone" dataKey="attendance" stroke="#10B981" strokeWidth={2} name="Attendance %" />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Explainable AI SHAP Chart */}
        <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
          <div className="flex items-center justify-between">
            <h2 className="text-sm font-bold text-slate-800">Explainable AI (SHAP Feature Importance)</h2>
            <SyntheticBadge isModel={true} />
          </div>

          <div className="h-44">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={shapChartData} layout="vertical">
                <CartesianGrid strokeDasharray="3 3" horizontal={false} stroke="#E2E8F0" />
                <XAxis type="number" tick={{ fontSize: 10 }} />
                <YAxis type="category" dataKey="feature" tick={{ fontSize: 9 }} width={120} />
                <Tooltip />
                <Bar dataKey="impact">
                  {shapChartData.map((entry: any, index: number) => (
                    <Cell key={`cell-${index}`} fill={entry.color} />
                  ))}
                </Bar>
              </BarChart>
            </ResponsiveContainer>
          </div>

          <div className="p-3.5 bg-slate-50 border border-slate-200 rounded-xl text-xs text-slate-700 leading-relaxed font-medium">
            <span className="font-bold block text-slate-900 mb-1">Human Narrative Explanation:</span>
            "{prediction.explanation?.human_explanation}"
          </div>
        </div>
      </div>

      {/* Recommendations & Interventions Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Evidence-backed Recommendations */}
        <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
          <h2 className="text-sm font-bold text-slate-800 flex items-center gap-2">
            <Lightbulb className="w-4 h-4 text-amber-500" />
            Personalized Academic Recommendations
          </h2>

          <div className="space-y-3">
            {recommendations.map((rec: any, idx: number) => (
              <div key={idx} className="p-4 bg-slate-50 border border-slate-200 rounded-xl space-y-1.5">
                <div className="flex items-center justify-between">
                  <span className="text-xs font-bold text-slate-900">{rec.title}</span>
                  <span className={`px-2 py-0.5 text-[10px] font-bold rounded ${
                    rec.priority === 'HIGH' ? 'bg-red-100 text-red-700' : 'bg-blue-100 text-blue-700'
                  }`}>
                    {rec.priority} PRIORITY
                  </span>
                </div>
                <p className="text-xs text-slate-600">{rec.description}</p>
                <div className="text-[11px] font-mono text-slate-400 pt-1">Evidence: {rec.evidence}</div>
              </div>
            ))}
          </div>
        </div>

        {/* Interventions & Outcome Tracker */}
        <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
          <h2 className="text-sm font-bold text-slate-800 flex items-center gap-2">
            <Clock className="w-4 h-4 text-blue-600" />
            Intervention History & Outcome Tracker
          </h2>

          <div className="space-y-3">
            {interventions.map((inv: any) => (
              <div key={inv.id} className="p-4 bg-white border border-slate-200 rounded-xl space-y-2">
                <div className="flex items-center justify-between">
                  <span className="text-xs font-bold text-slate-900">{inv.title}</span>
                  <span className="px-2 py-0.5 bg-blue-50 text-blue-700 font-bold rounded text-[10px]">
                    {inv.status}
                  </span>
                </div>
                <p className="text-xs text-slate-600">{inv.reason}</p>
                {inv.outcome_summary && (
                  <div className="text-xs p-2 bg-emerald-50 text-emerald-800 rounded-lg font-medium">
                    Outcome: {inv.outcome_summary}
                  </div>
                )}
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
