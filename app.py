from flask import Flask, jsonify, request
from flask_cors import CORS
import pymysql


app = Flask(__name__)
CORS(app)

def conexion():
    return pymysql.connect(host='localhost',user='root',passwd='290307', db='champions', port=3306, cursorclass=pymysql.cursors.DictCursor)

@app.route('/jugadores', methods = ['GET'])
def consulta():
    try:
        with conexion() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT id_jugador,jugador.nombre as nombre_jugador,equipo.nombre as nombre_equipo FROM jugador JOIN equipo ON jugador.id_equipo = equipo.id_equipo")
        jugadores = cur.fetchall()
        if jugadores:
            return jsonify({'Jugadores':jugadores, 'Mensaje': 'Lista de jugadores'})
        else:
            return jsonify({'Mensaje': 'No hay jugadores encontrados'})
    except Exception as err:
        print(err)
        return jsonify({'Mensaje': 'Errorn en la base de datos'})

@app.route('/jugadores/<int:id>')
def consulta_individual(id):
    try:
        with conexion() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT id_jugador,jugador.nombre as nombre_jugador,equipo.nombre as nombre_equipo FROM jugador JOIN equipo ON jugador.id_equipo = equipo.id_equipo WHERE id_jugador = %s",(id))
        jugadores = cur.fetchone()
        if jugadores:
            return jsonify({'Jugadores':jugadores, 'Mensaje': 'Jugador consultado'})
        else:
            return jsonify({'Mensaje': 'No se encontro el jugador'})
    except Exception as err:
        print(err)
        return jsonify({'Mensaje': 'Errorn en la base de datos'})

@app.route('/jugadores', methods = ['POST'])
def registrar():
    try:
        data = request.get_json()
        nombre = data["nombre"]
        id_equipo = data["id_equipo"]
        
        with conexion() as conn:
            with conn.cursor() as cur:
                cur.execute("INSERT INTO jugador VALUES(null,%s,%s)",(nombre,id_equipo))
                conn.commit()
        return jsonify({'Mensaje': 'Jugador Agregado'})
    except Exception as err:
        print(err)
        return jsonify({'Mensaje': 'Errorn en la base de datos'})


@app.route('/jugadores/<int:id>', methods = ['PUT'])
def actualizar(id):
    try:
        data = request.get_json()
        nombre = data["nombre"]
        id_equipo = data["id_equipo"]
        
        with conexion() as conn:
            with conn.cursor() as cur:
                cur.execute("UPDATE jugador SET nombre = %s, id_equipo = %s WHERE id_jugador = %s",(nombre,id_equipo,id))
                conn.commit()
        
        return jsonify({'Mensaje': 'Jugador Actualizado'})
        
    except Exception as err:
        print(err)
        return jsonify({'Mensaje': 'Errorn en la base de datos'})


@app.route('/jugadores/<int:id>', methods = ['DELETE'])
def eliminar(id):
    try:
        with conexion() as conn:
            with conn.cursor() as cur:
                cur.execute("DELETE FROM jugador WHERE id_jugador = %s",(id))
                conn.commit()
        return jsonify({'Mensaje': 'Jugador Eliminado'})
        
    except Exception as err:
        print(err)
        return jsonify({'Mensaje': 'Errorn en la base de datos'})

@app.route('/equipos')
def consultar_equipos():
    try:
        with conexion() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT id_equipo, nombre FROM equipo")
        info = cur.fetchall()
        if info:
            return jsonify(info)
        else:
            return jsonify({'Mensaje': 'No hay equipos registrados'})
    except Exception as err:
        print(err)
        return jsonify({'Mensaje': 'Errorn en la base de datos'})

if __name__ == "__main__":
    app.run(debug=True)