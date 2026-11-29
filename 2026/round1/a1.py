from collections import Counter

input: str = input()

word_list = list(input)
freq = Counter(input)
sorted_word_list = sorted(word_list, key=lambda x: -freq[x])
freq_map = {}

solution = []

def main():
    upper = 0

    for i in range(len(sorted_word_list)):
        if sorted_word_list[i] not in freq_map:
            freq_map.update({sorted_word_list[i]: 1})
        else:
            count = freq_map[sorted_word_list[i]] + 1
            freq_map.update({sorted_word_list[i]: count})

    for key, value in freq_map.items():
        upper = max(upper, value)

        if value == upper and key not in solution:
            solution.append(key)

    sorted_solution_list = sorted("".join(solution))
    sorted_solution = "".join(sorted_solution_list)
    print(sorted_solution)

main()
