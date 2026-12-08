import {Player} from "./player.js";
import {Zombie} from "./zombie.js";
import {HUD} from "./hud.js";


export class Game{


constructor(scene){


this.player =
new Player(scene);


this.zombie =
new Zombie(scene);



this.keys={};


window.addEventListener(
"keydown",
(e)=>{
this.keys[e.key.toLowerCase()]=true;
});


window.addEventListener(
"keyup",
(e)=>{
this.keys[e.key.toLowerCase()]=false;
});


this.hud =
new HUD(this.player);

}



update(){


this.player.update(this.keys);

this.zombie.update(
this.player
);


this.hud.update();


}


}