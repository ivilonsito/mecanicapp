import tkinter as tk
from tkinter import messagebox

piezas = []

def agregar_pieza():
    nombre = entrada_nombre.get().strip()
    peso = entrada_peso.get().strip()
    categoria = categoria_var.get()

    if not nombre or not peso:
        messagebox.showwarning("Error", "Complete todos los campos")
        return
    
    try:
        peso = float(peso)
        if peso <= 0:
            messagebox.showwarning("Error", "El peso debe ser positivo")
            return
    except ValueError:
        messagebox.showwarning("Error", "Peso inválido")
        return

    piezas.append({
        "nombre": nombre,
        "peso": peso,
        "categoria": categoria
    })

    actualizar_lista()
    actualizar_estadisticas()

    entrada_nombre.delete(0, tk.END)
    entrada_peso.delete(0, tk.END)
    
    messagebox.showinfo("Éxito", f"Pieza '{nombre}' agregada")

def actualizar_lista():
    lista_piezas.delete(0, tk.END)
    
    for pieza in piezas:
        texto = f"{pieza['nombre']} - {pieza['peso']} kg - {pieza['categoria']}"
        lista_piezas.insert(tk.END, texto)

        if pieza['categoria'] == "Motor":
            lista_piezas.itemconfig(tk.END, fg="#e74c3c")
        elif pieza['categoria'] == "Transmisión":
            lista_piezas.itemconfig(tk.END, fg="#3498db")
        else:
            lista_piezas.itemconfig(tk.END, fg="#2ecc71")

def actualizar_estadisticas():
    total = len(piezas)
    etiqueta_total.config(text=f"Total de piezas: {total}")

def filtrar_piezas():
    categoria_filtro = filtro_var.get()
    lista_piezas.delete(0, tk.END)
    
    for pieza in piezas:
        if categoria_filtro == "Todas" or pieza['categoria'] == categoria_filtro:
            texto = f"{pieza['nombre']} - {pieza['peso']} kg - {pieza['categoria']}"
            lista_piezas.insert(tk.END, texto)

            if pieza['categoria'] == "Motor":
                lista_piezas.itemconfig(tk.END, fg="#e74c3c")
            elif pieza['categoria'] == "Transmisión":
                lista_piezas.itemconfig(tk.END, fg="#3498db")
            else:
                lista_piezas.itemconfig(tk.END, fg="#2ecc71")

def limpiar_todo():
    if piezas:
        if messagebox.askyesno("Confirmar", "¿Eliminar todas las piezas?"):
            piezas.clear()
            actualizar_lista()
            actualizar_estadisticas()


ventana = tk.Tk()
ventana.title("CONTROL DE PIEZAS")
ventana.geometry("500x580")  
ventana.configure(bg="#f0f0f0")

categoria_var = tk.StringVar(value="Motor")
filtro_var = tk.StringVar(value="Todas")


tk.Label(ventana, text="CONTROL DE PIEZAS", 
        font=("Arial", 14, "bold"),  
        bg="#f0f0f0", fg="#2c3e50").pack(pady=5)  


frame_agregar = tk.LabelFrame(ventana, text="Agregar Pieza", 
        font=("Arial", 10, "bold"),  
        bg="white", padx=8, pady=8)  
frame_agregar.pack(padx=15, pady=5, fill="x")  


tk.Label(frame_agregar, text="Nombre:", bg="white", 
        font=("Arial", 9)).grid(row=0, column=0, padx=3, pady=2, sticky="e")
entrada_nombre = tk.Entry(frame_agregar, width=25)  
entrada_nombre.grid(row=0, column=1, padx=3, pady=2)


tk.Label(frame_agregar, text="Peso (kg):", bg="white", 
        font=("Arial", 9)).grid(row=1, column=0, padx=3, pady=2, sticky="e")
entrada_peso = tk.Entry(frame_agregar, width=25)
entrada_peso.grid(row=1, column=1, padx=3, pady=2)


tk.Label(frame_agregar, text="Categoría:", bg="white", 
        font=("Arial", 9)).grid(row=2, column=0, padx=3, pady=2, sticky="e")
frame_cat = tk.Frame(frame_agregar, bg="white")
frame_cat.grid(row=2, column=1, padx=3, pady=2, sticky="w")

tk.Radiobutton(frame_cat, text="Motor", variable=categoria_var, value="Motor", 
               bg="white", font=("Arial", 8)).pack(side="left", padx=3)
tk.Radiobutton(frame_cat, text="Transmisión", variable=categoria_var, value="Transmisión", 
               bg="white", font=("Arial", 8)).pack(side="left", padx=3)
tk.Radiobutton(frame_cat, text="Suspensión", variable=categoria_var, value="Suspensión", 
               bg="white", font=("Arial", 8)).pack(side="left", padx=3)


tk.Button(frame_agregar, text="AGREGAR", command=agregar_pieza,
          bg="#27ae60", fg="white", font=("Arial", 9, "bold"),
          padx=15, pady=2).grid(row=3, column=0, columnspan=2, pady=5)


frame_filtro = tk.LabelFrame(ventana, text="Filtrar por Categoría", 
                           font=("Arial", 10, "bold"),
                           bg="white", padx=8, pady=5)
frame_filtro.pack(padx=15, pady=5, fill="x")

tk.Radiobutton(frame_filtro, text="Todas", variable=filtro_var, value="Todas",
               command=filtrar_piezas, bg="white", 
               font=("Arial", 8)).pack(side="left", padx=5)
tk.Radiobutton(frame_filtro, text="Motor", variable=filtro_var, value="Motor",
               command=filtrar_piezas, bg="white", 
               font=("Arial", 8)).pack(side="left", padx=5)
tk.Radiobutton(frame_filtro, text="Transmisión", variable=filtro_var, value="Transmisión",
               command=filtrar_piezas, bg="white", 
               font=("Arial", 8)).pack(side="left", padx=5)
tk.Radiobutton(frame_filtro, text="Suspensión", variable=filtro_var, value="Suspensión",
               command=filtrar_piezas, bg="white", 
               font=("Arial", 8)).pack(side="left", padx=5)


tk.Label(ventana, text="Piezas Registradas", 
         font=("Arial", 10, "bold"),  
         bg="#f0f0f0").pack(pady=(5,0))

frame_lista = tk.Frame(ventana)
frame_lista.pack(padx=15, pady=5, fill="both", expand=True)

scrollbar = tk.Scrollbar(frame_lista)
scrollbar.pack(side="right", fill="y")

lista_piezas = tk.Listbox(frame_lista, yscrollcommand=scrollbar.set,
                         font=("Arial", 9), height=8, 
                         selectbackground="#3498db")
lista_piezas.pack(fill="both", expand=True)
scrollbar.config(command=lista_piezas.yview)


frame_estado = tk.Frame(ventana, bg="#f0f0f0")
frame_estado.pack(pady=2)

etiqueta_total = tk.Label(frame_estado, text="Total de piezas: 0",
                         font=("Arial", 10, "bold"),  
                         bg="#f0f0f0", fg="#2c3e50")
etiqueta_total.pack()


frame_botones = tk.Frame(ventana, bg="#f0f0f0")
frame_botones.pack(pady=8)

tk.Button(frame_botones, text="Limpiar Todo", command=limpiar_todo,
          bg="#e74c3c", fg="white", padx=12, pady=2,
          font=("Arial", 9, "bold")).pack(side="left", padx=8)

tk.Button(frame_botones, text="Salir", command=ventana.quit,
          bg="#7f8c8d", fg="white", padx=12, pady=2,
          font=("Arial", 9)).pack(side="left", padx=8)

ventana.mainloop()