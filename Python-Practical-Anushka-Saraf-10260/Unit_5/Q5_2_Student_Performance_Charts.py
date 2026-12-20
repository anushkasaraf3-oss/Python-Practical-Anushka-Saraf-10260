# Name: Anushka Saraf
# Roll Number: 10260
# Unit: 5
# Question Number: 5.2
# Multi-Chart Student Performance Report

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

def main():
    # Dataset: 20 students and 5 subjects.
    data = {
        "Student": [f"Student_{i:02d}" for i in range(1, 21)],
        "Python": [78, 85, 92, 66, 74, 88, 59, 81, 95, 70, 63, 89, 77, 84, 91, 68, 73, 86, 80, 94],
        "DSA":    [72, 81, 90, 61, 69, 84, 55, 79, 93, 67, 60, 86, 74, 82, 88, 64, 71, 83, 76, 91],
        "DBMS":   [80, 87, 94, 70, 76, 90, 62, 85, 96, 73, 68, 91, 79, 86, 92, 72, 75, 88, 82, 95],
        "CN":     [75, 83, 89, 64, 71, 86, 58, 80, 92, 69, 61, 88, 76, 84, 90, 66, 72, 85, 78, 93],
        "Maths":  [82, 89, 96, 73, 79, 91, 65, 87, 98, 75, 70, 93, 81, 88, 94, 74, 78, 90, 84, 97],
    }
    df = pd.DataFrame(data)
    subjects = ["Python", "DSA", "DBMS", "CN", "Maths"]
    df["Total"] = df[subjects].sum(axis=1)
    df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100

    def grade(percent):
        if percent >= 90: return "A"
        if percent >= 80: return "B"
        if percent >= 70: return "C"
        if percent >= 60: return "D"
        return "F"

    df["Grade"] = df["Percentage"].apply(grade)
    averages = df[subjects].mean()
    grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"], fill_value=0)

    print("===== STUDENT PERFORMANCE =====")
    print(df.to_string(index=False))
    print("\nSubject averages:")
    print(averages.round(2))
    print("\nGrade distribution:")
    print(grade_counts)

    # Chart 1: Bar chart of subject averages with value labels.
    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(subjects, averages, label="Average marks")
    ax.bar_label(bars, fmt="%.1f", padding=3)
    ax.set_title("Average Marks per Subject")
    ax.set_ylabel("Average marks")
    ax.set_ylim(0, 110)
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.legend()
    fig.tight_layout()
    fig.savefig(BASE_DIR / "subject_average_bar.png", dpi=300)
    plt.close(fig)

    # Chart 2: Pie chart of grade distribution with the largest slice exploded.
    fig, ax = plt.subplots(figsize=(7, 6))
    explode = [0.08 if count == grade_counts.max() and count > 0 else 0 for count in grade_counts]
    ax.pie(grade_counts, labels=grade_counts.index, autopct="%1.1f%%",
           startangle=90, explode=explode)
    ax.set_title("Grade Distribution")
    ax.legend(grade_counts.index, title="Grades", loc="best")
    fig.tight_layout()
    fig.savefig(BASE_DIR / "grade_distribution_pie.png", dpi=300)
    plt.close(fig)

    # Chart 3: Histogram of overall percentages.
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(df["Percentage"], bins=8, edgecolor="black", label="Students")
    ax.set_title("Distribution of Overall Percentages")
    ax.set_xlabel("Overall percentage")
    ax.set_ylabel("Number of students")
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.legend()
    fig.tight_layout()
    fig.savefig(BASE_DIR / "percentage_histogram.png", dpi=300)
    plt.close(fig)

    print("\nSaved 3 charts as high-resolution PNG files.")

if __name__ == "__main__":
    main()
