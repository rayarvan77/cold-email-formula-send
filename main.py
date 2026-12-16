"""Cold email formula entry: writes the formula text to /output/entry.txt."""
import os

FORMULA = """SUBJECT (pick one):
1. {{Company}} + {{outcome}}?
2. quick idea for {{team}}
3. saw {{trigger}} - one thought
4. {{FirstName}}, worth 12 min?
5. how {{peer}} cut {{pain}}

Hi {{FirstName}} - saw {{trigger: new hire / launch / post}} at {{Company}}; that usually means {{pain}} lands on your team next. {{Peer}} used {{product}} to {{result + number}} in {{timeframe}}, without {{usual cost or hassle}}.

Worth a look? I can show the exact setup in 12 minutes - Tue 10:30 or Wed 14:00 your time? Reply "Tue" or "Wed" and I will send the invite. If it is not relevant, reply "no" and I will close the loop.

- {{YourName}}, {{product}}

FOLLOW-UP (day 3, same thread):
{{FirstName}} - one useful bit: {{peer}}'s first win was {{specific tactic + result}}, and it took {{time}}. Want the 3-step version they used? Reply "send" and it is yours, no call needed.

DAY 7: Should I close this out, {{FirstName}}? If {{pain}} is a later problem, reply "later" and I will check back in {{month}}."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(FORMULA)


if __name__ == "__main__":
    main()
