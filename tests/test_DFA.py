import pytest
from DFA import State, DFA


def test_state_initialization_sets_name_accepting_flag_and_empty_transitions():
    s = State("s0")
    assert s.name == "s0"
    assert s.is_accepting is False
    assert s.next_states == {}

    f = State("f", accepting=True)
    assert f.is_accepting is True


def test_make_transition_creates_and_overwrites_transitions():
    s0 = State("s0")
    s1 = State("s1")
    s2 = State("s2")

    s0.make_transition("a", s1)
    assert s0.read_letter("a") == s1

    # overwrite same letter transition
    s0.make_transition("a", s2)
    assert s0.read_letter("a") == s2


def test_make_transition_rejects_non_single_letter_transition_labels():
    s0 = State("s0")
    s1 = State("s1")

    with pytest.raises(AssertionError):
        s0.make_transition("", s1)

    with pytest.raises(AssertionError):
        s0.make_transition("ab", s1)


def test_read_letter_returns_target_state_and_raises_on_missing_transition():
    s0 = State("s0")
    s1 = State("s1")
    s0.make_transition("a", s1)

    assert s0.read_letter("a") == s1

    with pytest.raises(KeyError):
        s0.read_letter("b")


def test_read_letter_rejects_non_single_letter_input():
    s = State("s")

    with pytest.raises(AssertionError):
        s.read_letter("")

    with pytest.raises(AssertionError):
        s.read_letter("ab")


def test_read_word_follows_transitions_correctly_and_supports_empty_word():
    s0 = State("s0")
    s1 = State("s1")
    s2 = State("s2")

    s0.make_transition("a", s1)
    s1.make_transition("b", s2)
    s2.make_transition("a", s2)

    assert s0.read_word("ab") == s2
    assert s0.read_word("") == s0
    assert s0.read_word("aba") == s2

    with pytest.raises(KeyError):
        s0.read_word("b")


def test_dfa_constructor_accepts_single_letter_alphabet_and_stores_fields():
    s = State("s")
    dfa = DFA(s, {"a", "b"})
    assert dfa.initial_state == s
    assert dfa.alphabet == {"a", "b"}


def test_dfa_constructor_rejects_alphabet_with_non_single_letter_symbols():
    s = State("s")

    with pytest.raises(AssertionError):
        DFA(s, {"a", "bb"})


def test_is_valid_true_for_complete_reachable_transition_graph():
    s0 = State("s0")
    s1 = State("s1", accepting=True)

    s0.make_transition("a", s1)
    s0.make_transition("b", s0)
    s1.make_transition("a", s1)
    s1.make_transition("b", s0)

    dfa = DFA(s0, {"a", "b"})
    assert dfa.is_valid() is True


def test_is_valid_false_if_state_misses_at_least_one_alphabet_transition():
    s0 = State("s0")
    s1 = State("s1", accepting=True)

    s0.make_transition("a", s1)
    s0.make_transition("b", s0)
    s1.make_transition("a", s1)
    # missing 'b' from s1

    dfa = DFA(s0, {"a", "b"})
    assert dfa.is_valid() is False


def test_is_valid_false_if_state_has_transition_outside_alphabet():
    s0 = State("s0")
    s1 = State("s1")

    s0.make_transition("a", s1)
    s0.make_transition("b", s0)
    s1.make_transition("a", s1)
    s1.make_transition("c", s0)  # outside alphabet

    dfa = DFA(s0, {"a", "b"})
    assert dfa.is_valid() is False


def test_is_valid_only_checks_reachable_states_from_initial_state():
    # reachable valid component
    s0 = State("s0")
    s1 = State("s1", accepting=True)
    s0.make_transition("a", s1)
    s0.make_transition("b", s0)
    s1.make_transition("a", s1)
    s1.make_transition("b", s0)

    # unreachable invalid component
    u0 = State("u0")
    u1 = State("u1")
    u0.make_transition("a", u1)  # incomplete, but unreachable
    # no transition setup to connect from s0/s1

    dfa = DFA(s0, {"a", "b"})
    assert dfa.is_valid() is True


def test_accepts_works_on_valid_dfa_for_accepted_and_rejected_words():
    # language: words over {a,b} ending with 'ab'
    s0 = State("s0")
    s1 = State("s1")
    s2 = State("s2", accepting=True)

    s0.make_transition("a", s1)
    s0.make_transition("b", s0)

    s1.make_transition("a", s1)
    s1.make_transition("b", s2)

    s2.make_transition("a", s1)
    s2.make_transition("b", s0)

    dfa = DFA(s0, {"a", "b"})
    assert dfa.accepts("ab") is True
    assert dfa.accepts("baaabababab") is True
    assert dfa.accepts("") is False
    assert dfa.accepts("a") is False
    assert dfa.accepts("abb") is False


def test_accepts_rejects_words_containing_symbols_not_in_alphabet():
    s0 = State("s0", accepting=True)
    s0.make_transition("a", s0)

    dfa = DFA(s0, {"a"})
    assert dfa.accepts("aaa") is True
    assert dfa.accepts("aaab") is False


def test_accepts_raises_value_error_on_invalid_dfa():
    s0 = State("s0")
    s1 = State("s1", accepting=True)

    s0.make_transition("a", s1)
    # s0 misses 'b'; invalid DFA for alphabet {a,b}

    dfa = DFA(s0, {"a", "b"})

    with pytest.raises(ValueError):
        dfa.accepts("a")


def test_is_empty_false_if_initial_state_is_accepting():
    s0 = State("s0", accepting=True)
    dfa = DFA(s0, set())
    assert dfa.is_valid() is True
    assert dfa.is_empty() is False
    assert dfa.accepts("") is True


def test_is_empty_true_when_no_reachable_accepting_state_exists():
    s0 = State("s0")
    s1 = State("s1")

    s0.make_transition("a", s1)
    s0.make_transition("b", s0)
    s1.make_transition("a", s1)
    s1.make_transition("b", s0)

    dfa = DFA(s0, {"a", "b"})
    assert dfa.is_valid() is True
    assert dfa.is_empty() is True


def test_is_empty_false_when_some_reachable_accepting_state_exists():
    s0 = State("s0")
    s1 = State("s1")
    s2 = State("s2", accepting=True)

    s0.make_transition("a", s1)
    s0.make_transition("b", s0)
    s1.make_transition("a", s1)
    s1.make_transition("b", s2)
    s2.make_transition("a", s2)
    s2.make_transition("b", s2)

    dfa = DFA(s0, {"a", "b"})
    assert dfa.is_valid() is True
    assert dfa.is_empty() is False


def test_is_empty_raises_value_error_on_invalid_dfa():
    s0 = State("s0")
    s1 = State("s1", accepting=True)

    s0.make_transition("a", s1)  # missing 'b'
    dfa = DFA(s0, {"a", "b"})

    with pytest.raises(ValueError):
        dfa.is_empty()