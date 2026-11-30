import { Engine } from "./engine.js";

import { Game } from "./game.js";





console.log(

    "🚀 Iniciando Last Frontier..."

);






const engine =

new Engine();






const game =

new Game(

    engine

);






game.start();






const loading =

document.getElementById(

    "loading"

);




if(loading){


    loading.remove();


}