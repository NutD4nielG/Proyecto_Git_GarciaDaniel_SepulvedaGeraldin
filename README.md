# MI BOLSILLO – FONDO DE EMPLEADOS UNIDOS

## 1. Descripción del proyecto

Mi Bolsillo es un programa desarrollado en Python que permite registrar y administrar gastos personales desde una terminal.

Su objetivo es facilitar el control de los gastos mediante el registro, consulta y cálculo del dinero gastado.

## 2. Integrantes del proyecto

*Estudiante A: Daniel Ricardo García Meza*
- Creación del repositorio en GitHub.
- Desarrollo del menú principal.
- Desarrollo de la función para registrar gastos.

*Estudiante B: Geraldin Natalia Mariño Sepúlveda*
- Desarrollo de la función para listar los gastos registrados.
- Desarrollo de la función para calcular y mostrar el total gastado.

## 3. Tecnologías utilizadas

- Python: lenguaje de programación utilizado para desarrollar el programa.
- Git: herramienta para controlar las versiones del proyecto.
- GitHub: plataforma para alojar y compartir el repositorio.
- Visual Studio Code: editor utilizado para escribir y ejecutar el código.

## 4. Funcionalidades del programa

El programa cuenta con un menú principal que contiene las siguientes opciones:

1. *Registrar gasto:* Permite ingresar la descripción, categoría y valor de un gasto.
2. *Listar gastos:* Muestra todos los gastos registrados.
3. *Ver total gastado:* Calcula y muestra la cantidad total de dinero gastado.
4. *Salir:* Permite finalizar la ejecución del programa.

### Validaciones

El programa verifica que el valor ingresado sea válido:
- No permite valores negativos.
- No permite ingresar cero.
- No permite ingresar letras en el campo del valor.
- Solicita nuevamente el valor cuando se presenta un error.

## 5. Organización de archivos

- main.py: contiene el menú principal y la ejecución del programa.
- registrar_gasto.py: contiene la función para registrar gastos.
- listar_gastos.py: contiene las funciones para listar los gastos y calcular el total.
- .gitignore: indica los archivos y carpetas que Git debe ignorar.
- README.md: contiene la documentación del proyecto.
- evidencias/: carpeta destinada a guardar las capturas de pantalla del desarrollo del proyecto.

## 6. Comandos de Git utilizados

| Comando | Descripción |
|---|---|
| git clone | Clona un repositorio remoto. |
| git status | Muestra el estado de los archivos. |
| git branch | Permite consultar las ramas. |
| git checkout | Permite cambiar de rama. |
| git add | Prepara los archivos para el commit. |
| git commit | Guarda los cambios en el historial. |
| git push | Envía los cambios a GitHub. |
| git pull | Descarga e integra cambios del repositorio remoto. |
| git merge | Une los cambios de diferentes ramas. |
| git revert | Revierte los cambios de un commit mediante otro commit. |

## 7. Trabajo con ramas

Durante el desarrollo se utilizaron diferentes ramas para organizar el trabajo de los integrantes:

- main: rama principal del proyecto.
- feature/registrar-gasto: desarrollo de la función para registrar gastos.
- feature/listar-total: desarrollo de las funciones para listar gastos y calcular el total.


## 8. Evidencias del proyecto

Configuración de Git en el dispositivo
![alt text](image-4.png)
---
Creación de .gitignore
![alt text](image-6.png)
---
Creación de README.md
![alt text](image-7.png)
---
Creación de repositorio local de "Initial commit" con archivos.
![alt text](image-2.png)
---
```bash
cd Proyecto_Git_GarciaDaniel_SepulvedaGeraldin
git init
git add .
git commit -m "Initial commit"
```
---
Repositorio publicado en Github
![alt text](image-1.png)
---
Agregando colaborador en repositorio remoto
![alt text](image-8.png)
---
Creación de branch
![alt text](image-5.png)
---
```powershell
git branch registrar-gasto
git status
```
---
Creación de función de feature/ registrar_gasto y su respectivo commit
![alt text](image-9.png)
---
Commit de bug fixes
![alt text](image-12.png)
---
```powershell
cd Proyecto_Git_GarciaDaniel_SepulvedaGeraldin
git add .
conventional commit
```
---
Cambio de nombre en branch en remoto
![alt text](image-13.png)
---
Ajuste de branch en repositorio local
![alt text](image-14.png)
---
Ajuste de error en branch
![alt text](image-15.png)
---
Refactor de función gasto
![alt text](image-16.png)
---
Git merge de ramas
![alt text](image-17.png)
---
```powershell
PS D:\CAMPUSLANDS\Git\NutD4nielG\Proyecto_Git_GarciaDaniel_SepulvedaGeraldin> git switch main
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
PSD:\CAMPUSLANDS\Git\NutD4nielG\Proyecto_Git_GarciaDaniel_SepulvedaGeraldin> git merge feature/registrar-gasto
Updating 714737c..ba5001c
Fast-forward
 main.py           | 10 +++++++++-
 registrar_gasto.py | 24 ++++++++++++++++++++++++
 2 files changed, 33 insertions(+), 1 deletion(-)
 create mode 100644 registrar_gasto.py
```
---
Uso de Git pull
![alt text](image-22.png)
---
```powershell
PS D:\CAMPUSLANDS\Git\NutD4nielG\Proyecto_Git_GarciaDaniel_SepulvedaGeraldin> git branch
  feature/listar-total
  feature/registrar-gasto
* main
PS D:\CAMPUSLANDS\Git\NutD4nielG\Proyecto_Git_GarciaDaniel_SepulvedaGeraldin> git pull
Updating 82b6323..ed947f3
Fast-forward
 README.md | 102 ++++++++++++++++++++++++++++++++++++++++++++++++++
 main.py   |  76 +++++++++++++++++++++++++++++++-------
 2 files changed, 163 insertions(+), 15 deletions(-)
```
## 9. Resolución de conflictos

<<<<<<< HEAD
Se realiza conflicto en la unión de las ramas: feature/registrar-gasto y feature/listar-total
![alt text](image-18.png)
---
Se selecciona "Accept current change" es el cambio que deseamos aplicar para solucionar el conflicto
![alt text](image-19.png)
---
Se realiza Git revert a versión anterior del conflicto
![alt text](image-20.png)
---
Parte 2 del Git revert
![alt text](image-21.png)
---
=======
## 9. Evidencias del proyecto

Las capturas de pantalla de los procesos realizados se encuentran organizadas en la carpeta ("...........?).

Se deben incluir las siguientes evidencias:

## Evidencias de los comandos utilizados en Git
>>>>>>> feature/listar-total

### 1. Clonación del repositorio (`git clone`)

Este comando permite copiar el repositorio remoto de GitHub en nuestro computador para trabajar en el proyecto de manera local.

![Evidencia de clonación del repositorio](<WhatsApp Image 2026-12-03 at 8.48.31 PM.jpeg>)

---

### 2. Consulta del estado del repositorio (`git status`)

Este comando permite revisar el estado del proyecto, identificar la rama actual y saber si existen archivos modificados o cambios pendientes de confirmar.

![Evidencia del comando git status](WhatsApp Image 2026-12-04 at 5.53.05 PM.jpeg>)

---

### 3. Actualización del repositorio (`git pull`)

Este comando permite descargar e integrar los cambios del repositorio remoto en nuestra rama local, manteniendo actualizado el proyecto.

![Evidencia del comando git pull](<WhatsApp Image 2026-12-04 at 10.10.11 AM.jpeg>)

---

### 4. Unión de ramas (`git merge`)

Este comando permite integrar los cambios realizados en una rama con otra, combinando el trabajo desarrollado por los integrantes del equipo.

![Evidencia del comando git merge](<WhatsApp Image 2026-12-05 at 8.37.11 AM.jpeg>)

---

### 5. Consulta y administración de ramas (`git branch`)

Este comando permite visualizar las ramas existentes en el repositorio y reconocer en cuál estamos trabajando. Las ramas permiten desarrollar diferentes funcionalidades sin modificar directamente la rama principal `main`.

![Evidencia del comando git branch](<WhatsApp Image 2026-12-05 at 8.21.33 AM.jpeg>)

---
## 10. Enlace del repositorio

[Proyecto_Git_GarciaDaniel_SepulvedaGeraldin](https://github.com/NutD4nielG/Proyecto_Git_GarciaDaniel_SepulvedaGeraldin.git)

## 11. Conclusión

El desarrollo de Mi Bolsillo permitió poner en práctica los conocimientos de Python, el manejo de funciones, las validaciones de datos y el trabajo colaborativo mediante Git y GitHub.

Además, se fortaleció el trabajo en equipo, la organización del código y el control de versiones durante el desarrollo del proyecto.