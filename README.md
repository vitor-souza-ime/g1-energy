# 🔋 Energy Characterization of Unitree G1 Arm Motions via ROS 2

ROS 2-based Battery Management System monitoring and energy-consumption analysis for the Unitree G1 EDU humanoid robot.

---

## Overview

This repository contains the experimental framework developed to monitor, record, and analyze the electrical energy consumption of the Unitree G1 EDU humanoid robot using ROS 2.

The system acquires real-time Battery Management System (BMS) telemetry directly from the robot through ROS 2 topic subscription. The acquired measurements can be processed to obtain descriptive statistics, instantaneous power, and estimated energy consumption during humanoid motion experiments.

The repository includes:

* the ROS 2 node used for BMS telemetry acquisition and processing;
* the controller used to execute the arm-motion experiments;
* statistical summaries generated during the experimental sessions reported in the associated study.

The original sample-level CSV files generated during the reported experiments are not included in this repository.

---

## Main Features

* 🔋 Real-time BMS monitoring
* 📡 ROS 2 DDS communication
* 📊 Descriptive statistical analysis of electrical variables
* 📄 CSV generation during new experimental acquisitions
* 🦾 Unitree G1 EDU arm-motion experiments
* ⚡ Instantaneous power and session-energy estimation
* 📈 Percentile-based descriptive analysis
* 🌡️ Battery temperature and SOC monitoring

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
2. bus-voltage and current processing;
3. instantaneous power computation;
4. descriptive statistical analysis;
5. CSV generation during new acquisitions;
6. session-energy estimation.

The BMS reports discharge current using a negative sign convention. Power is calculated using the discharge-current magnitude.

---

## Repository Structure

```text
.
├── BMS_Monitor.py                       # BMS acquisition and processing node
├── G1_EDU_code.py                       # Unitree G1 EDU arm-motion controller
├── experimental_statistical_summary.txt # Statistical summaries of the reported sessions
└── README.md                            # Project documentation
```

The repository does not contain the original sample-level CSV files used in the reported experimental sessions.

---

## Experimental Methodology

The experiments were conducted with the Unitree G1 EDU in a static standing posture. The lower limbs remained under the native balance controller, while controlled upper-limb movements were executed using the Unitree `arm_sdk`.

Six experimental conditions were evaluated:

* static baseline;
* 2 s duration parameter;
* 3 s duration parameter;
* 4 s duration parameter;
* 5 s duration parameter;
* 6 s duration parameter.

For each condition, the monitoring system collected approximately:

* 20 Hz sampling rate;
* 1,000 consecutive BMS samples;
* 49.4 seconds of acquisition.

The monitored variables included:

* bus voltage (V);
* battery current (A);
* instantaneous power (W);
* State of Charge (%);
* State of Health;
* internal battery temperatures (°C).

Because the complete motion-cycle duration was defined as seven times the selected duration parameter, the fixed acquisition windows contained different numbers and fractions of motion cycles.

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

Session energy is estimated from the mean sample-level electrical power and the total acquisition duration.

The statistical results generated during the reported experiments are available in:

```text
experimental_statistical_summary.txt
```

This file contains session-level statistical summaries and does not contain the original 1,000 individual samples collected for each condition.

---

## Data Availability

The source code used for BMS telemetry acquisition, CSV generation, statistical processing, and arm-motion control is publicly available in this repository.

The repository also provides the statistical summaries generated during the experimental sessions reported in the associated study.

The original sample-level CSV files are not available. Consequently, the original time series cannot be independently reanalyzed from this repository. Nevertheless, the provided code can be used to reproduce the acquisition and processing procedures in new experiments with the Unitree G1 EDU platform.

The statistical-summary file should therefore be cited and described as processed experimental results, not as a raw dataset.

---

## Experimental Results

The available statistical summary contains results for the baseline and five arm-motion conditions. For each condition, it reports:

* acquisition duration;
* number of samples;
* voltage statistics;
* current statistics;
* power statistics;
* SOC statistics;
* battery-temperature statistics;
* estimated energy consumption;
* SOC variation during the session.

Example:

```text
BMS STATISTICAL SUMMARY

Total duration   : 49.4 s
Samples          : 1000
Mean voltage     : 52.20 V
Mean current     : -2.47 A
Mean power       : 129.13 W
Estimated energy : 6376.0 J (1.771 Wh)
```

The negative current value indicates battery discharge according to the BMS sign convention.

---

## Video Demonstration

An example of the experimental arm motion is available at:

[Unitree G1 EDU arm-motion demonstration](https://www.youtube.com/shorts/nsSOlOcFbzA)

---

## Reproducibility

The repository supports the reproduction of:

* the ROS 2 BMS acquisition procedure;
* CSV generation in new experimental sessions;
* descriptive statistical processing;
* instantaneous power calculation;
* session-energy estimation;
* the arm-motion control procedure.

The exact numerical results of the original sessions cannot be fully reproduced without the original sample-level CSV files.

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
