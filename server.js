import express from "express";
import cors from "cors";
import dotenv from "dotenv";
import OpenAI from "openai";

dotenv.config();

const app = express();

app.use(cors());
app.use(express.json());

app.use(express.static("."));

const openai = new OpenAI({
  apiKey: process.env.OPENAI_API_KEY
});

app.post("/chat", async (req, res) => {
  try {
    const userMessage = req.body.message;

    if (!userMessage) {
      return res.status(400).json({
        error: "No message provided"
      });
    }

    const completion = await openai.chat.completions.create({
      model: "gpt-4.1-mini",
      messages: [
        {
          role: "system",
          content: "You are a powerful and helpful AI assistant."
        },
        {
          role: "user",
          content: userMessage
        }
      ],
      temperature: 0.7
    });

    const reply = completion.choices[0].message.content;

    res.json({
      reply: reply
    });

  } catch (error) {
    console.error("SERVER ERROR:", error);

    res.status(500).json({
      error: "Failed to connect to OpenAI"
    });
  }
});

const PORT = 3000;

app.listen(PORT, () => {
  console.log(`Running on http://localhost:${PORT}`);
});