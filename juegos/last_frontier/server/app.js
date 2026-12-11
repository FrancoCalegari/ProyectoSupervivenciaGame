import express from "express";
import path from "path";
import { fileURLToPath } from "url";


const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);


const app = express();

const PORT = process.env.PORT || 3000;


// Carpeta principal del proyecto
const rootDir = path.join(__dirname, "..");


// Archivos estáticos del proyecto completo
app.use(express.static(rootDir));


// Página principal Project Infinity
app.get("/", (req,res)=>{

    res.sendFile(
        path.join(
            rootDir,
            "index.html"
        )
    );

});


// Biblioteca de juegos
app.get("/juegos",(req,res)=>{

    res.sendFile(
        path.join(
            rootDir,
            "juegos/index.html"
        )
    );

});


// Servidor iniciado
app.listen(PORT,()=>{

    console.log(
        `🎮 Project Infinity corriendo en: http://localhost:${PORT}`
    );

});