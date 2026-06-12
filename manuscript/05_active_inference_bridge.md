# Active Inference: The Mathematical Formalization of Pragmatic Visionary Epistemology {#sec:aif}

> "The agent does not passively record sensory impressions; rather, it is ceaselessly engaged in prediction, and through action upon the world, in the verification or falsification of those predictions."
> — Parr, Pezzulo, and Friston, *Active Inference* [2022][@parr2022]

### The Triadic Synthesis: Connecting Blake, Pragmatism, and Friston

Throughout this manuscript, we have identified structural convergences between Blake's visionary epistemology and American Pragmatism across six dimensions: inquiry, truth, experience, social selfhood, anti-representationalism, and synergetics. We now propose that **Active Inference**—the process theory derived from Karl Friston's Free Energy Principle (FEP)—provides the formal mathematical framework in which these convergences become precise.

This synthesis is neither idiosyncratic nor speculative. An emerging research programme—spanning biosemiotics, philosophy of cognitive science, and computational neuroscience—has begun to formalize precisely the bridge we construct here. Pietarinen and Beni's award-winning work identifies active inference as the computational realization of Peirce's abductive logic, arguing that free energy minimization *is* formalized abduction under a generative model.[@pietarinen2021] Gallagher frames classical pragmatism as the "conceptual ancestor" of the enactivist and predictive processing traditions in which active inference now operates.[@gallagher2022] Bruineberg, Kiverstein, and Rietveld propose an "enactive interpretation of active inference" that follows "the pragmatic turn in cognitive science"—moving "away from a view of cognition as the rule-governed manipulation of internal representations, to a view of cognition as being essentially action-oriented, and therefore premised on the selection of adequate forms of situationally appropriate action."[@bruineberg2018] And the landmark MIT Press volume *The Pragmatic Turn* explicitly names the shift from representationalist to action-oriented views in cognitive science—a shift whose formal backbone is the Free Energy Principle.[@engel2016] Our manuscript converges with and extends this literature by adding Blake's visionary epistemology as a third vertex, revealing structural isomorphisms that neither the pragmatist-AIF bridge nor Blake scholarship has yet identified.

The claim is not that Blake or the pragmatists anticipated Active Inference, nor that Active Inference "proves" their philosophical positions. Rather, the claim is that all three intellectual traditions—Romantic vision, pragmatist inquiry, and Bayesian neuroscience—independently converged on the same deep structure: **the agent that knows the world by actively engaging with it, whose perception is inference, whose action is hypothesis-testing, and whose selfhood is constituted by the model it maintains**.

### The Free Energy Principle: A Primer on Action and Belief

The FEP posits that any self-organizing system that resists disorder must minimize its variational **free energy** $F$—an upper bound on surprisal (negative log-evidence):
\begin{equation}\label{eq:free_energy}
F = -\ln p(y|m) + D_{KL}(q(x) \| p(x|y,m))
\end{equation}
where:

- $p(y|m)$ is the marginal likelihood (model evidence)
- $q(x)$ is the approximate posterior (the agent's beliefs)
- $D_{KL}$ is the Kullback-Leibler divergence from true to approximate posterior

Free energy minimization is achieved through two complementary processes:

1. **Perception** — updating beliefs $q(x)$ to better match sensory evidence (reducing $D_{KL}$)
2. **Action** — changing the environment to make sensory evidence match predictions (reducing surprisal)

This dual process is the formal expression of the pragmatist rejection of the spectator theory: the agent does not passively observe but actively intervenes to bring world and model into alignment.

#### *America a Prophecy* as a Case Study in Free Energy Dynamics

Blake's *America a Prophecy* (1793) provides a remarkably precise mythological rendering of free energy dynamics.[@blake_america] The poem's central conflict—between Orc (revolutionary energy) and Urizen (repressive reason)—maps directly onto the Active Inference architecture:

**Orc as elevated free energy**: Orc embodies the state in which prediction error is high and the agent's model of the world no longer fits the sensory evidence. His "red flames" are the phenomenological experience of surprise—the organism encountering a world that defies its current generative model. The American revolutionaries, animated by Orc's energy, respond not by updating their beliefs to accommodate the old order but by *active inference*: changing the world to match their new model of how it should be.

**Urizen's "storèd snows" as pathological prior dominance**: In the poem's climax, Urizen descends and pours forth "storèd snows" and opens "his icy magazine" upon the Atlantic (*America*, lines 136–137). This is the formal condition $\pi_{prior} \gg \pi_{sensory}$—the state in which priors so dominate sensory precision that no prediction error can drive belief updating. Urizen's frozen intervention is the Active Inference analogue of Newton's Sleep: a generative model so rigid that it suppresses all evidence of the Infinite.

The plagues' recoiling—"The red fires rag'd! The plagues recoil'd!" (*America*, lines 101)—represents the failure of this strategy. Rigid priors, when confronted with agents who actively engage with their environment rather than passively submitting, cannot maintain their dominance. The "five gates" of Urizen's law-built Heaven are consumed because active agents generate sufficient free energy to overwhelm the prior constraints.

The dialectic of fire and ice is visualized as the mechanics of Active Inference: Orc (left), wreathed in red flames, embodies high-precision prediction error and model-updating force. He confronts Urizen (right), enthroned amid stored snows, representing overly rigid, dominant priors refusing to learn from sensory data. The plagues recoiling across the Atlantic dramatize the system's struggle to minimize free energy through competing strategies of active inference versus rigid perceptual control.

![*Orc and Urizen — Free Energy Dynamics.* Orc (left), wreathed in crimson flames of prediction error, embodies the revolutionary force of model updating — the agent who actively engages with sensory evidence. Urizen (right), enthroned amid "storèd snows" of rigid prior beliefs, represents pathological prior dominance ($\pi_{prior} \gg \pi_{sensory}$). Between them, fire meets ice: the dialectic of Active Inference enacted as mythological confrontation. *America a Prophecy*, lines 91–137; AI-generated illustration.](figures/orc_urizen_dynamics.png){#fig:orc_urizen}

### The Nine Correspondences: A Formal Mapping Atlas

Building on the Blake–Active Inference synthesis, we can now place pragmatism as the third vertex of a triangular correspondence:

The triadic synthesis diagram illustrates the three-way conceptual mapping structuring this manuscript. Blake's dynamic, mythological vocabulary (e.g., "Cleansing the Doors of Perception") maps onto Pragmatism's action-oriented epistemology (e.g., "Inquiry as Active Engagement"), which in turn maps onto the formal mathematical constructs of Active Inference (e.g., "Free Energy Minimization"). The synthesis demonstrates structural isomorphism across three registers: prophetic poetry, democratic philosophy, and Bayesian neuroscience.

![*The Triadic Synthesis: Blake × Pragmatism × Active Inference.* Three-way conceptual mapping revealing structural isomorphism across Blake's prophetic vocabulary, the pragmatist tradition of action-oriented epistemology, and the formal mathematics of Active Inference. Six convergence nodes mediate the triangle. Edge annotations detail specific correspondences: Doors $\leftrightarrow$ Transaction, Imagination $\leftrightarrow$ Tools, Inquiry $\leftrightarrow$ Free Energy Minimization, Markov Blanket $\leftrightarrow$ Doors of Perception, among others.](figures/triadic_bridge.png){#fig:triadic_bridge}

| Theme | Blake | Pragmatism | Active Inference |
|-------|-------|-----------|-----------------|
| **Boundary** | Doors of Perception | Organism-environment transaction (Dewey) | Markov Blanket $B = \{s, a\}$ |
| **Vision** | Fourfold Vision | Pluralism and fallibilism (James, Peirce) | Hierarchical depth of generative model |
| **States** | Newton's Sleep | Dogmatism / Tenacity (Peirce) | Prior dominance: $\pi_{prior} \gg \pi_{sensory}$ |
| **Imagination** | "Human Existence itself" | Ideas as tools (James, Dewey) | Generative model $p(o, \theta)$ |
| **Time** | "Eternity in an Hour" | Temporal horizon of inquiry (Peirce) | Deep temporal modeling $\tau_i = \tau_0 \cdot \gamma^i$ |
| **Space** | "World in a Grain of Sand" | Radical empiricism—relations as experienced (James) | Scale invariance via deep evidence |
| **Action** | Cleansing the Doors | Method of Science / experimental inquiry (Peirce, Dewey) | Free energy minimization $\arg\min_q F$ |
| **Collectives** | Building Jerusalem | Community of inquirers (Peirce) / Democracy (Dewey) | Shared generative models / TTOM |
| **Architecture** | Four Zoas | Six themes of pragmatism (Bernstein) | Factorized model $q(\theta) \approx \prod q(\theta_i)$ |

: Triadic Synthesis Atlas: Nine Blake–Pragmatism–Active Inference correspondences. {#tbl:nine_correspondences}

### Detailed Mappings of the Triadic Synthesis

#### 1. The Doors as Markov Blanket: The Topography of Perception

The structural isomorphism between Blake's "doors of perception" and the Active Inference concept of the Markov Blanket is foundational. As the author has argued elsewhere, the Doors of Perception function as the threshold of prediction—the selectively permeable epistemic boundary across which the organism-environment transaction occurs.[@friedman2026] The "cleansing" of these doors corresponds formally to the optimization of this boundary, reducing the friction (prediction error) between the internal generative model and external sensory states.

#### 2. Inquiry as Free Energy Minimization: The Engine of Belief Updating

Peirce's account of inquiry—the struggle from doubt to settled belief—maps directly onto the Active Inference cycle:[@peirce1877]

1. **Doubt** = Elevated free energy; the model fails to predict sensory evidence.
2. **Inquiry** = Free energy minimization via belief updating (perception) and intervention (action).
3. **Settled belief** = Reduced free energy; the model accounts for available evidence.
4. **Self-correction** = The model remains fallible; new evidence re-elevates free energy, restarting the cycle.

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

#### 4. The Zoas as Factorized Generative Model: Components of Cognitive Architecture

The Four Zoas map onto components of the generative model:

| Zoa | Cognitive Faculty | Model Component |
|-----|------------------|----------------|
| **Urizen** | Reason & Law | Likelihood $p(o\mid\theta)$ |
| **Luvah** | Passion & Love | Precision weighting $\pi{}$ |
| **Urthona/Los** | Imagination | Prior $p(\theta)$ |
| **Tharmas** | Instinct & Senses | Sensory states $s$ |

: The Four Zoas as Factorized Generative Model: Blake's psychological architecture formalized as independent optimization streams that must be integrated to achieve genuine fourfold vision. {#tbl:four_zoas}

The Fall of Albion—the fragmentation of the Zoas—is formalized as the transition from integrated variational inference to a **mean-field approximation**:
\begin{equation}\label{eq:factorized_model}
q(\theta) \approx q(\theta_U) \cdot q(\theta_L) \cdot q(\theta_V) \cdot q(\theta_T)
\end{equation}
This factorization enables computational tractability but introduces the "coordination problem"—exactly Blake's diagnosis of the fallen state, where reason, passion, imagination, and sensation optimize independently rather than jointly.

**Resurrection** (Building Jerusalem) is the re-establishment of the joint distribution: the Zoas returning to coordinated inference, with precision weighting (Luvah) appropriately balancing the contributions of each faculty.

#### 5. Mathematical Formulation of the Envelope: Formalizing the Blanket

Blake's "doors of perception" map onto the **Markov blanket**—the statistical boundary partitioning internal states $\mu{}$ from external states $\eta{}$. The blanket $B = \{s, a\}$ consists of sensory states (inputs) and active states (outputs):

\begin{equation}\label{eq:markov_blanket}
\eta \perp \mu \mid b: \quad p(\eta, \mu | b) = p(\eta | b) \cdot p(\mu | b)
\end{equation}

"Cleansing the doors" = optimizing the Markov blanket's capacity for informative exchange between agent and environment. A "dirty" door—Newton's Sleep—is one where the blanket passes impoverished signals (high prior precision suppresses sensory evidence). A "cleansed" door allows the full richness of environmental structure to inform the generative model.

#### 6. The Pragmatic Community as Multi-Agent Active Inference

Peirce's community of inquirers and Dewey's democratic community find their formal expression in **multi-agent Active Inference**. In this framework, multiple agents share **cultural priors** $\theta_{shared}$ that enable coordinated sense-making:[@veissiere2020]

- Each agent maintains its own generative model $p_i(o, \theta)$
- Shared generative models emerge through **Thinking Through Other Minds (TTOM)**—what Veissière, Constant, Ramstead, Friston, and Kirmayer formalize as the variational capacity to model other agents' beliefs and intentions[@veissiere2020]
- Truth, as Peirce defined it, corresponds to the convergent state of the multi-agent system where $D_{KL}(q_i(\theta) \| q_j(\theta)) \to 0$ as inquiry proceeds

Blake's "Building Jerusalem" is precisely this multi-agent convergence: the construction of shared generative models that enable the community to perceive and act in concert—not through authoritarian imposition (Urizen's method) but through the democratic coordination of diverse faculties and perspectives.

#### 7. Variational Semiotics: Peirce's Signs as Mechanisms of Generative Modeling

Ramstead, Friston, and Hipólito's programme of **variational semiotics** offers a striking formalization of Peirce's sign theory within the active inference framework.[@ramstead2020] Their mapping translates Peirce's semiotic triad into the mathematical components of the generative model:

- **Icons** (signs that resemble their objects) → **A-matrices** (likelihood mappings from hidden states to sensory observations)
- **Indices** (signs causally connected to their objects) → **B-matrices** (state transition dynamics encoding causal regularities)
- **Symbols** (signs related to objects by convention) → **Shared higher-order models** (cultural priors that coordinate interpretation across agents)
- **Interpretants** (the effect of the sign on the interpreter) → **Generative models** themselves (the structured beliefs through which signs acquire meaning)

This variational semiotics programme reveals that Peirce's theory of signs was already, in its deep structure, a theory of generative modeling—a set of claims about how organisms maintain structured probabilistic models of their environment and coordinate those models through shared sign systems. The pragmatist maxim—"consider what effects, that might conceivably have practical bearings, we conceive the object of our conception to have"—becomes, under this formalization, a statement about the counterfactual depth of the generative model: meaning *is* the space of predicted consequences.[@peirce1878]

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

: The Enduring Memes: A Triple Convergence aligning Blake's poetic figures, Pragmatist theories of action, and Active Inference formalisms across six core dimensions of inquiry. {#tbl:enduring_memes}
