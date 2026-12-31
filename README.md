# Hostlinku Python Quickstart

List active Hostlinku models and send your first OpenAI-compatible Chat Completions request in Python — built for **Priority**, **Performance**, and **Serverless** workloads using only the Python standard library.

## Run it

1. Use Python 3.10 or newer and create an API key in the [Hostlinku Console](https://console.hostlinku.cloud/).
2. Clone this repository and list active models:

   ```sh
   python quickstart.py --list
   ```

3. Send a test prompt with a model ID (for example `deepseek-v4-1-flash` or `glm-5-3-flash`):

   ```sh
   python quickstart.py --model "deepseek-v4-1-flash" --prompt "Explain SSE in one sentence."
   ```

Set `HOSTLINKU_API_KEY` in your environment or enter it at the masked prompt. On systems where Python is installed as `python3`, use that command instead. Listing models only reads `/v1/models`. Sending a prompt makes one billable request with a 256-token output limit.

One Hostlinku API key accesses the models returned by `/v1/models`; the selected model determines whether it uses the **Priority**, **Performance**, or **Serverless** service mode. See [Service Modes](https://docs.hostlinku.com/service-modes) for details.

## Bahasa Indonesia

Jalankan `python quickstart.py --list` untuk melihat daftar model aktif Hostlinku. Pilih ID model (mis. `deepseek-v4-1-flash` atau `glm-5-3-flash`), lalu jalankan `--model` dan `--prompt` untuk mengirim satu permintaan.

[Chat Completions API](https://docs.hostlinku.com/chat-completions) · [Models & Pricing](https://hostlinku.com/pricing) · [Hostlinku](https://hostlinku.com/)