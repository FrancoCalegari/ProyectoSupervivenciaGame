import {Game} from "./game.js";


const scene =
new THREE.Scene();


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



camera.position.set(
0,
5,
8
);



const light =
new THREE.AmbientLight(
0xffffff
);


scene.add(light);



const game =
new Game(scene);



function loop(){


requestAnimationFrame(loop);


game.update();


camera.lookAt(
game.player.mesh.position
);


renderer.render(
scene,
camera
);

}


loop();