import * as THREE from "https://cdn.jsdelivr.net/npm/three@0.187.0/build/three.module.js";

import { Engine } from "./engine.js";
import { Game } from "./game.js";


console.log("🚀 Iniciando Last Frontier...");


// Verificación de Three.js
console.log(
    "Three.js versión cargada:",
    THREE.REVISION
);


// Crear motor
const engine = new Engine();


// Crear juego
const game = new Game(engine);


// Iniciar mundo
if (game.start) {
    game.start();
}


// Loop principal
function animate(){

    requestAnimationFrame(animate);


    if(game.update){
        game.update();
    }


    if(engine.render){
        engine.render();
    }

}


animate();


console.log("🌎 Last Frontier iniciado correctamente");