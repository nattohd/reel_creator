import os
import time
from google import genai
from dotenv import load_dotenv
from google.genai import types

load_dotenv()

API_KEY = os.getenv("AI_API_KEY") or os.getenv("API_KEY")

if not API_KEY:
    raise ValueError(
        "No se encontró API key. Define la variable de entorno AI_API_KEY (o API_KEY)."
    )

client = genai.Client(api_key=API_KEY)

title = "video_3.mp4" # Cambia el nombre del archivo de salida aquí

prompt = """
Crea un video tamaño 1080 x 1920 px en estilo realista de los órganos en el cuerpo humano, en donde el intestino envíe al cerebro la señal de que segregue dopamina,
ES SUPER IMPORTANTE, que la señal de dopamina se muestre como sube desde el intestino pasando por todos los organos intermedios hasta llegar al cerebro, y que el cerebro reaccione a esta señal segregando dopamina, mostrando claramente la conexión entre ambos órganos.
Es super importante que los organos se vean correctamente, cada organo debe ser claramente identificable, y el torso y la cabeza deben ser identificales.
Importante, el video debe mostrar claramente el intestino y el cerebro, y la señal de dopamina debe ser visible como una especie de rayo o conexión entre ambos órganos.
Importante el video tener una calidad visual alta.
Es de suma importancia que el video sea educativo y científicamente preciso, mostrando de manera clara y detallada cómo el intestino envía la señal al cerebro para segregar dopamina.
"""

operation = client.models.generate_videos(
    model="veo-3.1-generate-preview",
    prompt=prompt,
    config=types.GenerateVideosConfig(
        aspect_ratio="9:16",
        resolution="1080p",
        duration_seconds=8,
    ),
    
)

# Poll the operation status until the video is ready.
while not operation.done:
    print("Waiting for video generation to complete...")
    time.sleep(10)
    operation = client.operations.get(operation)

# Download the generated video.
generated_video = operation.response.generated_videos[0]
client.files.download(file=generated_video.video)
generated_video.video.save(title)
print(f"Generated video saved to {title}")
    
# prompt = (
#     "Agrega unos lentes opticos a esta persona, (foto 1 ) los lentes son foto 2)",
#     "IMPORTANTE, no cambies nada mas de la foto, solo agrega los lentes, el resto de la foto debe quedar igual."
# )

# image = Image.open("base/camilobase.jpeg")
# lente= Image.open("base/lente.webp")

# response = client.models.generate_content(
#     model="gemini-3-pro-image-preview",
#     contents=[prompt, image,lente],
# )
# nombre = str(uuid4())

# # Crear el directorio respuestas si no existe
# os.makedirs("respuestas", exist_ok=True)
# print("Processing response...")
# for part in response.parts:
#     if part.text is not None:
#         print(part.text)
#     elif part.inline_data is not None:
#         image = part.as_image()
#         image.save(f"respuestas/{nombre}.png")
# print(f"Image saved as respuestas/{nombre}.png")