"use client";

import React, { useState } from 'react';
import { SyntheticBadge } from './SyntheticBadge';
import { Bell, User, LogOut, ShieldCheck, ChevronDown, Sparkles } from 'lucide-react';

interface NavbarProps {
  currentRole: string;
  onRoleChange: (role: string) => void;
}

export const Navbar: React.FC<NavbarProps> = ({ currentRole, onRoleChange }) => {
  const [showRoleDropdown, setShowRoleDropdown] = useState(false);

  const roles = [
    { id: "ADMIN", name: "Institution Admin", color: "bg-blue-600" },
    { id: "LECTURER", name: "Lecturer (Prof. Vance)", color: "bg-indigo-600" },
    { id: "MENTOR", name: "Mentor (Dr. Rostova)", color: "bg-purple-600" },
    { id: "STUDENT", name: "Student (Student D)", color: "bg-emerald-600" },
    { id: "PARENT", name: "Parent / Guardian", color: "bg-amber-600" },
  ];

  const activeRoleObj = roles.find(r => r.id === currentRole) || roles[0];

  return (
    <header className="h-16 bg-white border-b border-slate-200 px-6 flex items-center justify-between sticky top-0 z-30 shadow-sm">
      {/* Brand & Demo Mode Badge */}
      <div className="flex items-center gap-4">
        <div className="flex items-center gap-2 font-bold text-slate-800 text-lg">
          <div className="w-8 h-8 rounded-lg bg-blue-600 flex items-center justify-center text-white">
            <Sparkles className="w-5 h-5" />
          </div>
          <span className="hidden md:inline">Academic Success AI</span>
        </div>
        <SyntheticBadge text="Synthetic Demo Data Mode" />
      </div>

      {/* Role Switcher & User Profile */}
      <div className="flex items-center gap-4">
        {/* Role Quick Switcher */}
        <div className="relative">
          <button
            onClick={() => setShowRoleDropdown(!showRoleDropdown)}
            className="flex items-center gap-2 px-3 py-1.5 bg-slate-100 hover:bg-slate-200 rounded-lg text-xs font-semibold text-slate-700 transition"
          >
            <span className={`w-2 h-2 rounded-full ${activeRoleObj.color}`}></span>
            <span>{activeRoleObj.name}</span>
            <ChevronDown className="w-3.5 h-3.5 opacity-60" />
          </button>

          {showRoleDropdown && (
            <div className="absolute right-0 mt-2 w-56 bg-white rounded-xl shadow-xl border border-slate-100 py-1.5 z-50">
              <div className="px-3 py-1.5 text-[10px] uppercase font-bold text-slate-400">Switch Demo Persona</div>
              {roles.map((r) => (
                <button
                  key={r.id}
                  onClick={() => {
                    onRoleChange(r.id);
                    setShowRoleDropdown(false);
                  }}
                  className={`w-full text-left px-3 py-2 text-xs flex items-center gap-2 hover:bg-slate-50 font-medium ${
                    currentRole === r.id ? 'text-blue-600 font-bold bg-blue-50/50' : 'text-slate-700'
                  }`}
                >
                  <span className={`w-2 h-2 rounded-full ${r.color}`}></span>
                  {r.name}
                </button>
              ))}
            </div>
          )}
        </div>

        {/* Notifications */}
        <button className="relative p-2 text-slate-500 hover:text-slate-800 hover:bg-slate-100 rounded-lg transition">
          <Bell className="w-5 h-5" />
          <span className="absolute top-1.5 right-1.5 w-2 h-2 bg-red-500 rounded-full animate-pulse"></span>
        </button>

        {/* Profile Avatar */}
        <div className="flex items-center gap-2 pl-2 border-l border-slate-200">
          <div className="w-8 h-8 rounded-full bg-slate-200 text-slate-700 font-bold flex items-center justify-center text-xs">
            {activeRoleObj.id[0]}
          </div>
        </div>
      </div>
    </header>
  );
};
