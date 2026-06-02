import os
import re
import tkinter as tk
from tkinter import filedialog, messagebox
import openpyxl
from openpyxl.chart import LineChart, Reference
from openpyxl.chart.series import SeriesLabel
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

def parse_filename(filename):
    """Extrae RSSI_base y atenuacion del nombre del archivo."""
    # Patron: START-XX+YYAT
    match = re.search(r'START-(\d+)\+(\d+)AT', filename)
    if match:
        rssi_base = int(match.group(1))
        atenuacion = int(match.group(2))
        rssi_total = rssi_base + atenuacion
        return rssi_base, atenuacion, rssi_total
    return None, None, None

def parse_file(filepath):
    """Extrae el bitrate de la linea [SUM] receiver del archivo."""
    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        lines = f.readlines()

    # Buscar la ultima linea [SUM] que contenga 'receiver'
    for line in reversed(lines):
        if '[SUM]' in line and 'receiver' in line:
            # Extraer Mbits/sec
            match = re.search(r'([\d.]+)\s+Mbits/sec', line)
            if match:
                return float(match.group(1))
            # Tambien puede venir en Gbits/sec
            match = re.search(r'([\d.]+)\s+Gbits/sec', line)
            if match:
                return float(match.group(1)) * 1000
    return None

def process_folder(folder):
    results = []
    txt_files = [f for f in os.listdir(folder) if f.endswith('.txt')]

    if not txt_files:
        messagebox.showerror("Error", "No se encontraron archivos .txt en la carpeta seleccionada.")
        return

    for filename in txt_files:
        rssi_base, atenuacion, rssi_total = parse_filename(filename)
        if rssi_base is None:
            continue
        filepath = os.path.join(folder, filename)
        bitrate = parse_file(filepath)
        if bitrate is not None:
            results.append({
                'archivo': filename,
                'rssi_base': rssi_base,
                'atenuacion': atenuacion,
                'rssi_total': rssi_total,
                'bitrate': bitrate
            })

    if not results:
        messagebox.showerror("Error", "No se pudieron extraer datos de ningún archivo.")
        return

    results.sort(key=lambda x: x['atenuacion'])
    create_excel(results, folder)

def create_excel(results, folder):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Datos"

    # Estilos
    header_font = Font(name='Arial', bold=True, color='FFFFFF', size=11)
    header_fill = PatternFill('solid', start_color='1F4E79')
    center = Alignment(horizontal='center', vertical='center')
    border = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )
    data_font = Font(name='Arial', size=10)
    alt_fill = PatternFill('solid', start_color='D6E4F0')

    # Titulo
    ws.merge_cells('A1:D1')
    ws['A1'] = 'Análisis de Throughput iperf3 - 2.4GHz'
    ws['A1'].font = Font(name='Arial', bold=True, size=14, color='1F4E79')
    ws['A1'].alignment = center
    ws.row_dimensions[1].height = 30

    # Encabezados
    headers = ['Atenuación (dB)', f'RSSI Base (dB)', 'RSSI Total (dB)', 'Bitrate (Mbps)']
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=2, column=col, value=header)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = center
        cell.border = border
    ws.row_dimensions[2].height = 20

    # Datos
    for i, row in enumerate(results):
        r = i + 3
        fill = alt_fill if i % 2 == 0 else PatternFill()
        values = [row['atenuacion'], row['rssi_base'], row['rssi_total'], row['bitrate']]
        for col, val in enumerate(values, 1):
            cell = ws.cell(row=r, column=col, value=val)
            cell.font = data_font
            cell.alignment = center
            cell.border = border
            if fill.fill_type:
                cell.fill = fill

    # Anchos de columna
    col_widths = [20, 18, 18, 18]
    for col, width in enumerate(col_widths, 1):
        ws.column_dimensions[get_column_letter(col)].width = width

    # --- GRAFICO ---
    chart = LineChart()
    chart.title = "Throughput vs Atenuación"
    chart.style = 10
    chart.y_axis.title = "Bitrate (Mbps)"
    chart.x_axis.title = "Atenuación (dB)"
    chart.y_axis.numFmt = '0'
    chart.y_axis.majorGridlines = None

    n = len(results)
    data_ref = Reference(ws, min_col=4, min_row=2, max_row=2 + n)
    chart.add_data(data_ref, titles_from_data=True)

    cats = Reference(ws, min_col=1, min_row=3, max_row=2 + n)
    chart.set_categories(cats)

    chart.series[0].graphicalProperties.line.solidFill = '2E75B6'
    chart.series[0].graphicalProperties.line.width = 20000
    chart.series[0].marker.symbol = 'circle'
    chart.series[0].marker.size = 6
    chart.series[0].marker.graphicalProperties.solidFill = '2E75B6'

    chart.width = 20
    chart.height = 14
    ws.add_chart(chart, f'F2')

    # Guardar
    output_path = os.path.join(folder, 'resultado_iperf.xlsx')
    wb.save(output_path)
    messagebox.showinfo(
        "¡Listo!",
        f"Archivo generado exitosamente:\n{output_path}\n\n"
        f"Se procesaron {n} archivos."
    )

def main():
    root = tk.Tk()
    root.withdraw()

    messagebox.showinfo(
        "Analizador iperf3",
        "Seleccioná la carpeta que contiene los archivos .txt de iperf3."
    )

    folder = filedialog.askdirectory(title="Seleccionar carpeta con archivos .txt")
    if not folder:
        return

    process_folder(folder)

if __name__ == '__main__':
    main()
