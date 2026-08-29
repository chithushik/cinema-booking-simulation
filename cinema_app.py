"""
Cinema Booking Simulation – Web Interface (Solara)
NEW FEATURE (Web Interface): This file creates a clickable web UI.
"""

import solara
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import random
import numpy as np
from mesa.space import MultiGrid
import io
import base64

# ---------- Simulation Code ----------
SHOWTIMES = ["2:00 PM", "5:00 PM", "8:00 PM"]

class CustomerAgent:
    def __init__(self, unique_id, model):
        self.unique_id = unique_id
        self.model = model
        self.booking = 0
        self.waiting = False
        self.pos = None
        self.showtime = random.choice(SHOWTIMES)

    def step(self):
        if not self.waiting:
            x = random.randrange(self.model.grid.width)
            y = random.randrange(self.model.grid.height)
            cell_content = self.model.grid.get_cell_list_contents([(x, y)])
            same_show_agents = [a for a in cell_content if a.showtime == self.showtime]
            if len(same_show_agents) == 0:
                self.model.grid.move_agent(self, (x, y))
                self.booking = 1
                self.waiting = False
            else:
                self.waiting = True
                self.booking = 0
        else:
            x = random.randrange(self.model.grid.width)
            y = random.randrange(self.model.grid.height)
            cell_content = self.model.grid.get_cell_list_contents([(x, y)])
            same_show_agents = [a for a in cell_content if a.showtime == self.showtime]
            if len(same_show_agents) == 0:
                self.model.grid.move_agent(self, (x, y))
                self.booking = 1
                self.waiting = False

class CinemaModel:
    def __init__(self, N, width, height):
        self.num_agents = N
        self.grid = MultiGrid(width, height, True)
        self._agents = []
        for i in range(self.num_agents):
            a = CustomerAgent(i, self)
            x = random.randrange(self.grid.width)
            y = random.randrange(self.grid.height)
            self.grid.place_agent(a, (x, y))
            a.pos = (x, y)
            self._agents.append(a)

    def step(self):
        agents = self._agents.copy()
        random.shuffle(agents)
        for agent in agents:
            agent.step()

    def get_stats(self):
        total = len(self._agents)
        booked = sum(1 for a in self._agents if a.booking == 1)
        per_show = {}
        for show in SHOWTIMES:
            per_show[show] = sum(1 for a in self._agents if a.booking == 1 and a.showtime == show)
        return total, booked, per_show

# ---------- Helper to convert figure to base64 ----------
def fig_to_base64(fig):
    buf = io.BytesIO()
    fig.savefig(buf, format='png')
    buf.seek(0)
    img_base64 = base64.b64encode(buf.read()).decode('utf-8')
    plt.close(fig)
    return f"data:image/png;base64,{img_base64}"

def draw_grid_image(model):
    """Return a base64 image string of the grid."""
    fig, ax = plt.subplots(figsize=(10, 10))
    for x in range(model.grid.width):
        for y in range(model.grid.height):
            rect = patches.Rectangle((x, y), 1, 1, linewidth=1, edgecolor='gray', facecolor='none')
            ax.add_patch(rect)
    showtime_colors = {"2:00 PM": "green", "5:00 PM": "blue", "8:00 PM": "orange"}
    for agent in model._agents:
        x, y = agent.pos
        if agent.booking == 1:
            color = showtime_colors.get(agent.showtime, "green")
        else:
            color = 'red'
        ax.plot(x + 0.5, y + 0.5, 'o', color=color, markersize=18)
        label = agent.showtime[:5]
        ax.text(x + 0.5, y + 0.5, label, fontsize=8, ha='center', va='center', color='white', fontweight='bold')
    ax.set_xlim(0, model.grid.width)
    ax.set_ylim(0, model.grid.height)
    ax.set_aspect('equal')
    ax.invert_yaxis()
    ax.set_title("Cinema Seats - Colors by Showtime", fontsize=14)
    from matplotlib.patches import Patch
    legend_elements = [
        Patch(facecolor='green', label='2:00 PM'),
        Patch(facecolor='blue', label='5:00 PM'),
        Patch(facecolor='orange', label='8:00 PM'),
        Patch(facecolor='red', label='Failed (no seat)')
    ]
    ax.legend(handles=legend_elements, loc='upper right')
    img_src = fig_to_base64(fig)
    return img_src

# ---------- Solara App (FIXED: Using Row + Columns) ----------
@solara.component
def Page():
    num_agents, set_num_agents = solara.use_state(20)
    width, set_width = solara.use_state(10)
    height, set_height = solara.use_state(10)
    steps, set_steps = solara.use_state(5)
    results, set_results = solara.use_state(None)
    img_src, set_img_src = solara.use_state(None)

    def run_simulation():
        m = CinemaModel(num_agents, width, height)
        for _ in range(steps):
            m.step()
        total, booked, per_show = m.get_stats()
        set_results((total, booked, per_show))
        set_img_src(draw_grid_image(m))

    # FIXED: Use solara.Row with solara.Column for side-by-side layout
    with solara.Row(style={"height": "100vh", "overflow": "hidden"}):
        # Left sidebar (fixed width)
        with solara.Column(style={"width": "320px", "padding": "20px", "border-right": "1px solid #ddd", "overflow-y": "auto", "flex-shrink": "0"}):
            solara.Markdown("## 🎬 Cinema Controls")
            solara.Markdown("---")
            solara.SliderInt("👥 Customers", value=num_agents, min=5, max=50, step=1, on_value=set_num_agents)
            solara.SliderInt("📐 Grid Width", value=width, min=5, max=20, step=1, on_value=set_width)
            solara.SliderInt("📐 Grid Height", value=height, min=5, max=20, step=1, on_value=set_height)
            solara.SliderInt("⚡ Steps", value=steps, min=1, max=20, step=1, on_value=set_steps)
            solara.Markdown("---")
            solara.Button("▶ Run Simulation", on_click=run_simulation, color="primary")

        # Right content (fills remaining space)
        with solara.Column(style={"flex": "1", "padding": "20px", "overflow-y": "auto"}):
            solara.Markdown("## 📊 Simulation Results")

            if results is not None:
                total, booked, per_show = results
                solara.Markdown(f"**Total Customers:** {total}")
                solara.Markdown(f"**Booked:** {booked}  ({booked/total*100:.1f}%)")
                solara.Markdown("### Bookings by Showtime")
                for show, count in per_show.items():
                    solara.Markdown(f"- {show}: {count}")
            else:
                solara.Markdown("Press **Run Simulation** to see results.")

            if img_src is not None:
                solara.Markdown(f'<img src="{img_src}" style="max-width:100%; height:auto;" />')
