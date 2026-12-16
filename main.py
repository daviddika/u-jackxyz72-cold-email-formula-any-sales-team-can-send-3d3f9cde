import os

ENTRY = """SUBJECT — pick one:
1. [Company]: [outcome] without [pain]?
2. Saw [short trigger] — one idea
3. How [similar company] got [result]
4. Idea for [team] at [Company]

Hi [First name],

Saw [trigger: e.g. launch/hire/expansion] at [Company] — congrats. That usually means [team] starts losing [hours/$] to [specific pain]. Happening there?

[Product] helps [role/team] [outcome] by [plain-English how], without [usual hassle]. [Similar company] used it to [result + metric + timeframe].

Reply "send" for a 3-bullet plan tailored to [Company] and [trigger] — no call, no deck.

[Your name]
[Role], [Product]

P.S. Wrong person? Reply with the right name; I won't chase you.

FOLLOW-UP (day 3, same thread):
[First name] — one useful thing either way: [specific tip/benchmark/checklist for the pain]. [Product] does that for [team] automatically. Want the 2-minute version for [Company]? Reply "yes". Timing off? Reply "later" and I'll close the loop.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
