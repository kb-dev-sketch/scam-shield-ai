const behaviourPatterns = [
  {
    event: "ACCOUNT_THREAT",
    patterns: [
      /\b(account|bank account)\b.{0,50}\b(blocked|suspended|frozen|closed)\b/i,
    ],
    reason: "Possible account threat detected",
  },
  {
    event: "URGENT_LANGUAGE",
    patterns: [/\b(immediately|urgent|right now|today only|act now)\b/i],
    reason: "Urgency or pressure detected",
  },
  {
    event: "OTP_REQUEST",
    patterns: [
      /\b(share|send|provide|forward)\b.{0,40}\b(otp|one.time.password)\b/i,
    ],
    reason: "OTP sharing request detected",
  },
  {
    event: "LINK_REQUEST",
    patterns: [
      /\b(click|open|visit|tap)\b.{0,40}\b(link|url|website)\b/i,
      /https?:\/\/\S+/i,
    ],
    reason: "Link detected in message",
  },
  {
    event: "PAYMENT_REQUEST",
    patterns: [
      /\b(pay|transfer|send|deposit)\b.{0,50}\b(money|amount|rupees|upi|payment)\b/i,
    ],
    reason: "Payment request detected",
  },
];

export const detectBehaviour = (text) => {
  const detectedEvents = [];

  for (const item of behaviourPatterns) {
    const matched = item.patterns.some((pattern) => pattern.test(text));

    if (matched) {
      detectedEvents.push({
        event: item.event,
        reason: item.reason,
      });
    }
  }

  return detectedEvents;
};
