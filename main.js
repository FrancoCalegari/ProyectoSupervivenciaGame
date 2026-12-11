import * as THREE from "https://cdn.jsdelivr.net/npm/three@0.187.0/build/three.module.js";

import { Engine } from "./engine.js";
import { Game } from "./game.js";


console.log("🚀 Iniciando Last Frontier Build 0.1.2");


// Crear motor

const engine = new Engine();


// Crear juego

const game = new Game(engine);


// Iniciar mundo

game.init();


// Estado inicial

console.log("🌎 Mundo cargado");

console.log("🧍 Jugador creado");

console.log("🧟 Zombie IA activa");

console.log("❤️ HUD conectado");



// Animación principal

function loop(){

    requestAnimationFrame(loop);


    game.update();


    engine.render();

}


loop();