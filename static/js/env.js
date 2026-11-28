/**
 * Runtime environment configuration injected at build/deploy time.
 * Configured via Netlify Environment Variable: API_BASE_URL
 */
window.ENV = window.ENV || {};
window.ENV.API_BASE_URL = window.ENV.API_BASE_URL || "";
