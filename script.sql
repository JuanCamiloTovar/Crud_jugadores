CREATE DATABASE champions;

USE champions;

CREATE TABLE equipo(
id_equipo INT AUTO_INCREMENT PRIMARY KEY,
nombre VARCHAR(40) NOT NULL,
cuidad VARCHAR(40) NOT NULL
);

CREATE TABLE jugador(
id_jugador INT AUTO_INCREMENT PRIMARY KEY,
nombre VARCHAR(40) NOT NULL,
id_equipo INT NOT NULL,

FOREIGN KEY (id_equipo) REFERENCES equipo(id_equipo)
);

DESCRIBE equipo;
DESCRIBE jugador;

INSERT INTO equipo VALUES(NULL,'Real Madrid', 'España');
INSERT INTO jugador VALUES(NULL,'Esteban Romero', 1);

SELECT * FROM jugador;

SELECT id_jugador,jugador.nombre as nombre_jugador,equipo.nombre as nombre_equipo FROM jugador JOIN equipo ON jugador.id_equipo = equipo.id_equipo;