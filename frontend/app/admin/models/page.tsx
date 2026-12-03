"use client";

import React, { useState, useEffect } from 'react';
import { Cpu, CheckCircle2, ShieldCheck, TrendingUp, AlertTriangle, ArrowUpRight, Award, RefreshCw } from 'lucide-react';
import { ResponsiveContainer, LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip } from 'recharts';
import { SyntheticBadge } from '@/components/SyntheticBadge';
import { apiClient } from '@/lib/api';

export default function ModelRegistryPage() {
  const [models, setModels] = useState<any[]>([
    {
      id: "demo-xgboost-v1",
      name: "Synthetic Demo XGBoost + RF",
      version: "v1.0-demo",
      task_type: "REGRESSION & CLASSIFICATION",
      target_field: "final_score",
      algorithm_name: "XGBoost Regressor & Random Forest Classifier",
      status: "DEMO",
      is_champion: true,
      dataset_version_name: "Synthetic Multi-Dept Baseline Data",
      metrics: { accuracy: 0.88, recall_high_risk: 0.92, f1_weighted: 0.86, rmse: 4.12, r2: 0.82 },
      created_at: "2026-08-15"
    },
    {
      id: "real-candidate-v1",
      name: "Real Dataset Candidate Model",
      version: "v2.0-candidate",
      task_type: "REGRESSION & CLASSIFICATION",
      target_field: "final_score",
      algorithm_name: "Tuned XGBoost Regressor",
      status: "VALIDATED",
      is_champion: false,
      dataset_version_name: "Institutional Real Dataset v1.0",
      metrics: { accuracy: 0.92, recall_high_risk: 0.96, f1_weighted: 0.91, rmse: 3.25, r2: 0.89 },
      created_at: "2026-08-15"
    }
  ]);

  const [curves, setCurves] = useState<any>({
    roc_curve: [
      { fpr: 0.0, tpr: 0.0 }, { fpr: 0.05, tpr: 0.45 }, { fpr: 0.10, tpr: 0.72 },
      { fpr: 0.15, tpr: 0.88 }, { fpr: 0.25, tpr: 0.94 }, { fpr: 1.0, tpr: 1.0 }
    ],
    pr_curve: [
      { recall: 0.0, precision: 1.0 }, { recall: 0.40, precision: 0.95 },
      { recall: 0.70, precision: 0.90 }, { recall: 0.88, precision: 0.85 }, { recall: 1.0, precision: 0.65 }
    ]
  });

  const [message, setMessage] = useState("");

  const handlePromote = async (modelId: string) => {
    try {
      await apiClient.post(`/models/${modelId}/promote`);
      setMessage("Candidate model promoted to active CHAMPION production model.");
    } catch (err: any) {
      setMessage(err.response?.data?.detail || "Synthetic DEMO models cannot be directly promoted to CHAMPION.");
    }
  };

  return (
    <div className="space-y-8">
      {/* Header Banner */}
      <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm flex items-center justify-between">
        <div>
          <div className="flex items-center gap-2 mb-1">
            <h1 className="text-2xl font-bold text-slate-900">ML Model Registry & Promotion Lifecycle</h1>
            <SyntheticBadge text="MLflow Integrated" />
          </div>
          <p className="text-xs text-slate-500">
            Track parameters, compare baseline vs champion models, evaluate metrics, and manage model lifecycle promotion.
          </p>
        </div>
      </div>

      {message && (
        <div className="p-4 bg-blue-50 border border-blue-200 text-blue-800 rounded-xl text-xs font-semibold flex items-center justify-between">
          <span>{message}</span>
          <button onClick={() => setMessage("")} className="text-blue-500 hover:text-blue-800 font-bold">✕</button>
        </div>
      )}

      {/* Model Versions Table */}
      <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
        <h2 className="text-sm font-bold text-slate-800">Evaluated Model Versions</h2>

        <div className="border border-slate-200 rounded-xl overflow-hidden text-xs">
          <table className="w-full text-left">
            <thead className="bg-slate-100 text-slate-600 font-semibold border-b border-slate-200">
              <tr>
                <th className="p-3">Model Name / Version</th>
                <th className="p-3">Algorithm</th>
                <th className="p-3">Status</th>
                <th className="p-3">High Risk Recall</th>
                <th className="p-3">Accuracy / F1</th>
                <th className="p-3">RMSE / R²</th>
                <th className="p-3">Actions</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100 font-medium text-slate-700">
              {models.map((m) => (
                <tr key={m.id} className="hover:bg-slate-50">
                  <td className="p-3">
                    <div className="font-bold text-slate-900 flex items-center gap-1.5">
                      <span>{m.name}</span>
                      {m.is_champion && (
                        <span className="px-2 py-0.5 bg-emerald-500/10 border border-emerald-500/30 text-emerald-600 rounded text-[10px] font-bold">
                          CHAMPION
                        </span>
                      )}
                    </div>
                    <div className="text-[10px] text-slate-400 font-mono">{m.version}</div>
                  </td>
                  <td className="p-3 text-slate-600">{m.algorithm_name}</td>
                  <td className="p-3">
                    <span className={`px-2 py-0.5 rounded text-[10px] font-bold ${
                      m.status === 'DEMO' ? 'bg-amber-100 text-amber-800' :
                      m.status === 'CHAMPION' ? 'bg-emerald-100 text-emerald-800' : 'bg-blue-100 text-blue-800'
                    }`}>
                      {m.status}
                    </span>
                  </td>
                  <td className="p-3 font-bold text-emerald-600">{(m.metrics.recall_high_risk * 100).toFixed(1)}%</td>
                  <td className="p-3 text-slate-600">{(m.metrics.accuracy * 100).toFixed(1)}% / {(m.metrics.f1_weighted * 100).toFixed(1)}%</td>
                  <td className="p-3 text-slate-600">{m.metrics.rmse} / {m.metrics.r2}</td>
                  <td className="p-3">
                    {m.status === 'VALIDATED' && !m.is_champion && (
                      <button
                        onClick={() => handlePromote(m.id)}
                        className="px-3 py-1 bg-emerald-600 hover:bg-emerald-700 text-white rounded text-[11px] font-semibold transition"
                      >
                        Promote to Champion
                      </button>
                    )}
                    {m.status === 'DEMO' && (
                      <span className="text-[11px] text-slate-400 italic">Synthetic Demo Baseline</span>
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      {/* Model Curves Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
          <h2 className="text-sm font-bold text-slate-800">ROC Curve (Receiver Operating Characteristic)</h2>
          <div className="h-56">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={curves.roc_curve}>
                <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#E2E8F0" />
                <XAxis dataKey="fpr" tick={{ fontSize: 11 }} label={{ value: "False Positive Rate", position: "insideBottom", offset: -5, fontSize: 10 }} />
                <YAxis tick={{ fontSize: 11 }} label={{ value: "True Positive Rate", angle: -90, position: "insideLeft", fontSize: 10 }} />
                <Tooltip />
                <Line type="monotone" dataKey="tpr" stroke="#2563EB" strokeWidth={2} dot={{ r: 3 }} />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </div>

        <div className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
          <h2 className="text-sm font-bold text-slate-800">Precision-Recall Curve</h2>
          <div className="h-56">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={curves.pr_curve}>
                <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#E2E8F0" />
                <XAxis dataKey="recall" tick={{ fontSize: 11 }} label={{ value: "Recall", position: "insideBottom", offset: -5, fontSize: 10 }} />
                <YAxis tick={{ fontSize: 11 }} label={{ value: "Precision", angle: -90, position: "insideLeft", fontSize: 10 }} />
                <Tooltip />
                <Line type="monotone" dataKey="precision" stroke="#10B981" strokeWidth={2} dot={{ r: 3 }} />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </div>
      </div>
    </div>
  );
}
