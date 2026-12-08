import {CONFIG} from "./config.js";


export class Zombie {

    constructor(scene){

        this.mesh = new THREE.Mesh(
            new THREE.BoxGeometry(1,2,1),
            new THREE.MeshBasicMaterial({
                color:0xff0000
            })
        );


        this.mesh.position.set(5,1,5);

        scene.add(this.mesh);


        this.attackCooldown = 0;
    }



    update(player){


        let distance =
        this.mesh.position.distanceTo(
            player.mesh.position
        );


        if(distance < CONFIG.zombieDetectionRange){


            let direction =
            new THREE.Vector3()
            .subVectors(
                player.mesh.position,
                this.mesh.position
            )
            .normalize();


            this.mesh.position.add(
                direction.multiplyScalar(
                    CONFIG.zombieSpeed
                )
            );



            if(distance < CONFIG.zombieAttackRange){

                if(this.attackCooldown <=0){

                    player.takeDamage(
                        CONFIG.damage
                    );

                    this.attackCooldown = 60;
                }
            }
        }


        if(this.attackCooldown>0)
            this.attackCooldown--;
    }
}