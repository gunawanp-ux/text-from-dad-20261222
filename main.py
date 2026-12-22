"""Text From Dad: one dad reply, 160 characters or fewer."""

LINE = (
    "I'm not paying $14 for an app that tells me it's raining. "
    "I have a window. Also your tire looked low Sunday, check it "
    "before the highway. Love, Dad."
)


def main() -> None:
    assert len(LINE) <= 160, len(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
