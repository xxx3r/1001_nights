# The surf school with three teachers
One instructor points toward the wave that nobody understands. A second watches for the wave the student could have ridden with a different decision. A third notices that the student keeps looking at the light on the water. The three teachers disagree about what deserves the next hour of practice.

## The difficult wave
[Reward-Free Curricula for Training Robust World Models](https://arxiv.org/abs/2306.09205v2) motivates distinguishing high estimated error from rapid error reduction. Our tiny curriculum samples histories for a behavior probe using measured errors. The original work trains world models. Neither ensemble disagreement nor a reward-free minimax guarantee transfers to this result.

## The avoidable miss
[Improving Regret Approximation for Unsupervised Dynamic Environment Generation](https://arxiv.org/abs/2601.14957) separates dynamic generation and Maximised Negative Advantage. Its equations 7–10 motivate comparing alternatives over time. Here a simulator can evaluate all six local choices directly. Our sampling signal is a realized cost gap. It does not implement MNA or DEGen. Failure of every allowed sequence means no completion regret on that particular tape, but choices can still differ greatly in severity and cost.

## The light on the water
[Learning Task-Sufficient World Models by Synergizing Agentic Exploration and Structured Modeling](https://storage.googleapis.com/lacuna-pdfs-lunar-airport-385023/pdfs/a4/c7/a4c7f77ff4538e3333057f69a43b261042cb85032cae7cb0745b19b152115032.pdf) combines probing skills, representation structure and an adaptive curriculum. The curriculum includes reward prediction as well as dynamics disagreement (equation 6). We used a known mask and controlled perturbations. Discovering a mask and selecting skills remain open.

## The long wave and the mirror
[Bounou and LeCun](https://arxiv.org/abs/2612.27954v1) inspired the multiple-shooting comparison. Our gain-only diagnostic uses a quadratic penalty, not their PALM optimizer. [Alexander et al.](https://arxiv.org/abs/2110.06890v3) ask what happens when the environment can simulate hypothetical agent behavior. Our evaluator can score an external forecast. An internally self-reflective learner remains a separate hypothesis.

The skateboarder taught us to watch the whole rail. The goalie taught us to reassess the present. The surfer adds one more question. If practice had gone perfectly, was any route through this wave available with the information and actions we gave the student?
