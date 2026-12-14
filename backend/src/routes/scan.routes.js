import express from "express";

const router = express.Router();
import { scanMessage } from "../controllers/scanMessage.js";
router.post("/scan", scanMessage);
export default router;
