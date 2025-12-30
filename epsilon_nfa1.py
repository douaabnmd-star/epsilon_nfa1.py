# -------------------------------
# Task 1: Read the NFA
# -------------------------------

def read_nfa():
    states = {0, 1, 2}
    alphabet = {'a', 'b'}          # بدون ε
    start_state = 0
    final_states = {2}

    # transitions[state][symbol] = set(states)
    transitions = {
        0: {'ε': {1}},
        1: {'a': {1}, 'b': {2}},
        2: {}
    }

    return states, alphabet, start_state, final_states, transitions


# -------------------------------
# Task 2: ε-closure
# -------------------------------

def epsilon_closure(state, transitions):
    stack = [state]
    closure = {state}

    while stack:
        s = stack.pop()
        for nxt in transitions.get(s, {}).get('ε', set()):
            if nxt not in closure:
                closure.add(nxt)
                stack.append(nxt)

    return closure


def all_epsilon_closures(states, transitions):
    closures = {}
    for s in states:
        closures[s] = epsilon_closure(s, transitions)
    return closures


# -------------------------------
# Task 3: New transitions without ε
# -------------------------------

def remove_epsilon_transitions(states, alphabet, transitions, closures):
    new_transitions = {s: {} for s in states}

    for s in states:
        for a in alphabet:
            reachable = set()
            for c in closures[s]:
                for nxt in transitions.get(c, {}).get(a, set()):
                    reachable |= closures[nxt]
            if reachable:
                new_transitions[s][a] = reachable

    return new_transitions


# -------------------------------
# Task 4: New final states
# -------------------------------

def new_final_states(states, closures, old_finals):
    new_finals = set()
    for s in states:
        if closures[s] & old_finals:
            new_finals.add(s)
    return new_finals


# -------------------------------
# Task 5: Display automaton
# -------------------------------

def display_nfa(states, start_state, final_states, transitions):
    print("States:", states)
    print("Start state:", start_state)
    print("Final states:", final_states)
    print("Transitions:")
    for s in transitions:
        for a in transitions[s]:
            print(f"  {s} --{a}--> {transitions[s][a]}")


# -------------------------------
# MAIN
# -------------------------------

states, alphabet, start, finals, transitions = read_nfa()

closures = all_epsilon_closures(states, transitions)
print("ε-closures:")
for s in closures:
    print(f"  ε-closure({s}) = {closures[s]}")

new_transitions = remove_epsilon_transitions(
    states, alphabet, transitions, closures
)

new_finals = new_final_states(states, closures, finals)

print("\nNFA without ε-transitions:")
display_nfa(states, start, new_finals, new_transitions)