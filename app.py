from transformers import pipeline
from PIL import Image
import pyttsx3

print("Program started")

# Modelo que analisa imagem
print("Loading image model...")
image_to_text = pipeline(
    "image-text-to-text",
    model="Salesforce/blip-image-captioning-base"
)

# Modelo que cria história
print("Loading story model...")
story_model = pipeline(
    "text-generation",
    model="gpt2"
)

print("Models loaded!")

# Função principal
def img2story(path):
    # abrir imagem
    image = Image.open(path)

    # gerar descrição da imagem
    prompt_img = "Describe this image."
    result = image_to_text(image, prompt_img)
    description = result[0]["generated_text"]

    print("\nDescrição da imagem:")
    print(description)

    # gerar história a partir da descrição
    prompt = f"Write a short creative story based on the following image description:\n{description}\nStory:"
    story = story_model(
        prompt,
        max_new_tokens=120,
        do_sample=True,
        temperature=0.9
    )

    story_text = story[0]["generated_text"]
    print("\nHistória gerada:\n")
    print(story_text)

    # Transformar texto em áudio localmente
    engine = pyttsx3.init()
    engine.save_to_file(story_text, "story.wav")
    engine.runAndWait()
    print("\nAudio saved as story.wav")

# Rodar função com sua imagem
img2story("Happy.jpg")

print("\nProgram finished")