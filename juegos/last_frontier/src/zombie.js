import * as THREE from "https://cdn.jsdelivr.net/npm/three@0.187.0/build/three.module.js";
import { CONFIG } from "./config.js";


export class Zombie {


    constructor(scene, player) {


        this.player = player;


        this.mesh = new THREE.Mesh(

            new THREE.BoxGeometry(
                1,
                2,
                1
            ),

            new THREE.MeshStandardMaterial({
                color: 0xff0000
            })

        );


        this.mesh.position.set(
            10,
            1,
            10
        );


        scene.add(this.mesh);


        this.speed = CONFIG.zombieSpeed;

        this.attackCooldown = 0;


        console.log("🧟 Zombie creado");


    }



    update(delta) {


        const distance =
        this.mesh.position.distanceTo(
            this.player.mesh.position
        );


        if(distance < CONFIG.zombieDetectionDistance){


            const direction =
            new THREE.Vector3()
            .subVectors(
                this.player.mesh.position,
                this.mesh.position
            )
            .normalize();



            this.mesh.position.x +=
            direction.x *
            this.speed *
            delta;


            this.mesh.position.z +=
            direction.z *
            this.speed *
            delta;


        }



        if(distance < CONFIG.zombieAttackDistance){


            this.attackCooldown -= delta;


            if(this.attackCooldown <= 0){


                this.player.takeDamage(
                    CONFIG.zombieDamage
                );


                this.attackCooldown = 1;


            }


        }


    }


}