const express = require("express");
const router = express.Router();
const siaRoutes = require("../routes/sia.routes");
router.get("/", (req, res) => {
  res.send("Ruta base de SIA funcionando");
});
router.post("/procesar", (req, res) => {
  try {
    const datos = req.body;
    console.log("📩 Datos recibidos:", datos);

    res.json({
      mensaje: "Datos procesados correctamente",
      datosRecibidos: datos
    });

  } catch (error) {
    console.error("❌ Error en /sia/procesar:", error);
    res.status(500).json({ mensaje: "Error interno del servidor" });
  }
});

console.log("✅ Rutas SIA cargadas correctamente");
module.exports = router;