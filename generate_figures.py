import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

# Set font styling for publication
plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['font.size'] = 10

def generate_figure1():
    fig, ax = plt.subplots(figsize=(10, 6.5), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')

    # Main stage boxes
    stages = [
        {"num": "1", "title": "Collaborative Team Activity", "desc": "Explicit Individual Roles & Shared Norms\n(Research, Synthesis, Idea, Prototype, Test)", "xy": (10, 68), "w": 36, "h": 16, "color": "#1E3A8A"},
        {"num": "2", "title": "Structured Instructor Observation", "desc": "5-Item In-Class Monitoring Grid\n(Preparedness, Discussion, Ownership, Evidence, Feedback)", "xy": (54, 68), "w": 36, "h": 16, "color": "#2563EB"},
        {"num": "3", "title": "Individual Artefact Submission", "desc": "LMS Evidence Upload within 48 Hours\n(Insight Card, POV Statement, Revision Matrix)", "xy": (54, 38), "w": 36, "h": 16, "color": "#0284C7"},
        {"num": "4", "title": "Targeted Formative Feedback", "desc": "Differentiated Action Assignment\n(Continue, Revise, Mentor, Reassign, Scaffold)", "xy": (10, 38), "w": 36, "h": 16, "color": "#0D9488"},
        {"num": "5", "title": "Documented Progress Check", "desc": "Next Milestone Review & Loop Closure\n(Closed: Resolved | Extended: Monitor | Escalated: Mentor)", "xy": (32, 8), "w": 36, "h": 16, "color": "#059669"},
    ]

    for s in stages:
        rect = patches.FancyBboxPatch((s["xy"][0], s["xy"][1]), s["w"], s["h"],
                                      boxstyle="round,pad=1.5,rounding_size=2",
                                      facecolor=s["color"], edgecolor="#0F172A", linewidth=1.5,
                                      alpha=0.95)
        ax.add_patch(rect)
        ax.text(s["xy"][0] + s["w"]/2, s["xy"][1] + s["h"] - 3.5, f"Stage {s['num']}: {s['title']}",
                color="white", weight="bold", fontsize=10.5, ha="center", va="center")
        ax.text(s["xy"][0] + s["w"]/2, s["xy"][1] + (s["h"]-4)/2, s["desc"],
                color="#F8FAFC", fontsize=8.5, ha="center", va="center", linespacing=1.3)

    # Connecting arrows
    arrow_style = dict(arrowstyle="->,head_width=0.6,head_length=0.8", color="#0F172A", lw=2.2)
    
    # 1 -> 2
    ax.annotate("", xy=(54, 76), xytext=(46, 76), arrowprops=arrow_style)
    # 2 -> 3
    ax.annotate("", xy=(72, 54), xytext=(72, 68), arrowprops=arrow_style)
    # 3 -> 4
    ax.annotate("", xy=(46, 46), xytext=(54, 46), arrowprops=arrow_style)
    # 4 -> 5
    ax.annotate("", xy=(36, 24), xytext=(28, 38), arrowprops=arrow_style)
    # 5 -> 1 (loop back)
    ax.annotate("", xy=(24, 68), xytext=(32, 24),
                arrowprops=dict(arrowstyle="->,head_width=0.6,head_length=0.8", color="#059669", lw=2.5, linestyle="--"))
    
    # Loop annotation
    ax.text(19, 32, "Iterative Loop\nat Milestones\n(Wk 4, 9, 14)", color="#047857", weight="bold", fontsize=8.5, ha="center")

    plt.tight_layout()
    plt.savefig('E:/classroom_observation/figure1_scepl_flowchart.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("Figure 1 generated.")

def generate_figure2():
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(11, 7.5), dpi=300)
    
    # Chart A: Milestone Performance
    stages = ['Initial\n(Week 4)', 'Post-Feedback\n(Week 9)', 'Final\n(Week 14)']
    achievement = [68, 82, 95]
    colors = ['#93C5FD', '#3B82F6', '#1D4ED8']
    bars = ax1.bar(stages, achievement, color=colors, width=0.5, edgecolor='#1E3A8A', lw=1.2)
    ax1.set_ylim(0, 110)
    ax1.set_ylabel('Students Meeting Criteria (%)', fontsize=9.5, fontweight='bold')
    ax1.set_title('(a) Individual Milestone Achievement', fontsize=11, fontweight='bold', pad=10)
    ax1.grid(axis='y', linestyle='--', alpha=0.5)
    for bar in bars:
        yval = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2, yval + 2.5, f"{yval}%", ha='center', va='bottom', fontweight='bold', fontsize=9.5)

    # Chart B: Participation & Support Load
    x = np.arange(len(stages))
    part = [72, 88, 98]
    support = [15, 6, 2]
    
    ax2.plot(stages, part, marker='s', color='#2563EB', lw=2.2, label='Documented Participation (%)')
    ax2.set_ylabel('Participation Documentation (%)', color='#2563EB', fontsize=9.5, fontweight='bold')
    ax2.tick_params(axis='y', labelcolor='#2563EB')
    ax2.set_ylim(50, 105)
    ax2.grid(True, linestyle='--', alpha=0.5)
    
    ax2_twin = ax2.twinx()
    ax2_twin.plot(stages, support, marker='o', color='#DC2626', lw=2.2, linestyle='--', label='Students Needing Support')
    ax2_twin.set_ylabel('Students in Support (Count)', color='#DC2626', fontsize=9.5, fontweight='bold')
    ax2_twin.tick_params(axis='y', labelcolor='#DC2626')
    ax2_twin.set_ylim(0, 18)
    ax2.set_title('(b) Participation Rate vs. Support Needs', fontsize=11, fontweight='bold', pad=10)

    # Chart C: On-Time Submission Rate
    submission = [85, 92, 100]
    ax3.plot(stages, submission, marker='D', color='#059669', lw=2.5, markersize=7)
    ax3.fill_between(stages, submission, alpha=0.2, color='#10B981')
    ax3.set_ylim(70, 105)
    ax3.set_ylabel('On-Time Artefact Submission (%)', fontsize=9.5, fontweight='bold')
    ax3.set_title('(c) On-Time Milestone Submission Rate', fontsize=11, fontweight='bold', pad=10)
    ax3.grid(True, linestyle='--', alpha=0.5)
    for i, txt in enumerate(submission):
        ax3.annotate(f"{txt}%", (stages[i], submission[i] + 2), ha='center', fontweight='bold', fontsize=9.5)

    # Chart D: Student Satisfaction
    sat_stages = ['Initial\n(Week 4)', 'Post-Feedback\n(Week 9)', 'Final\n(Week 14)']
    sat_scores = [0, 4.2, 4.6]
    bar_colors = ['#E2E8F0', '#F59E0B', '#10B981']
    bars4 = ax4.bar(sat_stages, sat_scores, color=bar_colors, width=0.5, edgecolor='#475569', lw=1.2)
    ax4.set_ylim(0, 5.5)
    ax4.set_ylabel('Mean Likert Score (out of 5.0)', fontsize=9.5, fontweight='bold')
    ax4.set_title('(d) Student Feedback Clarity & Value', fontsize=11, fontweight='bold', pad=10)
    ax4.grid(axis='y', linestyle='--', alpha=0.5)
    ax4.text(0, 0.5, 'N/A\n(Pre-survey)', ha='center', va='center', color='#64748B', fontsize=9, fontweight='bold')
    ax4.text(1, 4.2 + 0.15, '4.2 / 5.0\n(N=58)', ha='center', va='bottom', color='#B45309', fontsize=9, fontweight='bold')
    ax4.text(2, 4.6 + 0.15, '4.6 / 5.0\n(N=60)', ha='center', va='bottom', color='#047857', fontsize=9, fontweight='bold')

    plt.tight_layout()
    plt.savefig('E:/classroom_observation/figure2_dashboard_results.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("Figure 2 generated.")

if __name__ == '__main__':
    generate_figure1()
    generate_figure2()
