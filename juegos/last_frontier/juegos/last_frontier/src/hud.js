export class HUD{


constructor(){


this.element=document.createElement("div");


this.element.style.position="absolute";

this.element.style.top="20px";

this.element.style.left="20px";

this.element.style.color="white";

this.element.style.fontSize="24px";


document.body.appendChild(
this.element
);



}



update(player,zombie){



let distance =
player.mesh.position.distanceTo(
zombie.mesh.position
);



let state="Seguro";


if(distance<15)
state="⚠ Zombi detectado";


if(distance<2)
state="🧟 Ataque";


this.element.innerHTML =

`
❤️ Vida: ${player.life}/100
<br>
${state}
`;



}



}