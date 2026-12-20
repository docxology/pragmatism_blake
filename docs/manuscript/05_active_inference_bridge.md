# Active Inference as a Framework for Reading Blake and Pragmatism {#sec:aif}

> "The agent does not passively record sensory impressions; rather, it is ceaselessly engaged in prediction, and through action upon the world, in the verification or falsification of those predictions."
> — Parr, Pezzulo, and Friston, *Active Inference* [2022][@parr2022]

### The Triadic Synthesis: Connecting Blake, Pragmatism, and Friston

We compare Blake's visionary writing and American pragmatism across inquiry, truth, experience, social selfhood, anti-representationalism, and synergetics. Active Inference offers mathematical models of perception, action, and social learning that can sharpen some of those comparisons. The equations describe probabilistic agents with specified observations, beliefs, and generative models. The correspondences with Blake's texts and pragmatist arguments are readings developed in this manuscript.

The literature offers related proposals. Pietarinen and Beni explore Active Inference as a model for Peircean abduction [@pietarinen2021]. Gallagher connects classical pragmatism to enactivism and predictive processing [@gallagher2022]. Bruineberg, Kiverstein, and Rietveld develop an enactive interpretation of Active Inference [@bruineberg2018]. *The Pragmatic Turn* places action-oriented accounts in a wider conversation in cognitive science [@engel2016]. This section brings Blake into that conversation.

### The Free Energy Principle: A Primer on Action and Belief

For observations $y$ and a specified generative model $m$, variational **free energy** $F$ is an upper bound on surprisal (negative log evidence):
\begin{equation}\label{eq:free_energy}
F = -\ln p(y|m) + D_{KL}(q(x) \| p(x|y,m))
\end{equation}
where:

- $p(y|m)$ is the marginal likelihood (model evidence)
- $q(x)$ is the approximate posterior (the agent's beliefs)
- $D_{KL}(q(x) \| p(x\mid y,m))$ is the Kullback–Leibler divergence from the approximate posterior $q(x)$ to the model posterior $p(x\mid y,m)$

For fixed observations and a fixed model, updating $q(x)$ to minimize $F$ reduces the divergence from the model posterior. In discrete-state models with planning, policy selection instead favors policies $\pi$ with lower expected free energy $G(\pi)$, evaluated over possible future observations. The model uses $G$ to evaluate policies based on predicted consequences [@ramstead2020, §2.5]. We use the distinction between revising beliefs and choosing interventions to compare Active Inference with the pragmatist rejection of the spectator theory.

#### *America a Prophecy* as a Case Study in Free Energy Dynamics

Blake's *America a Prophecy* (1793) can be read alongside a model of free energy dynamics.[@blake_america] The poem's central conflict—between Orc (revolutionary energy) and Urizen (repressive reason)—provides material for an Active Inference reading:

**Orc and model revision.** Orc's red flames suggest the disruption that can prompt a revision of settled expectations. The poem provides an analogy for encountering evidence an existing model handles poorly.

**Urizen and rigid expectations.** Albion's Angel sends out plagues, which recoil before Urizen appears (*America*, plate 14, lines 18–20 and 35; Erdman 56). Urizen later opens his stores of ice and snow (*America*, plate 16, lines 9–10; Erdman 57) [@blake_america; @erdman1988]. This second image suggests a model that gives prior beliefs greater weight than incoming observations.

![*Orc and Urizen.* An AI-generated illustration contrasting Orc's red flames with Urizen's stores of ice and snow. The juxtaposition illustrates a proposed comparison between model revision and rigid expectations.](figures/orc_urizen_dynamics.png){#fig:orc_urizen}

### Nine Interpretive Correspondences

Building on the Blake–Active Inference synthesis, we can now place pragmatism as the third vertex of a triangular correspondence:

The triadic synthesis diagram illustrates the three-way conceptual mapping structuring this manuscript. Blake's dynamic, mythological vocabulary (e.g., "Cleansing the Doors of Perception") maps onto Pragmatism's action-oriented epistemology (e.g., "Inquiry as Active Engagement"), which in turn maps onto the formal mathematical constructs of Active Inference (e.g., "Free Energy Minimization"). The diagram organizes proposed parallels among prophetic poetry, democratic philosophy, and Bayesian neuroscience.

![*The Triadic Synthesis: Blake × Pragmatism × Active Inference.* Three-way conceptual mapping showing proposed connections across Blake's prophetic vocabulary, the pragmatist tradition of action-oriented epistemology, and the formal mathematics of Active Inference. Six convergence nodes mediate the triangle. Edge annotations detail specific correspondences: Doors $\leftrightarrow$ Transaction, Imagination $\leftrightarrow$ Tools, Inquiry $\leftrightarrow$ Free Energy Minimization, Markov Blanket $\leftrightarrow$ Doors of Perception, among others.](figures/triadic_bridge.png){#fig:triadic_bridge}

| Theme | Blake | Pragmatism | Active Inference |
|-------|-------|-----------|-----------------|
| **Boundary** | Doors of Perception | Organism-environment transaction (Dewey) | Markov Blanket $B = \{s, a\}$ |
| **Vision** | Fourfold Vision | Pluralism and fallibilism (James, Peirce) | Hierarchical depth of generative model |
| **States** | Newton's Sleep | Dogmatism / Tenacity (Peirce) | Prior dominance: $\pi_{prior} \gg \pi_{sensory}$ |
| **Imagination** | "Human Existence itself" | Ideas as tools (James, Dewey) | Generative model $p(o, \theta)$ |
| **Time** | "Eternity in an Hour" | Temporal horizon of inquiry (Peirce) | Planning over multiple time horizons |
| **Space** | "World in a Grain of Sand" | Radical empiricism—relations as experienced (James) | Generative models at multiple scales |
| **Action** | Cleansing the Doors | Method of Science / experimental inquiry (Peirce, Dewey) | Policy selection using expected free energy $G(\pi)$ |
| **Collectives** | Building Jerusalem | Community of inquirers (Peirce) / Democracy (Dewey) | Shared generative models / TTOM |
| **Architecture** | Four Zoas | Six themes of pragmatism (Bernstein) | Illustrative analogy with factorized inference |

: Triadic Synthesis Atlas: Nine Blake–Pragmatism–Active Inference correspondences. {#tbl:nine_correspondences}

### Detailed Mappings of the Triadic Synthesis

#### 1. The Doors as Markov Blanket: The Topography of Perception

The manuscript compares Blake's “doors of perception” with the Markov blanket because both prompt questions about how a boundary mediates interaction [@friedman2026]. In the model, the blanket specifies conditional independence. Revising beliefs in response to observations supplies the analogy for “cleansing” the doors.

#### 2. Inquiry as Free Energy Minimization: The Engine of Belief Updating

Peirce's account of inquiry—the struggle from doubt to settled belief—offers a way to read the Active Inference cycle:[@peirce1877]

1. **Doubt.** Unexpected observations can unsettle a belief.
2. **Inquiry.** An agent can revise beliefs under current evidence and choose interventions that yield new evidence.
3. **Settled belief.** A revised account can explain the observations that prompted inquiry.
4. **Self-correction.** New evidence may reopen inquiry.

Peirce's four methods of fixing belief correspond to different strategies for minimizing free energy:

| Peirce's Method | FE Strategy | Failure Mode |
|----------------|-------------|-------------|
| **Tenacity** | Inflate prior precision; ignore evidence | Prediction error accumulates |
| **Authority** | Adopt shared priors uncritically | Fragile to novel environments |
| **A Priori** | Select priors for internal coherence | No empirical grounding |
| **Science** | Update via error-corrected perception and action | Self-correcting |

: Free Energy Strategies for Fixing Belief: Peirce's four methods mapped onto Active Inference strategies for managing precision and reducing model-evidence divergence. {#tbl:fe_strategies}

Pietarinen and Beni sharpen this mapping further in their "Beyond Bayesian Accuracy" programme, arguing that rationality under the FEP should be assessed not by abstract accuracy metrics (such as KL-divergence from a "true" posterior) but by Peirce's *skill scores*—context-sensitive measures of forecasting success in maintaining organismic viability.[@beni2024] On this reading, free energy minimization is not a pursuit of veridical representation but a pragmatic optimization of *skillful coping*: the agent that minimizes free energy most effectively is not the one with the most "accurate" model, but the one whose model enables the most adaptive action. This is precisely the pragmatist redefinition of truth as "what works"—now given formal mathematical expression.

#### 3. Abduction as Active Inference: Hypothesis Testing in the Active Organism

The deepest structural correspondence between Peirce and active inference lies in the logic of **abduction**. Peirce's mature theory of inquiry distinguishes three inferential modes—abduction (hypothesis generation in response to surprise), deduction (deriving testable consequences), and induction (experimentally checking and fixing belief)—which together constitute the self-correcting cycle of scientific inquiry.[@peirce1878] Pietarinen and Beni demonstrate that this triadic cycle maps directly onto the architecture of active inference:[@pietarinen2021]

1. **Abduction** = The generative model produces candidate hypotheses (latent causes) to explain away prediction error. Surprise—elevated free energy—is the trigger for abductive inference, just as Peirce's "real doubt" initiates inquiry.
2. **Deduction** = The model derives expected sensory consequences from each hypothesis, computing predicted observations under the generative model $p(o \mid \theta)$.
3. **Induction** = Belief updating via variational inference—comparing predictions against actual sensory evidence and adjusting posterior beliefs $q(\theta)$ accordingly.

This yields a Peircean reading of free energy minimization: prediction error is the trigger for abduction; the generative model is the space of candidate habits and hypotheses; and free energy minimization is the selection and stabilization of habits that improve skillful coping with the environment.[@beni2021] Beni's work on understanding and explanation within active inference further ties the FEP to Peirce's emphasis on explanatory virtues: model inversion—the process of inferring latent causes from sensory data—is itself a form of Inference to the Best Explanation (IBE), the explanationist norm that Peirce championed under the name "abduction."[@beni2021]

#### 4. The Four Zoas as an Analogy for Factorization

Each Zoa suggests a role found in a generative model or its inference procedure:

| Zoa | Cognitive Faculty | Model Analogue |
|-----|------------------|----------------|
| **Urizen** | Reason & Law | Likelihood $p(o\mid\theta)$ |
| **Luvah** | Passion & Love | Precision weighting |
| **Urthona/Los** | Imagination | Prior $p(\theta)$ |
| **Tharmas** | Instinct & Senses | Sensory observations |

: Interpretive correspondences between the Four Zoas and parts of an inference problem. {#tbl:four_zoas}

A generic mean-field approximation replaces a joint posterior over latent groups $\theta_i$ with a product of variational factors:
\begin{equation}\label{eq:factorized_model}
q(\theta) = \prod_i q_i(\theta_i).
\end{equation}
In this example, $q$ approximates the posterior and the factorization omits dependencies between the groups. The likelihood, prior, precision weighting, and observations in the table have different mathematical roles and do not define the $\theta_i$. The Fall and the restoration of fourfold vision provide literary images for fragmentation and coordination. No model of either transition is specified here.

#### 5. Mathematical Formulation of the Envelope: Formalizing the Blanket

Blake's "doors of perception" map onto the **Markov blanket**—the statistical boundary partitioning internal states $\mu{}$ from external states $\eta{}$. The blanket states $b=(s,a)$ consist of sensory states (inputs) and active states (outputs):

\begin{equation}\label{eq:markov_blanket}
\eta \perp \mu \mid b: \quad p(\eta, \mu | b) = p(\eta | b) \cdot p(\mu | b)
\end{equation}

The blanket describes a conditional-independence structure. Within a model that has such a structure, changes in how an agent weighs prior beliefs and sensory observations can affect belief updating. Blake's imagery gives us a way to discuss attention to evidence without assigning an objective to the boundary itself.

#### 6. The Pragmatic Community as Multi-Agent Active Inference

Peirce's community of inquirers and Dewey's democratic community find their formal expression in **multi-agent Active Inference**. In this framework, multiple agents share **cultural priors** $\theta_{shared}$ that enable coordinated sense-making:[@veissiere2020]

- Each agent maintains its own generative model $p_i(o, \theta)$
- Shared generative models emerge through **Thinking Through Other Minds (TTOM)**—what Veissière, Constant, Ramstead, Friston, and Kirmayer formalize as the variational capacity to model other agents' beliefs and intentions[@veissiere2020]
- When two agents use compatible latent variables, $D_{KL}(q_i(\theta) \| q_j(\theta))$ can describe disagreement between their posteriors. Whether that disagreement decreases depends on how the agents update and share evidence.

Blake's "Building Jerusalem" supplies literary imagery for this model of collective coordination: the construction of shared generative models that enable the community to perceive and act in concert—not through authoritarian imposition (Urizen's method) but through the democratic coordination of diverse faculties and perspectives.

#### 7. Variational Semiotics and Peirce's Signs

Milette-Gagnon and colleagues propose a partial formal interpretation of Peirce's sign categories [@milettegagnon2022, pp. 57–62]. In their account, likelihood mappings can play an iconic role and state transitions can play an indexical role. They also discuss how higher-level models can help explain conventional symbols and propose a role for the generative model in interpreting the relation between a sign and what it signifies.

These proposals give us a contemporary vocabulary for exploring how expectations shape interpretation. Peirce's pragmatic maxim concerns the conceivable practical effects of a concept [@peirce1878]. Its comparison with model predictions is an interpretation developed here.

### From Enactivism to Pragmatic Active Inference: Grounding the Models

The convergence we have traced is not merely a retrospective reconstruction; it reflects a living trajectory in contemporary cognitive science. The **pragmatic turn** in philosophy of mind—named and documented by Engel, Friston, and Kragic—marks the shift from representationalist to action-oriented cognitive science, with active inference as its formal backbone.[@engel2016] Gallagher's *Enactivist Interventions* situates active inference and predictive processing as candidates for the mechanistic backdrop to pragmatist theories of perception, action, and social understanding—while cautioning that internalist readings of predictive processing risk betraying the classical pragmatists' emphasis on embodied, situated practice.[@gallagher2017] Clark's foundational review of predictive brains and situated agents provides the computational neuroscience connecting these philosophical traditions to empirical research on neural prediction and active sensing.[@clark2013]

At the frontier of this programme stands Pietarinen's **Synechism 2.0**—a bold extension of Peirce's doctrine of continuity (*synechism*) into bioelectricity, morphogenesis, and emergence under the FEP.[@pietarinen2025] Where Peirce argued that all phenomena are continuous—that mind and matter, self and world, sign and object form an unbroken continuum—Pietarinen and Shumilina propose that the FEP provides the formal apparatus for making this continuity precise: the same variational principles that govern neural inference also govern cellular signaling, developmental morphogenesis, and ecosystem-level coordination. This is synechism given mathematical teeth—and it vindicates Blake's own intuition that "every thing that lives is Holy" not as mystical obscurantism but as a statement about the universal scope of self-organizing, free-energy-minimizing processes.

The pragmatist–enactivist–active inference pipeline thus runs from Peirce's Pragmatic Maxim and doubt–belief dynamics, through Dewey's transactional theory of experience, through Merleau-Ponty's phenomenology of perception, through Varela, Thompson, and Rosch's enactivism, to the contemporary FEP—with Blake's visionary epistemology as an independent, parallel articulation of the same deep structure at every stage.

### The Enduring Memes: A Triple Convergence of Thought

The "enduring memes" of pragmatism—those transmissible intellectual patterns that have spread across disciplines—take on new significance in the triple framework:

| Meme | Pragmatist Origin | Blake | Active Inference |
|---------|----------------|-------|-----------------|
| "Ideas are tools, not mirrors" | James, Dewey | "My business is to Create" | Generative models as instruments |
| "Truth is what works" | James | "Proved was once imagined" | Successful free energy minimization |
| "The end of inquiry" | Peirce | Building Jerusalem | Multi-agent convergence |
| "Learning by doing" | Dewey | Illuminated printing | Perception-action loop |
| "The cable, not the chain" | Peirce | The Four Zoas' integration | Distributed inference |
| "No God's-eye view" | Rorty | "I will not Reason & Compare" | No model transcends its blanket |
| "Democracy as a way of life" | Dewey | Universal Brotherhood of Eden | Shared generative models |

: The Enduring Memes: A Triple Convergence aligning Blake's poetic figures, Pragmatist theories of action, and Active Inference formalisms across seven themes of inquiry. {#tbl:enduring_memes}
