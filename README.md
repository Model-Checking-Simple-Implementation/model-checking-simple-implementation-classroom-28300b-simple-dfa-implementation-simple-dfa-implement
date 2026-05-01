# Simple DFA Implementation
As our first blog on Model Checking described Deterministic Finita Automata (DFA), we want to implement them as a python class.

### State class
To acheive this, we defined a class `State` which represents a state of a DFA, and to which we can make a transition to another state with a given letter of some alphabet using the method `make_transition`. It creates a transition with the given letter if it did not already exist, or overwrites the end-state of the transition if it does. We can also read letters and words from a state using the methods `read_letter` and `read_word` which return the state we arrive at after reading the letter/word. 

### DFA class
A `DFA` object is defined only through an initial state of type `State` and an alphabet (a set of letters). The other states of the DFA can be reached through graph traversal from the initial states. This guarantees that our DFA does not contain any non-reachable state. The class has mainly three methods:
* `is_valid` checks whether the current graph is a valid DFA. This includes the fact that every state has a transition with every letter of the alphabet. We do not worry about the case of multiple transitions of the same letter, as it is excluded by our definition of the `State` class: `make_transition` does not add a new transition, but overwrites the existing one.
* `accpets` checks whether the DFA accepts a given word.
* `is_empty` checks whether the DFA accepts any word at all or if it accepts the empty language.

Implement the methods for the `State` and `DFA` classes.
