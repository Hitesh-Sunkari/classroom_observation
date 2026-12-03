"use client";

import React, { useState } from 'react';
import './globals.css';
import { Navbar } from '@/components/Navbar';
import { Sidebar } from '@/components/Sidebar';

export default function RootLayout({ children }: { children: React.ReactNode }) {
  const [role, setRole] = useState<string>("ADMIN");

  return (
    <html lang="en">
      <head>
        <title>AI Academic Observation & Intelligent Notification System</title>
      </head>
      <body className="bg-slate-50 text-slate-900 min-h-screen flex flex-col">
        <Navbar currentRole={role} onRoleChange={setRole} />
        <div className="flex flex-1">
          <Sidebar currentRole={role} />
          <main className="flex-1 p-8 overflow-y-auto">
            {children}
          </main>
        </div>
      </body>
    </html>
  );
}
