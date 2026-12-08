import { CONFIG } from "./config.js";


export class Player {


    constructor(scene){

        this.mesh = new THREE.Mesh(
            new THREE.BoxGeometry(1,2,1),
            new THREE.MeshStandardMaterial({
                color:0x00ff00
            })
        );


        scene.add(this.mesh);


        this.speed = CONFIG.playerSpeed;

        this.life = CONFIG.playerLife;


        this.keys = {};

        window.addEventListener(
            "keydown",
            e=> this.keys[e.key.toLowerCase()] = true
        );


        window.addEventListener(
            "keyup",
            e=> this.keys[e.key.toLowerCase()] = false
        );

    }



    update(delta){


        let move = new THREE.Vector3();


        if(this.keys["w"])
            move.z -= 1;

        if(this.keys["s"])
            move.z += 1;

        if(this.keys["a"])
            move.x -= 1;

        if(this.keys["d"])
            move.x += 1;



        move.normalize();


        this.mesh.position.x += move.x * this.speed * delta;

        this.mesh.position.z += move.z * this.speed * delta;


    }



    takeDamage(amount){


        this.life -= amount;


        if(this.life < 0)
            this.life = 0;


    }


}