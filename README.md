# 🔋 Energy Characterization of Unitree G1 Arm Motions via ROS 2

ROS 2-based Battery Management System monitoring and energy-consumption analysis for the Unitree G1 EDU humanoid robot.

---

## Overview

This repository contains the experimental framework developed to monitor and analyze the electrical energy consumption of the Unitree G1 EDU humanoid robot using ROS 2.

The system acquires real-time Battery Management System (BMS) telemetry directly from the robot through ROS 2 topic subscription. The acquired measurements are processed to obtain descriptive statistics, instantaneous electrical power, battery State of Charge, internal temperature, and estimated session energy during controlled humanoid motion experiments.

The repository includes:

* the ROS 2 node used for BMS telemetry acquisition and statistical processing;
* the controller used to execute the Unitree G1 EDU arm-motion experiments;
* the statistical summaries generated during the experimental sessions reported in the associated study.

---

## Main Features

* 🔋 Real-time BMS monitoring
* 📡 ROS 2 DDS communication
* 📊 Descriptive statistical analysis of electrical variables
* 🦾 Unitree G1 EDU arm-motion experiments
* ⚡ Instantaneous power calculation
* 🔌 Session-energy estimation
* 📈 Percentile-based descriptive analysis
* 🌡️ Battery temperature and SOC monitoring
* 🧠 Support for robotic workload and energy benchmarking

---

## Hardware Platform

### Robot

* Unitree G1 EDU humanoid robot

### Embedded System

* NVIDIA Jetson Orin NX

### Communication

* Local Ethernet network
* ROS 2 DDS middleware

---

## Software Stack

### Operating System

* Ubuntu Linux

### Middleware

* ROS 2 Jazzy Jalisco

### Programming Language

* Python 3.12

### Unitree Interfaces

* `arm_sdk`
* `unitree_hg.msg.BmsState`

---

## ROS 2 Communication Architecture

The monitoring system subscribes to the following ROS 2 topic:

```bash
/lf/bmsstate
```

The topic provides BMS telemetry including:

* pack-level bus voltage;
* battery current;
* State of Charge (SOC);
* State of Health (SOH);
* individual cell voltages;
* internal battery temperatures.

The custom ROS 2 node `G1BMSMonitor` performs:

1. real-time telemetry acquisition;
2. bus-voltage and battery-current processing;
3. instantaneous electrical power computation;
4. descriptive statistical analysis;
5. session-energy estimation.

The BMS reports battery-discharge current using a negative sign convention. Electrical power is calculated using the discharge-current magnitude:

[
P = V_{\mathrm{bus}} \times |I_{\mathrm{BMS}}|
]

---

## Repository Structure

```text
.
├── BMS_Monitor.py
├── G1_EDU_code.py
├── experimental_statistical_summary.txt
└── README.md
```

### Files

* `BMS_Monitor.py`: ROS 2 node for BMS telemetry acquisition, electrical power computation, descriptive statistical analysis, and session-energy estimation.
* `G1_EDU_code.py`: controller used to execute the Unitree G1 EDU arm-motion experiments.
* `experimental_statistical_summary.txt`: statistical summaries generated during the experimental sessions reported in the associated study.
* `README.md`: project documentation.

---

## Experimental Methodology

The experiments were conducted with the Unitree G1 EDU humanoid robot in a static standing posture.

The lower limbs remained under the native balance controller, while controlled upper-limb movements were executed using the Unitree `arm_sdk`.

Six experimental conditions were evaluated:

* static baseline condition;
* 2 s duration parameter;
* 3 s duration parameter;
* 4 s duration parameter;
* 5 s duration parameter;
* 6 s duration parameter.

For each experimental condition, the monitoring system collected:

* approximately 20 Hz sampling rate;
* 1,000 consecutive BMS samples;
* approximately 49.4 seconds of acquisition.

The monitored electrical and battery variables included:

* bus voltage (V);
* battery current (A);
* instantaneous power (W);
* State of Charge (%);
* State of Health;
* internal battery temperature (°C).

---

## Arm-Motion Protocol

The arm-motion controller divided each movement cycle into four stages:

1. transition to the reference posture over (t) seconds;
2. arm lifting over (2t) seconds;
3. return to the reference posture over (3t) seconds;
4. release of the `arm_sdk` over (t) seconds.

Therefore, the total duration of one complete movement cycle was:

[
T_{\mathrm{cycle}} = 7t
]

Because all experimental sessions used the same acquisition duration, the number and fraction of movement cycles included in each session varied according to the selected duration parameter.

---

## Statistical Analysis

The monitoring framework computes the following descriptive statistics:

* minimum;
* maximum;
* arithmetic mean;
* standard deviation;
* 5th percentile;
* 25th percentile;
* median or 50th percentile;
* 75th percentile;
* 95th percentile.

The framework also estimates the electrical energy consumed during each experimental session using the mean sample-level power and the total acquisition duration.

The statistical results generated during the reported experimental sessions are available in:

```text
experimental_statistical_summary.txt
```

The file contains processed statistical results for the static baseline and the five arm-motion conditions.

---

## Data Availability

The source code used for BMS telemetry acquisition, statistical processing, electrical power calculation, session-energy estimation, and arm-motion control is publicly available in this repository.

The repository also provides the statistical summaries generated during the experimental sessions reported in the associated study.

The statistical-summary file includes descriptive results for:

* bus voltage;
* battery current;
* electrical power;
* State of Charge;
* battery temperatures;
* estimated session energy;
* SOC variation during each session.

The available file contains processed statistical results rather than the complete sample-level time series. The provided source code can be used to reproduce the acquisition and processing procedures in new experiments with the Unitree G1 EDU platform.

---

## Experimental Results

The statistical-summary file includes results for the following experimental conditions:

| Condition | Description                                     |
| --------- | ----------------------------------------------- |
| Baseline  | Robot standing without intentional arm movement |
| 2 s       | Arm motion with a 2 s duration parameter        |
| 3 s       | Arm motion with a 3 s duration parameter        |
| 4 s       | Arm motion with a 4 s duration parameter        |
| 5 s       | Arm motion with a 5 s duration parameter        |
| 6 s       | Arm motion with a 6 s duration parameter        |

For each condition, the file reports:

* total acquisition duration;
* number of samples;
* voltage statistics;
* current statistics;
* power statistics;
* SOC statistics;
* internal battery-temperature statistics;
* estimated energy consumption;
* SOC variation during the session.

---

## Example Output

```text
BMS STATISTICAL SUMMARY

Total duration   : 49.4 s
Samples          : 1000
Mean voltage     : 52.20 V
Mean current     : -2.47 A
Mean power       : 129.13 W
Estimated energy : 6376.0 J (1.771 Wh)
SOC variation    : 81% → 81%
```

The negative battery-current value indicates discharge according to the BMS sign convention.

When current is presented as a discharge-current magnitude, the corresponding value is reported as positive:

```text
Mean discharge-current magnitude: 2.47 A
```

---

## Example Applications

* energy benchmarking for humanoid robots;
* humanoid motion-efficiency evaluation;
* ROS 2 battery telemetry acquisition;
* embedded robotics experimentation;
* battery-aware robotic control;
* energy-aware trajectory planning;
* robotic workload analysis;
* comparison of motion-control strategies.

---

## Video Demonstration

An example of the experimental arm motion is available at:

[Unitree G1 EDU arm-motion demonstration](https://www.youtube.com/shorts/nsSOlOcFbzA)

---

## Reproducibility

The repository supports the reproduction of:

* the ROS 2 BMS telemetry acquisition procedure;
* bus-voltage and battery-current processing;
* instantaneous electrical power calculation;
* descriptive statistical processing;
* session-energy estimation;
* the Unitree G1 EDU arm-motion control procedure.

The published statistical-summary file provides the processed results of the original experimental sessions.

---

## Source Code

The project source code is available at:

[g1-energy repository](https://github.com/vitor-souza-ime/g1-energy)

---

## Citation

When using this repository in academic work, please cite:

```bibtex
@misc{souza2026g1energy,
  title        = {g1-energy: ROS 2-Based Energy Monitoring for the Unitree G1 EDU Humanoid Robot},
  author       = {Souza, Vitor Amadeu},
  year         = {2026},
  howpublished = {GitHub repository},
  url          = {https://github.com/vitor-souza-ime/g1-energy}
}
```

---

## Author

**Vitor Amadeu Souza**

Military Institute of Engineering
Rio de Janeiro, Brazil
Email: [vitor.souza@ime.eb.br](mailto:vitor.souza@ime.eb.br)
