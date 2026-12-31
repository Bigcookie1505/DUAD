text =  "python-variable-function-computer-monitor"


def sort_words(text):
    words = text.split("-")
    words.sort()
    return "-".join(words)


result = sort_words(text)
print(result)