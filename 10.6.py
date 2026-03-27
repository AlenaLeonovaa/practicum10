def limited_mtssage(text):
    """Checks the length of the message and returns it in its entirety,
  if it does not exceed 160 characters, or the first 160 characters,
  if it exceeds."""
    if len(text) < 160:
        return text
    return text[:160]


if __name__ == '__main__':
    print((limited_mtssage('A' * 200)))
