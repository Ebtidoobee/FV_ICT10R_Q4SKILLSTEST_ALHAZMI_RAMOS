from pyscript import document, display, window
import numpy as np
import matplotlib.pyplot as plt
import logging

# Silence logs
logging.getLogger('matplotlib').setLevel(logging.ERROR)

# Data setup
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
absence_counts = np.zeros(5)

def generate_graph():
  
    plt.style.use('bmh')
    
    fig, ax = plt.subplots(figsize=(7, 5), dpi=100)
    

    ax.plot(days, absence_counts, color='#0f5fb5', marker='o', 
            linewidth=3, markersize=8, markerfacecolor='white', 
            markeredgewidth=2)
    

    ax.fill_between(days, absence_counts, color='#0f5fb5', alpha=0.1)
    
    # Customizing the appearance
    ax.set_title("Student Absences Overview", fontsize=16, pad=20, color='#333', fontweight='bold')
    ax.set_ylabel("Total Absences", fontsize=12, labelpad=10)
    ax.set_ylim(0, max(np.max(absence_counts) + 3, 10))
    

    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    
    # Grid styling
    ax.grid(axis='y', linestyle='--', alpha=0.7)
    
    # Render
    display(fig, target="graph-area", append=False)

def update_data(event):
    day_idx_str = document.getElementById("day-select").value
    abs_val_str = document.getElementById("absences-input").value
    
    if abs_val_str:
        try:
            day_idx = int(day_idx_str)
            absence_counts[day_idx] = int(abs_val_str)
            generate_graph()
            document.getElementById("absences-input").value = ""
        except ValueError:
            pass

window.update_data = update_data

# Initial render
generate_graph()