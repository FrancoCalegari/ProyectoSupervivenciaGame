import * as THREE from "https://cdn.jsdelivr.net/npm/three@0.181.0/build/three.module.js";



export class Game {



    constructor(engine){


        this.engine = engine;


        this.clock =
            new THREE.Clock();


    }





    start(){


        this.createWorld();


        this.loop();


    }







    createWorld(){



        // Luz principal

        const light =
            new THREE.DirectionalLight(

                0xffffff,

                3

            );



        light.position.set(

            5,

            10,

            5

        );



        light.castShadow = true;



        this.engine.scene.add(

            light

        );






        // Luz ambiental

        const ambient =
            new THREE.AmbientLight(

                0xffffff,

                0.5

            );



        this.engine.scene.add(

            ambient

        );








        // Suelo inicial

        const floor =

            new THREE.Mesh(


                new THREE.PlaneGeometry(

                    50,

                    50

                ),



                new THREE.MeshStandardMaterial({

                    color:

                    0x333333

                })



            );





        floor.rotation.x =
            -Math.PI / 2;




        floor.receiveShadow = true;



        this.engine.scene.add(

            floor

        );





    }








    loop(){



        requestAnimationFrame(

            ()=>this.loop()

        );



        this.update();



        this.engine.render();



    }







    update(){



        const delta =

            this.clock.getDelta();



    }




}