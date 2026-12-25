---
title: "Light at the edge of a spinning black hole"
description: "A plain-language companion explaining how computer-assisted interval arithmetic proves electromagnetic mode stability on sixteen branches, certifies beta < 1/2, and establishes linearized Cauchy-horizon blow-up for Maxwell waves on Kerr-de Sitter black holes."
subtitle: "A plain-English companion to the spin-1 Kerr-de Sitter paper"
author: "Michaël Perreault"
date: "2026-12-25"
format: "article"
toc: false
header_footer_policy: "all"
footer: "© 2026 Michaël Perreault · CC BY 4.0"
pageof: true
date_footer: "YYYY-MM-DD"
header_title: "Light at the edge of a spinning black hole"
header-includes:
  - \usepackage{float}
  - \floatplacement{figure}{H}
---

**Abstract.** Electromagnetic waves inside a spinning black hole race toward an inner boundary called the Cauchy horizon, testing whether general relativity still predicts the future from smooth initial data. In an expanding universe, survival or breakdown depends on a ratio $\beta$ comparing how fast ripples decay outside the black hole with how strongly the inner horizon amplifies them. This plain-English companion explains how a computer-assisted proof rules out unstable modes on sixteen branches near spin one half, certifies $\beta < 1/2$ along a continuous spin curve and four small parameter rectangles, and shows that typical smooth bursts of light blow up at the inner edge; the full nonlinear Einstein-Maxwell problem remains open. It accompanies the research paper *Spin-1 electromagnetic Teukolsky mode stability for sixteen branches and linearized strong cosmic censorship on Kerr-de Sitter black holes*.

**Keywords.** Kerr-de Sitter black hole; Maxwell equations; Cauchy horizon; strong cosmic censorship; computer-assisted proof; introductory text.

*Version 1.0.1, 2026-12-25. DOI: [10.5281/zenodo.25641774](https://doi.org/10.5281/zenodo.25641774). CC BY 4.0; the accompanying code is MIT-licensed.*

## The question {#sec.question .unnumbered}

Physics is supposed to be predictable: know the world today, and the equations give you tomorrow. A spinning black hole puts this at risk. Inside it there is a second horizon, the *Cauchy horizon*. Beyond it, the past no longer decides the future.

Roger Penrose proposed a way out, called *strong cosmic censorship* [Chr]. Small ripples falling into the black hole should grow so violently at this inner edge that nobody can sensibly continue the story past it.

Our universe is expanding, and that makes the question harder. Expansion drains ripples away, so perhaps too little is left to do the damage. It is a race between fading outside and amplification inside.

## One number decides {#sec.number .unnumbered}

The race comes down to one number, called $\beta$. It is the rate at which the ripple fades, divided by the strength of the inner horizon. If $\beta$ is below one half, amplification wins and the energy at the edge is infinite. Censorship is safe, at least for small ripples [DERS].

![The number beta for light, compared with one half.](figures/beta_light.png){width=90%}

<!-- audio-description
Plot of the certified smoothness number beta for electromagnetic waves versus black hole spin a/M from 0.05 to 0.97, showing blue enclosures rising smoothly to about 0.21, far below the red dashed line at beta = 0.5.
-->

Every checked black hole along this family stays well below the $\beta = 1/2$ line.

## What we did {#sec.what .unnumbered}

Earlier companion papers treated a simple scalar wave and gravitational waves. This one treats light, that is, electromagnetic waves.

- **No runaway waves, in the cases checked.** Beyond the general region already ruled out by Casals and Teixeira da Costa [CT], we proved that for eight wave shapes and their mirror branches, and definite narrow boxes of spin and expansion near spin one half, no light wave grows forever outside the black hole.
- **The number stays below one half.** We followed one ringing pattern of light along a continuous family of black holes up to spin $0.9656$, and over four small patches where spin and expansion vary separately. In every case $\beta$ is below one half.
- **Typical light blows up at the edge.** Start with an ordinary, smooth, limited burst of light. For all but a negligible set of such bursts, the energy at the Cauchy horizon is infinite.

The picture below illustrates why $\beta = 1/2$ marks the dividing line between finite and infinite energy at the inner horizon.

![What happens to light at the inner edge.](figures/edge.png){width=90%}

<!-- audio-description
Two side-by-side panels illustrating why beta = 0.5 is the energy threshold. Left panel shows the wave shape y^beta approaching the inner horizon for beta = 0.75 and beta = 0.02. Right panel shows the cumulative squared slope remaining finite for beta = 0.75 while growing without bound for beta = 0.02.
-->

At half the maximal spin scale, $\beta$ is about 0.0195 for the electromagnetic branch ($m = 1$). The gravitational pattern gives slightly less, and the scalar one slightly more. All three are far below one half.

## How can a computer prove something? {#sec.computer .unnumbered}

Ordinary computer arithmetic rounds. Our programs never keep a single rounded number. They keep a lower and an upper limit, always rounded outward, so the true value is trapped between them. When the whole trapped range is below one half, that is a proof. A second program, written differently, checked samples and found no disagreement.

## What we did not prove {#sec.limits .unnumbered}

We did not check all wave shapes, only a list. We did not show that our ringing pattern is the slowest to fade. We say nothing about black holes spinning almost as fast as possible. And we treated light as a small ripple that does not bend space itself; the full problem, with Einstein's equations included, remains open. The work has not yet been refereed.

# Use of AI {#sec.ai .unnumbered}

Claude (Anthropic), Gemini (Google) and Grok (xAI) were used in December 2026, under the author's direction, for drafting, figures and checks.

# References {#sec.references .unnumbered}

[CT] M. Casals, R. Teixeira da Costa, *Hidden spectral symmetries and mode stability of subextremal Kerr(-de Sitter) black holes*, Commun. Math. Phys. 394 (2022), 797-832, [arXiv:2105.13329](https://arxiv.org/abs/2105.13329).

[Chr] D. Christodoulou, *The formation of black holes in general relativity*, European Mathematical Society (2009), [arXiv:0805.3880](https://arxiv.org/abs/0805.3880).

[DERS] O. J. C. Dias, F. C. Eperon, H. S. Reall, J. E. Santos, *Strong cosmic censorship in de Sitter space*, Phys. Rev. D 97 (2018), 104060, [arXiv:1801.09694](https://arxiv.org/abs/1801.09694).
