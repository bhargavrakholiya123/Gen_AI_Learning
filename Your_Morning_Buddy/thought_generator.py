from io import BytesIO
import re
import time
from urllib.parse import quote
import requests
from PIL import Image
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()




def Thought_generator():
    input = "Generate a good morning thought, keep it short, it can be express by image. Return only the thought text itself—no image description, no 'Picture this', no extra notes."
    interaction = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=input,
        generation_config={
            "temperature": 0.7,
        },
    )
    return interaction.output_text





def Image_generator(image_prompt, retries=3):
    encoded_prompt = quote(image_prompt)
    url = f"https://image.pollinations.ai/prompt/{encoded_prompt}"

    last_error = None
    for attempt in range(retries):
        try:
            response = requests.get(url, timeout=60)
            if response.status_code == 503 and attempt < retries - 1:
                time.sleep(2 * (attempt + 1))
                continue
            response.raise_for_status()
            return Image.open(BytesIO(response.content))
        except requests.RequestException as exc:
            last_error = exc
            if attempt < retries - 1:
                time.sleep(2 * (attempt + 1))

    if last_error is not None:
        raise last_error
    raise RuntimeError("Failed to generate image after retries.")


