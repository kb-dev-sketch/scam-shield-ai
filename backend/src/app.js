import express from "express";
import cors from "cors";
import scanRoutes from "./routes/scan.routes.js";
const app = express();

app.use(cors());
app.use(express.json({ limit: "100kb" }));

app.get("/api/health", (req, res) => {
  res.status(200).json({
    success: true,
    message: "Scam Shield API is running",
  });
});
app.use("/api", scanRoutes);
export default app;
