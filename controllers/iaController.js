const OpenAI = require("openai");
require("dotenv").config();

const openai = new OpenAI({
  apiKey: process.env.OPENAI_API_KEY,
});

exports.analizarTexto = async (req, res) => {
  try {
    const { texto, mensaje } = req.body;
    // Acepta ambos nombres (por compatibilidad), pero normalizamos a 'texto'
    const input = texto ?? mensaje;
    if (!input) {
      return res.status(400).json({ error: "Falta el campo 'texto' o 'mensaje' en el body" });
    }

    console.log("📩 Mensaje recibido:", input);

    const completion = await openai.chat.completions.create({
      model: "gpt-4o-mini",
      messages: [
        { role: "system", content: "Eres un asistente útil y conciso." },
        { role: "user", content: input },
      ],
    });

    const respuesta = completion.choices?.[0]?.message?.content ?? "Sin respuesta de OpenAI";

    res.json({
      mensaje: "Respuesta generada correctamente por la IA",
      respuesta,
    });
  } catch (error) {
    console.error("❌ Error al procesar IA:", error);
    // si OpenAI devuelve info extra, la mostramos en consola
    res.status(500).json({ error: "Error interno en la IA" });
  }
};