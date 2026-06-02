import os
import re
import tkinter as tk
from tkinter import filedialog, messagebox
import openpyxl
from openpyxl.chart import LineChart, Reference
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter


# ── Ventana de progreso ────────────────────────────────────────────────────────

class ProgressWindow:
    def __init__(self, root):
        self.win = tk.Toplevel(root)
        self.win.title("Analizador iperf3 — Progreso")
        self.win.geometry("560x340")
        self.win.resizable(False, False)
        self.win.configure(bg="#1e1e1e")
        self.win.protocol("WM_DELETE_WINDOW", lambda: None)  # no cerrar con X

        title = tk.Label(self.win, text="Analizador iperf3", bg="#1e1e1e",
                         fg="#4fc3f7", font=("Consolas", 13, "bold"))
        title.pack(pady=(14, 4))

        self.text = tk.Text(self.win, bg="#1e1e1e", fg="#e0e0e0",
                            font=("Consolas", 9), state="disabled",
                            relief="flat", wrap="word",
                            width=68, height=16)
        self.text.pack(padx=14, pady=(0, 10))

        self.text.tag_config("info",  foreground="#e0e0e0")
        self.text.tag_config("ok",    foreground="#81c784")
        self.text.tag_config("warn",  foreground="#ffb74d")
        self.text.tag_config("error", foreground="#e57373")
        self.text.tag_config("title", foreground="#4fc3f7", font=("Consolas", 9, "bold"))
        self.text.tag_config("dim",   foreground="#757575")

    def log(self, msg, tag="info"):
        self.text.configure(state="normal")
        self.text.insert("end", msg + "\n", tag)
        self.text.see("end")
        self.text.configure(state="disabled")
        self.win.update()

    def close(self):
        self.win.destroy()


# ── Parsing ────────────────────────────────────────────────────────────────────

def parse_filename(filename):
    match = re.search(r'START-(\d+)\+(\d+)AT', filename)
    if match:
        rssi_base  = int(match.group(1))
        atenuacion = int(match.group(2))
        return rssi_base, atenuacion, rssi_base + atenuacion
    return None, None, None


def parse_file(filepath):
    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        lines = f.readlines()
    for line in reversed(lines):
        if '[SUM]' in line and 'receiver' in line:
            m = re.search(r'([\d.]+)\s+Mbits/sec', line)
            if m:
                return float(m.group(1))
            m = re.search(r'([\d.]+)\s+Gbits/sec', line)
            if m:
                return float(m.group(1)) * 1000
    return None


# ── Procesamiento ──────────────────────────────────────────────────────────────

def process_folder(folder, prog):
    prog.log(f"\n📂 Carpeta: {folder}", "title")
    prog.log("─" * 60, "dim")

    txt_files = sorted([f for f in os.listdir(folder) if f.endswith('.txt')])

    if not txt_files:
        prog.log("✗ No se encontraron archivos .txt en la carpeta.", "error")
        messagebox.showerror("Error", "No se encontraron archivos .txt en la carpeta seleccionada.")
        return False

    prog.log(f"  Archivos .txt encontrados: {len(txt_files)}", "info")
    prog.log("", "info")

    results = []
    skipped = 0

    for filename in txt_files:
        rssi_base, atenuacion, rssi_total = parse_filename(filename)
        if rssi_base is None:
            prog.log(f"  ⚠  {filename}  →  nombre no reconocido, omitido", "warn")
            skipped += 1
            continue

        bitrate = parse_file(os.path.join(folder, filename))

        if bitrate is None:
            prog.log(f"  ⚠  {filename}  →  línea [SUM] receiver no encontrada, omitido", "warn")
            skipped += 1
            continue

        results.append({
            'rssi_base':  rssi_base,
            'atenuacion': atenuacion,
            'rssi_total': rssi_total,
            'bitrate':    bitrate,
        })
        prog.log(f"  ✓  Aten {atenuacion:>3} dB  |  RSSI {rssi_total:>3} dB  |  {bitrate:.1f} Mbps", "ok")

    prog.log("", "info")

    if not results:
        prog.log("✗ No se pudieron extraer datos de ningún archivo.", "error")
        messagebox.showerror("Error", "No se pudieron extraer datos de ningún archivo.")
        return False

    if skipped:
        prog.log(f"  ℹ  {skipped} archivo(s) omitido(s).", "warn")

    results.sort(key=lambda x: x['atenuacion'])

    prog.log("  Generando Excel...", "info")
    output_path = create_excel(results, folder)
    prog.log(f"  ✓ Excel guardado en:", "ok")
    prog.log(f"     {output_path}", "ok")
    prog.log("─" * 60, "dim")
    return True


# ── Excel ──────────────────────────────────────────────────────────────────────

def create_excel(results, folder):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Datos"

    header_font = Font(name='Arial', bold=True, color='FFFFFF', size=11)
    header_fill = PatternFill('solid', start_color='1F4E79')
    center      = Alignment(horizontal='center', vertical='center')
    border      = Border(
        left=Side(style='thin'), right=Side(style='thin'),
        top=Side(style='thin'),  bottom=Side(style='thin')
    )
    data_font = Font(name='Arial', size=10)
    alt_fill  = PatternFill('solid', start_color='D6E4F0')

    ws.merge_cells('A1:D1')
    ws['A1'] = 'Análisis de Throughput iperf3'
    ws['A1'].font      = Font(name='Arial', bold=True, size=14, color='1F4E79')
    ws['A1'].alignment = center
    ws.row_dimensions[1].height = 30

    for col, h in enumerate(['Atenuación (dB)', 'RSSI Base (dB)', 'RSSI Total (dB)', 'Bitrate (Mbps)'], 1):
        cell = ws.cell(row=2, column=col, value=h)
        cell.font, cell.fill, cell.alignment, cell.border = header_font, header_fill, center, border
    ws.row_dimensions[2].height = 20

    for i, row in enumerate(results):
        r    = i + 3
        fill = alt_fill if i % 2 == 0 else PatternFill()
        for col, val in enumerate([row['atenuacion'], row['rssi_base'],
                                    row['rssi_total'], row['bitrate']], 1):
            cell = ws.cell(row=r, column=col, value=val)
            cell.font, cell.alignment, cell.border = data_font, center, border
            if fill.fill_type:
                cell.fill = fill

    for col, w in enumerate([20, 18, 18, 18], 1):
        ws.column_dimensions[get_column_letter(col)].width = w

    n     = len(results)
    chart = LineChart()
    chart.title, chart.style          = "Throughput vs Atenuación", 10
    chart.y_axis.title                = "Bitrate (Mbps)"
    chart.x_axis.title                = "Atenuación (dB)"
    chart.y_axis.numFmt               = '0'
    chart.y_axis.majorGridlines       = None
    chart.add_data(Reference(ws, min_col=4, min_row=2, max_row=2+n), titles_from_data=True)
    chart.set_categories(Reference(ws, min_col=1, min_row=3, max_row=2+n))

    s = chart.series[0]
    s.graphicalProperties.line.solidFill    = '2E75B6'
    s.graphicalProperties.line.width        = 20000
    s.marker.symbol                         = 'circle'
    s.marker.size                           = 6
    s.marker.graphicalProperties.solidFill  = '2E75B6'
    chart.width, chart.height = 20, 14
    ws.add_chart(chart, 'F2')

    output_path = os.path.join(folder, 'resultado_iperf.xlsx')
    wb.save(output_path)
    return output_path


# ── Main loop ──────────────────────────────────────────────────────────────────

def main():
    root = tk.Tk()
    root.withdraw()

    prog = ProgressWindow(root)
    prog.log("  Analizador iperf3  |  listo para procesar", "title")
    prog.log("─" * 60, "dim")

    while True:
        prog.log("\n  Seleccioná la carpeta con los archivos .txt...", "info")
        root.update()

        folder = filedialog.askdirectory(title="Seleccionar carpeta con archivos .txt")

        if not folder:
            prog.log("  Selección cancelada.", "warn")
        else:
            process_folder(folder, prog)

        if not messagebox.askyesno("¿Continuar?", "¿Querés procesar otra carpeta?"):
            break

    prog.log("\n  Programa finalizado. Podés cerrar esta ventana.", "dim")
    prog.win.protocol("WM_DELETE_WINDOW", prog.close)
    root.mainloop()


if __name__ == '__main__':
    main()
