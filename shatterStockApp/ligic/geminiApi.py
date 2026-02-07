import collections.abc
from PIL import Image
from google import genai
from .configReader import ConfigReader


class GeminiApi:
    def __init__(self):

        # Wir mappen die fehlenden Klassen von collections.abc zurück nach collections
        if not hasattr(collections, 'MutableSet'):
            collections.MutableSet = collections.abc.MutableSet
        if not hasattr(collections, 'Mapping'):
            collections.Mapping = collections.abc.Mapping
        if not hasattr(collections, 'MutableMapping'):
            collections.MutableMapping = collections.abc.MutableMapping
        if not hasattr(collections, 'Iterable'):
            collections.Iterable = collections.abc.Iterable

        self.MODEL = 'gemma-3-27b-it'


        config_dict = ConfigReader().read_config("config/config.txt")
        if "GeminiApi" in config_dict.keys():
            self.client = genai.Client(api_key=config_dict["GeminiApi"])
        else:
            raise Exception("GeminiApi not in Config.txt")

    def frag_gemini_mit_bild(self, img_path, promt):
        print("START frag_gemini_mit_bild")
        print(img_path)

        img = Image.open(img_path)

        # Bild an Gemini senden
        response = self.client.models.generate_content(
            model=self.MODEL, contents=[promt, img]

        )
        return response.text

    def frag_gemini(self, prompt):
        print("START frag_gemini")
        for m in self.client.models.list():
            print(m.name)
        pass
        try:
            response = self.client.models.generate_content(
                model=self.MODEL,
                contents=prompt
            )
            return response.text
        except Exception as e:
            return f"Fehler: {e}"
