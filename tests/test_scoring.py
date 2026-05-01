import unittest

from winwin_agents.models import Option, Stakeholder
from winwin_agents.scoring import nash_social_welfare, pareto_frontier, build_proposal


class ScoringTests(unittest.TestCase):
    def test_utility_respects_signed_weights(self):
        stakeholder = Stakeholder(name="A", weights={"cost": -1.0, "quality": 1.0})
        low_cost = Option(name="low", effects={"cost": -0.5, "quality": 0.2})
        high_cost = Option(name="high", effects={"cost": 0.8, "quality": 0.2})
        p1 = build_proposal("p1", [stakeholder], {"issue": low_cost}, "test")
        p2 = build_proposal("p2", [stakeholder], {"issue": high_cost}, "test")
        self.assertGreater(p1.utilities["A"], p2.utilities["A"])

    def test_nash_social_welfare_penalizes_imbalance(self):
        balanced = nash_social_welfare({"a": 70, "b": 70})
        imbalanced = nash_social_welfare({"a": 100, "b": 40})
        self.assertGreater(balanced, imbalanced)

    def test_pareto_frontier_filters_dominated(self):
        stakeholders = [Stakeholder(name="A", weights={"x": 1}), Stakeholder(name="B", weights={"x": 1})]
        strong = Option(name="strong", effects={"x": 0.8})
        weak = Option(name="weak", effects={"x": 0.1})
        p1 = build_proposal("p1", stakeholders, {"issue": strong}, "test")
        p2 = build_proposal("p2", stakeholders, {"issue": weak}, "test")
        frontier = pareto_frontier([p1, p2])
        self.assertEqual([p.proposal_id for p in frontier], ["p1"])


if __name__ == "__main__":
    unittest.main()
