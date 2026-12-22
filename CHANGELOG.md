# Changelog

## First GitHub version

Changes from the original [Hugging Face Space](https://huggingface.co/spaces/aamirk4560/Water-Management):

- The AI model now receives the actual readings. Before, it was only given a row number.
- The network shows all meters. Before, it showed a single connection.
- Added the missing `streamlit` requirement and removed unused ones.
- The Colab notebook PDF was left out because it contained an API key.
- Removed the API key from the code, and replaced the AI model that Groq has shut down.
- Added tests.
