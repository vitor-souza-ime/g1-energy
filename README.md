# 🔋 Energy Characterization of Unitree G1 Arm Motions via ROS 2

Energy consumption analysis and ROS 2-based BMS monitoring for the Unitree G1 EDU humanoid robot.

---

## Overview

This repository contains the experimental framework developed to monitor, record, and analyze electrical energy consumption in the Unitree G1 EDU humanoid robot using ROS 2.

The system acquires real-time Battery Management System (BMS) telemetry directly from the robot through ROS 2 topic subscription, enabling statistical and energetic analysis during humanoid motion execution.

The project was designed to support research involving:

* humanoid robotics;
* energy-aware control;
* embedded systems;
* ROS 2 middleware;
* experimental benchmarking;
* AI and robotic workload analysis.

---

## Main Features

* 🔋 Real-time BMS monitoring
* 📡 ROS 2 DDS communication
* 📊 Statistical analysis of electrical variables
* 📄 CSV-based data logging
* 🦾 Humanoid arm motion experiments
* ⚡ Energy consumption estimation
* 📈 Percentile-based analysis
* 🧠 Support for AI workload benchmarking

---

## Hardware Platform

### Robot

* Unitree G1 EDU Humanoid Robot

### Embedded System

* NVIDIA Jetson Orin NX

### Communication

* Ethernet local network
* ROS 2 DDS middleware

---

## Software Stack

### Operating System

* Ubuntu Linux

### Middleware

* ROS 2 Jazzy Jalisco

### Programming Language

* Python 3.12

### Unitree SDK

* `arm_sdk`
* `unitree_hg.msg.BmsState`

---

## ROS 2 Communication Architecture

The monitoring system subscribes to the ROS 2 topic:

```bash
/lf/bmsstate
```

which publishes:

* cell voltages;
* current;
* battery SOC;
* SOH;
* internal temperatures.

The custom ROS 2 node `G1BMSMonitor` performs:

1. Real-time acquisition
2. Power computation
3. Statistical processing
4. CSV logging
5. Energy estimation

---

## Repository Structure

```text
.
├── scripts/                # Monitoring and analysis scripts
├── data/                   # Experimental CSV datasets
├── figures/                # Plots and diagrams
├── results/                # Processed experimental results
├── videos/                 # Motion demonstrations
└── README.md
```

---

## Experimental Methodology

The experiments were conducted with the robot in a static standing posture while upper-limb motion trajectories were executed using the Unitree `arm_sdk`.

The monitoring node collected approximately:

* 20 Hz sampling rate
* 1,000 samples per condition

The following variables were monitored:

* Voltage (V)
* Current (A)
* Power (W)
* State of Charge (SOC)
* State of Health (SOH)
* Temperature (°C)

---

## Statistical Analysis

The framework computes:

* minimum
* maximum
* mean
* standard deviation
* percentiles:

  * P5
  * P25
  * P50
  * P75
  * P95

Energy estimation is performed using average power over acquisition time.

---

## Example Applications

* Energy benchmarking for humanoid robots
* AI inference energy analysis
* Motion efficiency evaluation
* ROS 2 telemetry acquisition
* Embedded robotics experimentation
* Battery-aware robotic control

---

## Example Output

```text
📊 BMS SUMMARY

Voltage Mean      : 46.53 V
Current Mean      : 2.01 A
Power Mean        : 93.57 W
Energy Consumption: 12.84 Wh
Sampling Rate     : 20.2 Hz
```

---

## Video Demonstration

Experimental motion example:

🎥 [https://www.youtube.com/shorts/nsSOlOcFbzA](https://www.youtube.com/shorts/nsSOlOcFbzA)

---

## Source Code

GitHub repository:

[g1-energy Repository](https://github.com/vitor-souza-ime/g1-energy/tree/main?utm_source=chatgpt.com)

---

## Citation

If you use this repository in academic work, please cite:

```bibtex
@misc{souza2026g1energy,
  title={g1-energy: ROS2-Based Energy Monitoring for the Unitree G1 EDU Humanoid Robot},
  author={Vitor Amadeu Souza},
  year={2026},
  howpublished={GitHub repository}
}
```

---

## License

This project is released under the MIT License.

---

## Author

Vitor Amadeu Souza
vitor.souza@ime.eb.br
