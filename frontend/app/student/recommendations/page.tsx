"use client";

import React from 'react';
import { Lightbulb, Target, BookOpen, Clock, Calendar, CheckCircle2 } from 'lucide-react';
import { SyntheticBadge } from '@/components/SyntheticBadge';

export default function StudentRecommendationsPage() {
  const recommendations = [
    {
      id: "rec-01",
      category: "Attendance",
      icon: Clock,
      color: "text-blue-600",
      bgColor: "bg-blue-100",
      title: "Improve Consistency",
      desc: "Based on recent trends, attending your next 3 consecutive classes can boost your predicted success baseline significantly.",
      actionText: "View Schedule"
    },
    {
      id: "rec-02",
      category: "Academic",
      icon: BookOpen,
      color: "text-emerald-600",
      bgColor: "bg-emerald-100",
      title: "Focus Area: Data Structures",
      desc: "Your recent quiz scores in CS301 suggest reviewing Graph Traversal algorithms before the mid-term assessment.",
      actionText: "Access Study Materials"
    },
    {
      id: "rec-03",
      category: "Support",
      icon: Calendar,
      color: "text-amber-600",
      bgColor: "bg-amber-100",
      title: "Schedule Mentor Check-in",
      desc: "It has been 4 weeks since your last check-in. Booking a quick 15-minute sync is recommended.",
      actionText: "Book Appointment"
    }
  ];

  return (
    <div className="space-y-8 max-w-5xl mx-auto">
      <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm flex items-center justify-between">
        <div>
          <div className="flex items-center gap-2 mb-1">
            <h1 className="text-2xl font-bold text-slate-900">Personalized Recommendations</h1>
            <SyntheticBadge text="Student View Active" />
          </div>
          <p className="text-xs text-slate-500">
            AI-driven, evidence-based tips and actionable steps to optimize your academic trajectory.
          </p>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        {recommendations.map((rec) => {
          const Icon = rec.icon;
          return (
            <div key={rec.id} className="bg-white rounded-2xl border border-slate-200 shadow-sm overflow-hidden flex flex-col hover:border-slate-300 transition-colors">
              <div className="p-6 flex-grow">
                <div className={`w-12 h-12 rounded-2xl flex items-center justify-center mb-5 ${rec.bgColor} ${rec.color}`}>
                  <Icon className="w-6 h-6" />
                </div>
                <div className="text-[10px] font-bold text-slate-400 uppercase tracking-wider mb-2">{rec.category}</div>
                <h3 className="text-lg font-bold text-slate-900 mb-3">{rec.title}</h3>
                <p className="text-xs text-slate-600 leading-relaxed">
                  {rec.desc}
                </p>
              </div>
              <div className="p-4 border-t border-slate-100 bg-slate-50 flex items-center justify-between">
                <button className="text-xs font-bold text-blue-600 hover:text-blue-800 transition">
                  {rec.actionText} &rarr;
                </button>
                <button className="text-slate-400 hover:text-slate-600" title="Mark as Done">
                  <CheckCircle2 className="w-4 h-4" />
                </button>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}
