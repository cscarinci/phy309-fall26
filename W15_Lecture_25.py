import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium", app_title="PHY309 · Lecture 25 · Star interior and gravitational collapse", css_file="lecturekit/style.css")


@app.cell(hide_code=True)
async def _():
    import sys

    import marimo as mo
    import numpy as np
    from matplotlib.figure import Figure

    import matplotlib  # noqa: F401  (named here so the browser fetches it while Python starts)

    if sys.platform == "emscripten":
        import micropip

        await micropip.install(str(mo.notebook_location() / "public" / "lecturekit-0.1.0-py3-none-any.whl"), deps=False)
    import lecturekit as lk
    return Figure, lk, np


@app.cell(hide_code=True)
def _(lk):
    lk.lecture(25, "Star interior and gravitational collapse")
    return


@app.cell(hide_code=True)
def _(Figure, lk, np):
    def fluid_flow_sketch():
        fig = Figure(figsize=(3.4, 2.7), layout="constrained")
        ax = fig.subplots()
        ax.axis("off")

        t = np.linspace(0.0, 2.6, 120)
        for x0, amp in ((0.4, 0.06), (1.05, 0.04), (1.7, -0.05), (2.35, -0.08)):
            x = x0 + amp * np.sin(1.4 * t)
            ax.plot(x, t, color="black", lw=1.3)
            lk.arrow(ax, (x[52], t[52]), (x[62], t[62]), "black", lw=1.3)

        idx = 56
        px = 1.05 + 0.04 * np.sin(1.4 * t[idx])
        py = t[idx]
        vx = 0.04 * 1.4 * np.cos(1.4 * t[idx])
        vy = 1.0
        ax.plot(px, py, "o", color=lk.RED, ms=5.0, zorder=5)
        lk.arrow(ax, (px, py), (px + 0.65 * vx, py + 0.72 * vy), lk.RED, lw=2.0)
        ax.text(px + 0.14, py + 0.72, "$V$", color=lk.RED, fontsize=13, ha="left", va="center")
        ax.text(px - 0.14, py + 0.14, r"$\rho$", color="black", fontsize=12, ha="right", va="center")
        ax.text(px - 0.14, py - 0.18, "$P$", color="black", fontsize=12, ha="right", va="center")

        ax.set_xlim(-0.1, 2.9)
        ax.set_ylim(-0.2, 2.85)
        return fig

    def exterior_match_sketch():
        fig = Figure(figsize=(4.4, 3.1), layout="constrained")
        ax = fig.subplots()
        ax.axis("off")

        lk.arrow(ax, (0, -0.45), (0, 2.65), "black", lw=1.1)
        lk.arrow(ax, (-0.35, 0), (3.4, 0), "black", lw=1.1)
        ax.text(-0.14, 2.62, "$t$", fontsize=13, ha="right", va="center")
        ax.text(3.48, 0, "$r$", fontsize=13, ha="left", va="center")

        r0, r2m = 1.45, 0.58
        ax.fill([0, r0, r0, 0], [-0.4, -0.4, 2.45, 2.45], color=lk.LIGHT, alpha=0.45, zorder=0)
        for y0 in np.linspace(-0.3, 2.15, 6):
            ax.plot([0.05, r0 - 0.05], [y0, y0 + 0.32], color=lk.BLUE, lw=0.8, alpha=0.55)
        ax.plot([r0, r0], [-0.45, 2.5], color=lk.BLUE, lw=2.0)
        ax.plot([r2m, r2m], [-0.45, 2.5], color=lk.RED, lw=1.4, ls="--")

        ax.text(r2m, 2.62, "$r = 2M$", color=lk.RED, fontsize=11, ha="center", va="bottom")
        ax.text(r0 + 0.1, -0.18, "$r = r_0$", color=lk.BLUE, fontsize=11.5, ha="left", va="top")
        ax.text(r0 / 2, -0.62, "star interior", color=lk.BLUE, fontsize=11.5, ha="center", va="top")
        ax.text(2.45, 1.45, "Schwarzschild\nexterior", color=lk.RED, fontsize=11.5, ha="center", va="center")

        ax.set_xlim(-0.5, 3.8)
        ax.set_ylim(-0.95, 2.95)
        return fig

    def collapse_three_panel_sketch():
        fig = Figure(figsize=(7.6, 3.0), layout="constrained")
        axes = fig.subplots(1, 3)

        titles = ["static star", "evolving star", "black hole!"]
        colors = [lk.BLUE, lk.GREEN, lk.GREEN]
        for ax, title, col in zip(axes, titles, colors):
            ax.axis("off")
            ax.set_aspect("equal")
            lk.arrow(ax, (0, -0.25), (0, 2.45), "black", lw=1.0)
            lk.arrow(ax, (-0.25, 0), (2.45, 0), "black", lw=1.0)
            ax.text(-0.1, 2.42, r"$\tilde{t}$", fontsize=12.5, ha="right", va="center")
            ax.text(2.52, 0, "$r$", fontsize=12, ha="left", va="center")
            ax.plot([0.78, 0.78], [-0.25, 2.3], color=lk.RED, lw=1.3, ls="--", zorder=4)
            ax.text(0.78, -0.38, "$r = 2M$", color=lk.RED, fontsize=10, ha="center", va="top")
            ax.set_title(title, color=col, fontsize=11, pad=6)
            ax.set_xlim(-0.45, 2.75)
            ax.set_ylim(-0.7, 2.65)

        t = np.linspace(-0.2, 2.25, 160)

        # Panel 1: static star
        r_stat = np.full_like(t, 1.48)
        axes[0].fill_betweenx(t, 0, r_stat, color=lk.LIGHT, alpha=0.45)
        for y0 in np.linspace(-0.18, 1.95, 7):
            axes[0].plot([0.04, 1.44], [y0, y0 + 0.18], color=lk.BLUE, lw=0.85, alpha=0.6)
        axes[0].plot(r_stat, t, color=lk.BLUE, lw=2.0)
        axes[0].text(1.56, -0.18, "$r = r_0$", color=lk.BLUE, fontsize=10, ha="left", va="top")

        # Panel 2: evolving star (strictly timelike in (t~, r) light cones)
        def r_evol_fn(tau):
            return 1.48 + 0.11 * np.sin(1.7 * tau)

        r_evol = r_evol_fn(t)
        axes[1].fill_betweenx(t, 0, r_evol, color="#d8eedb", alpha=0.55)
        for y0 in np.linspace(-0.18, 2.02, 7):
            y1 = y0 + 0.12
            r_end = float(r_evol_fn(y1)) - 0.04
            axes[1].plot([0.04, r_end], [y0, y1], color=lk.GREEN, lw=0.85, alpha=0.6)
        axes[1].plot(r_evol, t, color=lk.GREEN, lw=2.0)
        axes[1].text(1.56, 2.08, r"$r(\tilde{t})$", color=lk.GREEN, fontsize=10.5, ha="left", va="center")

        # Panel 3: collapsing star -> black hole (strictly timelike, -1 < dr/dt~ <= 0)
        t_col = np.linspace(-0.2, 2.15, 160)

        def r_bh_fn(tau):
            s = (tau + 0.2) / 2.35
            return 1.42 * np.clip(1.0 - 0.55 * s - 0.45 * s**2, 0.0, None)

        r_bh = r_bh_fn(t_col)
        axes[2].fill_betweenx(t_col, 0, r_bh, color="#d8eedb", alpha=0.55)
        for y0 in np.linspace(-0.18, 1.82, 7):
            y1 = y0 + 0.10
            r_end = float(r_bh_fn(y1)) - 0.04
            if r_end > 0.08:
                axes[2].plot([0.04, r_end], [y0, y1], color=lk.GREEN, lw=0.85, alpha=0.6)
        axes[2].plot(r_bh, t_col, color=lk.GREEN, lw=2.0)

        return fig

    return collapse_three_panel_sketch, exterior_match_sketch, fluid_flow_sketch


@app.cell(hide_code=True)
def _(lk):
    # module: recap
    # recap
    lk.recap(
        r"""
        Under static and spherical symmetry, the vacuum solution is the Schwarzschild metric:

        $$
        g = g_{\mathrm{Sch}} = -\left(1 - \frac{2M}{r}\right)dt\,dt + \left(1 - \frac{2M}{r}\right)^{-1}dr\,dr + r^2 g_{\mathbb{S}^2}.
        $$

        - For $M > 0$, timelike geodesics give corrections to Newtonian orbits around a star of mass $M$.
        - $g_{\mathrm{Sch}}$ describes the spacetime geometry of the vacuum around a spherically symmetric star.
        - By Birkhoff's theorem, static symmetry is not required, so we can also consider stars evolving in time!
        """,
        title="Last time",
        topic="Vacuum solutions of the Einstein field equations",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: recap
    # references
    lk.references("Schutz 10.4-10.6, 11.1-11.2; Carroll 5.6-5.8")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: perfect fluid
    # section
    lk.section("Perfect fluid stars")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: perfect fluid
    # lead-in: star spacetime
    lk.prose(
        r"""
        Consider a star spacetime $\mathcal{M}_{\mathrm{star}} = \mathbb{R} \times \mathbb{R}^3$ of radius $r_0 > 0$ and mass $M > 0$ (for now assume $r_0 > 2M$).

        - **Exterior** ($r > r_0$): vacuum $\Longrightarrow g = g_{\mathrm{Sch}}$.
        - **Interior** ($0 \leqslant r < r_0$): we need a model for the matter structure.
        """
    )
    return


@app.cell(hide_code=True)
def _(fluid_flow_sketch, lk):
    # module: perfect fluid
    # definition: perfect fluid
    lk.definition(
        [
            r"""
            A **perfect fluid** consists of

            - a unit timelike vector field $V \in \Gamma(T\mathcal{M})$ (the 4-velocity vector field of particles in the fluid, parameterized by proper time), and
            - smooth functions $\rho, P \in C^\infty(\mathcal{M}, \mathbb{R})$ (the **density** and **pressure** of the fluid),

            such that the energy-momentum tensor

            $$
            T = \rho\,g(V) \otimes g(V) + P\big(g + g(V) \otimes g(V)\big)
            $$

            is **divergence-free** (conservation of energy):

            $$
            \nabla \cdot T = 0.
            $$

            > $\leadsto$ &nbsp; $4$ PDEs relating the $5$ degrees of freedom in $(V, \rho, P)$.
            """,
            lk.figure(fluid_flow_sketch()),
        ],
        label="def-perfect-fluid",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: perfect fluid
    # lead-in: interior EFE
    lk.prose(
        r"""
        Inside the star we want to solve

        $$
        \mathrm{Ric} - \frac{1}{2}\,S\,g = 8\pi T \quad \Longleftrightarrow \quad \mathrm{Ric} = 8\pi\Big(T - \frac{1}{2}\,\hat{T}\,g\Big).
        $$
        """
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: perfect fluid
    # proposition: static spherically symmetric perfect fluid
    lk.proposition(
        r"""
        A static, spherically symmetric perfect fluid is given in coordinates $(t, r, \phi, \theta)$ by

        $$
        V \overset{\varphi}{=} e^{-\lambda(r)}\,\partial_t, \qquad \rho \overset{\varphi}{=} \rho(r), \qquad P \overset{\varphi}{=} P(r),
        $$

        where $g_{tt} = -e^{2\lambda(r)}$ fixes $V$ (leaving $2$ degrees of freedom, $\rho$ and $P$), satisfying the single ODE

        $$
        P' = -(\rho + P)\lambda'.
        $$
        """,
        label="prop-static-fluid",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: perfect fluid
    # theorem: TOV equations
    lk.theorem(
        r"""
        A static, spherically symmetric solution of the Einstein field equations inside a perfect fluid $(V, \rho, P)$ is given by

        $$
        g \overset{\varphi}{=} -\underbrace{e^{2\lambda(r)}}_{A(r)}\,dt\,dt + \underbrace{\left(1 - \frac{2m(r)}{r}\right)^{-1}}_{B(r)}\,dr\,dr + r^2 g_{\mathbb{S}^2},
        $$

        where

        $$
        \begin{aligned}
        \lambda'(r) &= \frac{m(r) + 4\pi r^3 P(r)}{r^2}\left(1 - \frac{2m(r)}{r}\right)^{-1}, && (\text{EFE}) \\[6pt]
        m'(r) &= 4\pi r^2 \rho(r), && (\text{EFE}) \\[6pt]
        P'(r) &= -\big(\rho(r) + P(r)\big)\lambda'(r). && (\text{conservation of energy})
        \end{aligned}
        $$

        Substituting $\lambda'(r)$ into the third equation gives the **Tolman-Oppenheimer-Volkoff (TOV)** static equilibrium equation:

        $$
        P'(r) = -\big(\rho(r) + P(r)\big)\,\frac{m(r) + 4\pi r^3 P(r)}{r^2}\left(1 - \frac{2m(r)}{r}\right)^{-1}.
        $$
        """,
        title="Tolman-Oppenheimer-Volkoff Equations",
        label="thm-tov",
    )
    return


@app.cell(hide_code=True)
def _(exterior_match_sketch, lk):
    # module: perfect fluid
    # remark: matching to Schwarzschild exterior
    lk.remark(
        [
            r"""
            If $\rho(r) = 0$ for $r > r_0$, then for $r \geqslant r_0$:

            $$
            \begin{aligned}
            m(r) &= M = 4\pi \int_0^{r_0} \rho(\tilde{r})\,\tilde{r}^2\,d\tilde{r}, \\[4pt]
            P(r) &= 0, \\[4pt]
            \lambda(r) &= -\int_r^\infty \frac{M}{\tilde{r}^2\left(1 - \dfrac{2M}{\tilde{r}}\right)}\,d\tilde{r} = \frac{1}{2}\ln\left(1 - \frac{2M}{r}\right).
            \end{aligned}
            $$

            $\Longrightarrow$ &nbsp; $g$ agrees with the Schwarzschild metric for $r \geqslant r_0$ ($r_0 > 2M > 0$).
            """,
            lk.figure(exterior_match_sketch()),
        ]
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: collapse
    # section
    lk.section("Equation of state and gravitational collapse")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: collapse
    # remark: equation of state
    lk.remark(
        r"""
        EFE + TOV give $3$ ODEs for $4$ unknowns ($\lambda, m, \rho, P$), so we need one extra equation (the choice of matter model): an **equation of state**

        $$
        f(\rho, P) = 0,
        $$

        usually given as $P = P(\rho)$ with $\dfrac{dP}{d\rho} > 0$.
        """
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: collapse
    # remark: comparison with Newtonian gravity
    lk.remark(
        r"""
        In **Newtonian gravity**, a static ball of fluid satisfies

        $$
        \left\lbrace
        \begin{aligned}
        \Delta\Phi &= 4\pi\rho, \\
        m' &= 4\pi r^2\rho, \\
        P' &= -\rho\,\frac{m}{r^2}. && (\text{hydrostatic equilibrium})
        \end{aligned}
        \right.
        $$

        Compare with the relativistic **TOV** equation:

        $$
        P' = -(\rho + P)\,\frac{m + 4\pi r^3 P}{r^2}\left(1 - \frac{2m}{r}\right)^{-1}.
        $$

        - $P$ decreases faster with $r$ than in Newtonian gravity.
        - The star needs a higher central pressure to support its own gravitational pull!
        """
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: collapse
    # theorem: Buchdahl's theorem
    lk.theorem(
        r"""
        A static, spherically symmetric perfect fluid star with $\rho \geqslant 0$, $\rho' \leqslant 0$, and $P(0) < \infty$ satisfies the mass bound

        $$
        M < \frac{4}{9}\,r_0 \qquad (\text{for any equation of state!}).
        $$

        $\therefore$ &nbsp; If $M \geqslant \dfrac{4}{9}\,r_0$, the star **cannot remain static**.
        """,
        title="Buchdahl's Theorem",
        label="thm-buchdahl",
    )
    return


@app.cell(hide_code=True)
def _(collapse_three_panel_sketch, lk):
    # module: collapse
    # prose: collapse and new temporal coordinate
    lk.prose(
        lk.figure(collapse_three_panel_sketch()),
        r"""
        To follow the exterior geometry across $r = 2M$, we introduce a new temporal coordinate

        $$
        \tilde{t} = t + 2M\ln\left\lvert\frac{r}{2M} - 1\right\rvert.
        $$

        In these coordinates, the Schwarzschild metric becomes

        $$
        \begin{aligned}
        g_{\mathrm{Sch}} &= -\left(1 - \frac{2M}{r}\right)d\tilde{t}\,d\tilde{t} + \frac{2M}{r}\big(d\tilde{t}\,dr + dr\,d\tilde{t}\big) \\
        &\quad + \left(1 + \frac{2M}{r}\right)dr\,dr + r^2 g_{\mathbb{S}^2}.
        \end{aligned}
        $$
        """,
    )
    return


if __name__ == "__main__":
    app.run()
