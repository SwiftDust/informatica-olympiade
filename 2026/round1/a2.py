input: str = input()

numbers = list(input)
alphabet = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")

def main():
    uneven = 0
    even = 0

    for i in range(len(input)):
        num = int(numbers[i])

        if i % 2 == 0:
            uneven += num
        else:
            even += num

    total = uneven * 10 + even
    rest = total % 26
    check = rest + 1

    print(alphabet[check - 1])

main()
