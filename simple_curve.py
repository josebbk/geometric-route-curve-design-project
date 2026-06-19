"""
Simple Curve:
   - Has a single radius and central angle
   - Requires radius, central angle, PI station, and maximum arc length

Radius (R): Curve radius in meters --> example: 200
Central Angle (Δ): Total deflection angle in degrees --> example: 40
PI Station: Point of Intersection station --> example: 10000
Max Arc Length: Maximum segment length for staking --> example: 50
Azimuth: Direction of incoming tangent (degrees) --> example: 45
Direction: Curve direction (Left or Right) --> example: Right
Calculates PC, PT, curve geometry and staking points.

"""

import tkinter as tk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import numpy as np
import math

def calculate_curve():
    try:
        radius = int(input("Radius (R): "))
        central_angle_deg = int(input("Central Angle (Δ°): "))
        central_angle_rad = math.radians(central_angle_deg)
        pi_station = int(input("PI Station (m): "))
        max_arc = int(input("Max Arc Length (m): "))
        azimuth = int(input("Azimuth (°): "))
        curve_direction = str(input("Curve direction (Left or Right): "))
        
        if curve_direction not in ["Right", "Left"]:
            raise ValueError("Direction value should be either (Left) or (Right).")

        if radius <= 0 or central_angle_rad <= 0:
            raise ValueError("Radius and angle must be positive values.")

        curve_length = radius * central_angle_rad
        tangent_length = radius * math.tan(central_angle_rad / 2)
        chord_length = 2 * radius * math.sin(central_angle_rad / 2)
        external_distance = radius * (1 / math.cos(central_angle_rad / 2) - 1)
        middle_ordinate = radius * (1 - math.cos(central_angle_rad / 2))

        pc_station = pi_station - tangent_length
        pt_station = pc_station + curve_length

        result_text = f"""Simple Curve Results:
                    Radius (R): {radius:.2f} m
                    Angle (Δ): {central_angle_deg:.2f}°
                    Tangent (T): {tangent_length:.2f} m
                    Length (L): {curve_length:.2f} m
                    Chord (C): {chord_length:.2f} m
                    External (E): {external_distance:.2f} m
                    Middle Ordinate (M): {middle_ordinate:.2f} m
                    PC: {pc_station:.2f} m
                    PT: {pt_station:.2f} m"""

        print("\n\n")
        print(result_text)

        first_staking_point = math.ceil(pc_station / max_arc) * max_arc
        staking_points = [first_staking_point] if first_staking_point < pt_station else []

        while staking_points and staking_points[-1] + max_arc < pt_station:
            staking_points.append(staking_points[-1] + max_arc)

        if not staking_points or staking_points[-1] < pt_station:
            staking_points.append(pt_station)

        staking_data = []
        previous_point = pc_station
        total_deflection = 0

        for point_id, station in enumerate(staking_points, 1):
            arc_segment = station - previous_point
            if arc_segment <= 0:
                continue
                
            segment_angle_rad = arc_segment / (2 * radius)
            segment_angle_deg = math.degrees(segment_angle_rad)
            total_deflection += segment_angle_deg
            segment_chord = 2 * radius * math.sin(segment_angle_rad)

            staking_data.append({
                'id': point_id,
                'station': station,
                'arc_length': arc_segment,
                'deflection': segment_angle_deg,
                'total_deflection': total_deflection,
                'chord': segment_chord
            })
            previous_point = station

        staking_table = []
        staking_table.append({
                "Point": "PC",
                "Station": f"{pc_station:.2f}",
                "Arc Length": "0.00",
                "Δi (°)": "0.00",
                "ΣΔ (°)": "0.00",
                "Chord": "0.00"
            })
        
        for point in staking_data:
            is_pt = (math.isclose(point['total_deflection'], central_angle_deg / 2, abs_tol=0.5) or 
                    math.isclose(point['station'], pt_station, abs_tol=0.01))
            
            point_name = "PT" if is_pt else f"P{point['id']}"
            
            staking_table.append({
                "Point": point_name,
                "Station": f"{point['station']:.2f}",
                "Arc Length": f"{point['arc_length']:.2f}",
                "Δi (°)": f"{point['deflection']:.2f}",
                "ΣΔ (°)": f"{point['total_deflection']:.2f}",
                "Chord": f"{point['chord']:.2f}"
            })
        
        staking_table.append({
            "Point": "PT", 
            "Station": f"{pt_station:.2f}", 
            "Arc Length": f"{curve_length:.2f}", 
            "Δi (°)": "-", 
            "ΣΔ (°)": f"{central_angle_deg:.2f}", 
            "Chord": f"{chord_length:.2f}"
        })
        
        print_table(staking_table)
        plot_curve(radius, central_angle_rad, tangent_length,
                   pc_station, pt_station, curve_direction, azimuth, staking_data)
    except Exception as error:
        raise ValueError("Calculation Error", str(error))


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

    # print
    for row in data:
        row_str = "| " + " | ".join(str(row.get(h, "")).ljust(col_widths[i]) for i, h in enumerate(headers)) + " |"
        print(row_str)
    print_separator()



def plot_curve(curve_radius, curve_angle, tangent_length,
               pc_station, pt_station, curve_direction, azimuth, staking_data):
    try:
        root = tk.Tk()
        figure = Figure(figsize=(6, 4))
        axes = figure.add_subplot(111)
        canvas = FigureCanvasTkAgg(figure)
        canvas.get_tk_widget().pack(fill='both', expand=True, padx=10, pady=10)
        axes.clear()
        
        radius = curve_radius
        central_angle = curve_angle
        tangent = tangent_length
        pc = pc_station
        pt = pt_station
        direction = curve_direction
        azimuth = math.radians(azimuth)

        staking_stations = [pc] + [p['station'] for p in staking_data] + [pt]
        arc_lengths = [station - pc for station in staking_stations]
        arc_angles = [length / radius for length in arc_lengths]

        local_x = []
        local_y = []
        
        for angle in arc_angles:
            x = radius * np.cos(angle)
            y = radius * np.sin(angle)
            if direction == "Left":
                x = -x
            local_x.append(x)
            local_y.append(y)

        def rotate_point(x, y, angle):
            x_rotated = x * np.cos(-angle) - y * np.sin(-angle)
            y_rotated = x * np.sin(-angle) + y * np.cos(-angle)
            return x_rotated, y_rotated

        pc_x_local = radius if direction == "Right" else -radius
        pc_y_local = 0
        
        pt_x_local = radius * np.cos(central_angle)
        pt_y_local = radius * np.sin(central_angle)
        if direction == "Left":
            pt_x_local = -pt_x_local

        pi_x_local = radius if direction == "Right" else -radius
        pi_y_local = tangent

        pc_x, pc_y = rotate_point(pc_x_local, pc_y_local, azimuth)
        pt_x, pt_y = rotate_point(pt_x_local, pt_y_local, azimuth)
        pi_x, pi_y = rotate_point(pi_x_local, pi_y_local, azimuth)

        global_x = []
        global_y = []
        
        for x, y in zip(local_x, local_y):
            x_global, y_global = rotate_point(x, y, azimuth)
            global_x.append(x_global)
            global_y.append(y_global)

        theta = np.linspace(0, central_angle, 100)
        curve_x_local = radius * np.cos(theta)
        curve_y_local = radius * np.sin(theta)
        
        if direction == "Left":
            curve_x_local = -curve_x_local
            
        curve_x, curve_y = rotate_point(curve_x_local, curve_y_local, azimuth)
        
        axes.plot(curve_x, curve_y, 'c-', linewidth=2, label='Circular Curve')

        for i, (x, y) in enumerate(zip(global_x, global_y)):
            axes.plot(x, y, 'ro')
            point_label = 'PC' if i == 0 else ('PT' if i == len(global_x)-1 else f'P{i}')
            axes.text(x, y, point_label, fontsize=8, ha='right', va='bottom')

        axes.plot([pi_x, pc_x], [pi_y, pc_y], 'k--', label='Tangent In')
        axes.plot([pi_x, pt_x], [pi_y, pt_y], 'm--', label='Tangent Out')

        axes.plot(pi_x, pi_y, 'go', markersize=8, label='PI')
        axes.text(pi_x, pi_y, 'PI', fontsize=8, ha='right', va='bottom')

        axes.set_aspect('equal')
        axes.grid(True)
        axes.legend()
        axes.set_title('Simple Circular Curve')
        canvas.draw()
        
        root.mainloop()
        
    except Exception as error:
        raise ValueError("Plotting Error", str(error))

calculate_curve()