"""Ultrasonic flowmeter demo.

Shows the flow-rate relationship, the transit-time difference that the meter
actually measures, signal attenuation vs. frequency, and a check that the
recovered velocity matches the true velocity.

Usage:
    python main.py
Figures written to assets/.
"""

import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from flowmeter.model import (
    attenuation_steel,
    attenuation_water,
    flow_rate,
    transit_times,
    velocity_from_transit_times,
)

ASSETS = "assets"
DIAMETER = 1.0    # m
ANGLE = 15.0      # deg
WALL_MM = 10.0    # mm


def plot_flow_rate():
    v = np.linspace(0.1, 5.0, 100)
    fig, ax = plt.subplots(figsize=(8, 5))
    for d in (0.5, 1.0, 1.5):
        ax.plot(v, [flow_rate(d, vi) for vi in v], lw=1.8, label=f"D = {d} m")
    ax.set_xlabel("Flow velocity (m/s)")
    ax.set_ylabel("Volumetric flow rate Q (m³/s)")
    ax.set_title("Flow rate vs. velocity for different pipe diameters")
    ax.legend()
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(os.path.join(ASSETS, "flow_rate.png"), dpi=120)
    plt.close(fig)


def plot_transit_difference():
    v = np.linspace(0.0, 5.0, 100)
    dt_us = []
    for vi in v:
        t_up, t_down = transit_times(DIAMETER, vi, ANGLE)
        dt_us.append((t_up - t_down) * 1e6)
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(v, dt_us, lw=1.8, color="#2a7")
    ax.set_xlabel("Flow velocity (m/s)")
    ax.set_ylabel("Transit-time difference Δt (µs)")
    ax.set_title("Measured transit-time difference vs. flow velocity")
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(os.path.join(ASSETS, "transit_difference.png"), dpi=120)
    plt.close(fig)


def plot_attenuation():
    f = np.linspace(0.1, 5.0, 100)
    path_cm = DIAMETER / np.cos(np.deg2rad(ANGLE)) * 100
    water = [attenuation_water(fi, path_cm) for fi in f]
    steel = [attenuation_steel(fi, WALL_MM) for fi in f]
    total = np.array(water) + np.array(steel)
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(f, water, lw=1.6, label="Water path")
    ax.plot(f, steel, lw=1.6, label="Steel wall")
    ax.plot(f, total, lw=2.0, ls="--", color="k", label="Total")
    ax.set_xlabel("Frequency (MHz)")
    ax.set_ylabel("Attenuation (dB)")
    ax.set_title("Signal attenuation vs. frequency")
    ax.legend()
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(os.path.join(ASSETS, "attenuation.png"), dpi=120)
    plt.close(fig)


def main():
    os.makedirs(ASSETS, exist_ok=True)
    plot_flow_rate()
    plot_transit_difference()
    plot_attenuation()

    # recovery check
    true_v = 2.5
    t_up, t_down = transit_times(DIAMETER, true_v, ANGLE, temperature_c=20.0)
    rec_v = velocity_from_transit_times(t_up, t_down, DIAMETER, ANGLE)
    print(f"True velocity   = {true_v:.3f} m/s")
    print(f"Δt measured     = {(t_up - t_down)*1e6:.4f} µs")
    print(f"Recovered v     = {rec_v:.3f} m/s")
    print(f"Flow rate Q     = {flow_rate(DIAMETER, rec_v):.3f} m³/s")
    print("\nFigures written to assets/.")


if __name__ == "__main__":
    main()
