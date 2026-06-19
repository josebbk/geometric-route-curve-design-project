"""
Reverse Curve:
   - Consists of two curves with opposite directions
   - Requires radius, deflection angle for each curve, and PI station

Reverse Curve = Two simple curves with opposite directions.
Staking table and diagram are computed for both curves together.

Radius (R): --> example: 300
Deflection Angle (Δ°): --> example: 40
T1 Station (m): --> example: 1500
Max Arc Length (m): --> example: 50
Azimuth (°): --> example: 50

"""

import tkinter as tk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import numpy as np
import math

def calculate():
    try:
        R = int(input("Radius (R): "))
        delta_deg = int(input("Deflection Angle (Δ°): "))
        delta_rad = math.radians(delta_deg)
        T1_chainage = int(input("T1 Station (m): "))
        max_arc_length = int(input("Max Arc Length (m): "))
        azimuth_deg = int(input("Azimuth (°): "))
        
        T = R * math.tan(delta_rad / 2)
        L1 = R * delta_rad
        L2 = R * delta_rad
        L_total = L1 + L2
        P = 2 * R * (1 - math.cos(delta_rad))

        E_chainage = T1_chainage + L1
        T2_chainage = E_chainage + L2
        
        results = f"""Reverse Curve Results:
                    Radius (R): {R:.2f} m
                    Angle (Δ): {delta_deg:.2f}°
                    Tangent (T): {T:.2f} m
                    Curve 1 Length (L1): {L1:.2f} m
                    Curve 2 Length (L2): {L2:.2f} m
                    Total Length (L): {L_total:.2f} m
                    Distance Between Tangents (P): {P:.2f} m
                    T1 Station: {T1_chainage:.2f} m
                    E Station: {E_chainage:.2f} m
                    T2 Station: {T2_chainage:.2f} m"""
        
        print(results)
        
        impl_data1 = []
        first_impl1 = math.ceil(T1_chainage / max_arc_length) * max_arc_length
        impl_chainages1 = [first_impl1] if first_impl1 < E_chainage else []
        while impl_chainages1 and impl_chainages1[-1] + max_arc_length < E_chainage:
            impl_chainages1.append(impl_chainages1[-1] + max_arc_length)
        if not impl_chainages1 or impl_chainages1[-1] < E_chainage:
            impl_chainages1.append(E_chainage)

        prev_chainage = T1_chainage
        cumulative_deflection = 0
        
        tree = []
        tree.append({
            "Point": "T1",
            "Station (m)": f"{T1_chainage:.2f}",
            "Arc Length (m)": "0.00",
            "Δi (°)": "0.00",
            "ΣΔ (°)": "0.00",
            "Chord (m)": "0.00",
            "Curve": "Curve 1"
            })
        
        for i, ch in enumerate(impl_chainages1):
            arc_len = ch - prev_chainage
            if arc_len <= 0:
                continue
            delta_rad_i = arc_len / (2 * R)
            delta_deg_i = math.degrees(delta_rad_i)
            cumulative_deflection += delta_deg_i
            chord = 2 * R * math.sin(delta_rad_i)

            impl_data1.append({
                'id': i + 1,
                'chainage': ch,
                'arc_length': arc_len,
                'deflection': delta_deg_i,
                'cumulative_deflection': cumulative_deflection,
                'chord': chord,
                'curve': 'Curve 1'
            })

            point_name = "E" if math.isclose(ch, E_chainage, abs_tol=0.01) else f"P{i+1}"
            tree.append({
                "Point": point_name,
                "Station (m)": f"{ch:.2f}",
                "Arc Length (m)": f"{arc_len:.2f}",
                "Δi (°)": f"{delta_deg_i:.2f}",
                "ΣΔ (°)": f"{cumulative_deflection:.2f}",
                "Chord (m)": f"{chord:.2f}",
                "Curve": "Curve 1"
            })
            prev_chainage = ch
        
        impl_data2 = []
        first_impl2 = math.ceil(E_chainage / max_arc_length) * max_arc_length
        impl_chainages2 = [first_impl2] if first_impl2 < T2_chainage else []
        while impl_chainages2 and impl_chainages2[-1] + max_arc_length < T2_chainage:
            impl_chainages2.append(impl_chainages2[-1] + max_arc_length)
        if not impl_chainages2 or impl_chainages2[-1] < T2_chainage:
            impl_chainages2.append(T2_chainage)

        prev_chainage = E_chainage
        cumulative_deflection = 0

        tree.append({
            "Point": "E",
            "Station (m)": f"{E_chainage:.2f}",
            "Arc Length (m)": "0.00",
            "Δi (°)": "0.00",
            "ΣΔ (°)": "0.00",
            "Chord (m)": "0.00",
            "Curve": "Curve 2"
            })
        
        for i, ch in enumerate(impl_chainages2):
            arc_len = ch - prev_chainage
            if arc_len <= 0:
                continue
            delta_rad_i = arc_len / (2 * R)
            delta_deg_i = math.degrees(delta_rad_i)
            cumulative_deflection += delta_deg_i
            chord = 2 * R * math.sin(delta_rad_i)

            impl_data2.append({
                'id': len(impl_data1) + i + 1,
                'chainage': ch,
                'arc_length': arc_len,
                'deflection': delta_deg_i,
                'cumulative_deflection': cumulative_deflection,
                'chord': chord,
                'curve': 'Curve 2'
            })

            point_name = "T2" if math.isclose(ch, T2_chainage, abs_tol=0.01) else f"P{len(impl_data1)+i+1}"
            tree.append({
                "Point": point_name,
                "Station (m)": f"{ch:.2f}",
                "Arc Length (m)": f"{arc_len:.2f}",
                "Δi (°)": f"{delta_deg_i:.2f}",
                "ΣΔ (°)": f"{cumulative_deflection:.2f}",
                "Chord (m)": f"{chord:.2f}",
                "Curve": "Curve 2"
            })
            prev_chainage = ch
        
        print_table(tree)
        draw_curve(R, delta_rad, azimuth_deg, T, L1, 
                   E_chainage, T2_chainage, impl_data1, impl_data2)
        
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

    # print rows
    for row in data:
        row_str = "| " + " | ".join(str(row.get(h, "")).ljust(col_widths[i]) for i, h in enumerate(headers)) + " |"
        print(row_str)
    print_separator()


def draw_curve(R_val, delta_rad, azimuth_deg, T, L1,
               E_chainage, T2_chainage, impl_data1, impl_data2):
    try:
        root = tk.Tk()
        fig = Figure(figsize=(6, 4))
        ax = fig.add_subplot(111)
        canvas = FigureCanvasTkAgg(fig)
        canvas.get_tk_widget().pack(fill='both', expand=True, padx=10, pady=10)
        ax.clear()
        
        R = R_val
        delta_rad = delta_rad
        azimuth_rad = math.radians(azimuth_deg)

        T1_x, T1_y = 0, 0
        I1_x = T * math.sin(azimuth_rad)
        I1_y = T * math.cos(azimuth_rad)
        
        back_azimuth = (azimuth_rad + delta_rad) % (2 * math.pi)
        I2_x = I1_x + 2 * T * math.sin(back_azimuth)
        I2_y = I1_y + 2 * T * math.cos(back_azimuth)
        
        T2_x = I2_x + T * math.sin(azimuth_rad)
        T2_y = I2_y + T * math.cos(azimuth_rad)

        dir1 = azimuth_rad + math.pi / 2
        O1_x = T1_x + R * math.sin(dir1)
        O1_y = T1_y + R * math.cos(dir1)
        
        d1_start = math.atan2(T1_x - O1_x, T1_y - O1_y)
        d1_end = d1_start + delta_rad
        theta1 = np.linspace(d1_start, d1_end, 100)
        x1 = O1_x + R * np.sin(theta1)
        y1 = O1_y + R * np.cos(theta1)
        E_x, E_y = x1[-1], y1[-1]

        dir2 = azimuth_rad - math.pi / 2
        O2_x = T2_x + R * math.sin(dir2)
        O2_y = T2_y + R * math.cos(dir2)
        
        d2_start = math.atan2(E_x - O2_x, E_y - O2_y)
        d2_end = d2_start - delta_rad
        theta2 = np.linspace(d2_start, d2_end, 100)
        x2 = O2_x + R * np.sin(theta2)
        y2 = O2_y + R * np.cos(theta2)

        ax.plot([T1_x, I1_x], [T1_y, I1_y], 'k--')
        ax.plot([I1_x, I2_x], [I1_y, I2_y], 'k--')
        ax.plot([T2_x, I2_x], [T2_y, I2_y], 'k--')
        ax.plot(x1, y1, 'm-', label='Curve 1')
        ax.plot(x2, y2, 'c-', label='Curve 2')

        ax.plot(T1_x, T1_y, 'go', markersize=8)
        ax.annotate("T1", xy=(T1_x, T1_y), xytext=(T1_x - 5, T1_y + 5))
        ax.plot(I1_x, I1_y, 'yo', markersize=8)
        ax.annotate("I1", xy=(I1_x, I1_y), xytext=(I1_x, I1_y + 5))
        ax.plot(E_x, E_y, 'ko', markersize=8)
        ax.annotate("E", xy=(E_x, E_y), xytext=(E_x, E_y + 5))
        ax.plot(I2_x, I2_y, 'yo', markersize=8)
        ax.annotate("I2", xy=(I2_x, I2_y), xytext=(I2_x, I2_y + 5))
        ax.plot(T2_x, T2_y, 'ro', markersize=8)
        ax.annotate("T2", xy=(T2_x, T2_y), xytext=(T2_x + 5, T2_y + 5))

        for p in impl_data1 + impl_data2:
            arc_len = p['arc_length']
            if arc_len <= L1:
                delta_i = arc_len / R
                theta_i = d1_start + delta_i
                x_i = O1_x + R * math.sin(theta_i)
                y_i = O1_y + R * math.cos(theta_i)
                color = 'blue'
                point_name = "E" if math.isclose(p['chainage'], E_chainage, abs_tol=0.01) else f"P{p['id']}"
                ax.plot(x_i, y_i, 'o', color=color, markersize=6, markerfacecolor='none')
                ax.annotate(point_name, xy=(x_i, y_i), xytext=(x_i + 1, y_i + 1), 
                            fontsize=8, color=color)
            else:
                arc_len2 = arc_len - L1
                delta_i2 = arc_len2 / R
                theta_i2 = d2_start - delta_i2
                x_i = O2_x + R * math.sin(theta_i2)
                y_i = O2_y + R * math.cos(theta_i2)
                color = 'red'
                point_name = "T2" if math.isclose(p['chainage'], T2_chainage, abs_tol=0.01) else f"P{p['id']}"
            
                ax.plot(x_i, y_i, 'o', color=color, markersize=6, markerfacecolor='none')
                ax.annotate(point_name, xy=(x_i, y_i), xytext=(x_i + 1, y_i + 1), 
                            fontsize=8, color=color)

        ax.set_aspect('equal')
        ax.grid(True)
        ax.legend()
        ax.set_title('Reverse Curve with Staking Points')
        canvas.draw()
        
        root.mainloop()

    except Exception as e:
        raise ValueError("Error", str(e))

calculate()