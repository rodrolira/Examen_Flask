from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/')
def menu():
    return render_template('menu.html')


@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    if request.method == 'POST':
        # Obtener datos del formulario
        nombre = request.form['nombre']
        edad = int(request.form['edad'])
        cantidad = int(request.form['cantidad'])

        # Precio unitario y total sin descuento
        precio_tarro = 9000
        total_sin_descuento = cantidad * precio_tarro

        # Determinar porcentaje de descuento según la edad
        if edad < 18:
            porcentaje_descuento = 0
        elif 18 <= edad <= 30:
            porcentaje_descuento = 0.15
        else:  # edad > 30
            porcentaje_descuento = 0.25

        # Calcular descuento y total a pagar
        descuento = total_sin_descuento * porcentaje_descuento
        total_a_pagar = total_sin_descuento - descuento

        # Enviar resultados a la plantilla
        return render_template('ejercicio1.html',
                               nombre=nombre,
                               edad=edad,
                               cantidad=cantidad,
                               total_sin_descuento=total_sin_descuento,
                               descuento=round(descuento, 1),
                               total_a_pagar=round(total_a_pagar, 1))

    # Si es GET, mostrar formulario vacío
    return render_template('ejercicio1.html')


@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    if request.method == 'POST':
        # Obtener datos del formulario
        usuario = request.form['usuario']
        contrasena = request.form['contrasena']

        # Diccionario de usuarios registrados
        usuarios = {
            'juan': {'contrasena': 'admin', 'rol': 'Administrador'},
            'pepe': {'contrasena': 'user', 'rol': 'Usuario'}
        }

        # Verificar credenciales
        if usuario in usuarios and usuarios[usuario]['contrasena'] == contrasena:
            rol = usuarios[usuario]['rol']
            mensaje = f"Bienvenido {rol} {usuario}"
            return render_template('ejercicio2.html', mensaje=mensaje, exito=True)
        else:
            mensaje = "Usuario o contraseña incorrectos"
            return render_template('ejercicio2.html', mensaje=mensaje, exito=False)

    # Si es GET, mostrar formulario vacío
    return render_template('ejercicio2.html')


if __name__ == '__main__':
    app.run(debug=True)