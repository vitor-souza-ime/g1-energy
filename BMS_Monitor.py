#!/usr/bin/env python3
"""
BMS_Monitor.py
=================
source /opt/ros/jazzy/setup.bash
source ~/unitree_ros2/install/setup.bash
python3 /home/u7/Documentos/exPython/BMS_Monitor_02.py


Monitor de bateria do Unitree G1 via ROS2.


Lê:
 /lf/bmsstate


e registra:
 - tensão
 - corrente
 - potência
 - SOC
 - SOH
 - temperatura


Uso:
 python3 BMS_Monitor_01.py


Exemplos:
 python3 BMS_Monitor_01.py --samples 100


 python3 BMS_Monitor_01.py \
     --samples 300 \
     --condition yolo_gpu
"""


# ─────────────────────────────────────────────────────────────
# Ambiente ROS2 + Unitree
# ─────────────────────────────────────────────────────────────
import os
import sys


N=1000


os.environ.setdefault(
   'AMENT_PREFIX_PATH',
   '/home/u7/unitree_ros2/install/unitree_hg:'
   '/home/u7/unitree_ros2/install/unitree_go:'
   '/home/u7/unitree_ros2/install/unitree_api:'
   '/opt/ros/jazzy'
)


os.environ.setdefault('RMW_IMPLEMENTATION', 'rmw_cyclonedds_cpp')
#os.environ.setdefault('ROS_LOCALHOST_ONLY', '1')
os.environ.setdefault('ROS_LOCALHOST_ONLY', '0')


sys.path.insert(0, '/opt/ros/jazzy/lib/python3.12/site-packages')


sys.path.insert(
   0,
   '/home/u7/unitree_ros2/install/unitree_hg/local/lib/python3.12/dist-packages'
)


sys.path.insert(
   0,
   '/home/u7/unitree_ros2/install/unitree_go/local/lib/python3.12/dist-packages'
)


sys.path.insert(
   0,
   '/home/u7/unitree_ros2/install/unitree_api/local/lib/python3.12/dist-packages'
)


# ─────────────────────────────────────────────────────────────
# Imports
# ─────────────────────────────────────────────────────────────
import csv
import math
import argparse
from pathlib import Path
from datetime import datetime


try:


   import rclpy


   from rclpy.node import Node


   from rclpy.qos import (
       QoSProfile,
       ReliabilityPolicy,
       DurabilityPolicy,
       HistoryPolicy
   )


   from unitree_hg.msg import BmsState


except ImportError as e:


   print(f'ERRO: {e}')
   print()
   print('Verifique:')
   print('  source /opt/ros/jazzy/setup.bash')
   print('  source ~/unitree_ros2/install/setup.bash')
   sys.exit(1)


# ─────────────────────────────────────────────────────────────
# QoS
# ─────────────────────────────────────────────────────────────


QOS_BMS = QoSProfile(
   reliability=ReliabilityPolicy.RELIABLE,
   durability=DurabilityPolicy.VOLATILE,
   history=HistoryPolicy.KEEP_LAST,
   depth=1,
)


# ─────────────────────────────────────────────────────────────
# Helpers estatísticos (sem dependências externas)
# ─────────────────────────────────────────────────────────────


def _percentile(sorted_values: list[float], p: float) -> float:
   """Percentil p (0–100) por interpolação linear (método numpy padrão)."""
   n = len(sorted_values)
   if n == 1:
       return sorted_values[0]
   idx = p / 100 * (n - 1)
   lo  = int(idx)
   hi  = lo + 1 if lo + 1 < n else lo
   frac = idx - lo
   return sorted_values[lo] + frac * (sorted_values[hi] - sorted_values[lo])




def _stats(values: list[float]) -> dict:
   """Retorna min, max, mean, std e percentis (P5, P25, P50, P75, P95)."""
   if not values:
       return dict(min=0.0, max=0.0, mean=0.0, std=0.0,
                   p5=0.0, p25=0.0, p50=0.0, p75=0.0, p95=0.0)
   n      = len(values)
   sv     = sorted(values)
   mn     = sv[0]
   mx     = sv[-1]
   mu     = sum(values) / n
   std    = math.sqrt(sum((x - mu) ** 2 for x in values) / n)
   return dict(
       min=mn, max=mx, mean=mu, std=std,
       p5  = _percentile(sv,  5),
       p25 = _percentile(sv, 25),
       p50 = _percentile(sv, 50),
       p75 = _percentile(sv, 75),
       p95 = _percentile(sv, 95),
   )






def print_stats(log: dict[str, list[float]], duration_s: float, csv_path: str):
   """Imprime o resumo estatístico ao término da coleta."""


   W = 68  # largura do painel


   def line(txt=''):
       print(txt)


   def rule(char='─'):
       print(char * W)


   def header(txt):
       pad = (W - len(txt) - 2) // 2
       print('║' + ' ' * pad + txt + ' ' * (W - pad - len(txt) - 2) + '║')


   def boxplot_ascii(s: dict, width: int = 40) -> str:
       """
       Boxplot ASCII na escala [min, max]:
         ├──── [P25███P50███P75] ────┤
       Whiskers P5–P95; caixa P25–P75; mediana '┼'.
       """
       mn, mx = s['min'], s['max']
       if mx == mn:
           return '─' * width


       def pos(v):
           return round((v - mn) / (mx - mn) * (width - 1))


       p5_i  = pos(s['p5'])
       p25_i = pos(s['p25'])
       p50_i = pos(s['p50'])
       p75_i = pos(s['p75'])
       p95_i = pos(s['p95'])


       buf = [' '] * width
       for i in range(p5_i, p95_i + 1):
           buf[i] = '─'
       for i in range(p25_i, p75_i + 1):
           buf[i] = '█'
       buf[p50_i] = '┼'
       buf[p5_i]  = '├'
       buf[p95_i] = '┤'


       return ''.join(buf)


   def row(label: str, s: dict, unit: str):
       """Bloco por métrica: estatísticas + boxplot ASCII."""
       print(
           f"  {label:<14}"
           f"  min={s['min']:>8.2f}  P25={s['p25']:>8.2f}"
           f"  P50={s['p50']:>8.2f}  P75={s['p75']:>8.2f}"
           f"  max={s['max']:>8.2f}  {unit}"
       )
       print(
           f"  {'':14}"
           f"  μ={s['mean']:>8.2f}  σ={s['std']:>8.2f}"
           f"  P5={s['p5']:>8.2f}  P95={s['p95']:>8.2f}"
       )
       bx = boxplot_ascii(s)
       print(f"  {'':14}  P5={s['p5']:.2f} [{bx}] P95={s['p95']:.2f}")


   print()
   rule('═')
   print('║' + ' ' * ((W - 28) // 2) + '  📊  RESUMO ESTATÍSTICO BMS  ' + ' ' * ((W - 28 - (W - 28) // 2 - 2)) + '║')
   rule('═')


   line(f'  Duração total  : {duration_s:>8.1f} s')
   line(f'  Amostras       : {len(log["voltage_V"]):>8d}')
   line(f'  CSV salvo em   : {csv_path}')
   rule()


   metrics = [
       ('Tensão (V)',    'voltage_V',  'V'),
       ('Corrente (A)',  'current_A',  'A'),
       ('Potência (W)',  'power_W',    'W'),
       ('SOC (%)',       'soc',        '%'),
       ('Temp 1 (°C)',   'temp1',      '°C'),
       ('Temp 2 (°C)',   'temp2',      '°C'),
   ]


   for label, key, unit in metrics:
       s = _stats(log[key])
       row(label, s, unit)
       rule()


   # ── Energia estimada ─────────────────────────────────────
   # Integração trapezoidal simples: E = mean_P × Δt
   mean_p  = _stats(log['power_W'])['mean']
   energy_j = mean_p * duration_s
   energy_wh = energy_j / 3600.0


   line(f'  Energia estimada: {energy_j:>10.1f} J  ({energy_wh:.3f} Wh)')


   # ── Variação de SOC ──────────────────────────────────────
   if log['soc']:
       soc_delta = log['soc'][0] - log['soc'][-1]
       arrow = '▼' if soc_delta >= 0 else '▲'
       line(f'  ΔSOC (início→fim): {log["soc"][0]:.0f}% → {log["soc"][-1]:.0f}%  '
            f'({arrow} {abs(soc_delta):.1f} pp)')


   rule('═')
   print()




# ─────────────────────────────────────────────────────────────
# Node
# ─────────────────────────────────────────────────────────────


class G1BMSMonitor(Node):


   def __init__(self, csv_path: str, max_samples: int):


       super().__init__('g1_bms_monitor')


       self.csv_path    = csv_path
       self.samples     = 0
       self.max_samples = max_samples


       # ── Acumuladores para estatísticas ───────────────────
       self.log: dict[str, list[float]] = {
           'voltage_V': [],
           'current_A': [],
           'power_W':   [],
           'soc':       [],
           'temp1':     [],
           'temp2':     [],
       }


       self.csv_file = open(csv_path, 'w', newline='')
       self.writer   = csv.writer(self.csv_file)
       self.writer.writerow([
           'timestamp',
           'voltage_V',
           'current_A',
           'power_W',
           'soc_percent',
           'soh_percent',
           'temp1_C',
           'temp2_C'
       ])


       self.subscription = self.create_subscription(
           BmsState,
           '/lf/bmsstate',
           self.callback_bms,
           QOS_BMS
       )


       self.get_logger().info(
           f'Monitorando /lf/bmsstate | CSV: {csv_path}'
       )


       print()
       print(f'{"#":>5} {"t(s)":>10} {"V":>8} {"I(A)":>10} '
             f'{"P(W)":>10} {"SOC%":>6} {"T1°C":>6} {"T2°C":>6}')
       print('─' * 72)


       self.t0 = self.get_clock().now().nanoseconds * 1e-9


   # ─────────────────────────────────────────


   def callback_bms(self, msg: BmsState):


       now     = self.get_clock().now().nanoseconds * 1e-9
       elapsed = now - self.t0


       # ── Conversões ───────────────────────────────────────


       try:
           voltage_v = msg.bmsvoltage[0] / 1000.0
       except Exception:
           voltage_v = 0.0


       try:
           current_a = msg.current / 1000.0
       except Exception:
           current_a = 0.0


       power_w = voltage_v * abs(current_a)


       soc   = getattr(msg, 'soc', 0)
       soh   = getattr(msg, 'soh', 0)
       temps = [t for t in msg.temperature if t != 0]
       temp1 = temps[0] if len(temps) > 0 else 0
       temp2 = temps[1] if len(temps) > 1 else 0


       timestamp = datetime.now().isoformat()


       # ── CSV ──────────────────────────────────────────────


       self.writer.writerow([
           timestamp,
           voltage_v,
           current_a,
           power_w,
           soc,
           soh,
           temp1,
           temp2
       ])
       self.csv_file.flush()


       # ── Acumula para estatísticas ────────────────────────


       self.log['voltage_V'].append(voltage_v)
       self.log['current_A'].append(current_a)
       self.log['power_W'].append(power_w)
       self.log['soc'].append(float(soc))
       self.log['temp1'].append(float(temp1))
       self.log['temp2'].append(float(temp2))


       # ── Console ──────────────────────────────────────────


       self.samples += 1


       print(
           f'{self.samples:5d} '
           f'{elapsed:10.2f} '
           f'{voltage_v:8.2f} '
           f'{current_a:10.2f} '
           f'{power_w:10.2f} '
           f'{soc:6d} '
           f'{temp1:6.1f} '
           f'{temp2:6.1f}'
       )


       # ── Encerrar automaticamente ─────────────────────────


       if self.samples >= self.max_samples:


           print()
           print('══════════════════════════════════════════════════════════════')
           print(f'Limite de {self.max_samples} amostras atingido.')
           print('Encerrando monitor...')
           print('══════════════════════════════════════════════════════════════')


           self._duration = elapsed  # guarda duração para o resumo


           rclpy.shutdown()


   # ─────────────────────────────────────────


   def destroy_node(self):


       try:
           self.csv_file.close()
       except Exception:
           pass


       # ── Imprime estatísticas ao destruir o nó ────────────
       duration = getattr(self, '_duration', None)
       if duration is None and self.log['voltage_V']:
           # encerrado por Ctrl+C: estima pela quantidade de amostras
           duration = self.samples  # 1 s/amostra é conservador; aceito


       if self.log['voltage_V']:
           print_stats(self.log, duration or 0.0, self.csv_path)


       super().destroy_node()




# ─────────────────────────────────────────────────────────────
# Main
# ─────────────────────────────────────────────────────────────


def main():


   parser = argparse.ArgumentParser()


   parser.add_argument(
       '--condition',
       type=str,
       default='unknown',
       help='Condição experimental'
   )


   parser.add_argument(
       '--samples',
       type=int,
       default=N,
       help='Número de amostras do BMS'
   )


   args = parser.parse_args()


   output_dir = Path.home() / 'Documents' / 'bms_data'
   output_dir.mkdir(parents=True, exist_ok=True)


   timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
   csv_path  = output_dir / f'bms_{args.condition}_{timestamp}.csv'


   print('══════════════════════════════════════════════════════════════')
   print('  🔋 Monitor BMS — Unitree G1 Edu')
   print(f'  Condição  : {args.condition}')
   print('  Tópico    : /lf/bmsstate')
   print(f'  CSV       : {csv_path}')
   print(f'  Amostras  : {args.samples}')
   print('══════════════════════════════════════════════════════════════')


   rclpy.init()


   node = G1BMSMonitor(str(csv_path), args.samples)


   try:
       rclpy.spin(node)


   except KeyboardInterrupt:
       print()
       print('Encerrado pelo usuário.')


   finally:
       node.destroy_node()


       try:
           rclpy.shutdown()
       except Exception:
           pass


       print()
       print('══════════════════════════════════════════════════════════════')
       print('Concluído.')
       print('══════════════════════════════════════════════════════════════')




if __name__ == '__main__':
   main()

