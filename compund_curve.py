'''
Compound Curve:
   - Consists of two curves with different radii
   - Requires radii and central angles for both curves
   - The curves must have the same direction (both right or left)

Compound Curve = Two connected simple curves.
Staking table and diagram are computed separately for each curve.
Uses traverse + azimuth method.

Radius 1 (R1): --> example: 200
Angle 1 (Δ1°): --> example: 20
Radius 2 (R2): --> example: 300
Angle 2 (Δ2°): --> example: 20
PI Station (m): --> example: 10000
Max Arc Length (m): --> example: 50
Azimuth (°): --> example: 45
Curve direction (Left or Right): --> example: Right
'''

import tkinter as tk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import numpy as np
import math


def calculate():
    try:
        radius1 = int(input("Radius 1 (R1): "))
        angle1_deg = int(input("Angle 1 (Δ1°): "))
        radius2 = int(input("Radius 2 (R2): "))
        angle2_deg = int(input("Angle 2 (Δ2°):"))
        PI_station = int(input("PI Station (m): "))
        max_arc = int(input("Max Arc Length (m): "))
        azimuth = int(input("Azimuth (°): "))
        direction = str(input("Curve direction (Left or Right): "))

        azimuth_rad = math.radians(azimuth)
        angle1_rad = math.radians(angle1_deg)
        angle2_rad = math.radians(angle2_deg)
        
        if direction not in ["Right", "Left"]:
            raise ValueError("Direction value should be either (Left) or (Right).")
        
        total_angle_rad = angle1_rad + angle2_rad
        if total_angle_rad > math.pi:
            raise ValueError("Error", "Δ1 + Δ2 > π")
            return

        tangent1 = radius1 * math.tan(angle1_rad / 2)
        tangent2 = radius2 * math.tan(angle2_rad / 2)
        length1 = radius1 * angle1_rad
        length2 = radius2 * angle2_rad
        total_length = length1 + length2

        common_tangent = tangent1 + tangent2
        tangent1_PI = common_tangent * math.sin(angle2_rad) / math.sin(total_angle_rad)
        tangent2_PI = common_tangent * math.sin(angle1_rad) / math.sin(total_angle_rad)

        total_tangent1 = tangent1 + tangent1_PI
        total_tangent2 = tangent2 + tangent2_PI

        PC_station_raw = PI_station - total_tangent1
        PC_station = math.floor(PC_station_raw / max_arc) * max_arc
        if (PC_station_raw - PC_station) > (max_arc / 2):
            PC_station += max_arc

        PC1 = PC_station
        PT1 = PC1 + length1
        PC2 = PT1
        PT2 = PC2 + length2

        result = f'''Compund Curve Results:
                    Radius 1: {radius1:.2f} m
                    Angle 1: {angle1_deg:.2f}°
                    Radius 2: {radius2:.2f} m
                    Angle 2: {angle2_deg:.2f}°
                    Tangent 1: {tangent1:.2f} m
                    Tangent 2: {tangent2:.2f} m
                    Curve 1 Length: {length1:.2f} m
                    Curve 2 Length: {length2:.2f} m
                    Total Length: {total_length:.2f} m
                    PC1: {PC1:.2f} m
                    PT1/PC2: {PT1:.2f} m
                    PT2: {PT2:.2f} m'''

        first_station1 = math.ceil(PC1 / max_arc) * max_arc
        stations1 = [first_station1] if first_station1 < PT1 else []
        while stations1 and stations1[-1] + max_arc < PT1:
            stations1.append(stations1[-1] + max_arc)
        if not stations1 or stations1[-1] < PT1:
            stations1.append(PT1)

        prev_station = PC1
        total_deflection1 = 0
        curve1_data = []

        for i, station in enumerate(stations1):
            arc_len = station - prev_station
            if arc_len <= 0:
                continue
            deflection_rad = arc_len / (2 * radius1)
            deflection_deg = math.degrees(deflection_rad)
            total_deflection1 += deflection_deg
            chord = 2 * radius1 * math.sin(deflection_rad)

            curve1_data.append({
                'id': i + 1,
                'station': station,
                'arc_length': arc_len,
                'deflection': deflection_deg,
                'total_deflection': total_deflection1,
                'chord': chord,
                'curve': 'Curve 1'
            })
            prev_station = station

        first_station2 = math.ceil(PC2 / max_arc) * max_arc
        stations2 = [first_station2] if first_station2 < PT2 else []
        while stations2 and stations2[-1] + max_arc < PT2:
            stations2.append(stations2[-1] + max_arc)
        if not stations2 or stations2[-1] < PT2:
            stations2.append(PT2)

        prev_station = PC2
        total_deflection2 = 0
        curve2_data = []
        
        for i, station in enumerate(stations2):
            arc_len = station - prev_station
            if arc_len <= 0:
                continue
            deflection_rad = arc_len / (2 * radius2)
            deflection_deg = math.degrees(deflection_rad)
            total_deflection2 += deflection_deg
            chord = 2 * radius2 * math.sin(deflection_rad)

            curve2_data.append({
                'id': i + 1,
                'station': station,
                'arc_length': arc_len,
                'deflection': deflection_deg,
                'total_deflection': total_deflection2,
                'chord': chord,
                'curve': 'Curve 2'
            })
            prev_station = station
        
        staking_table = []
        
        staking_table.append({
            "Point": "PC1",
            "Station (m)": f"{PC1:.2f}",
            "Arc Length (m)": "0.00",
            "Δi (°)": "0.00",
            "ΣΔ (°)": "0.00",
            "Chord (m)": "0.00",
            "Curve": "Curve 1"
            })
        
        for p in curve1_data:
            staking_table.append({
                "Point": f"P{p['id']}",
                "Station (m)": f"{p['station']:.2f}",
                "Arc Length (m)": f"{p['arc_length']:.2f}",
                "Δi (°)": f"{p['deflection']:.2f}",
                "ΣΔ (°)": f"{p['total_deflection']:.2f}",
                "Chord (m)": f"{p['chord']:.2f}",
                "Curve": "Curve 1"
                })
        staking_table.append({
            "Point": "PT1",
            "Station (m)": f"{PT1:.2f}", 
            "Arc Length (m)": f"{length1:.2f}",
            "Δi (°)": "-",
            "ΣΔ (°)": f"{angle1_deg:.2f}",
            "Chord (m)": "-",
            "Curve": "Curve 1"
            })

        staking_table.append({
            "Point": "-"*10,
            "Station (m)": "-"*10,
            "Arc Length (m)": "-"*10,
            "Δi (°)": "-"*10,
            "ΣΔ (°)": "-"*10,
            "Chord (m)": "-"*10,
            "Curve": "-"*10
            })
        
        staking_table.append({
            "Point": "PC2",
            "Station (m)": f"{PC2:.2f}",
            "Arc Length (m)": "0.00",
            "Δi (°)": "0.00",
            "ΣΔ (°)": "0.00",
            "Chord (m)": "0.00",
            "Curve": "Curve 2"
            })

        for p in curve2_data:
            staking_table.append({
                "Point": f"P{p['id']}",
                "Station (m)": f"{p['station']:.2f}",
                "Arc Length (m)": f"{p['arc_length']:.2f}",
                "Δi (°)": f"{p['deflection']:.2f}",
                "ΣΔ (°)": f"{p['total_deflection']:.2f}",
                "Chord (m)": f"{p['chord']:.2f}",
                "Curve": "Curve 2"
                })
        
        staking_table.append({
                "Point": "PT2",
                "Station (m)": f"{PT2:.2f}",
                "Arc Length (m)": f"{length2:.2f}",
                "Δi (°)": "-",
                "ΣΔ (°)": f"{angle2_deg:.2f}",
                "Chord (m)": "-",
                "Curve": "Curve 2"
                })
        
        print(result)
        print_table(staking_table)
        draw_curve(radius1, radius2, azimuth_rad, direction,
               total_tangent1, total_tangent2, total_angle_rad,
               tangent1, tangent2_PI, angle1_rad, angle2_rad,
               curve1_data, curve2_data)
        
    except Exception as e:
            raise ValueError("Error", str(e))
        

def print_table(data):
    if not data:
        return
    headers = list(data[0].keys())
    # find the maximum width of each column
    col_widths = [len(h) for h in headers]
    for row in data:
        for i, h in enumerate(headers):
            cell_len = len(str(row.get(h, "")))
            if cell_len > col_widths[i]:
                col_widths[i] = cell_len

    # function for creating seperating lines
    def print_separator():
        print("+" + "+".join("-" * (w + 2) for w in col_widths) + "+")

    # print header
    print_separator()
    header_row = "| " + " | ".join(h.center(col_widths[i]) for i, h in enumerate(headers)) + " |"
    print(header_row)
    print_separator()

    # print rows
    for row in data:
        row_str = "| " + " | ".join(str(row.get(h, "")).ljust(col_widths[i]) for i, h in enumerate(headers)) + " |"
        print(row_str)
    print_separator()


def draw_curve(radius1, radius2, azimuth_rad_value, curve_direction,
               total_tangent1_value, total_tangent2_value, total_angle_rad_value,
               tangent1_value, tangent2_PI_value, angle1_rad_value, angle2_rad_value,
               curve1_data, curve2_data):
    try:
        root = tk.Tk()
        plot_figure = Figure(figsize=(6, 4))
        plot_axes = plot_figure.add_subplot(111)
        plot_canvas = FigureCanvasTkAgg(plot_figure)
        plot_canvas.get_tk_widget().pack(fill='both', expand=True, padx=10, pady=10)
        plot_axes.clear()
        
        radius1 = radius1
        radius2 = radius2
        azimuth_rad = azimuth_rad_value
        direction = curve_direction

        T1_x, T1_y = 0, 0

        PI_x = total_tangent1_value * math.sin(azimuth_rad_value)
        PI_y = total_tangent1_value * math.cos(azimuth_rad_value)

        back_azimuth = azimuth_rad_value + total_angle_rad_value
        T2_x = PI_x + total_tangent2_value * math.sin(back_azimuth)
        T2_y = PI_y + total_tangent2_value * math.cos(back_azimuth)

        if direction == "Right":
            dir_sign = 1
        else:
            dir_sign = -1

        dir1 = azimuth_rad_value + dir_sign * math.pi / 2

        t1_x = T1_x + tangent1_value * math.sin(azimuth_rad_value)
        t1_y = T1_y + tangent1_value * math.cos(azimuth_rad_value)

        t2_x = PI_x + tangent2_PI_value * math.sin(back_azimuth)
        t2_y = PI_y + tangent2_PI_value * math.cos(back_azimuth)

        dir1 = azimuth_rad_value + math.pi / 2
        O1_x = T1_x + radius1 * math.sin(dir1)
        O1_y = T1_y + radius1 * math.cos(dir1)

        d1_start = math.atan2(T1_x - O1_x, T1_y - O1_y)
        d1_end = d1_start + angle1_rad_value
        theta1 = np.linspace(d1_start, d1_end, 100)
        x1 = O1_x + radius1 * np.sin(theta1)
        y1 = O1_y + radius1 * np.cos(theta1)

        t_x, t_y = x1[-1], y1[-1]

        dir2 = d1_end - math.pi
        O2_x = t_x + radius2 * math.sin(dir2)
        O2_y = t_y + radius2 * math.cos(dir2)

        d2_start = d1_end
        d2_end = d2_start + angle2_rad_value
        theta2 = np.linspace(d2_start, d2_end, 100)
        x2 = O2_x + radius2 * np.sin(theta2)
        y2 = O2_y + radius2 * np.cos(theta2)

        for point in curve1_data:
            delta_angle = point['total_deflection'] * math.pi / 180
            angle = d1_start + delta_angle
            x_point = O1_x + radius1 * math.sin(angle)
            y_point = O1_y + radius1 * math.cos(angle)
            
            plot_axes.plot(x_point, y_point, 'go', markersize=6)
            plot_axes.annotate(f"P{point['id']}", 
                            xy=(x_point, y_point),
                            xytext=(3, 3),
                            textcoords='offset points',
                            fontsize=8,
                            color='green')

        for point in curve2_data:
            delta_angle = point['total_deflection'] * math.pi / 180
            angle = d2_start + delta_angle
            x_point = O2_x + radius2 * math.sin(angle)
            y_point = O2_y + radius2 * math.cos(angle)
            
            plot_axes.plot(x_point, y_point, 'ro', markersize=6)
            plot_axes.annotate(f"P{point['id']}", 
                            xy=(x_point, y_point),
                            xytext=(3, 3),
                            textcoords='offset points',
                            fontsize=8,
                            color='red')

        plot_axes.plot([T1_x, PI_x], [T1_y, PI_y], 'k--')
        plot_axes.plot([T2_x, PI_x], [T2_y, PI_y], 'k--')
        plot_axes.plot([t1_x, t2_x], [t1_y, t2_y], 'c--')
        plot_axes.plot(x1, y1, 'm-', label='curve 1')
        plot_axes.plot(x2, y2, 'r-', label='curve 2')
        plot_axes.plot(T1_x, T1_y, 'go')
        plot_axes.annotate("T1", xy=(T1_x, T1_y), xytext=(T1_x - 5, T1_y + 5))
        plot_axes.plot(PI_x, PI_y, 'ko')
        plot_axes.annotate("PI", xy=(PI_x, PI_y), xytext=(PI_x, PI_y + 5))
        plot_axes.plot(T2_x, T2_y, 'ro')
        plot_axes.annotate("T2", xy=(T2_x, T2_y), xytext=(T2_x + 5, T2_y + 5))
        plot_axes.plot(t1_x, t1_y, 'yo')
        plot_axes.annotate("t1", xy=(t1_x, t1_y), xytext=(t1_x - 5, t1_y + 5))
        plot_axes.plot(t2_x, t2_y, 'yo')
        plot_axes.annotate("t2", xy=(t2_x, t2_y), xytext=(t2_x + 5, t2_y + 5))
        plot_axes.plot(t_x, t_y, 'mo')
        plot_axes.annotate("t", xy=(t_x, t_y), xytext=(t_x, t_y + 5))

        plot_axes.set_aspect('equal')
        plot_axes.grid(True)
        plot_axes.legend()
        plot_canvas.draw()
        
        root.mainloop()

    except AttributeError:
        raise ValueError("Error")


calculate()