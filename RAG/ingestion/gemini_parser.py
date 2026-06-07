from email.mime import image
import os
from urllib import response
from PIL import Image
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel("gemini-2.5-flash")

PROMPT = """
Analyze this educational image extracted from a textbook.

Provide:

1. Image Type
2. Topic
3. Summary
4. Key Concepts
5. Detailed Explanation
6. Important Labels/Text Found
7. Student-Friendly Explanation

The response should help a student understand the image without seeing the image itself.
"""
def describe_image(image_path):

    image = Image.open(image_path)

    try:

        response = model.generate_content(
            [PROMPT, image]
        )

        return response.text

    except Exception as e:

        print(
            f"Gemini Error: {image_path}"
        )

        print(e)

        return ""