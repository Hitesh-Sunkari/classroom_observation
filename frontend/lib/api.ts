import axios from 'axios';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api/v1';

export const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Interceptor to inject JWT token
apiClient.interceptors.request.use((config) => {
  if (typeof window !== 'undefined') {
    const token = localStorage.getItem('access_token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
  }
  return config;
});

// Mock Fallback Data Store for standalone demo resilience
export const MOCK_ADMIN_ANALYTICS = {
  summary: {
    total_students: 1540,
    active_students: 1540,
    average_gpa: 3.42,
    average_attendance: 85.4,
    high_risk_count: 112,
    moderate_risk_count: 248,
    low_risk_count: 1180,
    open_interventions: 45,
    completed_interventions: 128,
    notification_delivery_rate: 98.6
  },
  risk_distribution: [
    { name: "Low Risk", count: 1180, color: "#10B981" },
    { name: "Moderate Risk", count: 248, color: "#F59E0B" },
    { name: "High Risk", count: 112, color: "#EF4444" }
  ],
  risk_trend: [
    { month: "Sep", low: 1250, moderate: 210, high: 80 },
    { month: "Oct", low: 1220, moderate: 230, high: 90 },
    { month: "Nov", low: 1190, moderate: 245, high: 105 },
    { month: "Dec", low: 1185, moderate: 242, high: 113 },
    { month: "Jan", low: 1180, moderate: 248, high: 112 }
  ],
  departments: [
    { name: "Computer Science & Engineering", students: 620, avg_score: 78.5, risk_pct: 11.2 },
    { name: "Information Technology", students: 480, avg_score: 75.2, risk_pct: 15.8 },
    { name: "Electronics & Communication", students: 440, avg_score: 72.4, risk_pct: 20.1 }
  ],
  attendance_vs_performance: [
    { attendance: 96, performance: 90, risk: "LOW" },
    { attendance: 92, performance: 84, risk: "LOW" },
    { attendance: 85, performance: 76, risk: "MODERATE" },
    { attendance: 78, performance: 68, risk: "MODERATE" },
    { attendance: 62, performance: 51, risk: "HIGH" },
    { attendance: 52, performance: 42, risk: "HIGH" }
  ]
};

export const MOCK_STUDENT_360 = {
  student_info: {
    id: "stu-104-id",
    student_code: "STU-104",
    full_name: "Student D (High Risk Demo)",
    email: "studentd@institution.edu",
    academic_year: "2025-2026",
    current_semester: 3,
    cgpa: 2.10,
    current_risk_level: "HIGH",
    current_risk_score: 85.0
  },
  features: {
    attendance_percentage: 58.0,
    recent_attendance_30d: 55.0,
    consecutive_absences: 3,
    assignment_avg_score: 62.0,
    quiz_avg_score: 45.0,
    internal_assessment_score: 50.0,
    previous_gpa: 2.10
  },
  prediction: {
    predicted_score: 52.5,
    predicted_risk_level: "HIGH",
    risk_probability: 0.85,
    is_demo: true,
    explanation: {
      shap_values: { attendance_percentage: -0.35, quiz_avg_score: -0.28, internal_assessment_score: -0.15 },
      top_positive_factors: [{ feature: "previous_gpa", impact: 0.08, value: 2.10 }],
      top_negative_factors: [
        { feature: "attendance_percentage", impact: -0.35, value: 58.0 },
        { feature: "quiz_avg_score", impact: -0.28, value: 45.0 }
      ],
      human_explanation: "Recent attendance (58.0%) and quiz scores (45.0%) are currently the strongest factors associated with the predicted high academic risk."
    }
  },
  recommendations: [
    {
      category: "ATTENDANCE",
      priority: "HIGH",
      title: "Prioritize Lecture & Class Attendance",
      description: "Consistent attendance is strongly correlated with course mastery. Aim to achieve at least 85% attendance over the next 4 weeks.",
      evidence: "Current attendance is 58.0% with 3 consecutive absence(s)."
    },
    {
      category: "ASSESSMENT_PREP",
      priority: "HIGH",
      title: "Schedule Subject Revision & Support Session",
      description: "Connect with the subject lecturer or course mentor to review key mid-term concepts.",
      evidence: "Current internal assessment score average is 50.0%."
    }
  ],
  interventions: [
    {
      id: "inv-101",
      title: "Academic Mentorship & Attendance Plan",
      reason: "High risk alert triggered due to attendance drop below 60%",
      status: "IN_PROGRESS",
      initial_risk: "HIGH",
      outcome_risk: null,
      outcome_summary: null,
      created_at: "2026-08-01T10:00:00Z"
    }
  ],
  timeline: [
    { period: "Sem 1", gpa: 2.8, attendance: 78.0, score: 70.0 },
    { period: "Sem 2", gpa: 2.4, attendance: 68.0, score: 60.0 },
    { period: "Sem 3", gpa: 2.1, attendance: 58.0, score: 52.5 }
  ]
};
