# 🎬 Cinema Booking Simulation

An agent-based simulation of cinema seat booking using **Mesa** (Python) and **Solara**.

---

## 🚀 New Features Added (By Me)

| # | Feature | Description |
|---|---------|-------------|
| 1 | **Agent Movement** | Agents actually move to the seat they book (instead of just checking) |
| 2 | **Multiple Showtimes** | 3 showtimes: 2:00 PM, 5:00 PM, 8:00 PM – each with a different color |
| 3 | **Waiting List** | Failed customers are added to a waiting list and try again next step |
| 4 | **Data Collector** | Tracks total bookings and bookings per showtime at each step |
| 5 | **Animation** | Step-by-step animation showing the grid update every second |
| 6 | **Visual Grid** | Color-coded grid: Green (2:00 PM), Blue (5:00 PM), Orange (8:00 PM), Red (Failed) |
| 7 | **Web Interface** | Interactive Solara UI with sliders and a "Run Simulation" button |

---

## ✨ Features

- 🎭 **Multiple showtimes** – 2:00 PM, 5:00 PM, 8:00 PM
- 🪑 **Seat booking logic** – agents check if seat is available for their showtime
- ⏳ **Waiting list** – failed bookings get another chance
- 📊 **Data collection** – tracks bookings per showtime
- 🎨 **Color-coded visualization** – easily see which seats are booked for which show
- 🌐 **Interactive web interface** – adjust parameters and run with one click

---

## 🚀 How to Run

### 1. Install Dependencies
```bash
pip install mesa solara matplotlib numpy
