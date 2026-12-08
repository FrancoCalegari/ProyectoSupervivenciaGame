export class HUD {


constructor(player){

this.element =
document.createElement("div");

this.element.style.position="fixed";
this.element.style.top="20px";
this.element.style.left="20px";
this.element.style.color="white";
this.element.style.fontSize="24px";

document.body.appendChild(this.element);


this.player=player;

}



update(){

this.element.innerHTML =
"❤️ Vida: "+
this.player.health;

}

}