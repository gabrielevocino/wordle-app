import requests

class Words:

    def __init__(self) -> None:

        self.valid_words_gist_id = "3c5fb8b416b233e3c3a99e9d6afb164c"
        self.valid_words_filename = "wordle-answers.txt"
        self.valid_words_url = f"https://api.github.com/gists/{self.valid_words_gist_id}"

        self.answers_gist_id = "a03ef2cba789d8cf00c08f767e0fad7b"
        self.answers_filename = "wordle-answers-alphabetical.txt"
        self.answers_url = f"https://api.github.com/gists/{self.answers_gist_id}"

        self.headers = {
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
        }

        self.valid_words_list = []
        self.answers_list = []

    def load(self) -> None:

        valid_words_response = requests.get(self.valid_words_url, headers=self.headers)

        if valid_words_response.status_code == 200:
            valid_words_data = valid_words_response.json()
            valid_words_file_content = valid_words_data["files"][self.valid_words_filename]["content"]
            self.valid_words_list = list(valid_words_file_content.split("\n"))
            print("Valid words downloaded")
        else:
            print(f"Error: {valid_words_response.status_code}")


        answers_response = requests.get(self.answers_url, headers=self.headers)

        if answers_response.status_code == 200:
            answers_data = answers_response.json()
            answers_file_content = answers_data["files"][self.answers_filename]["content"]
            self.answers_list = list(answers_file_content.split("\n"))
            print("Answers downloaded")
        else:
            print(f"Error: {answers_response.status_code}")