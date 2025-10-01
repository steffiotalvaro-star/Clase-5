import tkinter as tk

vehiculos_registrados = []

class Vehiculo:
    def __init__(self, placa, marca, color, tipo, hora_ingreso):
        self.placa = placa
        self.marca = marca
        self.color = color
        self.tipo = tipo
        self.hora_ingreso = hora_ingreso

    def to_dict(self):
        return {
            "placa": self.placa,
            "marca": self.marca,
            "color": self.color,
            "tipo": self.tipo,
            "hora_ingreso": self.hora_ingreso
        }

def guardar_vehiculo(entry_placa, entry_marca, entry_color, tipo_var, label_error, mostrar_registro):
    placa = entry_placa.get()
    marca = entry_marca.get()
    color = entry_color.get()
    tipo = tipo_var.get()
    hora_ingreso = "2025-10-01 12:00:00"

    if not placa or not marca or not color:
        label_error.config(text="Todos los campos son obligatorios.", fg="#8B008B")
        return

    vehiculo = Vehiculo(placa, marca, color, tipo, hora_ingreso)
    vehiculos_registrados.append(vehiculo)

    label_error.config(text="Vehículo guardado con éxito.", fg="#5C246E")
    limpiar_campos(entry_placa, entry_marca, entry_color)
    print(vehiculo.to_dict())
    mostrar_registro()

def limpiar_campos(entry_placa, entry_marca, entry_color):
    entry_placa.delete(0, tk.END)
    entry_marca.delete(0, tk.END)
    entry_color.delete(0, tk.END)

def mostrar_registro(label_registros):
    registros_text = ""
    for vehiculo in vehiculos_registrados:
        registros_text += f"Placa: {vehiculo.placa} | Marca: {vehiculo.marca} | Color: {vehiculo.color} | Tipo: {vehiculo.tipo} | Hora de ingreso: {vehiculo.hora_ingreso}\n"
    label_registros.config(text=registros_text)

def crear_formulario():
    root = tk.Tk()
    root.title("Registro de Vehículos")
    root.configure(bg="#FADADD")  # fondo rosado claro

    def estilo_label(texto, fila, columna):
        label = tk.Label(root, text=texto, bg="#FADADD", fg="#5C246E")
        label.grid(row=fila, column=columna, padx=10, pady=5, sticky="e")
        return label

    estilo_label("Placa:", 0, 0)
    entry_placa = tk.Entry(root, bg="#FFD6F3", fg="#5C246E")
    entry_placa.grid(row=0, column=1, padx=10, pady=5)

    estilo_label("Marca:", 1, 0)
    entry_marca = tk.Entry(root, bg="#FFD6F3", fg="#5C246E")
    entry_marca.grid(row=1, column=1, padx=10, pady=5)

    estilo_label("Color:", 2, 0)
    entry_color = tk.Entry(root, bg="#FFD6F3", fg="#5C246E")
    entry_color.grid(row=2, column=1, padx=10, pady=5)

    estilo_label("Tipo (Residente/Visitante):", 3, 0)
    tipo_var = tk.StringVar()
    tipo_var.set("Residente")

    radio_residente = tk.Radiobutton(root, text="Residente", variable=tipo_var, value="Residente",
                                     bg="#FADADD", fg="#5C246E", selectcolor="#E6A8D7", activebackground="#FADADD")
    radio_residente.grid(row=3, column=1, padx=5, pady=5, sticky="w")

    radio_visitante = tk.Radiobutton(root, text="Visitante", variable=tipo_var, value="Visitante",
                                     bg="#FADADD", fg="#5C246E", selectcolor="#E6A8D7", activebackground="#FADADD")
    radio_visitante.grid(row=3, column=2, padx=5, pady=5, sticky="w")

    label_registros = tk.Label(root, text="Registros de Vehículos", bg="#FADADD", fg="#5C246E", justify="left")
    label_registros.grid(row=5, column=0, columnspan=3, padx=10, pady=10)

    label_error = tk.Label(root, text="", bg="#FADADD", fg="#8B008B")
    label_error.grid(row=6, column=0, columnspan=3)

    button_guardar = tk.Button(root, text="Guardar", bg="#E6A8D7", fg="white", activebackground="#D291BC",
                               command=lambda: guardar_vehiculo(entry_placa, entry_marca, entry_color, tipo_var, label_error, lambda: mostrar_registro(label_registros)))
    button_guardar.grid(row=4, column=0, padx=10, pady=10)

    button_limpiar = tk.Button(root, text="Limpiar", bg="#E6A8D7", fg="white", activebackground="#D291BC",
                               command=lambda: limpiar_campos(entry_placa, entry_marca, entry_color))
    button_limpiar.grid(row=4, column=1, padx=10, pady=10)

    root.mainloop()
