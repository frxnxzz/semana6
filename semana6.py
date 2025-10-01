import tkinter as tk
from tkinter import messagebox
from datetime import datetime

class Vehiculo:
    def __init__(self, placa, marca, color, tipo, hora_ingreso):
        self.placa = placa
        self.marca = marca
        self.color = color
        self.tipo = tipo
        self.hora_ingreso = hora_ingreso

    def obtener_datos(self):
        return f"Placa: {self.placa}, Marca: {self.marca}, Color: {self.color}, Tipo: {self.tipo}, Hora de ingreso: {self.hora_ingreso}"

class SistemaRegistroVehiculos:
    def __init__(self, master):
        self.master = master
        self.master.title("Sistema de Registro de Vehículos")
        
        self.registros = []
        
        self.placa_label = tk.Label(master, text="Placa:")
        self.placa_label.grid(row=0, column=0)
        self.placa_entry = tk.Entry(master)
        self.placa_entry.grid(row=0, column=1)

        self.marca_label = tk.Label(master, text="Marca:")
        self.marca_label.grid(row=1, column=0)
        self.marca_entry = tk.Entry(master)
        self.marca_entry.grid(row=1, column=1)

        self.color_label = tk.Label(master, text="Color:")
        self.color_label.grid(row=2, column=0)
        self.color_entry = tk.Entry(master)
        self.color_entry.grid(row=2, column=1)

        self.tipo_label = tk.Label(master, text="Tipo (Residente/Visitante):")
        self.tipo_label.grid(row=3, column=0)
        self.tipo_entry = tk.Entry(master)
        self.tipo_entry.grid(row=3, column=1)

        self.guardar_button = tk.Button(master, text="Guardar", command=self.guardar_vehiculo)
        self.guardar_button.grid(row=4, column=0, columnspan=2)

        self.limpiar_button = tk.Button(master, text="Limpiar campos", command=self.limpiar_campos)
        self.limpiar_button.grid(row=5, column=0, columnspan=2)

        self.mostrar_button = tk.Button(master, text="Mostrar registros", command=self.mostrar_registros)
        self.mostrar_button.grid(row=6, column=0, columnspan=2)

        self.registro_label = tk.Label(master, text="", justify="left")
        self.registro_label.grid(row=7, column=0, columnspan=2)

    def guardar_vehiculo(self):
        placa = self.placa_entry.get()
        marca = self.marca_entry.get()
        color = self.color_entry.get()
        tipo = self.tipo_entry.get()
        hora_ingreso = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        if not placa or not marca or not color or not tipo:
            messagebox.showerror("Error", "Todos los campos deben ser llenados.")
            return

        vehiculo = Vehiculo(placa, marca, color, tipo, hora_ingreso)
        self.registros.append(vehiculo)
        self.limpiar_campos()
        messagebox.showinfo("Éxito", "Vehículo registrado correctamente.")

    def limpiar_campos(self):
        self.placa_entry.delete(0, tk.END)
        self.marca_entry.delete(0, tk.END)
        self.color_entry.delete(0, tk.END)
        self.tipo_entry.delete(0, tk.END)

    def mostrar_registros(self):
        registros_texto = "\n".join([vehiculo.obtener_datos() for vehiculo in self.registros])
        self.registro_label.config(text=registros_texto)

if __name__ == "__main__":
    root = tk.Tk()
    sistema = SistemaRegistroVehiculos(root)
    root.mainloop()
