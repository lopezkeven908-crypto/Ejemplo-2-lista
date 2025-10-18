
import tkinter as tk
from tkinter import messagebox
def agregar_tarea():
    tarea = entrada.get()
    if tarea:
        listbox.insert(tk.END, tarea)
        entrada.delete(0, tk.END)
    else:
        messagebox.showwarning("Advertencia","escribe una tarea antes de agregar")

def eliminar_tarea():
    seleccion = listbox.curselection()
    if seleccion:
        listbox.delete(seleccion)
    else:
        messagebox.showwarning("Advertencia","Selecciona una tareapara eliminar")    

def mostar_tarea():
    seleccion = listbox.curselection()
    if seleccion:
        tarea = listbox.get(seleccion)
        messagebox.showinfo("Tarea seleccionada", tarea)
    else:
        messagebox.showinfo("Informacion", "No hay tarea seleccionada")
ventana = tk.Tk()
ventana.title("Lista de Tareas")
ventana.geometry("400x300") 
# entry para escribir una tarea
entrada = tk.Entry(ventana, width=30)
entrada.pack(pady=10)
#Botones
boton_agregar = tk.Button(ventana, text="Agerar tarea", command=agregar_tarea)
boton_agregar.pack()
boton_eliminar = tk.Button(ventana, text="Eliminar tarea", command=eliminar_tarea)
boton_eliminar.pack()                
boton_mostrar = tk.Button(ventana, text="Mostrar tarea seleccionada", command=mostar_tarea)
boton_mostrar.pack()
#listabox
listbox = tk.Listbox(ventana, width=40, height=10, bg="#000000",fg="#ffffff")
listbox.pack(pady=10)

#Iniciar el loo`de la interfaz
ventana.mainloop()

