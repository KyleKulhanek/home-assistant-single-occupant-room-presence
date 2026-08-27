# Design notes

This pattern tracks evidence, not ground truth. Motion sensors report recent activity and often remain active for a manufacturer-defined timeout. Overlap is useful: when the destination fires before the origin clears, the automation learns a plausible transition.

The previous-room preference handles the common case where someone briefly enters a small adjoining space and returns. The any-active fallback handles overlapping clear events without a floor-plan-specific decision tree. For multiple occupants, use per-person signals or a Bayesian/multi-target presence system instead.
