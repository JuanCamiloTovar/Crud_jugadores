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
                    <button type="button">Actualizar</button>
                    <button type="button">Eliminar</button>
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

