# REVOICES

REVOICES is a Python project for running text-to-speech and voice conversion locally. It is based on [Chatterbox by Resemble AI](https://github.com/resemble-ai/chatterbox) and includes Python examples and Gradio interfaces.

## Get started

Use Python 3.11 and Git. The first model run needs an internet connection to download pretrained weights from Hugging Face.

```bash
git clone https://github.com/chandarr7/REVOICES.git
cd REVOICES
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
```

The installation provides the `revoices` Python package.

Generate a WAV file on a CPU with the English Nano model.

```python
import torchaudio
from revoices.tts_turbo import RevoicesTurboTTS

model = RevoicesTurboTTS.from_pretrained(device="cpu", nano=True)
audio = model.generate("Hello from REVOICES.")
torchaudio.save("revoices.wav", audio, model.sr)
```

## Models and examples

| Task | Python example | Gradio interface |
| --- | --- | --- |
| English text-to-speech | [Standard](example_tts.py), [Turbo](example_tts_turbo.py), [Nano](example_tts_nano.py) | [Standard](gradio_tts_app.py), [Turbo](gradio_tts_turbo_app.py) |
| Multilingual text-to-speech | | [Multilingual](multilingual_app.py) |
| Voice conversion | [Voice conversion](example_vc.py) | [Voice conversion](gradio_vc_app.py) |

Run an interface with Python, for example `python gradio_tts_turbo_app.py`. Some example scripts default to CUDA or require a reference audio file. For the [macOS example](example_for_mac.py), set `AUDIO_PROMPT_PATH` to your reference WAV before running it.

Use reference recordings you have permission to use. The generation code applies Resemble AI's [Perth watermark](https://github.com/resemble-ai/Perth).

## Attribution and license

The Chatterbox source code, models, and bundled examples originate with Resemble AI. The source code is distributed under the [MIT License](LICENSE), which retains Resemble AI's copyright notice. For research citations and model documentation, see the [upstream Chatterbox repository](https://github.com/resemble-ai/chatterbox).
