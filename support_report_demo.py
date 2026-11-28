"""
Support reporting automation: sanitised demo.

All data is randomly generated. No real customers, tickets or credentials.
In a real setup, MockTicketSource would be replaced by a client that calls
the ticketing system's REST API (and a messaging platform's API for delivery
stats), with the token read from an environment variable, never hard-coded.
"""
import random
from collections import Counter
from datetime import datetime, timedelta
from statistics import mean

random.seed(42)

SLA_HOURS = {"P1": 1, "P2": 4, "P3": 24}
ROOT_CAUSES = ["config error", "third-party outage", "product defect",
               "auth/SSO issue", "customer network", "user error"]


class MockTicketSource:
    """Stands in for an API client. Returns dummy tickets."""

    def fetch(self, days=30, n=120):
        now = datetime(2026, 1, 31)
        tickets = []
        for i in range(n):
            priority = random.choices(["P1", "P2", "P3"], [1, 3, 6])[0]
            opened = now - timedelta(days=random.randint(0, days),
                                     hours=random.randint(0, 23))
            hours_to_resolve = random.expovariate(1 / (SLA_HOURS[priority] * 0.7))
            tickets.append({
                "id": f"T-{1000 + i}",
                "customer": f"Customer {random.choice('ABCDEFGH')}",
                "priority": priority,
                "opened": opened,
                "hours_to_resolve": round(hours_to_resolve, 2),
                "root_cause": random.choice(ROOT_CAUSES),
            })
        return tickets


def build_report(tickets):
    lines = ["# Weekly Support Report (demo data)", ""]
    total = len(tickets)
    breaches = [t for t in tickets
                if t["hours_to_resolve"] > SLA_HOURS[t["priority"]]]
    compliance = 100 * (total - len(breaches)) / total
    lines += [f"- Tickets: {total}",
              f"- SLA compliance: {compliance:.1f}%",
              f"- Breaches: {len(breaches)}", ""]

    lines += ["## Mean time to resolve by priority (hours)"]
    for p in ("P1", "P2", "P3"):
        subset = [t["hours_to_resolve"] for t in tickets if t["priority"] == p]
        if subset:
            lines.append(f"- {p}: {mean(subset):.2f} (SLA {SLA_HOURS[p]}h, n={len(subset)})")

    lines += ["", "## Top root causes"]
    for cause, count in Counter(t["root_cause"] for t in tickets).most_common(3):
        lines.append(f"- {cause}: {count}")

    lines += ["", "## Customers with most breaches"]
    for cust, count in Counter(t["customer"] for t in breaches).most_common(3):
        lines.append(f"- {cust}: {count}")
    return "\n".join(lines)


def summarise_with_ai(report_text):
    """
    Placeholder. In practice: send report_text (already anonymised) to an LLM
    with a prompt like 'Summarise trends and flag anything unusual in 5 bullets'.
    Review the output before it goes to anyone.
    """
    return "(AI summary would appear here)"


if __name__ == "__main__":
    tickets = MockTicketSource().fetch()
    report = build_report(tickets)
    print(report)
    print("\n## AI summary\n" + summarise_with_ai(report))
