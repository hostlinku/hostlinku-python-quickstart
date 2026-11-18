# Hostlinku Python Quickstart

List the AI models available to a Hostlinku API key and send your first OpenAI-compatible Chat Completions request in Python. This example uses only the Python standard library.

## Run it

1. Use Python 3.10 or newer and create an API key in the [Hostlinku Console](https://console.hostlinku.com/).
2. Clone this repository and list models for your key:

   ```sh
   python quickstart.py --list
   ```

3. Copy a text chat model ID from the list:

   ```sh
   python quickstart.py --model "YOUR_MODEL_ID" --prompt "Explain SSE in one sentence."
   ```

Set `HOSTLINKU_API_KEY` in your environment or enter it at the masked prompt. On systems where Python is installed as `python3`, use that command instead. Listing models only reads the catalog. Sending a prompt makes one potentially billable request with a 256-token output limit.

If a model works with one key and is unavailable with another, check the [Service Mode](https://docs.hostlinku.com/en/service-modes) of each key. The model list is scoped to the key.

## Bahasa Indonesia

Jalankan `python quickstart.py --list` untuk melihat model sesuai mode API key. Salin ID model teks, lalu gunakan `--model` dan `--prompt` untuk mengirim satu permintaan.

[Chat Completions API](https://docs.hostlinku.com/en/chat-completions) · [Model catalog](https://hostlinku.com/models) · [Hostlinku](https://hostlinku.com/)
