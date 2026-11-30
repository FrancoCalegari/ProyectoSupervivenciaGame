import * as THREE from "https://cdn.jsdelivr.net/npm/three@0.187.0/build/three.module.js";


export class Player {


    constructor(scene){


        // =========================
        // MOVIMIENTO
        // =========================


        this.speed = 0.15;


        this.jumpPower = 0.35;


        this.gravity = -0.015;


        this.velocityY = 0;


        this.onGround = true;



        this.keys = {};






        // =========================
        // PERSONAJE
        // =========================


        this.mesh = new THREE.Group();







        // CUERPO


        const body = new THREE.Mesh(


            new THREE.CapsuleGeometry(

                0.35,

                1.1,

                4,

                8

            ),


            new THREE.MeshStandardMaterial({

                color:0x0066ff

            })


        );


        body.castShadow = true;


        this.mesh.add(body);







        // CABEZA


        const head = new THREE.Mesh(


            new THREE.SphereGeometry(

                0.3,

                16,

                16

            ),


            new THREE.MeshStandardMaterial({

                color:0xffcc99

            })


        );


        head.position.y = 1;


        head.castShadow = true;


        this.mesh.add(head);







        // POSICIÓN INICIAL


        this.mesh.position.set(

            0,

            1,

            0

        );



        scene.add(

            this.mesh

        );








        // =========================
        // CONTROLES
        // =========================



        window.addEventListener(

            "keydown",

            (e)=>{


                this.keys[e.key.toLowerCase()] = true;



                // SALTO


                if(

                    e.code === "Space" &&

                    this.onGround

                ){


                    this.velocityY = this.jumpPower;


                    this.onGround = false;


                }



            }


        );







        window.addEventListener(

            "keyup",

            (e)=>{


                this.keys[e.key.toLowerCase()] = false;


            }


        );



    }









    update(camera){





        // =========================
        // MOVIMIENTO HORIZONTAL
        // =========================



        if(this.keys["w"]){


            this.mesh.position.z -= this.speed;


        }





        if(this.keys["s"]){


            this.mesh.position.z += this.speed;


        }





        if(this.keys["a"]){


            this.mesh.position.x -= this.speed;


        }





        if(this.keys["d"]){


            this.mesh.position.x += this.speed;


        }









        // =========================
        // GRAVEDAD
        // =========================


        this.velocityY += this.gravity;



        this.mesh.position.y += this.velocityY;







        // SUELO


        if(this.mesh.position.y <= 1){


            this.mesh.position.y = 1;


            this.velocityY = 0;


            this.onGround = true;


        }









        // =========================
        // CÁMARA TERCERA PERSONA
        // =========================


        camera.position.x =

            this.mesh.position.x;



        camera.position.y =

            this.mesh.position.y + 3;



        camera.position.z =

            this.mesh.position.z + 6;





        camera.lookAt(

            this.mesh.position

        );



    }



}