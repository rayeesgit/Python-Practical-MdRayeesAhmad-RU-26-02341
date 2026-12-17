# Name: Md Rayees Ahmad
# Roll Number: RU-26-02341
# Unit: Unit 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question Number: 5.2 - Multi-Chart Student Performance Report

from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
DATA_CSV = BASE_DIR / "student_performance.csv"


def assign_grade(pct: float) -> str:
    if pct >= 85:
        return "A"
    if pct >= 70:
        return "B"
    if pct >= 55:
        return "C"
    if pct >= 40:
        return "D"
    return "F"


def build_dataset() -> pd.DataFrame:
    rng = np.random.default_rng(42)
    names = [
        "Rayees", "Muskan", "Hamza", "Aarav", "Priya", "Rohan",
        "Sneha", "Vikram", "Kavya", "Ankit", "Isha", "Kabir",
        "Diya", "Arjun", "Neha", "Siddharth", "Pooja", "Manish",
        "Ritu", "Karan", "Tanya", "Nikhil", "Aditi", "Varun",
    ]
    subjects = ["Python", "DBMS", "DSA", "Maths", "OS"]
    data = {"Student": names}
    # Student ability offsets create a realistic spread across A/B/C/D/F grades
    ability = np.array([
        16, 14, 12, 10, 8, 6, 4, 2, 1, 0, -2, -3,
        -5, -6, -8, -10, -12, -15, -18, -22, -26, -30, -34, 15
    ])
    means = [80, 75, 72, 70, 76]
    for subj, mean in zip(subjects, means):
        marks = np.clip(np.round(mean + ability + rng.normal(0, 6, size=len(names))), 24, 99).astype(int)
        data[subj] = marks

    df = pd.DataFrame(data)
    df["Total"] = df[subjects].sum(axis=1)
    df["Percentage"] = (df["Total"] / (len(subjects) * 100) * 100).round(2)
    df["Grade"] = df["Percentage"].apply(assign_grade)
    return df


def main() -> None:
    subjects = ["Python", "DBMS", "DSA", "Maths", "OS"]
    df = build_dataset()
    df.to_csv(DATA_CSV, index=False)

    plt.rcParams.update({"font.family": "DejaVu Sans", "axes.spines.top": False, "axes.spines.right": False})

    # (a) Bar Chart: Average Marks per Subject
    avg_marks = df[subjects].mean()
    colors = ["#1d4ed8", "#0d9488", "#d97706", "#7c3aed", "#dc2626"]
    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(avg_marks.index, avg_marks.values, color=colors, width=0.6, edgecolor="#1e293b", linewidth=0.6)
    ax.set_title("Average Marks per Subject (24 Students)", fontsize=14, fontweight="bold", pad=12)
    ax.set_xlabel("Subject", fontsize=11)
    ax.set_ylabel("Average Marks (out of 100)", fontsize=11)
    ax.set_ylim(0, 100)
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width() / 2, height + 1.5, f"{height:.1f}", ha="center", va="bottom", fontweight="bold")
    fig.tight_layout()
    fig.savefig(BASE_DIR / "avg_marks_bar.png", dpi=200)
    plt.close(fig)

    # (b) Pie Chart: Grade Distribution
    grade_order = [g for g in ["A", "B", "C", "D", "F"] if g in df["Grade"].values]
    grade_counts = df["Grade"].value_counts().reindex(grade_order)
    top_idx = int(np.argmax(grade_counts.values))
    explode = [0.08 if i == top_idx else 0.0 for i in range(len(grade_counts))]
    pie_colors = ["#16a34a", "#2563eb", "#eab308", "#f97316", "#ef4444"][:len(grade_counts)]

    fig, ax = plt.subplots(figsize=(7, 6))
    wedges, texts, autotexts = ax.pie(
        grade_counts.values,
        labels=[f"Grade {g} ({c})" for g, c in zip(grade_counts.index, grade_counts.values)],
        autopct="%1.1f%%",
        startangle=140,
        explode=explode,
        colors=pie_colors,
        wedgeprops={"edgecolor": "white", "linewidth": 1.2},
    )
    for at in autotexts:
        at.set_color("white")
        at.set_fontweight("bold")
    ax.set_title("Grade Distribution of Students", fontsize=14, fontweight="bold", pad=14)
    ax.legend(wedges, [f"Grade {g}" for g in grade_counts.index], title="Grades", loc="lower right")
    fig.tight_layout()
    fig.savefig(BASE_DIR / "grade_distribution_pie.png", dpi=200)
    plt.close(fig)

    # (c) Histogram: Distribution of Overall Percentages
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(df["Percentage"], bins=8, color="#2563eb", edgecolor="#0f172a", alpha=0.85, label="Student Count")
    mean_pct = df["Percentage"].mean()
    ax.axvline(mean_pct, color="#dc2626", linestyle="--", linewidth=2, label=f"Class Mean: {mean_pct:.1f}%")
    ax.set_title("Distribution of Overall Student Percentages", fontsize=14, fontweight="bold", pad=12)
    ax.set_xlabel("Overall Percentage (%)", fontsize=11)
    ax.set_ylabel("Number of Students", fontsize=11)
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.legend()
    fig.tight_layout()
    fig.savefig(BASE_DIR / "overall_percentage_histogram.png", dpi=200)
    plt.close(fig)

    print("Saved student_performance.csv and 3 high-DPI charts (bar, pie, histogram).")


if __name__ == "__main__":
    main()
