import * as THREE from "https://cdn.jsdelivr.net/npm/three@0.187.0/build/three.module.js";
import { Player } from "./player.js";


export class Game {


    constructor(engine){

        this.engine = engine;

        this.player = null;

    }





    start(){

        this.createWorld();

        this.loop();

    }







    createWorld(){


        const scene = this.engine.scene;





        // =========================
        // ILUMINACIÓN
        // =========================


        const sun = new THREE.DirectionalLight(

            0xffffff,

            2.5

        );


        sun.position.set(

            10,

            15,

            10

        );


        sun.castShadow = true;


        scene.add(sun);







        const ambient = new THREE.AmbientLight(

            0xffffff,

            0.6

        );


        scene.add(ambient);









        // =========================
        // TERRENO
        // =========================


        const ground = new THREE.Mesh(

            new THREE.PlaneGeometry(

                100,

                100,

                10,

                10

            ),

            new THREE.MeshStandardMaterial({

                color:0x4b5320

            })

        );



        ground.rotation.x = -Math.PI / 2;


        ground.receiveShadow = true;


        scene.add(ground);









        // =========================
        // ÁRBOLES
        // =========================


        const createTree = (x,z)=>{


            const trunk = new THREE.Mesh(

                new THREE.CylinderGeometry(

                    0.25,

                    0.35,

                    2

                ),

                new THREE.MeshStandardMaterial({

                    color:0x5b3a1a

                })

            );


            trunk.position.set(

                x,

                1,

                z

            );


            trunk.castShadow = true;


            scene.add(trunk);







            const leaves = new THREE.Mesh(

                new THREE.SphereGeometry(

                    1.2,

                    16,

                    16

                ),

                new THREE.MeshStandardMaterial({

                    color:0x228b22

                })

            );



            leaves.position.set(

                x,

                2.5,

                z

            );


            leaves.castShadow = true;


            scene.add(leaves);


        };







        createTree(-5,-5);
        createTree(0,-8);
        createTree(5,-6);
        createTree(-8,4);
        createTree(7,5);
        createTree(-12,-2);
        createTree(10,-10);









        // =========================
        // ROCAS
        // =========================


        const createRock = (x,z)=>{


            const rock = new THREE.Mesh(

                new THREE.DodecahedronGeometry(

                    0.7

                ),

                new THREE.MeshStandardMaterial({

                    color:0x777777

                })

            );



            rock.position.set(

                x,

                0.5,

                z

            );


            rock.castShadow = true;


            scene.add(rock);


        };






        createRock(-3,2);
        createRock(4,3);
        createRock(1,-4);
        createRock(8,-2);
        createRock(-9,7);









        // =========================
        // MARCADOR INICIAL
        // =========================


        const marker = new THREE.Mesh(

            new THREE.BoxGeometry(

                1,

                1,

                1

            ),

            new THREE.MeshStandardMaterial({

                color:0xff0000

            })

        );



        marker.position.set(

            0,

            0.5,

            0

        );


        marker.castShadow = true;


        scene.add(marker);









        // =========================
        // JUGADOR
        // =========================


        this.player = new Player(scene);


        console.log(

            "👤 Jugador creado"

        );








        console.log(

            "🌎 Last Frontier BUILD 0.0.0.3"

        );


        console.log(

            "🌲 Árboles creados"

        );


        console.log(

            "🪨 Rocas creadas"

        );


        console.log(

            "⬜ Terreno generado"

        );


        console.log(

            "💡 Iluminación activa"

        );


        console.log(

            "📷 Cámara funcionando"

        );


    }









    loop(){


        requestAnimationFrame(

            ()=>this.loop()

        );




        if(this.player){


            this.player.update(

                this.engine.camera

            );


        }





        this.engine.render();


    }


}