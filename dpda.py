# function that reverses the stack: top is at end; display top on the left like the slides
def stack_to_string(stack):
    if not stack:
        return "e"
    return "".join(reversed(stack))

# helper function that checks if the input is empty and if not returns an unread input
def unread_input_string(input, i): # here, the input is the whole input string and i is the curr position of the input pointer
    if i >= len(input):
        return "e"
    return input[i:]

# function that takes an input and simulates the DPDA work from ppts 6 & 7
def simulate_dpda(input):
    state = "p" # default state is p
    i = 0
    stack = []
    step = 0 # number of steps for the outputs
    rows = []

    # helper function to add one row to the output
    def add_row(delta_used="--", r_used="--"):
        nonlocal step # nonlocal used to acquire the step var from the main function -- simulate_dpda
        rows.append({
            "step": step,
            "state": state,
            "unread": unread_input_string(input, i),
            "stack": stack_to_string(stack),
            "delta": delta_used,
            "rule": r_used
        })
        step += 1

    add_row("--", "--")  # step 0, initial row

    while True: # keep running forever until explicitly stop with break
        next_sym = input[i] if i < len(input) else None # Initiates next symbol from the next input index
        top = stack[-1] if stack else None # initiates stack at -1

        # Rule 1: state p, stack is empty
        if state == "p" and not stack:
            state = "q"
            stack.append("S")
            add_row("1", "--")

        # Rule 2: state q with next symbol a
        elif state == "q" and next_sym == "a":
            state = "qa"
            i += 1
            add_row("2", "--")

        # Rule 3: c
        elif state == "qa" and top == "a":
            stack.pop()
            state = "q"
            add_row("3", "--")

        # Rule 4: state q with next symbol b
        elif state == "q" and next_sym == "b":
            state = "qb"
            i += 1
            add_row("4", "--")

        # Rule 5: state qb with top b
        elif state == "qb" and top == "b":
            stack.pop()
            state = "q"
            add_row("5", "--")

        # Rule 6: state q with next symbol $ and stack is empty
        elif state == "q" and next_sym == "$" and not stack:
            state = "q$"
            i += 1
            add_row("6", "--")
            break

        # Rule 7: S -> aSb -- pops S and adds aSb in the correct order
        elif state == "qa" and top == "S":
            stack.pop()
            stack.append("b")
            stack.append("S")
            stack.append("a")
            add_row("7", "S -> aSb")

        # Rule 8: S -> e -- state qb with top S
        elif state == "qb" and top == "S":
            stack.pop()
            add_row("8", "S -> e")

        # Rule 9: if anything else comes in --> reject
        else:
            state = "stuck"
            add_row("--", "--")
            break

    return rows


def print_trace(input_str):
    rows = simulate_dpda(input_str)
    print(f"\nInput: {input_str}")
    print(f"{'Step':<6} {'State':<8} {'Unread Input':<20} {'Stack':<20} {'Δ Used':<8} {'R Used'}")
    for r in rows:
        print(f"{r['step']:<6} {r['state']:<8} {r['unread']:<20} {r['stack']:<20} {r['delta']:<8} {r['rule']}")
    final = rows[-1]["state"]
    result = "ACCEPTED" if final == "q$" else "REJECTED"
    print(f"\n Final state: {final}  |  Result: {result}")
    print()


if __name__ == "__main__":
    print_trace("ab$")

    inputs = ["aabb$", "aaabbb$", "aaaabbbb$", "aaaaabbbbb$", "aaaaaabbbbbb$"]
    labels = ["a²b²$", "a³b³$", "a⁴b⁴$", "a⁵b⁵$", "a⁶b⁶$"]

    for label, inp in zip(labels, inputs):
        print(f"{label}")
        print_trace(inp)