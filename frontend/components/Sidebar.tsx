"use client";

import React from 'react';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import {
  LayoutDashboard, Database, Cpu, Users, UserCheck, AlertTriangle,
  ClipboardList, Bell, FileText, Settings, ShieldAlert, BookOpen, UserCircle
} from 'lucide-react';

interface SidebarProps {
  currentRole: string;
}

export const Sidebar: React.FC<SidebarProps> = ({ currentRole }) => {
  const pathname = usePathname();

  const navByRole: Record<string, Array<{ label: string; href: string; icon: any }>> = {
    ADMIN: [
      { label: "Institutional Overview", href: "/admin/dashboard", icon: LayoutDashboard },
      { label: "Dataset Onboarding Wizard", href: "/admin/onboarding", icon: Database },
      { label: "Model Registry & Lifecycle", href: "/admin/models", icon: Cpu },
      { label: "All Students Directory", href: "/admin/students", icon: Users },
      { label: "Intervention Outcomes", href: "/interventions", icon: ClipboardList },
      { label: "Data Quality Dashboard", href: "/admin/quality", icon: ShieldAlert },
      { label: "SCEPL Research Evidence", href: "/admin/research", icon: BookOpen },
      { label: "Export Reports", href: "/admin/reports", icon: FileText }
    ],
    LECTURER: [
      { label: "Lecturer Dashboard", href: "/lecturer/dashboard", icon: LayoutDashboard },
      { label: "My Assigned Subjects", href: "/lecturer/subjects", icon: BookOpen },
      { label: "Course At-Risk Students", href: "/lecturer/at-risk", icon: AlertTriangle },
      { label: "Interventions", href: "/interventions", icon: ClipboardList }
    ],
    MENTOR: [
      { label: "Mentor Dashboard", href: "/mentor/dashboard", icon: LayoutDashboard },
      { label: "My Student Cohort", href: "/mentor/cohort", icon: Users },
      { label: "Risk & Attendance Alerts", href: "/mentor/alerts", icon: AlertTriangle },
      { label: "Intervention Follow-ups", href: "/interventions", icon: ClipboardList }
    ],
    STUDENT: [
      { label: "Academic Health Summary", href: "/student/dashboard", icon: LayoutDashboard },
      { label: "Student 360 Profile", href: "/student/STU-104/360", icon: UserCircle },
      { label: "Recommendations & Tips", href: "/student/recommendations", icon: FileText },
      { label: "My Notifications", href: "/student/notifications", icon: Bell }
    ],
    PARENT: [
      { label: "Parent Overview", href: "/parent/dashboard", icon: LayoutDashboard },
      { label: "Attendance & Progress", href: "/parent/progress", icon: UserCheck },
      { label: "Alerts & Notifications", href: "/parent/notifications", icon: Bell }
    ]
  };

  const navItems = navByRole[currentRole] || navByRole.ADMIN;

  return (
    <aside className="w-64 bg-slate-900 text-slate-300 min-h-[calc(100vh-4rem)] p-4 flex flex-col justify-between">
      <div className="space-y-6">
        <div className="px-3 py-2">
          <div className="text-[10px] font-bold uppercase tracking-wider text-slate-500 mb-2">Role Navigation</div>
          <nav className="space-y-1">
            {navItems.map((item) => {
              const Icon = item.icon;
              const isActive = pathname === item.href;
              return (
                <Link
                  key={item.href}
                  href={item.href}
                  className={`flex items-center gap-3 px-3 py-2.5 rounded-lg text-xs font-medium transition ${
                    isActive
                      ? 'bg-blue-600 text-white font-semibold shadow-md'
                      : 'hover:bg-slate-800 text-slate-400 hover:text-white'
                  }`}
                >
                  <Icon className={`w-4 h-4 ${isActive ? 'text-white' : 'text-slate-400'}`} />
                  <span>{item.label}</span>
                </Link>
              );
            })}
          </nav>
        </div>
      </div>

      {/* Role Footer */}
      <div className="p-3 bg-slate-800/60 rounded-xl border border-slate-700/50">
        <div className="text-[10px] text-slate-400 font-semibold uppercase">Active Persona</div>
        <div className="text-xs font-bold text-white mt-0.5">{currentRole} Access Mode</div>
        <div className="text-[10px] text-emerald-400 mt-1 flex items-center gap-1">
          <span className="w-1.5 h-1.5 rounded-full bg-emerald-400 animate-ping"></span>
          RBAC Protected Session
        </div>
      </div>
    </aside>
  );
};
