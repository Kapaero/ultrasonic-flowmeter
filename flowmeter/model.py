"""Transit-time ultrasonic flowmeter model for large-diameter water pipes.

A pair of transducers send ultrasonic pulses diagonally across the pipe, one
with the flow and one against it. The flow speeds up the downstream pulse and
slows the upstream one; the transit-time difference gives the flow velocity, and
hence the volumetric flow rate. This module models transit times, flow rate, and
acoustic attenuation through water and the steel pipe wall.
"""

import numpy as np


def speed_of_sound(temperature_c: float = 20.0) -> float:
    """Approximate speed of sound in water (m/s) as a function of temperature.

    Simplified quadratic fit valid over roughly 0-40 °C.
    """
    t = temperature_c
    return 1402.4 + 5.01 * t - 0.055 * t**2 + 0.00022 * t**3


def flow_rate(diameter_m: float, velocity_m_s: float) -> float:
    """Volumetric flow rate Q (m^3/s) for a circular pipe."""
    area = np.pi * diameter_m**2 / 4.0
    return area * velocity_m_s


def transit_times(diameter_m: float, velocity_m_s: float, angle_deg: float,
                  temperature_c: float = 20.0):
    """Upstream and downstream transit times (s).

    Returns (t_up, t_down): against-flow and with-flow travel times along the
    diagonal path.
    """
    c = speed_of_sound(temperature_c)
    theta = np.deg2rad(angle_deg)
    path_length = diameter_m / np.cos(theta)
    v_along = velocity_m_s * np.cos(theta)
    t_down = path_length / (c + v_along)
    t_up = path_length / (c - v_along)
    return t_up, t_down


def velocity_from_transit_times(t_up: float, t_down: float, diameter_m: float,
                                angle_deg: float) -> float:
    """Recover flow velocity from the measured transit-time difference."""
    theta = np.deg2rad(angle_deg)
    path_length = diameter_m / np.cos(theta)
    # v_along = L/2 * (1/t_down - 1/t_up); divide by cos(theta) for axial velocity
    v_along = 0.5 * path_length * (1.0 / t_down - 1.0 / t_up)
    return v_along / np.cos(theta)


def attenuation_water(freq_mhz: float, path_cm: float, alpha: float = 0.002) -> float:
    """Acoustic attenuation in water (dB): proportional to frequency and path."""
    return alpha * freq_mhz * path_cm


def attenuation_steel(freq_mhz: float, wall_mm: float, alpha: float = 60.0) -> float:
    """Acoustic attenuation through the steel wall (dB)."""
    return alpha * freq_mhz * wall_mm
