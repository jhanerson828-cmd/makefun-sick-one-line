"""Sick-day excuse: one sneeze, one line, zero attendance."""


def excuse() -> str:
    parts = [
        "I can't come in: I sneezed so hard my calendar filed a restraining order,",
        "and HR approved its sick leave instead.",
    ]
    return " ".join(parts)


if __name__ == "__main__":
    print(excuse())
