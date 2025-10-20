const express = require("express");
const router = express.Router();
const iaController = require("../controllers/iaController");

// Ruta base IA
router.get("/", (req, res) => res.send("Ruta base de IA funcionando correctamente 🤖"));

// POST a /api/ia  (usa mismo controlador si quieres)
router.post("/", iaController.analizarTexto);

console.log("✅ Rutas IA cargadas correctamente");
module.exports = router;