import random
import words as w

class Game:

    def __init__(self, loading) -> None:
        self.loading = loading
        self.mistery_word = self.random_answer()
        self.current_attempt = 0
        print("Game started")

    def check(self, entry) -> bool:
        print(entry in self.loading.valid_words_list)
        return entry in self.loading.valid_words_list

    def random_answer(self) -> str:
        value = random.randrange(0, len(self.loading.answers_list))
        random_answer = self.loading.answers_list[value]
        print(f'Chose random word: {random_answer}')
        return random_answer