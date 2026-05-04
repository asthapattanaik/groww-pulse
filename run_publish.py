"""
Temporary script to run publish command without pydantic-settings .env loading.
"""
import os
import sys

# Manually load .env file
env_vars = {
    "PULSE_ENV": "dev",
    "PULSE_DB_PATH": "data/app_reviews.db",
    "PULSE_PRODUCTS_FILE": "products.yaml",
    "PULSE_LOG_LEVEL": "INFO",
    "GROQ_API_KEY": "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",
    "PULSE_LLM_MODEL": "llama-3.1-8b-instant",
    "PULSE_LLM_COST_CAP_USD": "2.0",
    "PULSE_GDOC_ID": "1PbXO8cnCsY-q347z1C__8WxiT6zI-BLxOiWvAeJMt4s",
    "GDOCS_MCP_URL": "https://google-docs-gmail-mcp-server-woi9.onrender.com",
    "GMAIL_MCP_URL": "https://google-docs-gmail-mcp-server-woi9.onrender.com",
    "PULSE_EMAIL_TO": "test.task07@gmail.com",
    "PULSE_EMAIL_FROM": "asthapattnaik01@gmail.com",
    "CONFIRM_SEND": "false",
}

for key, value in env_vars.items():
    os.environ[key] = value

# Now import and run the CLI
from agent.__main__ import app

if __name__ == "__main__":
    sys.argv = ["pulse", "publish", "groww_20260425211228_cc60a5cb", "--target", "docs"]
    app()
