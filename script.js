const URL_BASE = "http://127.0.0.1:5000";

function mostrar(jugadores){
    let info = "";
    jugadores.Jugadores.forEach(i => {
        info += `
            <tr>
                <td>${i.id_jugador}</td>
                <td>${i.nombre_jugador}</td>
                <td>${i.nombre_equipo}</td>
                <td>
                    <button type="button" onclick="location.href = 'actualizar.html?id=${i.id_jugador}'">Actualizar</button>
                    <button type="button" onclick="eliminar(${i.id_jugador})" )>Eliminar</button>
                </td>
            </tr>
        `;
    });
    document.getElementById('jugadores').innerHTML = info;
}

async function consulta_jugadores() {
    try{
        const promesa = await fetch(`${URL_BASE}/jugadores`, {method : 'GET'});
        const response = await promesa.json();
        console.log(response)
        mostrar(response)
    }catch(error){
        console.error(error)
    }
}

async function consulta_indi(id) {
    try{
        const promesa = await fetch(`${URL_BASE}/jugadores/${id}`, {method : 'GET'});
        const response = await promesa.json();
        console.log(response)
        
        document.getElementById('nombre_jugador').value = response.Jugadores.nombre_jugador;
        document.getElementById('id_equipo').value = response.Jugadores.nombre_equipo;
        return response
        
    }catch(error){
        console.error(error)
    }
}

async function agregar(){
    try {
        const nombre_valor = document.getElementById('nombre_jugador').value;
        const id_equipo_valor = document.getElementById('id_equipo').value;

        const jugador = {
            "nombre": nombre_valor,
            "id_equipo": id_equipo_valor
        }

        const promesa = await fetch(`${URL_BASE}/jugadores`, {
            method : 'POST',
            body: JSON.stringify(jugador),
            headers: {
                "Content-type" : "application/json"
            }
        });

        const response = await promesa.json()
        console.log(response)
        if (response.Mensaje == 'Jugador Agregado') {
            Swal.fire({
            title: "Mensaje",
            text: `${response.Mensaje}`,
            icon: "success"
            });
        }
        
        return response

    } catch (error) {
        console.error(error)
    }
}

async function actualizar(id){
    try {
        const nombre_valor = document.getElementById('nombre_jugador').value;
        const id_equipo_valor = document.getElementById('id_equipo').value;

        const jugador = {
            "nombre": nombre_valor,
            "id_equipo": id_equipo_valor
        }

        const promesa = await fetch(`${URL_BASE}/jugadores/${id}`, {
            method : 'PUT',
            body: JSON.stringify(jugador),
            headers: {
                "Content-type" : "application/json"
            }
        });

        const response = await promesa.json()
        console.log(response)
        if (response.Mensaje == 'Jugador Actualizado') {
            Swal.fire({
            title: "Mensaje",
            text: `${response.Mensaje}`,
            icon: "success"
            });
        }
        
        return response

    } catch (error) {
        console.error(error)
    }
}

async function eliminar(id){
    try {
        const promesa = await fetch(`${URL_BASE}/jugadores/${id}`, {method : 'DELETE',});
        const response = await promesa.json()
        location.reload()
        return response

    } catch (error) {
        console.error(error)
    }
}