import { Game } from "./game.js";


const scene =
new THREE.Scene();



scene.background =
new THREE.Color(
0x222222
);



const camera =
new THREE.PerspectiveCamera(
75,
window.innerWidth/window.innerHeight,
0.1,
1000
);



const renderer =
new THREE.WebGLRenderer();



renderer.setSize(
window.innerWidth,
window.innerHeight
);



document.body.appendChild(
renderer.domElement
);



const light =
new THREE.DirectionalLight(
0xffffff,
1
);


scene.add(light);



const game =
new Game(scene);



let clock =
new THREE.Clock();



function animate(){


requestAnimationFrame(
animate
);


let delta =
clock.getDelta();



game.update(delta);



camera.position.x =
game.player.mesh.position.x;


camera.position.z =
game.player.mesh.position.z + 10;


camera.lookAt(
game.player.mesh.position
);



renderer.render(
scene,
camera
);



}



animate();