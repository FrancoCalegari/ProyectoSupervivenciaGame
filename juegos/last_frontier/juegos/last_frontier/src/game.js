import { Player } from "./player.js";
import { Zombie } from "./zombie.js";
import { HUD } from "./hud.js";


export class Game{


constructor(scene){


this.scene=scene;


this.player =
new Player(scene);


this.zombie =
new Zombie(scene,this.player);



this.hud =
new HUD();



}



update(delta){


this.player.update(delta);


this.zombie.update(delta);


this.hud.update(
this.player,
this.zombie
);



}



}