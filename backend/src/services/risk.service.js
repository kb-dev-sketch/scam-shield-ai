const eventWeights = {
  ACCOUNT_THREAT: 15,
  URGENT_LANGUAGE: 5,
  OTP_REQUEST: 30,
  LINK_REQUEST: 10,
  PAYMENT_REQUEST: 20,
};

export const calculateRisk = (events, intents) => {
  let score = 0;

  for (const item of events) {
    score += eventWeights[item.event] || 0;
  }

  score += intents.length * 10;

  score = Math.min(score, 100);

  let riskLevel = "LOW";

  if (score >= 70) {
    riskLevel = "HIGH";
  } else if (score >= 35) {
    riskLevel = "MEDIUM";
  }

  return {
    riskScore: score,
    riskLevel,
    scoringMethod: "INITIAL_RULE_BASED_HEURISTIC",
  };
};
export default { calculateRisk };
