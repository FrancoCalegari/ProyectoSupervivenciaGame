import * as THREE from "https://cdn.jsdelivr.net/npm/three@0.187.0/build/three.module.js";



export class Game {



    constructor(engine){


        this.engine = engine;


    }







    start(){


        this.createWorld();


        this.loop();


    }









    createWorld(){





        // LUZ PRINCIPAL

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









        // LUZ AMBIENTE

        const ambient =

        new THREE.AmbientLight(

            0xffffff,

            0.5

        );



        this.engine.scene.add(

            ambient

        );









        // SUELO GRIS

        const floor =

        new THREE.Mesh(

            new THREE.PlaneGeometry(

                50,

                50

            ),



            new THREE.MeshStandardMaterial({

                color:0x444444

            })

        );




        floor.rotation.x =

        -Math.PI / 2;



        floor.receiveShadow = true;



        this.engine.scene.add(

            floor

        );









        // CUBO DE PRUEBA

        const cube =

        new THREE.Mesh(

            new THREE.BoxGeometry(

                1,

                1,

                1

            ),



            new THREE.MeshStandardMaterial({

                color:0x884422

            })

        );



        cube.position.y = 0.5;



        cube.castShadow = true;



        this.engine.scene.add(

            cube

        );








        console.log(
            "🌑 Fondo 3D"
        );


        console.log(
            "⬜ Suelo gris"
        );


        console.log(
            "💡 Iluminación"
        );


        console.log(
            "📷 Cámara funcionando"
        );



    }









    loop(){



        requestAnimationFrame(

            ()=>this.loop()

        );




        this.engine.render();



    }



}