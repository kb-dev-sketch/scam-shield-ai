const preprocessMessage = (message) => {
  // Basic text normalization
  const normalized = message.trim().toLowerCase().replace(/\s+/g, " ").trim();

  return {
    originalText: message,
    normalizedText: normalized,
    length: normalized.length,
  };
};

export { preprocessMessage };
