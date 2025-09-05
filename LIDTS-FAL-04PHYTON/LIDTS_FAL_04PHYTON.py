
import tkinter as tk
from tkinter import END, messagebox
###Definición de funciones
def limpiar_Campos():
    tbNombre.delete(o,tk.END)
    tbApellidos.delete(0,tk.END)
    tbEdad.delete(0,tk.END)
    tbEstatura.delete(0,tk.End)
    tbTelefono.delete(0,tk.END)
    var_genero.set(0)
def borrar_fun():
    limpiar_campos()
def guardar_valores():
    nombres = tbNombre.get()
    apelliddos = tbApellido.get()
    edad = tbEdad.get()
    estatura = tbEstatura.get()
    telefono = tbTelefono.get()
    ### Genero de radiobuttons
    genero =""
    if var_genero.get()==1:
        genero = "Hombre"
    elif var_genero.get()==2:
        genero = "Mujer"
    ###Generar la cadena de caracteres
    datos = "Nombres: " + nombres + "\n" + "Apellidos: "+apelliddos + "\n"+"Edad: "+edad+"anos\n"+"Estatura: "+ estatura +"\n "+ "Telefonos: "+ telefono
    ###Guardar los datos en el archivo TXT
    with open("302024Datos.txt","a") as archivo: 
        archivo.write(datos+"\n\n")
    ###Mostrar Mensaje de confirmación
    messagebox.showinfo("Informacion","datos guardados con exito: \n\n"+datos)
    tbNombre.delete(0,tk.END)
    tbApellidos.Delete(0,tk.END)
    tbEdad.delete(0,tk.END)
    tbEstatura.delete(0,tk.END)
    tbTelefono.delete(0,tk.END)
    var_genero.set(0)
###creación de Ventana
ventana = tk.Tk()
ventana.geometry("520x500")
ventana.title("Formulario v 0.1")
#crear variable para radiobutton
var_genero = tk.IntVar()
###creación de etiquetas y campos de entrada
lbNombre = tk.Label(ventana,text = "Nombre:  ")
lbNombre.pack()
tbNombre = tk.Entry()
tbNombre.pack()
lbApellido = tk.Label(ventana,text = "Apellido: ")
lbApellido.pack()
tbApellidos = tk.Entry()
tbApellidos.pack
lbTelefono = tk.Label(ventana,text = "Telefono: ")
lbTelefono.pack()
tbTelefono = tk.Entry()
tbTelefono.pack()
lbEdad = tk.Label(ventana,text= "Edad")
lbEdad.pack()
tbEdad = tk.Entry()
tbEdad.pack()
lbEstatura = tk.Label(ventana,text="Estatura" )
lbEstatura.pack()
tbEstatura = tk.Entry()
tbEstatura.pack()
lbGenero = tk.Label(ventana,text = "Genero")
lbGenero.pack()
rbHombre=tk.Radiobutton(ventana, text = "Hombre", variable = var_genero,value = 1)
rbHombre.pack()
rbMujer = tk.Radiobutton(ventana,text = "Mujer", variable=var_genero,value= 2)
rbMujer.pack()
###Creación de botones
btnBorrar = tk.Button(ventana,text= "Borrar Valores", command=borrar_fun)
btnBorrar.pack()
btnGuardar= tk.Button(ventana,text= "Guardar Valores", command=guardar_valores)
btnGuardar.pack()
###
ventana.mainloop()