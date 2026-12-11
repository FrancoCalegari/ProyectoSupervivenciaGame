import * as THREE from "https://cdn.jsdelivr.net/npm/three@0.187.0/build/three.module.js";
import { CONFIG } from "./config.js";

export class Player {

    constructor(scene) {

        this.scene = scene;

        this.speed = CONFIG.playerSpeed;
        this.life = CONFIG.playerLife;

        this.keys = {};

        // Modelo del jugador
        this.mesh = new THREE.Mesh(

            new THREE.BoxGeometry(1, 2, 1),

            new THREE.MeshStandardMaterial({
                color: 0x00ff00
            })

        );

        this.mesh.position.set(0, 1, 0);

        this.scene.add(this.mesh);

        // Controles
        window.addEventListener("keydown", (e) => {

            this.keys[e.key.toLowerCase()] = true;

        });

        window.addEventListener("keyup", (e) => {

            this.keys[e.key.toLowerCase()] = false;

        });

        console.log("👤 Jugador creado");

    }

    update(delta) {

        const move = new THREE.Vector3();

        if (this.keys["w"]) move.z -= 1;
        if (this.keys["s"]) move.z += 1;
        if (this.keys["a"]) move.x -= 1;
        if (this.keys["d"]) move.x += 1;

        if (move.length() > 0) {

            move.normalize();

            this.mesh.position.x += move.x * this.speed * delta;
            this.mesh.position.z += move.z * this.speed * delta;

        }

    }

    takeDamage(amount) {

        this.life -= amount;

        if (this.life < 0) {

            this.life = 0;

        }

        console.log("❤️ Vida:", this.life);

    }

    heal(amount) {

        this.life += amount;

        if (this.life > CONFIG.playerLife) {

            this.life = CONFIG.playerLife;

        }

    }

    getPosition() {

        return this.mesh.position;

    }

}