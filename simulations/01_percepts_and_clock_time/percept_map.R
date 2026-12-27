# =============================================================================
# RTC raven: the percept map
# Simulation S1 of the online supplement. The dynamics is indexed
# by PERCEPTS, not by clock time.
#
# Edward F. Hillenaar (2026). Companion script to the essay
# "The Picture of the World Without Combination" and to the thesis
# "The Resonating Self: A Vibrational-Temporal Ontology of Consciousness".
#
# The principle
#   In RTC the Kuramoto phases are not differentiated with respect to clock
#   time t, but with respect to percepts. The independent variable is the
#   percept index n (experiential time tau), and the dynamics is a map
#
#                      P_{n+1} = F(P_n, R_n)
#
#   P_n : the state of the vision door when percept n begins
#         (the phases of the coupled oscillators)
#   R_n : the resonance with the vibrational field during percept n
#         (the raven, as the door meets it)
#   F   : the return map (Poincare map) of the resonance dynamics: it carries
#         the door from one percept to the next.
#
# What is NOT in F
#   No seconds, no dt. Inside F the door and the field advance in ordinal
#   steps k = 1, 2, 3, ...: an ordering of states without duration. Below the
#   threshold r_c,i the resonance stays subliminal (no percept); a percept is
#   differentiated when the collective phase completes a cycle while the
#   synchrony r is above the threshold.
#
# Where clock time comes in
#   Only AFTERWARDS (section 5), as a measuring rod in M_p: one calibration
#   constant c (seconds per ordinal step) converts the ordinal length m_n of
#   each percept into a thickness d_n = c * m_n. Changing c rescales every
#   clock axis but changes nothing in the percepts. This is the methodological
#   point: a computational step is an ordinal, not a duration; calling it
#   "0.001 s" is an interpretation added in M_p.
#
# Overlap (Dainton 2017, fig. 7.3; James' log)
#   Section 4 measures how much of percept n is carried into percept n+1:
#   P_{n+1} is generated from P_n, so successive percepts are not separate
#   frames on a time line but inherit one another.
#
# All parameter values are illustrative, not estimated from data. They are
# chosen to give plausible thicknesses after the calibration in
# section 5 (c = 0.001 s per ordinal step).
# Requirements: R (>= 4.1), ggplot2, patchwork. Reproducible: set.seed(42).
# Output: four PNG figures in the working directory (S01_*.png).
# =============================================================================

library(ggplot2)
library(patchwork)
set.seed(42)

# -----------------------------------------------------------------------------
# 0. Parameters (no seconds anywhere: rates are per ordinal step)
# -----------------------------------------------------------------------------
W <- 64; H <- 28            # retinotopic grid of the vision door (W x H)
nu_mean <- 0.010            # natural rhythm of the door: cycles per ordinal step
nu_sd   <- 0.0006           # spread of natural rhythms across the door
kappa   <- 0.060            # coupling per ordinal step
sigma   <- 0.055            # phase noise per ordinal step
r_c     <- 0.55             # personal threshold r_c,i
sky     <- 0.04             # weak drive from the uniform sky
flap    <- 0.004            # wing beats per ordinal step of the field
v_x     <- 0.040            # flight: grid cells per ordinal step of the field
k_enter <- 150              # the raven enters the field of view
n_percepts <- 14            # how many percepts to differentiate
max_inner  <- 2000          # safety cap on ordinal steps inside one F
k_exit  <- k_enter + (W - 4) / v_x   # the raven is about to leave the view

gx <- rep(1:W, times = H); gy <- rep(1:H, each = W)
N  <- W * H

# -----------------------------------------------------------------------------
# 1. The vibrational field: the raven, as a function of the field's own
#    ordinal k (the world's sequence of states), not of clock time.
# -----------------------------------------------------------------------------
raven_field <- function(k) {
  if (k < k_enter) return(rep(0, N))
  cx <- 4 + v_x * (k - k_enter)
  cy <- H / 2 + 3 * sin(2 * pi * 0.0007 * k)
  wing <- 5 * sin(2 * pi * flap * k)
  dx <- gx - cx; dy <- gy - cy
  body <- exp(-((dx / 2.2)^2 + (dy / 1.1)^2))
  head <- exp(-(((dx - 2.6) / 0.9)^2 + ((dy - 0.4) / 0.9)^2))
  wl <- exp(-((dy - wing * pmin(abs(dx), 6) / 6) / 0.9)^2) * (abs(dx) < 6.5)
  pmin(1, body + head + 0.9 * wl)
}

wrap <- function(a) a - 2 * pi * round(a / (2 * pi))

# -----------------------------------------------------------------------------
# 2. The percept map F
#    One call of F = one percept. Inside: ordinal steps of resonance between
#    the door and the field. F returns the next state P_{n+1} together with
#    what was differentiated: the picture (pattern of phase-locking), the
#    mean synchrony, and the ordinal length m_n (a count, not a duration).
# -----------------------------------------------------------------------------
F <- function(P, omega) {
  theta <- P$theta; k <- P$k
  lock_sum <- complex(N); light_sum <- numeric(N)
  progress <- 0; m <- 0; r_sum <- 0; sub <- 0; formed <- FALSE
  repeat {
    s <- pmax(raven_field(k), sky)                 # R_n: the field as met now
    w <- s^3
    z <- sum(w * exp(1i * theta)) / sum(w)
    r <- Mod(z); psi <- Arg(z)
    lock_sum  <- lock_sum + exp(1i * (theta - psi))
    light_sum <- light_sum + s
    r_sum <- r_sum + r
    theta_new <- theta + omega + kappa * s * r * sin(psi - theta) +
      sigma * rnorm(N)
    z2 <- sum(w * exp(1i * theta_new)) / sum(w)
    progress <- progress + wrap(Arg(z2) - psi)
    theta <- theta_new; k <- k + 1; m <- m + 1
    if (progress >= 2 * pi) {                      # a collective cycle closed
      if (Mod(z2) > r_c) { formed <- TRUE; break } # above threshold: percept
      progress <- progress - 2 * pi; sub <- sub + 1  # below: subliminal cycle
    }
    if (m >= max_inner) break
  }
  light <- light_sum / m
  img <- Mod(lock_sum / m) * (light > 2 * sky) * pmin(1, light * 3)
  list(P = list(theta = theta, k = k),             # P_{n+1}
       img = img, r = r_sum / m, m = m, subliminal = sub, formed = formed)
}

# Iterate the map: n is the independent variable.
run_person <- function(nu, seed, n_max = n_percepts, until_exit = FALSE) {
  set.seed(seed)
  omega <- 2 * pi * rnorm(N, nu, nu_sd)
  P <- list(theta = runif(N, 0, 2 * pi), k = 0)
  out <- vector("list", n_max)
  for (n in seq_len(n_max)) {
    if (until_exit && P$k >= k_exit) { out <- out[seq_len(n - 1)]; break }
    res <- F(P, omega)
    if (!res$formed) { out <- out[seq_len(n - 1)]; break }  # no percept: only subliminal resonance
    out[[n]] <- c(res[c("img", "r", "m", "subliminal")],
                  list(theta_start = P$theta, k_start = P$k))
    P <- res$P
  }
  out
}

cat("Iterating the percept map for the vision door...\n")
seq1 <- run_person(nu_mean, seed = 42)

# -----------------------------------------------------------------------------
# 3. Description in tau: everything indexed by the percept n
# -----------------------------------------------------------------------------
tau <- seq_along(seq1)
m_n <- sapply(seq1, `[[`, "m")
r_n <- sapply(seq1, `[[`, "r")
s_n <- sapply(seq1, `[[`, "subliminal")

# -----------------------------------------------------------------------------
# 4. Inheritance between successive percepts (the overlap)
#    (a) state carried over: phase coherence between the start states of
#        percept n and n+1, after removing the common rotation;
#    (b) picture carried over: correlation of the phase-locking patterns.
#    For comparison: two unrelated door states give values near 0.
# -----------------------------------------------------------------------------
carry_state <- sapply(1:(length(seq1) - 1), function(n) {
  d <- seq1[[n + 1]]$theta_start - seq1[[n]]$theta_start
  Mod(mean(exp(1i * (d - Arg(mean(exp(1i * d)))))))
})
carry_img <- sapply(1:(length(seq1) - 1), function(n)
  cor(seq1[[n]]$img, seq1[[n + 1]]$img))
baseline <- Mod(mean(exp(1i * runif(N, 0, 2 * pi))))
cat(sprintf("Mean state carried over between successive percepts: %.2f (unrelated: %.2f)\n",
            mean(carry_state), baseline))

# -----------------------------------------------------------------------------
# 5. AFTERWARDS: clock time as a measuring rod (M_p)
#    One calibration constant converts ordinal lengths into seconds.
#    Nothing in sections 2-4 depends on it.
# -----------------------------------------------------------------------------
c_cal <- 0.001                         # seconds per ordinal step (calibration)
d_n <- c_cal * m_n * 1000              # thickness of each percept in ms
t_n <- c_cal * cumsum(m_n)             # clock time at the end of each percept
cat(sprintf("Percepts: %d, reconstructed mean thickness %.1f ms (SD %.1f)\n",
            length(d_n), mean(d_n), sd(d_n)))

cat("Iterating the percept map for two persons...\n")
# Both persons meet the same raven, from its entry until it has left the view.
seqA <- run_person(0.0085, seed = 7, n_max = 200, until_exit = TRUE)
seqB <- run_person(0.0120, seed = 7, n_max = 200, until_exit = TRUE)
stair <- function(sq, who) {
  t_end <- c_cal * cumsum(sapply(sq, `[[`, "m"))
  data.frame(t = c(0, t_end), tau = 0:length(t_end), who = who)
}
tau_df <- rbind(stair(seqA, "Person A, natural rhythm 0.0085 cycles/step"),
                stair(seqB, "Person B, natural rhythm 0.0120 cycles/step"))
cat(sprintf("Same raven: person A differentiates %d percepts, person B %d\n",
            length(seqA), length(seqB)))

# -----------------------------------------------------------------------------
# Figures
# -----------------------------------------------------------------------------
th <- theme_minimal(base_size = 11) +
  theme(panel.grid.minor = element_blank(), plot.title = element_text(face = "bold"),
        text = element_text(family = "serif"))   # Garamond house style (APA 7 guide)

# Figure 1: the dynamics in tau. x-axis is the percept, not the second.
df1 <- data.frame(tau, r = r_n, m = m_n, sub = s_n)
p1a <- ggplot(df1, aes(tau, r)) + geom_line(colour = "#0b4f8a") +
  geom_point(colour = "#0b4f8a", size = 2) +
  geom_hline(yintercept = r_c, linetype = 2, colour = "#c1121f") +
  annotate("text", x = 1, y = r_c - 0.05, label = "threshold r_c,i",
           hjust = 0, colour = "#c1121f", size = 3.3) +
  scale_x_continuous(breaks = tau) + ylim(0, 1) +
  labs(title = "The percept map P_{n+1} = F(P_n, R_n): the dynamics indexed by tau",
       x = NULL, y = "mean synchrony r in percept n") + th
p1b <- ggplot(df1, aes(tau, m)) + geom_col(fill = "#3d7ab8") +
  geom_text(aes(label = ifelse(sub > 0, paste0(sub, " subl."), "")),
            vjust = -0.4, size = 2.6, colour = "grey30") +
  scale_x_continuous(breaks = tau) +
  labs(title = "Ordinal length m_n of each percept (a count of steps, not a duration)",
       subtitle = "'subl.' = collective cycles below the threshold inside F: subliminal resonance",
       x = "experiential time tau (percept n)", y = "m_n (steps)") + th
fig1 <- p1a / p1b + plot_layout(heights = c(1.4, 1))
ggsave("S01_extra_1_dynamics_in_tau.png", fig1, width = 9, height = 6, dpi = 200, bg = "white")

# Figure 2: the raven-flying, percept by percept (no clock labels needed)
n_show <- min(10, length(seq1))
frames <- do.call(rbind, lapply(seq_len(n_show), function(n)
  data.frame(x = gx, y = gy, v = seq1[[n]]$img, lab = sprintf("tau = %d", n))))
frames$lab <- factor(frames$lab, levels = unique(frames$lab))
fig2 <- ggplot(frames, aes(x, y, fill = v)) + geom_raster() +
  facet_wrap(~lab, ncol = 2) + coord_fixed(expand = FALSE) +
  scale_fill_gradient(low = "#0f1217", high = "#f2f2f2", limits = c(0, 1), guide = "none") +
  labs(title = "The raven-flying, percept by percept (pattern of phase-locking)",
       subtitle = "Each picture is one step of the percept map; no clock is involved",
       x = NULL, y = NULL) + th +
  theme(axis.text = element_blank(), strip.text = element_text(size = 9))
ggsave("S01_extra_2_percepts.png", fig2, width = 8, height = 9, dpi = 200, bg = "white")

# Figure 3: inheritance between successive percepts
df3 <- rbind(data.frame(n = 1:length(carry_state), v = carry_state,
                        what = "state carried over (phase coherence of P_n -> P_n+1)"),
             data.frame(n = 1:length(carry_img), v = carry_img,
                        what = "picture carried over (correlation of percept n and n+1)"))
fig3 <- ggplot(df3, aes(n + 0.5, v, colour = what)) + geom_line() + geom_point(size = 2) +
  geom_hline(yintercept = baseline, linetype = 3, colour = "grey40") +
  annotate("text", x = 1.5, y = baseline + 0.04, label = "unrelated states",
           hjust = 0, size = 3, colour = "grey40") +
  scale_colour_manual(values = c("#c1121f", "#0b4f8a"), name = NULL) +
  scale_x_continuous(breaks = seq_along(carry_state) + 0.5,
                     labels = paste0(seq_along(carry_state), "-", seq_along(carry_state) + 1)) +
  ylim(-0.1, 1) +
  labs(title = "Overlap as inheritance: each percept is generated from its predecessor",
       subtitle = "Successive percepts are not separate frames on a time line (cf. Dainton 2017, fig. 7.3)",
       x = "pair of successive percepts", y = "carried over") +
  th + theme(legend.position = "bottom", legend.direction = "vertical")
ggsave("S01_extra_3_inheritance.png", fig3, width = 8, height = 5.5, dpi = 200, bg = "white")

# Figure 4: clock time filled in afterwards, for two persons
fig4 <- ggplot(tau_df, aes(t, tau, colour = who)) + geom_step(linewidth = 0.8) +
  scale_colour_manual(values = c("#c1121f", "#0b4f8a"), name = NULL) +
  labs(title = "Clock time filled in afterwards: tau against t",
       subtitle = sprintf("Same raven, different numbers of percepts. t = c x steps, c = %.3f s, applied afterwards", c_cal),
       x = "clock time t (s): the measuring rod, reconstructed",
       y = "experiential time tau (percepts)") +
  th + theme(legend.position = "bottom", legend.direction = "vertical")
ggsave("S01_percepts_and_clock_time.png", fig4, width = 8, height = 5.5, dpi = 200, bg = "white")

cat("Done. Figures written: S01_extra_1_dynamics_in_tau.png, S01_extra_2_percepts.png,\n",
    "S01_extra_3_inheritance.png, S01_percepts_and_clock_time.png\n")
