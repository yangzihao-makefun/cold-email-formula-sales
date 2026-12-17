#!/usr/bin/env python3
"""Cold Email Formula Any Sales Team Can Send.

At most 1000 characters, copy-paste ready: subject
variants, a personalised opener with placeholders,
one clear call to action, and a short follow-up.
The formula sells relevance, not features: the
opener names something the prospect already did,
the middle offers one measurable outcome for a
similar team, and the ask is small enough to answer
between meetings. Every bracket is a blank a rep
can fill in under a minute, and the follow-up adds
a new reason instead of repeating "just checking
in", which is the line that gets cold email deleted.
"""

import os

# Revision: follow-up adds a proof point instead of
# repeating the ask; every bracket fills in a minute.


def formula():
    # The whole card, under the 1000-character cap:
    # subjects, opener, outcome, ask, follow-up.
    text = (
        "SUBJECTS: [Company] + [outcome] in [timeframe] / "
        "Quick idea for [team] / Saw [trigger], thought of you\n"
        "OPENER: Hi [Name], saw [specific trigger: launch, "
        "hire, post] at [Company] -- congrats. Teams at that "
        "stage usually hit [pain] next.\n"
        "VALUE: We helped [similar company] cut [pain] by "
        "[number] in [timeframe], without [usual cost].\n"
        "ASK: Worth a 15-minute look at how, Thursday or "
        "Friday? If not, I will close the loop.\n"
        "FOLLOW-UP (day 4): [Name], one detail I skipped: "
        "[new proof point]. Still worth 15 minutes, or "
        "should I send the one-pager instead?"
    )
    assert len(text) <= 1000
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as f:
        f.write(formula() + "\n")
    print(formula())


if __name__ == "__main__":
    main()
