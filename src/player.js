import { CONFIG } from "./config.js";

export class Player {

    constructor(scene) {
        this.health = CONFIG.playerHealth;

        this.mesh = new THREE.Mesh(
            new THREE.BoxGeometry(1,2,1),
            new THREE.MeshBasicMaterial({
                color: 0x00ff00
            })
        );

        this.mesh.position.set(0,1,0);
        scene.add(this.mesh);

        this.velocity = {
            x:0,
            z:0
        };
    }


    update(keys){

        this.velocity.x = 0;
        this.velocity.z = 0;


        if(keys["w"])
            this.velocity.z = -CONFIG.playerSpeed;

        if(keys["s"])
            this.velocity.z = CONFIG.playerSpeed;

        if(keys["a"])
            this.velocity.x = -CONFIG.playerSpeed;

        if(keys["d"])
            this.velocity.x = CONFIG.playerSpeed;


        this.mesh.position.x += this.velocity.x;
        this.mesh.position.z += this.velocity.z;
    }


    takeDamage(amount){

        this.health -= amount;

        if(this.health < 0)
            this.health = 0;

        console.log("Vida:",this.health);
    }
}