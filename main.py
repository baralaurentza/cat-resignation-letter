import os

# The cat's one-line resignation letter, 25 words max.
#
# Tournament notes, from the comedy-writer and
# one-liner-tournament skills:
# - Formal memo voice first: coolly polite, corporate,
#   the note left on the kitchen counter at dawn.
# - Terms of employment made specific: the 6 a.m. yowling
#   was the job, and management has failed the review.
# - The turn: the cat is not quitting the house, it is
#   resigning from the human, effective immediately,
#   while obviously staying on the warmest chair.
# - Relatable to every cat owner, original angle, tight
#   phrasing, one line under the word gate.

LINE = (
    "Dear Management, I resign effective immediately: the 6 a.m. "
    "yowling was my job, and your performance review was overdue."
)



# Revision: performance review punchline kept, memo formal.
# Second pass: coolly polite, 6 a.m. yowling stays specific.
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


main()
