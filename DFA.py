class State:
    def __init__(self, name: str, accepting: bool = False) -> None:
        pass

    def make_transition(self, letter: str, to: "State") -> None:
        assert len(letter) == 1, "Only single-letter transitions are supported."
        pass

    def read_letter(self, letter: str) -> "State":
        assert len(letter) == 1, "Only single-letter transitions are supported."
        pass

    def read_word(self, word: str) -> "State":
        pass

class DFA:
    def __init__(self, initial_state: State, alphabet: set[str]) -> None:
        assert all({len(letter) == 1 for letter in alphabet}), "Alphabet should only contain single-letters"
        pass

    def is_valid(self) -> bool:
        pass

    def accepts(self, word: str) -> bool:
        if not self.is_valid():  # We exclude non-valid DFAs
            raise ValueError("Cannot check acceptance on invalid DFAs")
        pass

    def is_empty(self) -> bool:
        if not self.is_valid():  # We exclude non-valid DFAs
            raise ValueError("Cannot check emptiness on invalid DFAs")
        pass