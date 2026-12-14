const extractIntent = (events) => {
  const eventNames = events.map((item) => item.event);

  const intents = [];

  if (
    eventNames.includes("ACCOUNT_THREAT") &&
    eventNames.includes("OTP_REQUEST")
  ) {
    intents.push("POSSIBLE_ACCOUNT_TAKEOVER");
  }

  if (
    eventNames.includes("LINK_REQUEST") &&
    eventNames.includes("OTP_REQUEST")
  ) {
    intents.push("POSSIBLE_CREDENTIAL_THEFT");
  }

  if (
    eventNames.includes("PAYMENT_REQUEST") &&
    eventNames.includes("URGENT_LANGUAGE")
  ) {
    intents.push("POSSIBLE_PAYMENT_PRESSURE");
  }

  return intents;
};
export { extractIntent };
