def word_count(text):
    return len(text.split(" "))


def title_case(text):
    return " ".join(word[0].upper() + word[1:] for word in text.split(" "))


def truncate(text, limit):
    if len(text) > limit:
        return text[:limit] + "..."
    return text


def is_blank(text):
    return text.strip() == ""


def initials(text):
    return "".join(word[0] for word in text.split())
