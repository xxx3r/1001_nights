# Who gets to see the other landing?
A skateboarder misses the rail. Another meets it perfectly and slips halfway. A third struggles, recovers and rides away. The photograph at the bottom gives us the last frame. M’s question gives us the experimental instrument. Keep the whole recording.

[The Roads Not Taken](https://github.com/xxx3r/1001_nights/pull/17) asked whether a second future was still available. The Three R’s asked when to look. Now the sleeping learner can replay the same six seconds of imagined movement in several ways. The actual unit here is a simulation step, with no mapping to physical seconds. The awake learner gets one attempt. Its training record needs to say which path really happened.

## The paper and the boundary
Samuel Allen Alexander, Michael Castaneda, Kevin Compher and Oscar Martinez, [Extending Environments to Measure Self-reflection in Reinforcement Learning](https://arxiv.org/abs/2110.06890v3). In the tempting-button example (§3.2), the environment can use what the agent would have done in another situation. The simulation leaves the actual agent untouched. In §5 the Reality Check transformation tests whether an action history is consistent with the policy. It does not measure a sensor residual.

Here we fix an intervention, simulate its consequences and train a cost predictor. A stronger test would ask the learner to predict which intervention its own frozen copy would select on an altered history. Make the environment score that forecast before showing the counterfactual. Compare to another policy, shuffled histories and frequency baselines. Keep the prediction of an action separate from the value of performing it. An agent can know exactly what it would do and still choose badly.

[Memory](https://github.com/xxx3r/1001_nights/pull/10) asks which evidence to retain. [Transfer](https://github.com/xxx3r/1001_nights/pull/18) asks whether prior learning helps a proposer use it. [SOMNIA](https://github.com/xxx3r/1001_nights/issues/15) keeps those questions separate.
