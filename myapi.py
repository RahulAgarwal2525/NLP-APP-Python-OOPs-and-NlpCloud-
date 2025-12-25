import nlpcloud

class API:

    def __init__(self):
        self.api_key = "9e6f9bf471eb0b9a9e7e1078928f6175f760dea0"

    def ner(self, text, search):
        client = nlpcloud.Client("gpt-oss-120b", self.api_key, gpu=True)
        response = client.entities(
            text,
            searched_entity=search
        )
        return response

    def sent_analysis(self, text):
        client = nlpcloud.Client("gpt-oss-120b", self.api_key, gpu=True)
        response = client.sentiment(
            text
        )
        return response
