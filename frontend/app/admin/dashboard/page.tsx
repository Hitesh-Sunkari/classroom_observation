"use client";

import React, { useState, useEffect } from 'react';
import Link from 'next/link';
import {
  Users, AlertTriangle, CheckCircle, TrendingUp, Filter,
  ArrowUpRight, ShieldAlert, Sparkles, BookOpen
} from 'lucide-react';
import {
  BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer,
  PieChart, Pie, Cell, AreaChart, Area
} from 'recharts';
import { SyntheticBadge } from '@/components/SyntheticBadge';
import { MOCK_ADMIN_ANALYTICS, apiClient } from '@/lib/api';

export default function AdminDashboard() {
  const [data, setData] = useState<any>(MOCK_ADMIN_ANALYTICS);
  const [loading, setLoading] = useState(false);
  const [selectedDept, setSelectedDept] = useState("ALL");

  useEffect(() => {
    async function fetchData() {
      try {
        const res = await apiClient.get('/analytics/admin');
        if (res.data) setData(res.data);
      } catch (err) {
        console.log("Using mock analytics fallback.");
      }
    }
    fetchData();
  }, []);

  const { summary, risk_distribution, risk_trend, departments, attendance_vs_performance } = data;

  return (
    <div className="space-y-8">
      {/* Header Banner */}
      <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 bg-white p-6 rounded-2xl border border-slate-200 shadow-sm">
        <div>
          <div className="flex items-center gap-2 mb-1">
            <h1 className="text-2xl font-bold text-slate-900">Institutional Success Overview</h1>
            <SyntheticBadge text="Synthetic Demo Mode Active" />
          </div>
          <p className="text-xs text-slate-500">
            Continuous academic observation, risk prediction, and intervention monitoring engine.
          </p>
        </div>

        <div className="flex items-center gap-3">
          <Link
            href="/admin/onboarding"
            className="px-4 py-2 bg-blue-600 hover:bg-blue-700 text-white rounded-xl text-xs font-semibold shadow-md flex items-center gap-2 transition"
          >
            <Sparkles className="w-4 h-4" />
            <span>Dataset Onboarding Wizard</span>
          </Link>
        </div>
      </div>

      {/* KPI Cards Grid */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-5">
        <div className="bg-white p-5 rounded-2xl border border-slate-200 shadow-sm space-y-2">
          <div className="flex items-center justify-between text-slate-500">
            <span className="text-xs font-semibold uppercase">Total Observed Students</span>
            <Users className="w-4 h-4 text-blue-600" />
          </div>
          <div className="text-3xl font-extrabold text-slate-900">{summary.total_students}</div>
          <div className="text-[11px] text-emerald-600 font-medium flex items-center gap-1">
            <TrendingUp className="w-3 h-3" /> 100% Enrollment Verified
          </div>
        </div>

        <div className="bg-white p-5 rounded-2xl border border-slate-200 shadow-sm space-y-2">
          <div className="flex items-center justify-between text-slate-500">
            <span className="text-xs font-semibold uppercase">High Risk Students</span>
            <AlertTriangle className="w-4 h-4 text-red-500" />
          </div>
          <div className="text-3xl font-extrabold text-red-600">{summary.high_risk_count}</div>
          <div className="text-[11px] text-slate-500 font-medium">
            Requires active mentorship intervention
          </div>
        </div>

        <div className="bg-white p-5 rounded-2xl border border-slate-200 shadow-sm space-y-2">
          <div className="flex items-center justify-between text-slate-500">
            <span className="text-xs font-semibold uppercase">Moderate Risk Students</span>
            <AlertTriangle className="w-4 h-4 text-amber-500" />
          </div>
          <div className="text-3xl font-extrabold text-amber-500">{summary.moderate_risk_count}</div>
          <div className="text-[11px] text-slate-500 font-medium">
            Under regular lecturer observation
          </div>
        </div>

        <div className="bg-white p-5 rounded-2xl border border-slate-200 shadow-sm space-y-2">
          <div className="flex items-center justify-between text-slate-500">
            <span className="text-xs font-semibold uppercase">Active Interventions</span>
            <CheckCircle className="w-4 h-4 text-emerald-600" />
          </div>
          <div className="text-3xl font-extrabold text-slate-900">{summary.open_interventions}</div>
          <div className="text-[11px] text-emerald-600 font-medium">
            {summary.completed_interventions} Completed successfully
          </div>
        </div>
      </div>

      {/* Visualizations Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Chart 1: Risk Distribution Pie */}
        <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
          <div className="flex items-center justify-between">
            <h2 className="text-sm font-bold text-slate-800">Academic Risk Level Distribution</h2>
            <SyntheticBadge isModel={true} />
          </div>
          <div className="h-64">
            <ResponsiveContainer width="100%" height="100%">
              <PieChart>
                <Pie
                  data={risk_distribution}
                  cx="50%"
                  cy="50%"
                  innerRadius={60}
                  outerRadius={90}
                  paddingAngle={5}
                  dataKey="count"
                >
                  {risk_distribution.map((entry: any, index: number) => (
                    <Cell key={`cell-${index}`} fill={entry.color} />
                  ))}
                </Pie>
                <Tooltip />
              </PieChart>
            </ResponsiveContainer>
          </div>
          <div className="flex justify-center gap-6 text-xs font-semibold">
            {risk_distribution.map((r: any) => (
              <div key={r.name} className="flex items-center gap-2">
                <span className="w-3 h-3 rounded-full" style={{ backgroundColor: r.color }}></span>
                <span>{r.name} ({r.count})</span>
              </div>
            ))}
          </div>
        </div>

        {/* Chart 2: Risk Trajectory Over Time */}
        <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
          <h2 className="text-sm font-bold text-slate-800">Risk Trajectory & Trend Over Semester</h2>
          <div className="h-64">
            <ResponsiveContainer width="100%" height="100%">
              <AreaChart data={risk_trend}>
                <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#E2E8F0" />
                <XAxis dataKey="month" tick={{ fontSize: 12 }} />
                <YAxis tick={{ fontSize: 12 }} />
                <Tooltip />
                <Area type="monotone" dataKey="low" stackId="1" stroke="#10B981" fill="#10B981" fillOpacity={0.2} />
                <Area type="monotone" dataKey="moderate" stackId="1" stroke="#F59E0B" fill="#F59E0B" fillOpacity={0.3} />
                <Area type="monotone" dataKey="high" stackId="1" stroke="#EF4444" fill="#EF4444" fillOpacity={0.4} />
              </AreaChart>
            </ResponsiveContainer>
          </div>
        </div>
      </div>

      {/* Chart 3: Department Performance Comparison */}
      <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
        <h2 className="text-sm font-bold text-slate-800">Department Performance & Risk Breakdown</h2>
        <div className="h-64">
          <ResponsiveContainer width="100%" height="100%">
            <BarChart data={departments}>
              <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#E2E8F0" />
              <XAxis dataKey="name" tick={{ fontSize: 11 }} />
              <YAxis tick={{ fontSize: 12 }} />
              <Tooltip />
              <Bar dataKey="avg_score" fill="#2563EB" radius={[4, 4, 0, 0]} name="Average Score (%)" />
              <Bar dataKey="risk_pct" fill="#EF4444" radius={[4, 4, 0, 0]} name="High Risk %" />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>
    </div>
  );
}
