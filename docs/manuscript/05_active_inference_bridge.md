# Active Inference as a Framework for Reading Blake and Pragmatism {#sec:aif}

Parr, Pezzulo, and Friston describe perception as inference from observations. They explain how action can help an agent gather observations that test its expectations [@parr2022, p. 200].

### The Triadic Synthesis: Connecting Blake, Pragmatism, and Friston

We compare Blake's visionary writing and American pragmatism across inquiry, truth, experience, social selfhood, anti-representationalism, and synergetics. Active Inference offers mathematical models of perception, action, and social learning that can sharpen some of those comparisons. The equations describe probabilistic agents with specified observations, beliefs, and generative models. The correspondences with Blake's texts and pragmatist arguments are readings developed in this manuscript.

The literature offers related proposals. Pietarinen and Beni explore Active Inference as a model for Peircean abduction [@pietarinen2021]. Gallagher discusses connections between pragmatism and enactive cognition and distinguishes pragmatist from internalist versions of predictive processing [@gallagher2022, pp. 239, 246–247]. Bruineberg, Kiverstein, and Rietveld develop an enactive interpretation of Active Inference [@bruineberg2018]. *The Pragmatic Turn* places action-oriented accounts in a wider conversation in cognitive science [@engel2016]. This section brings Blake into that conversation.

### The Free Energy Principle: A Primer on Action and Belief

For observations $y$ and a specified generative model $m$, variational **free energy** $F$ is an upper bound on surprisal (negative log evidence):
\begin{equation}\label{eq:free_energy}
F = -\ln p(y|m) + D_{KL}(q(x) \| p(x|y,m))
\end{equation}
The examples use the following notation.

| Notation | Meaning |
|---|---|
| $m$, $x$, $y$ | Specified generative model, latent state, and observed data in the free-energy identity |
| $p(y\mid m)$, $p(x\mid y,m)$ | Marginal likelihood of the observations and the model posterior over the latent state |
| $q(x)$, $D_{KL}$, $F$ | Approximate posterior, directional Kullback–Leibler divergence, and variational free energy |
| $\pi$, $G(\pi)$ | Candidate sequence of actions over future time steps and its expected free energy in a discrete-state planning model [@ramstead2020, §2.5, fig. 3] |
| $o$, $\theta$, $q_i(\theta_i)$ | Observations and latent variables in the later examples, with $i$ indexing a latent group in the factorization |
| $b=(s,a)$, $\mu$, $\eta$ | Blanket composed of sensory and active states, with internal and external states denoted by $\mu$ and $\eta$ [@parr2022, p. 43, box 3.1] |
| $q_j^{\mathrm{agent}}(\theta)$ | Posterior for agent $j$ in the separate example of comparing agents' beliefs |

For fixed observations and a fixed model, updating $q(x)$ to minimize $F$ reduces the divergence from the model posterior. In discrete-state models with planning, policy selection instead favors policies $\pi$ with lower expected free energy $G(\pi)$, evaluated over possible future observations. The model uses $G$ to evaluate policies based on predicted consequences [@ramstead2020, §2.5]. We use the distinction between revising beliefs and choosing interventions to compare Active Inference with the pragmatist rejection of the spectator theory.

#### *America a Prophecy* as a Case Study in Free Energy Dynamics

In Blake's *America a Prophecy* (1793), Albion's Angel confronts Orc (plate 7, lines 1–7). Orc replies by denouncing Urizen's commands (plate 8, lines 1–5) [@blake_america; @erdman1988, pp. 53–54]. Urizen appears on the closing plate (plate 16, lines 1–10) [@erdman1988, p. 57]. The chapter pairs Orc and Urizen in an Active Inference reading of model revision and rigid expectations.

**Orc and model revision.** Orc's red flames sweep around the shores (plate 14, lines 25–27) [@erdman1988, p. 56]. The image suggests how a disruption can prompt a revision of settled expectations. The poem provides an analogy for encountering evidence an existing model handles poorly.

**Urizen and rigid expectations.** Albion's Angel sends out plagues, which recoil before Urizen appears (*America*, plate 14, lines 18–20 and 35; Erdman 56). Urizen later opens his stores of ice and snow (*America*, plate 16, lines 9–10; Erdman 57) [@blake_america; @erdman1988]. This second image suggests a model that gives prior beliefs greater weight than incoming observations.

The [Orc and Urizen illustration](#fig:orc_urizen) pairs these readings.

![*Orc and Urizen.* An AI-generated illustration contrasting Orc's red flames with Urizen's stores of ice and snow. The juxtaposition illustrates a proposed comparison between model revision and rigid expectations.](figures/orc_urizen_dynamics.png){#fig:orc_urizen}

The [March 5 deposit](https://zenodo.org/records/18807971) and the [March 12 deposit](https://zenodo.org/records/18984939) each contain byte-identical copies of this PNG in the archived source and output figure directories. The generation tool, prompt, input assets, and image-specific reuse terms remain unverified.

### Nine Interpretive Correspondences

The three vertices in the [triadic diagram](#fig:triadic_bridge) organize proposed comparisons among Blake's imagery, pragmatist accounts of inquiry, and models of perception and action. The diagram presents six convergence themes. The nine topics in the [atlas](#tbl:nine_correspondences) organize the comparisons made in this chapter.

![*The Triadic Synthesis: Blake × Pragmatism × Active Inference.* Six themes connect the three vertices. The symbols are visual shorthand for proposed readings. The project generates this diagram with `generate_triadic_bridge()` in `src/figures.py`. Project-authored figure, CC BY 4.0.](figures/triadic_bridge.png){#fig:triadic_bridge}

| Theme | Blake | Pragmatism | Active Inference |
|-------|-------|-----------|-----------------|
| **Boundary** | Doors of perception (*The Marriage of Heaven and Hell*, plate 14) [@blake_mhh; @erdman1988, p. 39] | Organism-environment transaction (Dewey) | Markov blanket $b=(s,a)$ |
| **Vision** | Fourfold vision (letter to Thomas Butts, 22 November 1802, verse lines 83–86) [@erdman1988, p. 722] | Pluralism and fallibilism (James, Peirce) | Hierarchical depth of generative model |
| **States** | Newton’s Sleep (same letter, verse line 88) [@erdman1988, p. 722] | Dogmatism / Tenacity (Peirce) | Greater weight on prior expectations than on sensory evidence |
| **Imagination** | “Human Existence itself” (*Milton*, M32.32) [@erdman1988, p. 132] | Ideas as tools (James, Dewey) | Generative model $p(o, \theta)$ |
| **Time** | “Eternity in an hour” (*Auguries of Innocence*, line 4) [@blake_auguries; @erdman1988, p. 490] | Inquiry and eventual agreement (Peirce) [@peirce1878, § IV] | Planning over multiple time horizons |
| **Space** | “World in a Grain of Sand” (*Auguries of Innocence*, line 1) [@blake_auguries; @erdman1988, p. 490] | Radical empiricism—relations as experienced (James) | Generative models at multiple scales |
| **Action** | Cleansing the doors (*The Marriage of Heaven and Hell*, plate 14) [@blake_mhh; @erdman1988, p. 39] | Method of Science / experimental inquiry (Peirce, Dewey) | Policy selection using expected free energy $G(\pi)$ |
| **Collectives** | Building Jerusalem (*Milton*, preface, lines 15–16) [@erdman1988, p. 96] | Community of inquirers (Peirce) / Democracy (Dewey) | Thinking through other minds |
| **Architecture** | The four Mighty Ones (*The Four Zoas*, Night I) [@erdman1988, p. 300] | Themes selected in the foundations chapter | Illustrative analogy with factorized inference |

: Triadic Synthesis Atlas: Nine Blake–Pragmatism–Active Inference correspondences. {#tbl:nine_correspondences}

The manuscript’s six themes overlap with the five in Bernstein’s account of the pragmatic ethos, which include contingency [@frega2014bernstein, pp. 3–4]. The correspondence heatmap and the generated score file `correspondence_scores.json` retain `Six Themes (Bernstein)` as the label for one pragmatism column of the author’s ratings.

### Detailed Mappings of the Triadic Synthesis

The seven discussions below develop selected comparisons from the atlas. Sections 1 and 5 take up the boundary in sequence. The first reads Blake's image, and the fifth gives the model's conditional-independence statement. The discussions of belief, policy selection, shared expectations, and factorization address the States, Action, Collectives, and Architecture rows.

Four additional rows identify questions for the reading. Vision asks how a reading can retain different perspectives, as in [the discussion of fourfold vision](#sec:blake-fourfold). Hierarchical depth concerns levels of a model and leaves the number of perspectives open. Imagination connects [the discussion of truth and invention](#sec:c2) with a model's expectations about possible observations. Time concerns how far ahead a model evaluates the consequences of action. Space concerns the scale at which a model describes [relations and experience](#sec:c3).

#### 1. The Doors as Markov Blanket: The Topography of Perception

The manuscript compares Blake's “doors of perception” with the Markov blanket because both prompt questions about how a boundary mediates interaction [@friedman2026, p. 20]. In the model, the blanket specifies conditional independence. Revising beliefs in response to observations supplies the analogy for “cleansing” the doors.

#### 2. Inquiry and the Fixation of Belief {#inquiry-as-free-energy-minimization-the-engine-of-belief-updating}

Peirce describes inquiry as the effort to settle a genuine doubt [@peirce1877, sec. IV]. This chapter compares that process with how a modeled agent revises expectations after an unexpected observation. The comparison concerns how inquiry begins and how evidence can change a belief.

Peirce distinguishes four ways of settling belief [@peirce1877, sec. V]. The last column of the [belief-fixing methods table](#tbl:fe_strategies) asks how each account might inform a comparison with belief revision.

| Peirce’s method | How it settles belief | Question for the comparison |
|----------------|-----------------------|-----------------------------|
| **Tenacity** | A person holds to a chosen belief and avoids contrary views. | What happens when contrary observations are set aside? |
| **Authority** | An institution maintains a doctrine and suppresses competing views. | How can a community’s rules shape which evidence people consider? |
| **A priori** | People adopt views that seem reasonable to them. | How might expectations persist when agreement rests on shared preferences? |
| **Science** | Inquiry tests beliefs against a reality independent of what any investigator thinks. | How can further observations lead investigators to revise a belief? |

: Peirce’s methods of fixing belief and questions they raise for the chapter’s comparison. {#tbl:fe_strategies}

Pietarinen and Beni propose using Peirce’s skill score to assess forecasts of rare events [@beni2024, sec. 6.2]. The score compares forecasts with observed outcomes. They bring this account of forecasting skill and abductive inquiry into a pragmatist account of rationality informed by the free energy principle [@beni2024, secs. 6.3 and 7]. The variational objective above concerns inference under a specified generative model. The comparison here concerns how forecasters use and assess predictions in a particular context.

#### 3. Peircean Abduction and Active Inference {#abduction-as-active-inference-hypothesis-testing-in-the-active-organism}

In his 1903 Harvard lectures, Peirce distinguishes three roles in inquiry. Abduction proposes an explanation, deduction draws out its testable consequences, and induction checks those consequences against experience [@peirce_cp, CP 5.171–172]. Pietarinen and Beni propose an account of Peircean abduction informed by Active Inference [@pietarinen2021]. Their proposal gives us a way to compare the role of expectations and observations in the two accounts.

This chapter compares revising expectations in response to observations with Peirce’s account of considering candidate explanations. In a separate study, Parr and Pezzulo use inference to the best explanation to frame how a modeled agent might infer the reasons for its past choices [@parr_pezzulo2021, p. 2].

#### 4. The Four Zoas as an Analogy for Factorization

The [Four Zoas table](#tbl:four_zoas) places each Zoa beside a role in a generative model or its inference procedure.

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

#### 5. The Markov Blanket

This chapter compares Blake’s “doors of perception” with the statistical boundary described by a **Markov blanket**. In Parr, Pezzulo, and Friston’s example, sensory and active states form the blanket $b=(s,a)$. Given those states, internal states $\mu{}$ and external states $\eta{}$ are conditionally independent [@parr2022, p. 43, box 3.1].

\begin{equation}\label{eq:markov_blanket}
\eta \perp \mu \mid b: \quad p(\eta, \mu | b) = p(\eta | b) \cdot p(\mu | b)
\end{equation}

The blanket describes a conditional-independence structure. Within a model that has such a structure, changes in how an agent weighs prior beliefs and sensory observations can affect belief updating. Blake's imagery gives us a way to discuss attention to evidence without assigning an objective to the boundary itself.

#### 6. Inquiry and Shared Expectations

Veissière and colleagues use *thinking through other minds* for the process of inferring what others expect and how to behave in a social setting. Their account emphasizes the expectations people encounter through shared practices [@veissiere2020, abstract]. The chapter compares this proposal with Peirce’s community of inquirers and Dewey’s account of democratic participation. The comparison concerns how a social setting shapes inquiry.

In an illustrative model with compatible latent variables, $D_{KL}(q_j^{\mathrm{agent}}(\theta) \| q_k^{\mathrm{agent}}(\theta))$ measures a directional discrepancy between the posteriors of agents $j$ and $k$. Whether that discrepancy decreases depends on the updating and information sharing in the model.

The chapter reads Blake’s building of Jerusalem as an image of shared work. The image raises a question about how people can coordinate while bringing different capacities and perspectives to a task.

#### 7. Variational Semiotics and Peirce's Signs

Milette-Gagnon and colleagues propose a partial formal interpretation of Peirce's sign categories [@milettegagnon2022, pp. 57–62]. In their account, likelihood mappings can play an iconic role and state transitions can play an indexical role. They also discuss how higher-level models can help explain conventional symbols and propose a role for the generative model in interpreting the relation between a sign and what it signifies.

These proposals give us a contemporary vocabulary for exploring how expectations shape interpretation. Peirce's pragmatic maxim concerns the conceivable practical effects of a concept [@peirce1878]. Its comparison with model predictions is an interpretation developed here.

### From Enactivism to Pragmatic Active Inference: Grounding the Models

In the introduction to their collection on the pragmatic turn, Engel, Friston, and Kragic describe a shift toward action-oriented accounts of cognition [@engel2016, p. 2]. Gallagher examines predictive-coding accounts of perception and develops an enactivist alternative [@gallagher2017, ch. 6]. Clark’s review proposes an account that relates prediction to both perception and action [@clark2013, p. 181].

In *Synechism 2.0*, Pietarinen and Shumilina revisit Peirce’s doctrine of continuity as a guide for research on agency and development across scales. Their review discusses the free energy principle as one modeling approach [@pietarinen2025, p. 8]. They present synechism as a principle that can guide how researchers frame questions [@pietarinen2025, p. 12]. This chapter reads it alongside Blake’s chorus, “For every thing that lives is Holy” (*The Marriage of Heaven and Hell*, plate 27) [@blake_mhh; @erdman1988, p. 45]. The comparison is literary and concerns continuity across forms of life.

This chapter compares Peirce’s inquiry and Dewey’s account of experience with selected contemporary models of perception and action. Blake’s poetry supplies the literary comparison.

### The Enduring Memes: A Triple Convergence of Thought

The [seven themes](#tbl:enduring_memes) bring documented pragmatist positions into conversation with Blake’s literary images. The final column gives proposed comparisons with Active Inference.

| Theme | Historical source | Blake | Proposed Active Inference comparison |
|-------|-------------------|-------|--------------------------------------|
| Theories as instruments | James [@james1907, lecture II] | Los takes creation as his task (*Jerusalem*, plate 10, lines 20–21) [@blake_jerusalem; @erdman1988, p. 153] | Generative models as instruments |
| Practical consequences of belief | Peirce [@peirce1878, sec. II] and James [@james1907, lecture II] | Imagining before proof (*The Marriage of Heaven and Hell*, plate 8) [@blake_mhh; @erdman1988, p. 36] | Forecasting skill as a proposed comparison [@beni2024, sec. 6.2] |
| Eventual agreement in inquiry | Peirce [@peirce1878, sec. IV] | Building Jerusalem (*Milton*, preface, lines 15–16) [@erdman1988, p. 96] | How agreement among modeled agents might develop |
| Learning through action and its consequences | Dewey [@dewey1916, ch. 11] | Blake’s 1793 prospectus for illuminated printing [@blake1793prospectus, pp. 692–693] | Perception and action as a cycle |
| Mutually supporting lines of reasoning | Peirce’s cable image [@peirce1868, p. 141] | The four Zoas rise into Albion’s bosom (*Jerusalem*, plate 96, lines 41–43) [@blake_jerusalem; @erdman1988, p. 256] | Distributed inference |
| Critique of the mind as a mirror | Rorty [@rorty1979, p. 12] | Los challenges reasoning and comparison (*Jerusalem*, plate 10, line 21) [@blake_jerusalem; @erdman1988, p. 153] | The perspective afforded by a particular model |
| Democracy as an ideal for community life | Dewey [@dewey1927, ch. 5] | “Universal Brotherhood of Eden” (*The Four Zoas*, Night I) [@erdman1988, p. 300] | How modeled agents might coordinate |

: Seven pragmatist themes with literary and modeling comparisons. {#tbl:enduring_memes}
