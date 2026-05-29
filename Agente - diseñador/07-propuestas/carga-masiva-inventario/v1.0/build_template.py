from pathlib import Path

from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation


OUTPUT = Path(__file__).parent / "entregables" / "plantilla-carga-masiva-articulos-v1.0.xlsx"

REQUIRED_HEADERS = [
    "sku",
    "nombre",
    "tipo_articulo",
    "categoria",
    "unidad",
    "ubicacion_principal",
    "stock_inicial",
    "stock_minimo",
]

OPTIONAL_HEADERS = ["estado", "descripcion", "url_imagen"]

ALL_HEADERS = REQUIRED_HEADERS + OPTIONAL_HEADERS

COMMENTS = {
    "sku": "Obligatorio. Debe ser unico. Si ya existe en TuInventario, el sistema lo tratara como coincidencia para revisar si quieres actualizarlo.",
    "nombre": "Obligatorio. Nombre visible del articulo.",
    "tipo_articulo": "Obligatorio. Usa una de estas opciones: CONSUMABLE, LENDABLE, HYBRID.",
    "categoria": "Obligatorio. Usa el nombre real de la categoria tal como se maneja en tu operacion.",
    "unidad": "Obligatorio. Ejemplo: und, caja, paquete, litro.",
    "ubicacion_principal": "Obligatorio. Ubicacion inicial del articulo dentro de la operacion.",
    "stock_inicial": "Obligatorio. Solo numeros enteros iguales o mayores a 0.",
    "stock_minimo": "Obligatorio. Punto a partir del cual se considera stock minimo.",
    "estado": "Opcional. Si lo dejas vacio, el sistema puede asumir AVAILABLE.",
    "descripcion": "Opcional. Texto breve para describir el articulo.",
    "url_imagen": "Opcional. Solo si tienes una URL publica de la imagen.",
}


def style_header(ws):
    required_fill = PatternFill("solid", fgColor="DFF1EA")
    optional_fill = PatternFill("solid", fgColor="FEF4D7")
    header_font = Font(name="Segoe UI", size=11, bold=True, color="172033")
    border = Border(
        left=Side(style="thin", color="D8E1E8"),
        right=Side(style="thin", color="D8E1E8"),
        top=Side(style="thin", color="D8E1E8"),
        bottom=Side(style="thin", color="D8E1E8"),
    )

    for index, header in enumerate(ALL_HEADERS, start=1):
        cell = ws.cell(row=1, column=index, value=header)
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = border
        cell.fill = required_fill if header in REQUIRED_HEADERS else optional_fill
        cell.comment = Comment(COMMENTS[header], "TuInventario")

    widths = {
        "A": 18,
        "B": 28,
        "C": 18,
        "D": 22,
        "E": 14,
        "F": 24,
        "G": 14,
        "H": 14,
        "I": 16,
        "J": 34,
        "K": 34,
    }
    for column, width in widths.items():
        ws.column_dimensions[column].width = width

    ws.freeze_panes = "A2"
    ws.auto_filter.ref = f"A1:K1"


def style_instruction_sheet(ws):
    title_fill = PatternFill("solid", fgColor="DBF1F7")
    section_fill = PatternFill("solid", fgColor="EEF6FB")
    border = Border(
        left=Side(style="thin", color="D8E1E8"),
        right=Side(style="thin", color="D8E1E8"),
        top=Side(style="thin", color="D8E1E8"),
        bottom=Side(style="thin", color="D8E1E8"),
    )

    ws["A1"] = "Plantilla de carga masiva de articulos"
    ws["A1"].font = Font(name="Segoe UI", size=15, bold=True, color="0F5F84")
    ws["A1"].fill = title_fill
    ws["A1"].alignment = Alignment(wrap_text=True, vertical="center")

    rows = [
        ("Como usar esta plantilla", ""),
        ("1. Descarga esta plantilla y llena la hoja Articulos.", ""),
        ("2. Completa una fila por articulo.", ""),
        ("3. El campo SKU es obligatorio y ayuda a detectar si un articulo ya existe.", ""),
        ("4. Si el SKU ya existe, la plataforma debera mostrarte si quieres actualizar ese articulo.", ""),
        ("5. Cuando termines, sube el mismo archivo .xlsx a TuInventario.", ""),
        ("", ""),
        ("Campos obligatorios", ", ".join(REQUIRED_HEADERS)),
        ("Campos opcionales", ", ".join(OPTIONAL_HEADERS)),
        ("", ""),
        ("Valores validos para tipo_articulo", "CONSUMABLE, LENDABLE, HYBRID"),
        ("Valores validos para estado", "AVAILABLE, RESERVED, ON_LOAN, MAINTENANCE, LOST, ARCHIVED"),
    ]

    for idx, (col_a, col_b) in enumerate(rows, start=3):
        ws.cell(row=idx, column=1, value=col_a)
        ws.cell(row=idx, column=2, value=col_b)
        ws.cell(row=idx, column=1).border = border
        ws.cell(row=idx, column=2).border = border
        ws.cell(row=idx, column=1).alignment = Alignment(wrap_text=True, vertical="top")
        ws.cell(row=idx, column=2).alignment = Alignment(wrap_text=True, vertical="top")
        if idx in (3, 10):
            ws.cell(row=idx, column=1).fill = section_fill
            ws.cell(row=idx, column=2).fill = section_fill
            ws.cell(row=idx, column=1).font = Font(name="Segoe UI", size=11, bold=True, color="172033")
            ws.cell(row=idx, column=2).font = Font(name="Segoe UI", size=11, bold=True, color="172033")

    ws.column_dimensions["A"].width = 38
    ws.column_dimensions["B"].width = 72


def build_workbook():
    wb = Workbook()

    ws_items = wb.active
    ws_items.title = "Articulos"
    style_header(ws_items)

    ws_instructions = wb.create_sheet("Instrucciones")
    style_instruction_sheet(ws_instructions)

    ws_lists = wb.create_sheet("Listas")
    ws_lists["A1"] = "tipo_articulo"
    ws_lists["A2"] = "CONSUMABLE"
    ws_lists["A3"] = "LENDABLE"
    ws_lists["A4"] = "HYBRID"

    ws_lists["B1"] = "estado"
    ws_lists["B2"] = "AVAILABLE"
    ws_lists["B3"] = "RESERVED"
    ws_lists["B4"] = "ON_LOAN"
    ws_lists["B5"] = "MAINTENANCE"
    ws_lists["B6"] = "LOST"
    ws_lists["B7"] = "ARCHIVED"
    ws_lists.sheet_state = "hidden"

    type_validation = DataValidation(type="list", formula1="=Listas!$A$2:$A$4", allow_blank=False)
    status_validation = DataValidation(type="list", formula1="=Listas!$B$2:$B$7", allow_blank=True)
    non_negative_validation = DataValidation(type="whole", operator="greaterThanOrEqual", formula1="0", allow_blank=False)

    ws_items.add_data_validation(type_validation)
    ws_items.add_data_validation(status_validation)
    ws_items.add_data_validation(non_negative_validation)

    type_validation.add("C2:C501")
    status_validation.add("I2:I501")
    non_negative_validation.add("G2:H501")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    wb.save(OUTPUT)


if __name__ == "__main__":
    build_workbook()
    print(OUTPUT)
