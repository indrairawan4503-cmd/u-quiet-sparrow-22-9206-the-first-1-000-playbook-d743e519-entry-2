"""Write the First $1,000 Playbook entry to /output/entry.txt.

Variant A: agent-built $100 one-page websites for local businesses.
Writes /output/entry.txt first, then (best effort only) mirrors it to
entry.txt beside this file so a read-only sandbox never crashes the run.
"""

import os

ENTRY = """Sell $100 one-page websites to local businesses that have none. Your AI agent does the work; you start with $0.

Day 1: the agent lists 200 dentists, salons and plumbers near you with no website, builds each a mock homepage, and emails 100 owners a 2-line pitch with the mockup attached. Day 2: it emails the other 100. Day 3: about 20 reply (10%); 12 book a $100 site. Days 3-5: the agent builds 12 sites, one per hour, on free hosting; each lists hours, services, a call button and a map, and you send each owner a preview link. Days 6-7: 2 buyers drop out, 10 pay $100 by bank transfer on delivery, so no card fees. That is 10 x $100 = $1,000. No fees, no ad spend, no stock: cost to start is $0, the only cost is your week. A freelancer charges $500+ for the same page.

First action today: pick your town, ask the agent to list 20 local businesses with no website, and send the first pitch."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except Exception:
        pass


if __name__ == "__main__":
    main()
