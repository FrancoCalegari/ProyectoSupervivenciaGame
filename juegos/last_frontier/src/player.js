import * as THREE from "https://cdn.jsdelivr.net/npm/three@0.187.0/build/three.module.js";


export class Player {


    constructor(scene){


        this.speed = 0.12;

        this.keys = {};



        this.mesh = new THREE.Mesh(

            new THREE.CapsuleGeometry(
                0.35,
                1.1,
                4,
                8
            ),

            new THREE.MeshStandardMaterial({

                color: 0x0066ff

            })

        );



        this.mesh.position.set(

            0,

            1,

            0

        );



        this.mesh.castShadow = true;



        scene.add(

            this.mesh

        );






        window.addEventListener(

            "keydown",

            (e)=>{

                this.keys[e.key.toLowerCase()] = true;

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






        camera.position.x = this.mesh.position.x;


        camera.position.z = this.mesh.position.z + 5;


        camera.lookAt(

            this.mesh.position

        );


    }



}