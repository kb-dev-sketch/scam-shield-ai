import { preprocessMessage } from "../services/preprocessing.service.js";
import { detectBehaviour } from "../services/behaviour.service.js";
import { extractIntent } from "../services/intent.service.js";
import { calculateRisk } from "../services/risk.service.js";

export const scanMessage = (req, res) => {
  try {
    // 1. Get message from request body
    const { message } = req.body;

    // 2. Validate input
    if (
      typeof message !== "string" ||
      !message.trim() ||
      message.length > 10000
    ) {
      return res.status(400).json({
        success: false,
        message: "Provide a valid message (1–10000 characters).",
      });
    }

    // 3. Preprocess message
    const processed = preprocessMessage(message);

    // 4. Detect suspicious behaviour
    const events = detectBehaviour(processed.normalizedText);

    // 5. Extract possible scam intent
    const intents = extractIntent(events);

    // 6. Calculate risk score
    const risk = calculateRisk(events, intents);

    // 7. Send final response
    return res.status(200).json({
      success: true,
      data: {
        events,
        intents,
        ...risk,
        reasons: events.map((item) => item.reason),

        recommendation:
          risk.riskLevel === "HIGH"
            ? "Do not share OTPs, passwords or make payments based on this message. Verify independently."
            : "Review the message carefully and verify unexpected requests independently.",
      },
    });
  } catch (error) {
    console.error("Scan error:", error.message);

    return res.status(500).json({
      success: false,
      message: "Internal server error",
    });
  }
};
