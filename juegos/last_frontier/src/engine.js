import * as THREE from "three";

import { CONFIG } from "./config.js";



export class Engine {



    constructor(){



        // ESCENA

        this.scene = new THREE.Scene();



        this.scene.background =

        new THREE.Color(

            0x111111

        );







        // CAMARA

        this.camera =

        new THREE.PerspectiveCamera(

            75,

            window.innerWidth /

            window.innerHeight,

            0.1,

            1000

        );



        this.camera.position.set(

            0,

            2,

            5

        );







        // RENDER

        this.renderer =

        new THREE.WebGLRenderer({

            antialias:

            CONFIG.graphics.antialias

        });



        this.renderer.setSize(

            window.innerWidth,

            window.innerHeight

        );





        this.renderer.shadowMap.enabled =

        CONFIG.graphics.shadows;







        document.body.appendChild(

            this.renderer.domElement

        );







        window.addEventListener(

            "resize",

            ()=>{

                this.resize();

            }

        );



    }








    resize(){



        this.camera.aspect =

        window.innerWidth /

        window.innerHeight;



        this.camera.updateProjectionMatrix();





        this.renderer.setSize(

            window.innerWidth,

            window.innerHeight

        );



    }







    render(){



        this.renderer.render(

            this.scene,

            this.camera

        );



    }




}