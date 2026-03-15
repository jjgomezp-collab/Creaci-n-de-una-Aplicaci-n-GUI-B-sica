import tkinter as tk

ventana = tk.Tk()
ventana.title("Aplicación GUI Básica")
ventana.geometry("400x300")

etiqueta = tk.Label(ventana, text="Ingrese un dato:")
etiqueta.pack(pady=5)

entrada = tk.Entry(ventana, width=30)
entrada.pack(pady=5)

lista = tk.Listbox(ventana, width=40, height=10)
lista.pack(pady=10)

def agregar():
    dato = entrada.get()
    if dato != "":
        lista.insert(tk.END, dato)
        entrada.delete(0, tk.END)

def limpiar():
    lista.delete(0, tk.END)

boton_agregar = tk.Button(ventana, text="Agregar", command=agregar)
boton_agregar.pack(pady=5)

boton_limpiar = tk.Button(ventana, text="Limpiar", command=limpiar)
boton_limpiar.pack(pady=5)

ventana.mainloop()