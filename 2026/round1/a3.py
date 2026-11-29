amount_input: str = input()
amount = int(amount_input)

ALPHABET = "abcdefghijklmnopqrstuvwxyz"
NUMERICALS = "0123456789"
SYMBOLS = "+_)(*&^%$#@!./,;{}"

def main():
    for i in range(amount):
        password_input = input()
        checksum = password_checksum(password_input)

        if checksum == 0:
            print("voldoet wel")
        else:
            print(f"voldoet niet {checksum}")

def password_checksum(password: str) -> int:
    criteria_met = [False] * 6
    first_criterion_unmet = 0

    for token in password:
        if token in ALPHABET:
            criteria_met[0] = True
        elif token in ALPHABET.upper():
            criteria_met[1] = True
        elif token in NUMERICALS:
            criteria_met[2] = True
        elif token in SYMBOLS:
            criteria_met[3] = True

    if not len(password) < 12:
        criteria_met[4] = True
    if not len(password) > 30:
        criteria_met[5] = True

    for i in range(len(criteria_met)):
        if not criteria_met[i]:
            return i + 1

    return 0

main()
