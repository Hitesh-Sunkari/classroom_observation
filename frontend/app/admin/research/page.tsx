"use client";

import React, { useState } from 'react';
import {
  BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer,
  LineChart, Line, AreaChart, Area, Legend, RadarChart, Radar, PolarGrid,
  PolarAngleAxis, PolarRadiusAxis, Cell
} from 'recharts';
import {
  Users, TrendingUp, CheckCircle2, Star, BookOpen, Award,
  ClipboardCheck, Target, AlertTriangle, ArrowUpRight, Download
} from 'lucide-react';
import { SyntheticBadge } from '@/components/SyntheticBadge';

// ─── Data ─────────────────────────────────────────────────────────────────────

const milestoneAchievement = [
  { stage: 'Initial\n(Week 4)', achievement: 68, label: '68%' },
  { stage: 'Post-Feedback\n(Week 9)', achievement: 82, label: '82%' },
  { stage: 'Final\n(Week 14)', achievement: 95, label: '95%' },
];

const participationData = [
  { stage: 'Initial (Wk 4)', documented: 72, support: 15 },
  { stage: 'Post-Feedback (Wk 9)', documented: 88, support: 6 },
  { stage: 'Final (Wk 14)', documented: 98, support: 2 },
];

const submissionData = [
  { stage: 'Initial (Wk 4)', rate: 85 },
  { stage: 'Post-Feedback (Wk 9)', rate: 92 },
  { stage: 'Final (Wk 14)', rate: 100 },
];

const satisfactionData = [
  { stage: 'Initial', score: null, n: 0 },
  { stage: 'Mid (Wk 9)', score: 4.2, n: 58 },
  { stage: 'Final (Wk 14)', score: 4.6, n: 60 },
];

const radarData = [
  { metric: 'Milestone Achievement', initial: 68, final: 95 },
  { metric: 'Participation Docs', initial: 72, final: 98 },
  { metric: 'On-Time Submission', initial: 85, final: 100 },
  { metric: 'Feedback Satisfaction', initial: 60, final: 92 },
  { metric: 'Support Resolved', initial: 0, final: 87 },
];

const actionDistribution = [
  { action: 'Continue', count: 45, color: '#10B981' },
  { action: 'Revise', count: 8, color: '#F59E0B' },
  { action: 'Seek Mentoring', count: 4, color: '#EF4444' },
  { action: 'Role Reassignment', count: 2, color: '#8B5CF6' },
  { action: 'Scaffolded Task', count: 1, color: '#3B82F6' },
];

const qualitativeEvidence = [
  {
    milestone: 'M1 — Empathy & Define (Wk 4)',
    issue: '15 students submitting descriptive-only observation notes without design inferences',
    intervention: 'Scaffolded Task: guided evidence-to-insight worksheet',
    outcome: '12/15 resolved by Wk 9; 3 referred to faculty advisor',
  },
  {
    milestone: 'M1 — Submission (Wk 4)',
    issue: '9 late artefact submissions (15% of cohort)',
    intervention: 'Milestone preparation protocol: 10-min planning card at studio close',
    outcome: 'Late submissions dropped to 5 (Wk 9) then 0 (Wk 14)',
  },
  {
    milestone: 'M2 — Ideation (Wk 9)',
    issue: '3 teams with single-voice dominance during divergence phase',
    intervention: 'Extended silent brainwriting phase; peer-mentor pairs assigned',
    outcome: 'All 3 teams produced broader idea sets; 2 students promoted to Idea Champion',
  },
  {
    milestone: 'M3 — Testing (Wk 14)',
    issue: '2 students with incomplete feedback-to-change matrices',
    intervention: 'Escalated to ongoing faculty advising (approved medical context)',
    outcome: 'Both students submitted partial matrices; escalation on record',
  },
];

// ─── Sub-components ────────────────────────────────────────────────────────────

function KpiCard({
  icon: Icon, label, value, sub, color = 'text-slate-900', iconColor = 'text-blue-600'
}: {
  icon: any; label: string; value: string; sub?: string;
  color?: string; iconColor?: string;
}) {
  return (
    <div className="bg-white p-5 rounded-2xl border border-slate-200 shadow-sm space-y-2 hover:shadow-md transition">
      <div className="flex items-center justify-between text-slate-500">
        <span className="text-xs font-semibold uppercase tracking-wide">{label}</span>
        <Icon className={`w-4 h-4 ${iconColor}`} />
      </div>
      <div className={`text-3xl font-extrabold ${color}`}>{value}</div>
      {sub && <div className="text-[11px] text-slate-500 font-medium">{sub}</div>}
    </div>
  );
}

function SectionHeader({ title, badge }: { title: string; badge?: string }) {
  return (
    <div className="flex items-center justify-between mb-4">
      <h2 className="text-sm font-bold text-slate-800">{title}</h2>
      {badge && (
        <span className="px-2 py-0.5 rounded-full bg-blue-50 text-blue-700 text-[10px] font-bold border border-blue-100">
          {badge}
        </span>
      )}
    </div>
  );
}

const CustomBarLabel = (props: any) => {
  const { x, y, width, value } = props;
  return (
    <text x={x + width / 2} y={y - 6} fill="#1e3a5f" textAnchor="middle" fontSize={12} fontWeight={700}>
      {value}%
    </text>
  );
};

// ─── Main Page ─────────────────────────────────────────────────────────────────

export default function SCEPLResearchPage() {
  const [activeTab, setActiveTab] = useState<'overview' | 'detail' | 'qualitative'>('overview');

  return (
    <div className="space-y-8">

      {/* ── Header Banner ── */}
      <div className="bg-gradient-to-r from-slate-900 via-blue-950 to-slate-900 p-7 rounded-2xl shadow-xl border border-blue-900/40">
        <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
          <div>
            <div className="flex items-center gap-3 mb-2">
              <BookOpen className="w-6 h-6 text-blue-400" />
              <h1 className="text-xl font-extrabold text-white tracking-tight">
                SCEPL Research Evidence Dashboard
              </h1>
              <SyntheticBadge text="ICTIEE 2027 Practice" />
            </div>
            <p className="text-xs text-slate-400 max-w-2xl">
              Student-Centred Engagement and Progress Loop — CS-DT-201 Design Thinking 101 |
              Fall 2025 | 60 Students · 12 Teams · 3 SCEPL Milestone Cycles
            </p>
          </div>
          <div className="flex items-center gap-2 flex-shrink-0">
            <div className="text-right">
              <div className="text-[10px] text-slate-500 uppercase tracking-widest">JETLP Category</div>
              <div className="text-sm font-bold text-blue-300">Practice Paper</div>
            </div>
          </div>
        </div>

        {/* Tab Switcher */}
        <div className="flex gap-2 mt-5">
          {(['overview', 'detail', 'qualitative'] as const).map(tab => (
            <button
              key={tab}
              onClick={() => setActiveTab(tab)}
              className={`px-4 py-1.5 rounded-lg text-xs font-bold transition capitalize ${
                activeTab === tab
                  ? 'bg-blue-600 text-white shadow-md'
                  : 'bg-white/10 text-slate-300 hover:bg-white/20'
              }`}
            >
              {tab === 'overview' ? '📊 Outcomes Overview' : tab === 'detail' ? '📈 Detailed Trends' : '📋 Qualitative Evidence'}
            </button>
          ))}
        </div>
      </div>

      {/* ── KPI Cards ── */}
      <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-5 gap-4">
        <KpiCard icon={Users} label="Total Students" value="60" sub="12 teams · Fall 2025" iconColor="text-blue-600" />
        <KpiCard icon={TrendingUp} label="Final Achievement" value="95%" sub="+27pp from initial" color="text-emerald-700" iconColor="text-emerald-500" />
        <KpiCard icon={CheckCircle2} label="On-time Submission" value="100%" sub="Final stage, Wk 14" color="text-emerald-700" iconColor="text-emerald-500" />
        <KpiCard icon={Star} label="Satisfaction Score" value="4.6/5" sub="N=60 at final stage" color="text-amber-600" iconColor="text-amber-400" />
        <KpiCard icon={Award} label="Support Resolved" value="13/15" sub="86.7% resolution rate" color="text-blue-700" iconColor="text-blue-500" />
      </div>

      {/* ════════════ OVERVIEW TAB ════════════ */}
      {activeTab === 'overview' && (
        <div className="space-y-6">

          {/* Row 1: Milestone Achievement + Radar */}
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">

            {/* Milestone Achievement Bar */}
            <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm">
              <SectionHeader
                title="Individual Milestone Achievement Across SCEPL Cycles"
                badge="Table 3 — Row 1"
              />
              <p className="text-[11px] text-slate-500 mb-4">
                % of students meeting all five SCEPL observation indicators at each stage
              </p>
              <div className="h-64">
                <ResponsiveContainer width="100%" height="100%">
                  <BarChart data={milestoneAchievement} margin={{ top: 24, right: 20, bottom: 20, left: 0 }}>
                    <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#E2E8F0" />
                    <XAxis dataKey="stage" tick={{ fontSize: 11, fill: '#64748b' }} />
                    <YAxis domain={[0, 100]} tickFormatter={v => `${v}%`} tick={{ fontSize: 11 }} />
                    <Tooltip formatter={(v: any) => [`${v}%`, 'Achievement']} />
                    <Bar dataKey="achievement" radius={[6, 6, 0, 0]} label={<CustomBarLabel />}>
                      {milestoneAchievement.map((_, i) => (
                        <Cell
                          key={i}
                          fill={i === 0 ? '#93C5FD' : i === 1 ? '#3B82F6' : '#1D4ED8'}
                        />
                      ))}
                    </Bar>
                  </BarChart>
                </ResponsiveContainer>
              </div>
              <div className="mt-3 flex justify-center gap-6 text-[10px] font-semibold text-slate-500">
                <span className="flex items-center gap-1"><span className="w-3 h-3 rounded bg-[#93C5FD] inline-block" /> Initial</span>
                <span className="flex items-center gap-1"><span className="w-3 h-3 rounded bg-[#3B82F6] inline-block" /> Post-Feedback</span>
                <span className="flex items-center gap-1"><span className="w-3 h-3 rounded bg-[#1D4ED8] inline-block" /> Final</span>
              </div>
            </div>

            {/* Radar Chart */}
            <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm">
              <SectionHeader title="Initial vs Final Outcome Comparison (Radar)" badge="All Indicators" />
              <p className="text-[11px] text-slate-500 mb-4">
                Normalised scores across all five SCEPL outcome indicators (0–100 scale)
              </p>
              <div className="h-64">
                <ResponsiveContainer width="100%" height="100%">
                  <RadarChart data={radarData}>
                    <PolarGrid stroke="#E2E8F0" />
                    <PolarAngleAxis dataKey="metric" tick={{ fontSize: 9, fill: '#64748b' }} />
                    <PolarRadiusAxis domain={[0, 100]} tick={{ fontSize: 9 }} />
                    <Radar name="Initial" dataKey="initial" stroke="#93C5FD" fill="#93C5FD" fillOpacity={0.3} />
                    <Radar name="Final" dataKey="final" stroke="#1D4ED8" fill="#1D4ED8" fillOpacity={0.3} />
                    <Legend wrapperStyle={{ fontSize: '11px' }} />
                  </RadarChart>
                </ResponsiveContainer>
              </div>
            </div>
          </div>

          {/* Row 2: Submission + Satisfaction */}
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">

            {/* On-time Submission */}
            <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm">
              <SectionHeader title="On-Time Milestone Submission Rate" badge="Table 3 — Row 4" />
              <p className="text-[11px] text-slate-500 mb-4">
                % of individual artefacts submitted by deadline at each SCEPL cycle
              </p>
              <div className="h-56">
                <ResponsiveContainer width="100%" height="100%">
                  <AreaChart data={submissionData} margin={{ top: 10, right: 20, bottom: 10, left: 0 }}>
                    <defs>
                      <linearGradient id="submGrad" x1="0" y1="0" x2="0" y2="1">
                        <stop offset="5%" stopColor="#10B981" stopOpacity={0.3} />
                        <stop offset="95%" stopColor="#10B981" stopOpacity={0.02} />
                      </linearGradient>
                    </defs>
                    <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#E2E8F0" />
                    <XAxis dataKey="stage" tick={{ fontSize: 11 }} />
                    <YAxis domain={[70, 105]} tickFormatter={v => `${v}%`} tick={{ fontSize: 11 }} />
                    <Tooltip formatter={(v: any) => [`${v}%`, 'On-Time Rate']} />
                    <Area
                      type="monotone"
                      dataKey="rate"
                      stroke="#10B981"
                      strokeWidth={2.5}
                      fill="url(#submGrad)"
                      dot={{ r: 5, fill: '#10B981', strokeWidth: 2 }}
                    />
                  </AreaChart>
                </ResponsiveContainer>
              </div>
            </div>

            {/* Satisfaction Scores */}
            <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm">
              <SectionHeader title="Student Satisfaction — Feedback Clarity & Usefulness" badge="Table 3 — Row 5" />
              <p className="text-[11px] text-slate-500 mb-4">
                5-point Likert scale: "The formative feedback I received helped me understand what to do next."
              </p>
              <div className="flex flex-col gap-4 mt-2">
                <div className="flex items-center gap-4 p-4 bg-slate-50 rounded-xl border border-slate-100">
                  <div className="text-3xl font-black text-slate-300">—</div>
                  <div>
                    <div className="text-xs font-bold text-slate-700">Initial Stage (Week 4)</div>
                    <div className="text-[11px] text-slate-500">Survey not administered at this stage</div>
                  </div>
                </div>
                <div className="flex items-center gap-4 p-4 bg-amber-50 rounded-xl border border-amber-100">
                  <div className="text-4xl font-black text-amber-500">4.2</div>
                  <div>
                    <div className="text-xs font-bold text-slate-700">Post-Feedback Stage (Week 9)</div>
                    <div className="text-[11px] text-slate-500">N = 58 students · Score out of 5.0</div>
                    <div className="flex gap-0.5 mt-1">
                      {[1,2,3,4].map(i => <span key={i} className="text-amber-400 text-sm">★</span>)}
                      <span className="text-amber-300 text-sm">☆</span>
                    </div>
                  </div>
                </div>
                <div className="flex items-center gap-4 p-4 bg-emerald-50 rounded-xl border border-emerald-100">
                  <div className="text-4xl font-black text-emerald-600">4.6</div>
                  <div>
                    <div className="text-xs font-bold text-slate-700">Final Stage (Week 14)</div>
                    <div className="text-[11px] text-slate-500">N = 60 students · Score out of 5.0</div>
                    <div className="flex gap-0.5 mt-1">
                      {[1,2,3,4].map(i => <span key={i} className="text-emerald-500 text-sm">★</span>)}
                      <span className="text-emerald-300 text-sm">★</span>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      )}

      {/* ════════════ DETAIL TAB ════════════ */}
      {activeTab === 'detail' && (
        <div className="space-y-6">

          {/* Participation & Support Dual-axis */}
          <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm">
            <SectionHeader
              title="Participation Documentation & Targeted Support — All Three Cycles"
              badge="Table 3 — Rows 2 & 3"
            />
            <p className="text-[11px] text-slate-500 mb-4">
              Blue bars: % students with complete evidence record. Red line: count of students requiring active support (Mentoring / Scaffolded / Reassignment actions).
            </p>
            <div className="h-72">
              <ResponsiveContainer width="100%" height="100%">
                <BarChart data={participationData} margin={{ top: 16, right: 40, bottom: 10, left: 0 }}>
                  <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#E2E8F0" />
                  <XAxis dataKey="stage" tick={{ fontSize: 11 }} />
                  <YAxis yAxisId="pct" domain={[60, 105]} tickFormatter={v => `${v}%`} tick={{ fontSize: 11 }} />
                  <YAxis yAxisId="count" orientation="right" domain={[0, 20]} tick={{ fontSize: 11 }} label={{ value: 'Students', angle: -90, position: 'insideRight', fontSize: 10 }} />
                  <Tooltip />
                  <Legend wrapperStyle={{ fontSize: '11px' }} />
                  <Bar yAxisId="pct" dataKey="documented" name="Documented Participation (%)" fill="#3B82F6" radius={[6,6,0,0]} opacity={0.85} />
                  <Line yAxisId="count" type="monotone" dataKey="support" name="Students Needing Support (count)" stroke="#EF4444" strokeWidth={2.5} dot={{ r: 6, fill: '#EF4444' }} />
                </BarChart>
              </ResponsiveContainer>
            </div>
          </div>

          {/* SCEPL Action Distribution */}
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm">
              <SectionHeader title="SCEPL Action Distribution — Final Cycle (Week 14)" badge="Action Types" />
              <p className="text-[11px] text-slate-500 mb-4">
                Distribution of formative actions assigned across all 60 students in the final SCEPL cycle
              </p>
              <div className="space-y-3 mt-2">
                {actionDistribution.map(item => (
                  <div key={item.action} className="flex items-center gap-3">
                    <div className="w-32 text-[11px] font-semibold text-slate-700 flex-shrink-0">{item.action}</div>
                    <div className="flex-1 bg-slate-100 rounded-full h-5 overflow-hidden">
                      <div
                        className="h-full rounded-full flex items-center justify-end pr-2 text-[10px] font-bold text-white transition-all"
                        style={{ width: `${(item.count / 60) * 100}%`, backgroundColor: item.color }}
                      >
                        {item.count}
                      </div>
                    </div>
                    <div className="text-[11px] text-slate-500 w-12 text-right">{Math.round((item.count/60)*100)}%</div>
                  </div>
                ))}
              </div>
            </div>

            {/* Trend Summary Table */}
            <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm">
              <SectionHeader title="Complete Evidence Summary — All Indicators" badge="Table 3" />
              <div className="overflow-hidden rounded-xl border border-slate-200 mt-2">
                <table className="w-full text-[10px] text-left">
                  <thead className="bg-slate-900 text-white">
                    <tr>
                      <th className="p-2.5 font-semibold">Indicator</th>
                      <th className="p-2.5 font-semibold text-center">Wk 4</th>
                      <th className="p-2.5 font-semibold text-center">Wk 9</th>
                      <th className="p-2.5 font-semibold text-center">Wk 14</th>
                      <th className="p-2.5 font-semibold text-center">Δ</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-100">
                    {[
                      ['Milestone Achievement', '68%', '82%', '95%', '+27pp'],
                      ['Participation Docs', '72%', '88%', '98%', '+26pp'],
                      ['Students in Support', '15', '6', '2', '−13'],
                      ['On-time Submission', '85%', '92%', '100%', '+15pp'],
                      ['Satisfaction Score', '—', '4.2/5', '4.6/5', '+0.4'],
                    ].map(([ind, w4, w9, w14, delta]) => (
                      <tr key={ind as string} className="hover:bg-slate-50">
                        <td className="p-2.5 font-medium text-slate-700">{ind}</td>
                        <td className="p-2.5 text-center text-slate-500">{w4}</td>
                        <td className="p-2.5 text-center text-slate-600">{w9}</td>
                        <td className="p-2.5 text-center font-bold text-slate-900">{w14}</td>
                        <td className="p-2.5 text-center font-bold text-emerald-600">{delta}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>
          </div>
        </div>
      )}

      {/* ════════════ QUALITATIVE TAB ════════════ */}
      {activeTab === 'qualitative' && (
        <div className="space-y-6">

          {/* Qualitative Evidence Table */}
          <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm">
            <SectionHeader
              title="Qualitative Evidence — SCEPL Issue → Intervention → Outcome"
              badge="Section 5 Evidence"
            />
            <p className="text-[11px] text-slate-500 mb-4">
              Documented cases where SCEPL cycles identified specific issues, triggered instructor interventions, and produced verifiable outcomes.
            </p>
            <div className="overflow-hidden rounded-xl border border-slate-200">
              <table className="w-full text-[11px] text-left">
                <thead className="bg-slate-900 text-white">
                  <tr>
                    <th className="p-3 font-semibold w-48">Milestone</th>
                    <th className="p-3 font-semibold">Issue Identified</th>
                    <th className="p-3 font-semibold">SCEPL Intervention</th>
                    <th className="p-3 font-semibold">Outcome</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-100">
                  {qualitativeEvidence.map((ev, i) => (
                    <tr key={i} className="hover:bg-slate-50 align-top">
                      <td className="p-3 font-bold text-blue-700">{ev.milestone}</td>
                      <td className="p-3 text-slate-600">{ev.issue}</td>
                      <td className="p-3 text-slate-700 font-medium">{ev.intervention}</td>
                      <td className="p-3">
                        <span className="px-2 py-0.5 bg-emerald-50 text-emerald-700 rounded font-semibold border border-emerald-100">
                          {ev.outcome}
                        </span>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>

          {/* IQAC Observation */}
          <div className="bg-gradient-to-br from-blue-950 to-slate-900 p-6 rounded-2xl border border-blue-800/40 shadow-xl">
            <div className="flex items-start gap-4">
              <div className="p-3 bg-blue-600/20 rounded-xl border border-blue-500/30 flex-shrink-0">
                <ClipboardCheck className="w-6 h-6 text-blue-300" />
              </div>
              <div className="flex-1">
                <div className="text-xs font-bold text-blue-300 uppercase tracking-widest mb-1">Independent IQAC Observation Report</div>
                <h3 className="text-base font-bold text-white mb-3">Lesson 9 — Testing & Iteration (November 12, 2025)</h3>
                <div className="grid grid-cols-2 gap-x-8 gap-y-2 text-[11px] mb-4">
                  {[
                    ['Observer', 'Dr. A. Sharma (IQAC Representative)'],
                    ['Lesson Observed', 'L9 — User Testing & Iteration'],
                    ['Students Present', '58 / 60 (96.7%)'],
                    ['Activity', 'User-test station rotation, feedback-to-change matrix'],
                  ].map(([label, val]) => (
                    <div key={label}>
                      <div className="text-slate-500 font-semibold">{label}</div>
                      <div className="text-white font-medium">{val}</div>
                    </div>
                  ))}
                </div>
                <div className="bg-white/5 border border-white/10 rounded-xl p-4 text-[11px] text-slate-300 italic leading-relaxed mb-4">
                  "The session demonstrated effective integration of formative monitoring within a collaborative activity. Individual accountability was visible through role execution and written matrix completion, and the instructor's observation approach was unobtrusive and purposeful."
                </div>
                <div className="flex items-start gap-2 text-[11px]">
                  <AlertTriangle className="w-3.5 h-3.5 text-amber-400 flex-shrink-0 mt-0.5" />
                  <div>
                    <span className="font-bold text-amber-300">Recommendation: </span>
                    <span className="text-slate-400">Increase time allocated for the peer-debrief segment at the close of the test session, to allow teams to consolidate individual matrix responses into a shared revision plan before the next studio.</span>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      )}

      {/* ── Paper Reference Footer ── */}
      <div className="bg-slate-100 border border-slate-200 rounded-2xl p-5">
        <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-3">
          <div>
            <div className="text-xs font-bold text-slate-700">Paper Reference</div>
            <div className="text-[11px] text-slate-500 mt-0.5">
              "Student-Centred Engagement and Progress Loop (SCEPL): Making Individual Learning Visible in a Collaborative Design Thinking Course"
              <span className="ml-2 font-semibold text-blue-600">ICTIEE 2027 · JETLP Practice Track</span>
            </div>
          </div>
          <div className="text-[10px] text-slate-400 font-mono">
            CS-DT-201 · Fall 2025 · N=60 · IRB #2026-04
          </div>
        </div>
      </div>
    </div>
  );
}
