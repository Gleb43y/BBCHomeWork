def normalize_text(text):
    punctuation = ".,!?:;"
    clean = ""
    for ch in text:
        if ch.isalnum() or ch in punctuation or ch == "-":
            clean += ch
        else:
            clean += " "

    clean = " ".join(clean.split())
    answer = ""
    for ch in clean:
        if ch in punctuation:
            answer = answer.rstrip(" ")
            if answer.endswith(ch):
                continue
        answer += ch

    return answer.capitalize()
