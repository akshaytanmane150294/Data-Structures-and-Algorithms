
def fullJustify(words, maxWidth):
    res = []
    i = 0

    while i < len(words):
        line_len = len(words[i])
        j = i + 1

        # Try to fit as many words as possible
        while j < len(words) and line_len + 1 + len(words[j]) <= maxWidth:
            line_len += 1 + len(words[j])
            j += 1

        gaps = j - i - 1  # window len i se j
        line = ""

        # Case 1: Last line OR single word
        if j == len(words) or gaps == 0:
            for k in range(i, j):
                line += words[k]
                if k < j - 1:
                    line += " "

            # Fill remaining spaces at end
            line += " " * (maxWidth - len(line))

        else:
            # Fully justify
            total_chars = sum(len(words[k]) for k in range(i, j))
            total_spaces = maxWidth - total_chars

            space = total_spaces // gaps
            extra = total_spaces % gaps

            for k in range(i, j):
                line += words[k]
                if k < j - 1:
                    # Extra space goes to left gaps first
                    spaces_to_add = space + (1 if extra > 0 else 0)
                    line += " " * spaces_to_add
                    extra -= 1

        res.append(line)
        i = j

    return res


print(fullJustify(["This", "is", "an", "example",
      "of", "text", "justification."], 16))
