import express from "express";
import path from "path";
import { fileURLToPath } from "url";



const __filename = fileURLToPath(import.meta.url);

const __dirname = path.dirname(__filename);



const app = express();

const PORT = 3000;





// =========================
// CARPETAS PUBLICAS
// =========================


// Proyecto completo

app.use(

    express.static(

        path.join(__dirname, "..")

    )

);




// Assets

app.use(

    "/assets",

    express.static(

        path.join(__dirname, "../assets")

    )

);




// Juegos

app.use(

    "/juegos",

    express.static(

        path.join(__dirname, "../juegos")

    )

);




// CSS

app.use(

    "/css",

    express.static(

        path.join(__dirname, "../css")

    )

);




// JS

app.use(

    "/js",

    express.static(

        path.join(__dirname, "../js")

    )

);







// =========================
// PAGINA PRINCIPAL
// =========================


app.get(

    "/",

    (req,res)=>{


        res.sendFile(

            path.join(

                __dirname,

                "../index.html"

            )

        );


    }

);








// =========================
// PLATAFORMA
// =========================


app.get(

    "/plataforma",

    (req,res)=>{


        res.sendFile(

            path.join(

                __dirname,

                "../plataforma.html"

            )

        );


    }

);









// =========================
// LAST FRONTIER
// =========================


app.get(

    "/juegos/last_frontier",

    (req,res)=>{


        res.sendFile(

            path.join(

                __dirname,

                "../juegos/last_frontier/game.html"

            )

        );


    }

);







// =========================
// SUPERVIVENCIA GAME
// =========================


app.get(

    "/juegos/supervivenciagame",

    (req,res)=>{


        res.sendFile(

            path.join(

                __dirname,

                "../juegos/supervivenciagame/index.html"

            )

        );


    }

);








// =========================
// ZONACERO
// =========================


app.get(

    "/juegos/zonacero",

    (req,res)=>{


        res.sendFile(

            path.join(

                __dirname,

                "../juegos/zonacero/index.html"

            )

        );


    }

);








// =========================
// ERROR 404
// =========================


app.use(

    (req,res)=>{


        res.status(404).send(

            "❌ Página no encontrada en Project Infinity"

        );


    }

);








app.listen(

    PORT,

    ()=>{


        console.log(

            `🎮 Project Infinity corriendo en: http://localhost:${PORT}`

        );


    }

);