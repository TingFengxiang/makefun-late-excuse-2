#!/usr/bin/env python3
"""Entry for make.fun "Funniest One-Line Excuse for Being Late" bounty.

Prints the entry text (one line, 194 characters, under the 200-character cap).
"""

# The excuse is built from its four beats, so the pile-up is visible
# in the code as well as in the line:
#   - mishap 1: the calendar moved itself to 3 a.m.
#   - mishap 2: the cat sat on the snooze button in solidarity
#   - mishap 3: the elevator filed a formal complaint about my timing
#   - the sign-off: I am here now, and the cat sends its regards
MISHAP_1 = "My calendar invite moved itself to 3 a.m.,"
MISHAP_2 = "my cat sat on the snooze button in solidarity,"
MISHAP_3 = "and the elevator filed a formal complaint about my timing."
SIGN_OFF = "I am here now, and the cat sends its regards."

print(f"{MISHAP_1} {MISHAP_2} {MISHAP_3} {SIGN_OFF}")
