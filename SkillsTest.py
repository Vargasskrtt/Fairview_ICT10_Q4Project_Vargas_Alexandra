from pyscript import document, display
import logging; logging.getLogger('matplotlib').setLevel(logging.ERROR)
import numpy as np, matplotlib.pyplot as plt

days = ['Monday','Tuesday','Wednesday','Thursday','Friday']
absences = np.zeros(len(days), dtype=int)

def add_attendance(e):
    # clear previous output
    document.getElementById("result").innerHTML = ""
    # get values
    day = document.getElementById("day").value
    try:
        count = int(document.getElementById("absences").value)
    except:
        document.getElementById("result").innerHTML = "Please enter a number."
        return
    idx = days.index(day)
    absences[idx] += count
    # plot
    plt.figure(figsize=(7,5))
    plt.plot(days, absences, marker='o', color="#FDBAD0", linewidth=2)
    plt.fill_between(days, absences, color="#FEE6EE", alpha=0.6)
    plt.title("Weekly Attendance", fontsize=16, fontweight='bold', color="#FDBAD0")
    plt.xlabel("Day"); plt.ylabel("Number of Absences")
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.tight_layout()
    display(plt, target="result")
    plt.close()
