---
title: "Supplement A: Formalism, Simulations and the Web Edition"
---

# Supplement A: Formalism, Simulations and the Web Edition

## A.1 What the Formalism Is For

The book uses mathematics sparingly and puts most of it in notes. This part of the supplement gives what the notes promise: the model, the derivation of its results, the constants of the simulations, and the places at which the model says less than one might think.

It is as well to begin with the last point. Nothing in the following pages is about experience. The equations describe populations of rhythms. That a certain kind of episode in such a population is an experience is the identity thesis, which Chapter 10 defends and no calculation can prove. Nor do the equations show that brains work in this way. What they can do is more modest and still worth having. They show that the things which the theory requires, a threshold, a unit with a beginning and an end, an order without a clock, can be had together, and under which conditions. And they show what cannot be had. There are three results of the second kind, and one of them sets a limit to a prediction of Chapter 12.

Whoever has no use for formulas can read sections A.8, A.9 and A.16, where the outcome is given in words.

## A.2 Symbols

Table A.1. *The symbols and their meaning*

| Symbol | Meaning |
|:-----------------|:-----------------------------------------------------------------------------|
| *θ*~*i*~, *ω*~*i*~ | phase and natural frequency of oscillator *i*, one of *N* |
| *K* | strength of the coupling |
| *K*~c~ | critical coupling, a property of the population |
| *k* | fresh coupling in multiples of the critical value, *K*/*K*~c~ |
| *r*, *ψ* | coherence and common phase; together the order parameter |
| *r*~c~ | coherence at which an observer counts a pattern as formed; a criterion, not a property |
| γ | half-width of the distribution of the frequencies |
| *a* | exhaustion of the coupling, between 0 and 1 |
| *b* | strength of self-support |
| *T*~1~, *T*~2~ | time constants of exhaustion and of recovery |
| *e* | strength of the drive from the surroundings (in Chapter 8 of the book this is called *a*) |
| *q*~*μ*~, *f*~*μ*~, *k*~*μ*~ | coherence with pattern *μ*, its exhaustion, and the inclination towards it |
| *C*, *H* | coherence and articulation of a network of areas |
| *P*~*n*~, *R*~*n*~ | the *n*-th percept with what it leaves behind; what is taken up |
| *F*, *G* | the rule from percept to percept; the rule by which two sources act together |
| *T*~f~ | time of formation |
| δ~*n*~ | thickness of the *n*-th percept on the clock |
| τ, ρ | count of percepts; number of percepts per unit of clock time |
| *t* | clock time, the variable of the description |

Two pairs are easily confused. *K*~c~ and *r*~c~ should be kept apart: the first says when a pattern can form, the second when somebody says that it has. And τ is a number, not a duration. It has no unit.

## A.3 The Population

The model of Kuramoto (1975) describes *N* oscillators, each with a frequency of its own and each drawn to all the others:[^kur]

> (A1)  d*θ*~*i*~/d*t* = *ω*~*i*~ + (*K*/*N*) *Σ*~*j*~ sin(*θ*~*j*~ − *θ*~*i*~)

The order parameter is the average of the phases, taken as points on the unit circle:

> (A2)  *r* exp(i*ψ*) = (1/*N*) *Σ*~*j*~ exp(i*θ*~*j*~)

Multiply both sides of (A2) by exp(−i*θ*~*i*~) and take the imaginary parts. On the left this gives *r* sin(*ψ* − *θ*~*i*~), and on the right the sum that occurs in (A1). Hence, without any approximation,

> (A3)  d*θ*~*i*~/d*t* = *ω*~*i*~ + *K r* sin(*ψ* − *θ*~*i*~)

Each oscillator responds to the population through two numbers only. The strength of the pull contains *r*, and *r* is made by the oscillators. This is the loop on which everything else depends.

## A.4 The Threshold

Let the population be very large, let its frequencies be distributed symmetrically around a mean with density *g*, and count phases relative to the common rhythm, so that the mean frequency is zero and *ψ* = 0. Suppose that a steady coherence *r* exists. By (A3) an oscillator whose frequency is smaller in amount than *K r* comes to rest at the phase for which *ω* = *K r* sin *θ*. The others drift round, and by symmetry their contributions to the coherence cancel. What remains must reproduce the coherence with which we began:

> (A4)  *r* = *K r* ∫ cos²*θ* · *g*(*K r* sin *θ*) d*θ*, taken from −π/2 to π/2

One solution is *r* = 0. Any other must satisfy the equation that is left when *r* is divided out. As *r* becomes small, *g*(*K r* sin *θ*) approaches *g*(0) and the integral of cos² is π/2. A second solution therefore branches off at

> (A5)  *K*~c~ = 2/(π *g*(0))

For the Lorentzian distribution, *g*(*ω*) = γ/[π(*ω*² + γ²)], the density at the centre is 1/(πγ), and *K*~c~ = 2γ. In this case the integral can be evaluated for every *r*, and the result is

> (A6)  *r* = √(1 − *K*~c~/*K*) for *K* > *K*~c~

This is the curve of Figure 9.1 of the book. The calculation is Kuramoto's, and Strogatz (2000) explains how much labour it took to show that the solution is also stable.[^strog] For the argument of the thesis two features matter. The threshold is fixed by the diversity of the population and by nothing else. And it separates a region in which (A4) has one solution from a region in which it has two. That is what was meant by saying that it divides two regimes and not two amounts.

## A.5 The Time That Formation Takes

For the course of events in time a further result is needed. Ott and Antonsen (2008) found that for a very large population with Lorentzian frequencies the coherence obeys an equation of its own:[^oa]

> (A7)  d*r*/d*t* = −γ*r* + ½*K r*(1 − *r*²)

The idea is briefly this. The distribution of the phases at a given frequency can be written as a series of harmonics. If the *n*-th harmonic is at the start the *n*-th power of the first, it remains so, and a whole distribution is described by one complex number. For the Lorentzian the average over all frequencies can be carried out by evaluating this number at a single point, and (A7) results. It holds for a common pull of any form and not only for constant *K*, and use will be made of this below.

If *r* is small, the last term can be neglected, and the coherence grows or declines at the rate

> (A8)  λ = ½*K* − γ

which is negative below the threshold, zero at the threshold and positive above it. To follow the growth further, write *x* = *r*². Then d*x*/d*t* = 2*x*(λ − ½*K x*), which can be solved by separating the variables. The time in which the coherence rises from *r*~0~ to *r*~c~ is

> (A9)  *T*~f~ = (1/2λ) · ln{[*r*~c~²(λ − ½*K r*~0~²)] / [*r*~0~²(λ − ½*K r*~c~²)]}

provided that *r*~c~ lies below the value (A6) at which the population settles. What Chapter 9 says about the time of formation can be read from the formula. *T*~f~ is greater than zero for every finite *K*. It becomes smaller as *K* grows. With a greater diversity γ, and the coupling unchanged, λ is smaller and the time longer. And it is shorter the greater the coherence *r*~0~ that is left from before. Table A.2 gives some values. They have been checked by solving (A7) numerically.

Table A.2. *Time of formation, in units of 1/γ, for* r~c~ *= 0.5*

| Coupling, in multiples of *K*~c~ | from *r*~0~ = 0.03 | from *r*~0~ = 0.15 |
|:-------------------------------------|---------------:|---------------:|
| 1.4 | 9.6 | 5.5 |
| 1.5 | 7.0 | 3.7 |
| 2 | 3.2 | 1.5 |
| 3 | 1.5 | 0.7 |
| 5 | 0.8 | 0.3 |
| 10 | 0.3 | 0.2 |

The first column stands for a start from disorder. In a population of a thousand oscillators chance alone produces a coherence of about 1/√1000, or 0.03. That is worth noticing. In an unlimited population that started from perfect disorder nothing would ever form, because there would be nothing from which to begin. That a finite population is never quite without coherence is not an imperfection of the model but the reason why anything happens in it.

## A.6 Why Exhaustion Is Not Enough

From here on time is measured in units of 1/γ and the coupling in multiples of the critical value. Equation (A7) then reads d*r*/d*t* = −*r* + *k r*(1 − *r*²). Suppose that a pattern uses up the coupling by which it is held. Let *a* be the part that is exhausted, let it grow with the coherence and with what is left to exhaust, and let it recover by itself:

> (A10)  d*r*/d*t* = −*r* + *k*(1 − *a*) *r*(1 − *r*²)
>
> (A11)  d*a*/d*t* = *r*²(1 − *a*)/*T*~1~ − *a*/*T*~2~

*No succession of patterns can come from these equations, whatever the constants.* A succession would be a closed orbit, a path that returns to its beginning. Put *u* = ln *r*, which is permissible as long as there is any coherence at all, and form the divergence of the flow in the plane of *u* and *a*. It is

> (A12)  −2*k*(1 − *a*)*r*² − *r*²/*T*~1~ − 1/*T*~2~

All three terms are negative or zero, and the last is negative everywhere. By a theorem of Bendixson a flow whose divergence has one sign throughout a region without holes has no closed orbit there.[^bend] The intuitive content is simple. Every small patch of states shrinks as it is carried along. A closed orbit encloses a patch that would have to keep its size. Since the states cannot leave the region either, the population must come to rest.

This is the first of the three negative results. It concerns exhaustion that acts at once and in the manner of (A11). With a delay, or with a further variable, the matter may be different.

## A.7 Self-Support, the Leap and the Loop

Let the coupling be stronger where there is already coherence, by a factor 1 + *b r*²:

> (A13)  d*r*/d*t* = −*r* + *k*(1 − *a*)(1 + *b r*²) *r*(1 − *r*²)

Write κ for the coupling that is available, *k*(1 − *a*), and hold it fixed for the moment. Apart from *r* = 0 the states that can last are those for which

> (A14)  κ = 1/[(1 + *b r*²)(1 − *r*²)]

At *r* = 0 this gives κ = 1. A pattern can begin to form at the critical value, as before. For small *r* the right-hand side is approximately 1 − (*b* − 1)*r*². If *b* is less than 1, κ rises with *r*, and the coherence grows smoothly from zero. If *b* is greater than 1, the curve first runs *backwards*. Its turning point is found by setting the derivative of (1 + *b r*²)(1 − *r*²) to zero:

> (A15)  *r*~min~ = √((*b* − 1)/(2*b*)),  κ~min~ = 4*b*/(1 + *b*)²

Between κ~min~ and 1 there are two states that last, no pattern and a strong one, with an unstable state between them. When the coupling is raised slowly, a pattern forms at 1 and leaps to the upper branch. When it is lowered, the pattern is held down to κ~min~ and then lost. At that point its coherence is *r*~min~. There is thus a least pattern and a loop, and both come from *b*. If *b* is eliminated from (A15), the width of the loop is found to be

> (A16)  1 − κ~min~ = [*r*~min~²/(1 − *r*~min~²)]²

which is the relation used in section 12.3 of the book.

### Does this depend on the form of the support?

The factor 1 + *b r*² was chosen because it is simple. Nothing is known that speaks for it in particular. What remains if it is replaced by 1 + *b s*(*r*), where *s* is any function that is zero at zero and increases with *r*?

The direction of the relation remains. The width of the loop is determined by the greatest value that *M*(*r*) = (1 + *b s*(*r*))(1 − *r*²) attains, and *r*~min~ is the place at which it is attained. If *b* is increased, *M* becomes greater at every *r* above zero, and so does its maximum. The loop becomes wider. As to the place, consider the logarithm of *M*. How steeply it rises with *r* depends on *b* through the term *b s*′/(1 + *b s*), and this increases with *b*. So the point at which the rise turns into a decline moves to a higher *r*, or at least never to a lower one. Hence, for any fixed form of support, more support means both a wider loop and a stronger least pattern. Panel B of Figure A.1 shows four examples.

The curve itself does not remain. In the panel the four curves lie far apart, and at a least coherence of 0.45 the loop may be almost closed or cover seven tenths of the range. If the support is of a kind that is nearly complete as soon as there is any coherence at all, a wide loop goes together with a least pattern that is as faint as one likes. With *s* = *r*²/(*r*² + 0.0001) and *b* = 3 the width is 0.75 and the least coherence 0.09.

This is the second negative result. From the claim that patterns support themselves it does *not* follow that a wide loop requires a big leap. It follows only for persons or states that differ in the degree of support and not in its form. Section 12.3 of the book states its prohibition accordingly: it concerns one person, measured in different states.

![Figure A.1. Turns of a self-supporting pattern. A: outcome of equations (A11) and (A13) for each strength of self-support and of fresh coupling, the latter in multiples of the critical value, with T1 = 3 and T2 = 30. Dots: the two settings discussed in section A.8, with *b* = 1.5 and *b* = 5. B: least coherence and width of the loop for four forms of self-support; along each curve the degree of support increases. C: thickness of successive turns with *b* = 5, for the equations and for two finite populations with noise, in units of 1/γ. Calculations and simulations; no neural or behavioural data.](../simulations/10_supplement_A/figA_1_turns.png){width=95%}

## A.8 When There Is a Succession

Now let exhaustion act again, so that (A11) and (A13) hold together. The divergence becomes

> (A17)  2κ*r*²(*b* − 1 − 2*b r*²) − *r*²/*T*~1~ − 1/*T*~2~

For *b* ≤ 1 the first term is nowhere positive, and the argument of section A.6 applies unchanged. *Without a fold there is no succession.* The condition *b* > 1, which section A.7 found to be the condition for a leap, is at the same time a necessary condition for there being more than one percept. Release and leap are bought together. This is the exact form of the thought in Chapter 9 that a pattern must be able to hold on in order to be let go.

The condition is not sufficient. The two equations always have at least one common state of rest above *r* = 0 if *k* > 1. The population settles there if that state is stable. If there is only one such state and it is unstable, then the population, which can neither leave the region nor come to rest, must go round for ever; this is the theorem of Poincaré and Bendixson. The state is unstable if (A17) is positive there. That requires in the first place that *r* at the state of rest is smaller than *r*~min~. In words: the balance between use and recovery must lie in a region in which no pattern can be held.

Panel A of Figure A.1 shows the outcome for one pair of time constants. For a fresh coupling of 2.2 the state of rest loses its stability at *b* = 1.80, so a population with *b* = 1.5 comes to rest. The figure also shows that there is an upper limit. If the fresh coupling is too strong in relation to exhaustion, the pattern is not worn down far enough to be lost. For *b* = 5 this occurs at a coupling between 2.5 and 2.6. Above it the population comes to rest with a single strong pattern, which is held and never let go.

Succession therefore has four neighbours, and none of them is a succession. If the fresh coupling is below the critical value, nothing forms. If support is too weak, a pattern forms, fades to a compromise and remains. If the coupling is too strong, a pattern forms and stays at its height. And if it is so strong and so uniform that all relations of phase become alike, there is unison, which section A.11 distinguishes. A flow of percepts exists in a region between these, and it has borders on all sides. That a system may become fixed because its couplings are too strong, and not only because they are too weak, is a result about equations. Whether it has anything to do with the fixity described in Chapter 11 is a question that the equations cannot answer.

## A.9 The Turn, the Function *F* and the Clock

### The map

Let the system go round, and consider the states at which the coherence falls through some fixed value on the way down. From one such state the equations determine the next. The rule that leads from the one to the other is *F*:

> (A18)  *P*~*n*+1~ = *F*(*P*~*n*~, *R*~*n*~)

*P*~*n*~ contains everything that is left at release and has a bearing on what follows: the remaining phases, the exhaustion and the inclinations. *R*~*n*~ stands for the influences during the turn. The clock time between the two states is the thickness δ~*n*+1~. It is a result, like *P*~*n*+1~ itself.

### Independence of the clock

Suppose that *t* is replaced by *t*′, where d*t*′ = *φ* d*t* and *φ* is any positive function of the time or of the state. All rates are divided by the same factor. The direction in which the system moves at each state is unchanged, and so therefore are the paths, the states at which they meet the section, and *F*. The number of turns is unchanged as well. What changes is δ. Whoever replaces the clock changes the thicknesses and neither the percepts nor their order. If there are influences from outside, they must be expressed in *t*′ too, because what matters is the state in which the system is when they arrive.

This is all that the formalism contributes to the argument of Chapter 4. It does not show that experience has no other time than τ. It shows that a theory which counts turns can be stated in terms of states and their succession, and that the variable *t* can be exchanged without loss.

### Are the turns regular?

Here is the third negative result, and it must be stated plainly, because Chapter 9 rejects the idea that percepts are timed by a clock. *Without noise, and under constant conditions, the model with one pattern is a clock.* The equations are drawn into a single closed orbit, and after the first turn every turn takes the same time. With the constants of Figure 9.2 of the book and *b* = 5 the first takes 15.4 units and each of the others 29.7 (Figure A.1, C).

In a finite population with noise the regularity is broken, but only in part. With 2000 oscillators the turns after the first had a mean of 30.9 and a standard deviation of 1.9, that is, six per cent. With 200 oscillators the mean was 26.4 and the standard deviation 2.9, eleven per cent. If percepts vary more than this, as the findings discussed in Chapter 9 suggest, the variation must come from something that this simple model leaves out: changing surroundings, several patterns that displace each other, and shifts in the state of the organism. What has been said against the clock is not thereby withdrawn. The clock of Kristofferson was a mechanism whose function it is to divide time, and its period did not depend on what was perceived. Here the period is a consequence of forming, holding and letting go, it changes when any of these changes, and there are no multiples of it. But if somebody found percepts under constant conditions to be fairly regular, RTC would have no reason for surprise.

### How much is inherited?

There is a second point at which the one-pattern model says less than the book requires. Start it immediately after a release with an exhaustion of 0.6, 0.7, 0.8 or 0.9. The state at the next release is in all four cases 0.738. Within a single turn the difference has disappeared. What is inherited from the last percept affects how long the next one takes, and hardly anything beyond that.

Chapter 4 explained the continuity of experience by the fact that each percept begins in the state that its predecessor has left. For this to carry any content, *P* must contain more than one number. It must contain which patterns are exhausted, which phases remain, and how the inclinations have shifted. That is the case in the model of the next section, and it is there, and not in the model with one pattern, that inheritance has its place.

## A.10 Several Patterns and Two Sources

Let there be *M* patterns, each of which assigns to every oscillator a phase *ξ*~*i*~^*μ*^. The coherence with pattern *μ* and its common phase are defined as in (A2), after the assigned phases have been subtracted:

> (A19)  *q*~*μ*~ exp(i*ψ*~*μ*~) = (1/*N*) *Σ*~*j*~ exp[i(*θ*~*j*~ − *ξ*~*j*~^*μ*^)]

The surroundings present at any time an event *s*, which is likewise a set of phases, with strength *e*. Then

> (A20)  d*θ*~*i*~/d*t* = *ω*~*i*~ + *e* sin(*ξ*~*i*~^*s*^ − *θ*~*i*~) + *Σ*~*μ*~ *k*~*μ*~(1 − *f*~*μ*~)(1 + *b q*~*μ*~²) *q*~*μ*~ sin(*ψ*~*μ*~ + *ξ*~*i*~^*μ*^ − *θ*~*i*~) + noise

The second term is outer resonance and the third inner resonance. Their sum is the function *G*, the rule by which the two sources of Chapter 8 act together. That the coherence occurs in the third term to the first and to the third power has an effect which was not put in as a rule: patterns compete. The one that is slightly ahead gains more than in proportion, and the others are left behind.

*The case of one pattern.* If *M* = 1 and *e* = 0, put *θ*′~*i*~ = *θ*~*i*~ − *ξ*~*i*~. Since the *ξ*~*i*~ do not change, (A20) becomes the equation of an ordinary population with self-support, and (A19) becomes (A2). Everything that was derived in sections A.4 to A.9 therefore holds word for word of a pattern in which every oscillator has a phase of its own. Differentiated patterns have the same threshold, the same time of formation and the same least coherence as unison. That is why the simple model could be used in the book without loss, and also why it cannot tell a percept from a seizure.

*The case of several.* With patterns that are independent of each other the coherence with one of them contributes to the coherence with another only by chance, to the order of 1/√*N*. As long as the number of patterns is small compared with the number of oscillators, each behaves approximately as if it were alone, until two of them grow at the same time. I know of no exact result for this case in the present form, and what is said about it rests on simulation.

One discrepancy between the simulations should be mentioned. In the networks of Simulations S2 and S4 a pattern is exhausted while its coherence exceeds 0.5 and recovers otherwise. That is a rule with a criterion in it. Only the model behind Figure 9.2 of the book does without one. What has been shown about boundaries that come out of the dynamics has been shown for one pattern and has yet to be repeated for a network.

## A.11 Coherence and Articulation

Divide a network into *A* areas, and let *Z*~*g*~ be the average of the phases in area *g*, as in (A2). Over a window of time let

> (A21)  *w*~*gh*~ = mean of *Z*~*g*~ *Z*\*~*h*~

where the star denotes the complex conjugate. The amount |*w*~*gh*~| says how steadily the two areas keep their relation, and the angle of *w*~*gh*~ says which relation it is. Then, with averages over all pairs of different areas,

> (A22)  *C* = mean of |*w*~*gh*~|,  *H* = *C* − |mean of *w*~*gh*~|

The mean of a set of arrows is never longer than the mean of their lengths. So *H* lies between 0 and *C*. It is zero if nothing is kept, and also if all relations that are kept are the same, since then the arrows are parallel.

A weakness of *H* can be made exact. Let a wave travel round the network, so that area *g* has the phase 2π*g*/*A*. All relations are kept, and *C* = 1. The sum of all *Z*~*g*~ is zero, from which it follows that the mean of the *w*~*gh*~ over different areas is −1/(*A* − 1). Hence

> (A23)  *H* = 1 − 1/(*A* − 1)

For thirty areas this is 0.97. Thirty phases drawn at random yield the same value on average, and so does a network that has merely split into two halves of opposite phase. *H* measures *that* the relations differ and not how much has to be said in order to describe them. It is suitable for excluding unison. It is not a measure of richness, and it should not be reported as one.

In the network of Simulation S4 the two quantities have been determined in three conditions, each for five networks. The values are means, with the lowest and highest of the five in brackets.

| Condition | *C* | *H* |
|:-----------------------------------------|:------------------|:------------------|
| weak coupling, no pattern | 0.04 (0.03-0.04) | 0.03 (0.03-0.04) |
| couplings that carry four patterns | 0.53 (0.42-0.61) | 0.51 (0.42-0.60) |
| the same, with a strong coupling that treats all areas alike | 0.94 (0.93-0.94) | 0.01 (0.00-0.02) |

The third condition has the greatest coherence and almost no articulation. That is what the book calls mere unison.

A caution for anyone who wants to apply it: over a short window even unrelated areas appear to keep some relation. The value of 0.04 in state A of Simulation S4 is of this kind. In recordings the level that chance produces has to be determined separately, for instance by shifting the signals against each other.

## A.12 The Count and the Order

Within one series the experiential time of an episode is the number of its percepts, and the clock time is the sum of their thicknesses:

> (A24)  τ = *n*,  *t* = δ~1~ + ... + δ~*n*~,  ρ = τ/*t*

The ratio ρ is the reciprocal of the mean thickness. It is the only place at which τ and *t* meet, and it is a comparison between a number and a measure.

Where there are several series, percepts are ordered by dependence. Write *P* < *Q* if *Q* begins in a state to which *P* has contributed, directly or through others. The relation is transitive, and no percept precedes itself. It is a partial order. A *chain* is a set of percepts of which each two are ordered. Then

> (A25)  τ of an episode = the number of percepts in the longest chain it contains

For a single series this is the same as (A24). For two series that never meet it is the greater of the two numbers. In both cases adding a percept that depends on the last one increases τ by one, and adding a percept beside the others may leave it as it is. The thicknesses along a chain do add up to clock time, those of the whole episode do not, because percepts that are not ordered may overlap on the clock. The definition is a proposal. Its merit is that it mentions no clock.

## A.13 A Model Without Oscillators

For questions about a life, which comprises very many percepts, equation (A20) is too laborious. Chapter 11 refers to a reduced model, in which the inside of a turn is left out and only the map from percept to percept is kept. It takes (A18) literally.

A percept is a selection *x* of 6 out of 60 features. Its successor is found as follows. From the features that have recently been present, *r*, and the connections *W* between features one obtains the inner pull *W r*, scaled to a fixed length. To this are added the outer pull of what the surroundings present, a little noise, and a deduction for features that have just been held. The six features with the greatest total form the next percept. Afterwards the connections between features that occurred together are strengthened, and all others fade by a small fraction:

> (A26)  *W* → (1 − η)*W* + η *x x*^T^

There is no threshold in this model, since every step yields a percept by construction, and there are no phases. It cannot be used as evidence for anything that was said about formation or release. What it can show is what becomes of a system in which each percept leaves an inclination behind and begins from the inclinations that were left. The self in Simulation S10 is the matrix *W*, and it lasts in the way in which a path lasts.

Two measures of likeness are used with this model. The likeness of two percepts *x* and *y* is the cosine of the angle between them, which here is simply the share of the six features that they have in common. The likeness of two states of the self is the same cosine, taken over all connections in *W*:

> (A26a)  *S*(*W*, *W*′) = Σ *W*~*ij*~ *W*′~*ij*~ / (|*W*| |*W*′|)

Both lie between 0, nothing in common, and 1, the same direction. The second compares the pattern of the connections and disregards how strong they are as a whole. In S10 the likeness of the self at one moment and a hundred turns later is 0.99 on average; between the first and the last moment of the life it is 0.10. Two percepts from different times have a likeness of 0.11 on average. How much a percept belongs to a person's own pattern (S11) is measured by *x*^T^*W x*, the summed strength of the connections among its features, on a scale on which 0 is the value for features drawn at random and 1 the value for the intact system in its own surroundings.

## A.14 The Simulations

Table A.3 lists the simulations. Those behind Figures 9.1 and 9.2 are shown in the book. The others are numbered S1 to S17, and their figures are in the folder *simulations* of this supplement. The constants were chosen by hand so that the phenomenon in question would be visible. None has been estimated from data, and the units of time are arbitrary unless otherwise stated. The programmes are in the same folder and contain the seeds of the random numbers.

Table A.3. *The simulations and their constants*

| Simulation | Model | Constants |
|:-----------|:------------------------------------------|:---------------------------------------------------------|
| S1 | grid of 64 × 28 oscillators driven by a moving image; counts cycles of the common rhythm | coupling 0.060, noise 0.055, criterion 0.55; rhythms 0.0085 and 0.0120 per step; 1 step = 0.001 s |
| S2 | (A20), *N* = 400, *M* = 4 | γ = 0.5, *b* = 5, *T*~1~ = 3, *T*~2~ = 8; *e* = 2.4 or 0.15, *k*~*μ*~ = 1.8, 0.5 or 0 |
| S3 | (A1), *N* = 1000, exhaustion with a criterion | γ = 10 per second; *K* = 140 or 60; formed at 0.5, released at 0.3 |
| Figure 9.1 | (A1), *N* = 1000 | γ = 1 |
| S4 | (A20), 30 areas of 20, *M* = 4, with a uniform coupling added | γ = 0.5, *b* = 5; *k*~*μ*~ = 0.5 or 1.8; uniform coupling 0 to 10 |
| Figure 9.2 | (A13) and (A11) with *N* = 2000 | *k* = 2.2, *b* = 0 or 5, *T*~1~ = 3, *T*~2~ = 30, noise 0.02 |
| S5 | 30 areas of 20, twelve inputs, one pattern each | coupling 3, drive 0.6 |
| S6, S8 | 30 areas of 20, *M* = 12 | coupling 5; drive 0 to 3 |
| S7 | line of 1500 oscillators, coupled to neighbours, more strongly in three places | coupling 0.35 to 3.55 |
| S9 | two groups of 200 oscillators | coupling within 1.6, between 0 to 1.2 |
| S10, S11 | (A26), 60 features, 6 per percept, 6000 percepts | inner weight 2, outer 1, noise 0.25 |
| S12, S13 | as S10, with an imposed event | inner weight 2 or 9 |
| S14 to S16 | (A13) with noise, exhaustion left out | *b* = 2; for S15 also 1 and 5 |
| S17 | exact binomial distribution | see section A.17 |
| Figure A.1 | (A11) and (A13); four forms of *s*(*r*); *N* = 2000 and 200 | *b* = 5, *k* = 2.2 in panel C |

The entry for S1 calls for a remark. That simulation, which is written in R, is simpler than the model of Chapter 9. It counts a percept whenever the common rhythm has completed a cycle while the coherence is above the criterion. By the definition of section 9.10 that is not a percept, for a percept is a turn of forming, holding and letting go, and it must not be equated with the period of a rhythm. The figure illustrates one thing only, for which it is sufficient: that the ratio between a count of units and the time of the clock can differ between two observers of the same event, and that the clock can be filled in afterwards. It should not be taken as a model of what a percept is.

All other simulations are written in Python. The parameter grid and the long runs for Figure A.1 were computed in C.

## A.15 The Web Edition

A companion to these pages is available on the internet at the-resonating-self.netlify.app/suite.[^web] It contains a manual in English and in Dutch, a calculator, and an environment in which programmes written in R can be run in the browser without installing anything. It is intended for readers who understand an equation best by changing one of its numbers and watching what happens.

It is a companion and not a source. It is revised independently of this text. Where the two should differ in symbols or in formulas, what is said here is what the thesis claims.

## A.16 What the Formalism Does Not Show

*The model is not a brain.* Every oscillator is coupled to every other with the same strength. The interaction is a simple sine. The frequencies follow a distribution that was chosen because it allows exact solutions. Real networks have structure, delays, and connections that inhibit. Some of the results are known to depend on the simplifications: with evenly distributed frequencies the coherence leaps even without self-support.

*What is proved and what is simulated.* Proved, for an unlimited population with Lorentzian frequencies that obeys (A7), are the threshold, the time of formation, the absence of succession for *b* ≤ 1, the least pattern, and the relation between leap and loop, together with its direction for any form of support. Independence of the clock holds quite generally. Shown only by calculation or simulation, for particular constants, are the region of succession in Figure A.1, the variation of the turns, the competition of patterns, and the behaviour of *C* and *H*.

*What has been chosen.* That a pattern exhausts what sustains it, and that it supports itself, are assumptions. The second is necessary if the first is made, and Chapter 9 mentioned some evidence for it. But there are other ways of bringing about a succession, some of which Chapter 9 mentioned, and RTC is not tied to this one.

*What is missing.* There is no derivation of the time constants from physiology, and hence no value in milliseconds. There is no proof that a network with several patterns forms and releases them without a criterion. There is no measure that distinguishes a rich pattern from a merely varied one. And there is no equation in which the word "experience" occurs. The last is not a gap that further work will fill. If the identity thesis is right, there is nothing to be added at the end of the calculation. If it is wrong, no addition would help.

## A.17 The Calculation for the Dream Study

Chapter 12 discusses a study in which it had to be decided blindly, from recordings of the sleeping brain, whether a person had been dreaming. There were 54 awakenings, from nine sleepers.[^wong17] The question is what such a test is able to show.

Suppose that dreams and dreamless periods are equally frequent, so that guessing is right in half of all cases, and that the cases are independent. The number of correct judgments among *n* then follows a binomial distribution. Someone who merely guesses is right in at least *m* cases with the probability

> (A27)  *P*(*m*; *n*, ½) = Σ~*j*=*m*..*n*~ C(*n*, *j*) (½)^*n*^

where C(*n*, *j*) is the number of ways of choosing *j* cases out of *n*. For *n* = 54 this is 0.067 when *m* = 33 and 0.038 when *m* = 34. At the usual level of 5 per cent, tested on one side, a measure must therefore be right 34 times in order to do reliably better than guessing.

Now let a measure be right in the long run in a proportion *p* of all cases. The chance that it reaches the 34 is found by replacing (½)^*n*^ in (A27) by *p*^*j*^(1 − *p*)^*n*−*j*^. The results are in Table A.4.

Table A.4. *The chance that a measure succeeds in a blind test*

| Right in the long run | 54 awakenings | 100 | 200 | 220 |
|:----------------------|:-------------|:-----|:-----|:-----|
| 60 per cent | 0.38 | 0.62 | 0.86 | 0.90 |
| 65 per cent | 0.68 | 0.91 | 0.99 | 1.00 |
| 70 per cent | 0.90 | 0.99 | 1.00 | 1.00 |
| 80 per cent | 1.00 | 1.00 | 1.00 | 1.00 |

A measure that is right in 60 per cent of all cases would thus have failed this test about six times in ten. With two hundred awakenings it would succeed in about 86 per cent of such studies. The failure of a measure in a study of this size excludes a strong relation with dreaming and not a weak one. Simulation S17 shows the same quantity for other numbers of awakenings.

The assumption of independence is favourable to the test. Awakenings of the same sleeper resemble one another, and where they do, more of them are needed.

## References

Hillenaar, E. F. (2026). *De suite* [Web application]. Totale Gezondheid. https://the-resonating-self.netlify.app/suite

Kuramoto, Y. (1975). Self-entrainment of a population of coupled non-linear oscillators. In H. Araki (Ed.), *International Symposium on Mathematical Problems in Theoretical Physics* (Lecture Notes in Physics, Vol. 39, pp. 420-422). Springer.

Ott, E., & Antonsen, T. M. (2008). Low dimensional behavior of large systems of globally coupled oscillators. *Chaos, 18*(3), 037113.

Strogatz, S. H. (2000). From Kuramoto to Crawford: Exploring the onset of synchronization in populations of coupled oscillators. *Physica D, 143*(1-4), 1-20. https://doi.org/10.1016/S0167-2789(00)00094-4

Strogatz, S. H. (2015). *Nonlinear dynamics and chaos: With applications to physics, biology, chemistry, and engineering* (2nd ed.). Westview Press.

Wong, W., Noreika, V., Móró, L., Revonsuo, A., Windt, J., Valli, K., & Tsuchiya, N. (2020). The Dream Catcher experiment: Blinded analyses failed to detect markers of dreaming consciousness in EEG spectral power. *Neuroscience of Consciousness, 2020*(1), niaa006. https://doi.org/10.1093/nc/niaa006

[^wong17]: Wong, W., Noreika, V., Móró, L., Revonsuo, A., Windt, J., Valli, K., & Tsuchiya, N. (2020). The Dream Catcher experiment: Blinded analyses failed to detect markers of dreaming consciousness in EEG spectral power. *Neuroscience of Consciousness, 2020*(1), niaa006.

[^kur]: Kuramoto, Y. (1975). Self-entrainment of a population of coupled non-linear oscillators. In H. Araki (Ed.), *International Symposium on Mathematical Problems in Theoretical Physics* (Lecture Notes in Physics, Vol. 39, pp. 420-422). Springer.

[^strog]: Strogatz, S. H. (2000). From Kuramoto to Crawford: Exploring the onset of synchronization in populations of coupled oscillators. *Physica D, 143*(1-4), 1-20. For a distribution with more than one peak the threshold need not lie at the value (A5), because other states may arise first.

[^oa]: Ott, E., & Antonsen, T. M. (2008). Low dimensional behavior of large systems of globally coupled oscillators. *Chaos, 18*(3), 037113. The result concerns distributions of phase of a special kind. For a continuous spread of frequencies such as the Lorentzian, other distributions are in general drawn towards this kind in the long run. During the first moments of a simulation small departures are to be expected.

[^bend]: Strogatz, S. H. (2015). *Nonlinear dynamics and chaos: With applications to physics, biology, chemistry, and engineering* (2nd ed.). Westview Press, sect. 7.2; for the theorem of Poincaré and Bendixson, which is used in section A.8, sect. 7.3. In the plane of *u* and *a* the region consists of all *u* below 0 and all *a* between 0 and 1. It has no holes. The same argument excludes closed paths that lead from a state of rest back to it.

[^web]: Hillenaar, E. F. (2026). *De suite* [Web application]. Totale Gezondheid. https://the-resonating-self.netlify.app/suite
