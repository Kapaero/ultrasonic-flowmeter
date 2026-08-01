# Transit-Time Ultrasonic Flowmeter

Physical model of a **transit-time ultrasonic flowmeter** for large-diameter
water pipes. Two transducers exchange ultrasonic pulses along a diagonal path
across the pipe; the flow speeds up the downstream pulse and delays the upstream
one. The transit-time difference gives the flow velocity, and hence the
volumetric flow rate.

---

## Overview

- **Transit-time model** — upstream/downstream travel times as a function of pipe
  diameter, flow velocity, beam angle, and water temperature (through the speed
  of sound).
- **Flow recovery** — invert the transit-time difference to recover flow velocity
  and volumetric flow rate.
- **Acoustic attenuation** — signal losses through the water path and the steel
  pipe wall vs. frequency, which drive transducer frequency selection.

---

## Results

Volumetric flow rate vs. velocity for several pipe diameters:

![Flow rate](assets/flow_rate.png)

The transit-time difference Δt the meter actually measures, as a function of flow
velocity — this is the raw quantity the electronics resolve:

![Transit-time difference](assets/transit_difference.png)

Signal attenuation vs. frequency, split into the water path and the steel wall —
higher frequencies give finer timing but attenuate faster:

![Attenuation](assets/attenuation.png)

A recovery check inverts the transit times back to velocity and reproduces the
true 2.5 m/s exactly in the ideal (noise-free) case.

---

## Repository structure

```
ultrasonic-flowmeter/
├── flowmeter/
│   └── model.py     # transit times, flow rate, velocity recovery, attenuation
├── main.py          # demo: flow rate, Δt, attenuation; writes assets/
├── assets/          # generated figures
├── requirements.txt
└── LICENSE
```

---

## Getting started

```bash
pip install -r requirements.txt
python main.py
```

Programmatic use:

```python
from flowmeter.model import transit_times, velocity_from_transit_times, flow_rate

t_up, t_down = transit_times(diameter_m=1.0, velocity_m_s=2.5, angle_deg=15.0,
                             temperature_c=20.0)
v = velocity_from_transit_times(t_up, t_down, diameter_m=1.0, angle_deg=15.0)
print(v, flow_rate(1.0, v))
```

---

## Notes

Dependency-light (NumPy + Matplotlib). The speed-of-sound model is a simplified
temperature fit for water; the attenuation coefficients are illustrative and can
be replaced with values for a specific pipe and transducer setup.

---

## License

Released under the MIT License — see [LICENSE](LICENSE).
