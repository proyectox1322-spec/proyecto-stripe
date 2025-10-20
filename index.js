const express = require("express");
const app = express();
const PORT = proceess.env.PORT || 3000;

app.use(express.json());

// Importa las rutas
const siaRoutes = require("./routes/sia.routes");
const iaRoutes = require("./routes/ia.routes");

// Usa las rutas
app.use("/sia", siaRoutes);
app.use("/ia", iaRoutes);

app.get("/", (req, res) => {
  res.send("🚀 Servidor funcionando correctamente");
});

app.listen(PORT, () => {
  console.log(`🚀 Servidor activado correctamente en http://localhost:${PORT}`);
});