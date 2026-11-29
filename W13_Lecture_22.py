import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium", app_title="PHY309 · Lecture 22 · Tidal forces and curvature", css_file="lecturekit/style.css")


@app.cell(hide_code=True)
async def _():
    import sys

    import marimo as mo

    import matplotlib  # noqa: F401  (required by lecturekit in Pyodide)
    import numpy as np

    if sys.platform == "emscripten":
        import micropip

        await micropip.install(str(mo.notebook_location() / "public" / "lecturekit-0.1.0-py3-none-any.whl"), deps=False)
    import lecturekit as lk
    return lk, np


@app.cell(hide_code=True)
def _(lk):
    lk.lecture(22, "Tidal forces and curvature")
    return


@app.cell(hide_code=True)
def _(lk, np):
    # The sphere of the recap (radius drawn as 2): the loop gamma at p (on the equator) along the equator, up a meridian,
    # back along a circle of latitude and down a meridian to p (red); Z parallel transported along it, computed from the
    # Christoffel symbols of the round metric: green along the two geodesic sides, orange along the circle of latitude and
    # the last meridian, ending in P(Z) at p; the coordinate vectors d_theta and -d_phi at p (black).
    def _transport(path, z):
        """Z^phi, Z^theta parallel along the coordinate path [(phi, theta), ...] (midpoint steps)."""
        out = [np.array(z, float)]
        for (f0, t0), (f1, t1) in zip(path, path[1:]):
            f, df, dt = (f0 + f1) / 2, f1 - f0, t1 - t0
            zf, zt = out[-1]

            def rhs(zf, zt):
                # dZ^k = -Gamma^k_ij dx^i Z^j, with Gamma^phi_tt = -sin cos, Gamma^theta_pt = Gamma^theta_tp = cot
                return np.array([np.sin(f) * np.cos(f) * dt * zt, -(np.cos(f) / np.sin(f)) * (df * zt + dt * zf)])

            k = rhs(zf, zt)
            out.append(out[-1] + rhs(zf + k[0] / 2, zt + k[1] / 2))
        return out

    def _point(f, t):
        return 2 * np.array([np.sin(f) * np.cos(t), np.sin(f) * np.sin(t), np.cos(f)])

    def _vec(f, t, z, length=0.8):
        dphi = np.array([np.cos(f) * np.cos(t), np.cos(f) * np.sin(t), -np.sin(f)])
        dtheta = np.array([-np.sin(f) * np.sin(t), np.sin(f) * np.cos(t), 0.0])
        v = z[0] * dphi + z[1] * dtheta
        return _point(f, t), _point(f, t) + length * v / np.linalg.norm(v)

    _ta, _tb, _f1, _n = -0.6, 0.6, np.pi / 2 - 0.6, 120
    _sides = [
        [(np.pi / 2, t) for t in np.linspace(_ta, _tb, _n)],
        [(f, _tb) for f in np.linspace(np.pi / 2, _f1, _n)],
        [(_f1, t) for t in np.linspace(_tb, _ta, _n)],
        [(f, _ta) for f in np.linspace(_f1, np.pi / 2, _n)],
    ]
    _path = [q for k, s in enumerate(_sides) for q in (s if k == 0 else s[1:])]
    _z = _transport(_path, [-np.sin(np.pi / 12), np.cos(np.pi / 12)])
    _green = [0, _n // 2, _n - 1, _n - 1 + _n // 2]
    _orange = [2 * _n - 2, 2 * _n - 2 + _n // 2, 3 * _n - 3]
    _arrows = [(*_vec(*_path[k], _z[k]), lk.GREEN, 1.8) for k in _green]
    _arrows += [(*_vec(*_path[k], _z[k]), lk.ORANGE, 1.8) for k in _orange + [len(_path) - 1]]
    _p = _point(np.pi / 2, _ta)
    _arrows += [(*_vec(np.pi / 2, _ta, [0, 1], 0.6), "#000000", 1.6), (*_vec(np.pi / 2, _ta, [-1, 0], 0.6), "#000000", 1.6)]
    _loop = np.array([_point(*q) for q in _path])
    # the direction of the loop: a head in the middle of each side
    _heads = [(_loop[m - 8 : m + 9, 0], _loop[m - 8 : m + 9, 1], _loop[m - 8 : m + 9, 2], lk.RED, 2.4) for m in (_n // 2 + k * (_n - 1) for k in range(4))]
    _s, _t = np.meshgrid(np.linspace(0, np.pi, 25), np.linspace(0, 2 * np.pi, 97), indexing="ij")
    _T = np.linspace(0, 2 * np.pi, 181)
    _tips = {
        "Z": _vec(np.pi / 2, _ta, _z[0])[1],
        "PZ": _vec(np.pi / 2, _ta, _z[-1])[1],
        "dt": _vec(np.pi / 2, _ta, [0, 1], 0.6)[1],
        "df": _vec(np.pi / 2, _ta, [-1, 0], 0.6)[1],
    }
    parallel_loop = lk.turntable(
        0,
        12,
        "the sphere with a loop at p on the equator: along the equator, up a meridian, back along a circle of latitude and down a meridian; the vector Z parallel transported around it comes back as P(Z), turned",
        [
            lk.panel(
                1.0,
                surfaces=[lk.sheet(2 * np.sin(_s) * np.cos(_t), 2 * np.sin(_s) * np.sin(_t), 2 * np.cos(_s), wire=[(0, 4, lk.BLUE, 0.4), (1, 8, lk.BLUE, 0.4)], alpha=0.85)],
                lines=[
                    (2 * np.cos(_T), 2 * np.sin(_T), 0 * _T, lk.GREY, 1.0, [4, 3]),
                    (_loop[:, 0], _loop[:, 1], _loop[:, 2], lk.RED, 2.4),
                ],
                arrows=_arrows,
                arcs=_heads,
                points=[(tuple(_p), lk.RED)],
                texts=[
                    (tuple(_p), "p", lk.RED, -150, 10),
                    (tuple(_tips["Z"]), "Z", lk.GREEN, -10, 8),
                    (tuple(_tips["PZ"]), "P(Z)", lk.ORANGE, 20, 8),
                    (tuple(_tips["dt"]), r"\partial_\theta", "#000000", -60, 8),
                    (tuple(_tips["df"]), r"-\partial_\phi", "#000000", 170, 8),
                ],
                box=((-1.8, 1.8), (-1.8, 1.8), (-1.8, 1.8)),
            )
        ],
        height=lk.H3D,
    )
    return (parallel_loop,)


@app.cell(hide_code=True)
def _(lk, parallel_loop):
    # module: recap
    # recap
    lk.recap(
        r"Riemann curvature tensor on $(\mathcal{M},g)$",
        lk.under(
            r"""
            $\mathrm{Riem}\in\Gamma(T\mathcal{M}^1_3)$,

            $$
            \mathrm{Riem}(X,Y)\,Z=\nabla_X(\nabla_YZ)-\nabla_Y(\nabla_XZ)-\nabla_{[X,Y]}Z.
            $$

            In a chart $\varphi$ (2nd derivatives of $g$):

            $$
            \begin{aligned}
            R^k{}_{lij}\,X^iY^jZ^l&=\big(\mathrm{Riem}(\partial_i,\partial_j)\,\partial_l\big)^k\,X^iY^jZ^l\\
            &=\big(\partial_i\Gamma^k_{jl}-\partial_j\Gamma^k_{il}+\Gamma^k_{im}\Gamma^m_{jl}-\Gamma^k_{jm}\Gamma^m_{il}\big)\,X^iY^jZ^l.
            \end{aligned}
            $$

            Levi-Civita connection $\nabla$ (1st derivatives of $g$):

            $$
            \nabla_XY\overset{\varphi}{\leadsto}X^i\big(\partial_iY^k+\Gamma^k_{ij}\,Y^j\big),\qquad (\nabla_{\partial_i}\partial_j)^k=\Gamma^k_{ij}=\tfrac12\,g^{kl}(\partial_ig_{lj}+\partial_jg_{il}-\partial_lg_{ij}).
            $$
            """,
        ),
        r"$(\mathbb S^2,g_{\mathbb S^2})$",
        lk.under(
            r"""
            $$
            \begin{aligned}
            g_{\mathbb S^2}&\overset{\psi}{=}d\phi\,d\phi+(\sin\phi)^2\,d\theta\,d\theta&&\leadsto\quad g_{ij}=\begin{bmatrix}1&0\\0&(\sin\phi)^2\end{bmatrix},\\[6pt]
            g^{-1}_{\mathbb S^2}&\overset{\psi}{=}\partial_\phi\partial_\phi+\frac{1}{(\sin\phi)^2}\,\partial_\theta\partial_\theta&&\leadsto\quad g^{ij}=\begin{bmatrix}1&0\\0&(\sin\phi)^{-2}\end{bmatrix}.
            \end{aligned}
            $$

            $$
            \Longrightarrow\quad\Gamma^\phi_{ij}=\begin{bmatrix}0&0\\0&-\sin\phi\cos\phi\end{bmatrix},\qquad\Gamma^\theta_{ij}=\begin{bmatrix}0&\cot\phi\\\cot\phi&0\end{bmatrix},
            $$

            $$
            \Longrightarrow\quad\underbrace{R^k{}_{l\phi\theta}}_{\mathclap{\footnotesize\mathrm{Riem}(\partial_\phi,\partial_\theta):\Gamma(T\mathcal{M})\to\Gamma(T\mathcal{M})}}=-R^k{}_{l\theta\phi}=\begin{bmatrix}0&(\sin\phi)^2\\-1&0\end{bmatrix}.
            $$

            $\leadsto$ &nbsp; parallel transport of $Z_p$ around a small loop $\gamma$ with sides $\varepsilon X_p$, $\delta Y_p$:

            $$
            P^\gamma(Z_p)-Z_p=-\varepsilon\delta\,\mathrm{Riem}(X_p,Y_p)\,Z_p+\dots,
            $$

            $$
            -\mathrm{Riem}(\partial_\theta,-\partial_\phi)\,Z=-(\sin\phi)^2Z^\theta\,\partial_\phi+Z^\phi\,\partial_\theta\approx\frac{P^\gamma(Z)-Z}{\varepsilon\delta}.
            $$
            """,
            lk.figure(parallel_loop),
        ),
        title="Last time",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: recap
    # references
    lk.references("Schutz 6.6, 8.3; Carroll 3.10, 4.1; Sasane 8.3, 13.1")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: Newtonian gravity
    # section
    lk.section("Newtonian gravity as a geodesic equation")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: Newtonian gravity
    # lead-in: Newtonian gravity
    lk.prose(
        r"""
        Newtonian gravity in $\mathbb G^4$:

        > • &nbsp; inertial source $\sigma(t)$ of mass $M$,

        > • &nbsp; free-falling particle $\gamma(t)$ of mass $m$,

        $$
        \cancel{m}\,\gamma''(t)=-M\cancel{m}\,\frac{\gamma(t)-\sigma(t)}{\lVert\gamma(t)-\sigma(t)\rVert^3}.
        $$

        > $\leadsto$ &nbsp; same acceleration for every free-falling particle!
        """,
        lk.gap(),
        r"""
        Choose an inertial chart with $\sigma(t)=o+t\,e_0$ and $\gamma(t)=o+t\,e_0+x^i(t)\,e_i$, for $i=1,2,3$:

        $$
        \left\lbrace
        \begin{aligned}
        \ddot t&=0,\\
        \ddot x^i(t)&=-M\,\frac{x^i(t)}{\lVert x(t)\rVert^3}=-\big(\nabla\Phi(x(t))\big)^i,
        \end{aligned}
        \right.
        $$

        where $\nabla$ is the gradient in $\mathbb R^3$ and $\Phi(x)=-\dfrac{M}{\lVert x\rVert}$ is the gravitational potential.
        """,
        lk.gap(),
        r"$\leadsto$ &nbsp; Can this be written as a geodesic equation?",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: Newtonian gravity
    # argument: Newton as a geodesic equation
    lk.prose(
        r"""
        On $(\mathcal{M},g)$, the geodesic equation (in a chart) is $\ddot x^\mu+\Gamma^\mu_{\nu\rho}\,\dot x^\nu\dot x^\rho=0$ ($\mu=0,1,2,3$):

        $$
        \left\lbrace
        \begin{aligned}
        \ddot t+\Gamma^t_{tt}\,\dot t\,\dot t+2\Gamma^t_{ti}\,\dot t\,\dot x^i+\Gamma^t_{ij}\,\dot x^i\dot x^j&=0,\\
        \ddot x^i+\Gamma^i_{tt}\,\dot t\,\dot t+2\Gamma^i_{tj}\,\dot t\,\dot x^j+\Gamma^i_{jk}\,\dot x^j\dot x^k&=0.
        \end{aligned}
        \right.
        $$

        This matches Newton's equations when $\Gamma^t_{\mu\nu}\approx 0\approx\Gamma^i_{tj}\approx\Gamma^i_{jt}\approx\Gamma^i_{jk}$, $\Gamma^i_{tt}\approx\nabla^i\Phi$.

        $\Longrightarrow$ &nbsp; Non-zero curvature components:

        $$
        \boxed{\,R^i{}_{tjt}=-R^i{}_{ttj}=\nabla^i\partial_j\Phi.\,}
        $$

        $\Longrightarrow$ &nbsp; The curvature tensor encodes the 2nd derivatives (Hessian matrix) of the gravitational potential!
        """
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: tidal effects
    # section
    lk.section("Geodesic deviation")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: tidal effects
    # argument: two neighbouring free-falling particles
    lk.prose(
        r"""
        Consider two neighboring free-falling particles:

        $$
        \left.
        \begin{aligned}
        \gamma_1(t)&=(t,x_1(t)),\\
        \gamma_2(t)&=(t,x_2(t)),
        \end{aligned}
        \right\rbrace\quad\delta(t)=x_2(t)-x_1(t),
        $$

        where $\delta(t)$ is the coordinate displacement vector at time $t$. Then

        $$
        \begin{aligned}
        \ddot\delta^i=\ddot x_2^i-\ddot x_1^i&=-\nabla^i\Phi(x_1+\delta)+\nabla^i\Phi(x_1)\\
        &\approx-\nabla^i\partial_j\Phi(x_1)\,\delta^j=-R^i{}_{tjt}\,\delta^j.
        \end{aligned}
        $$

        > $\leadsto$ &nbsp; relative acceleration depends on displacement via curvature (**tidal forces!**)
        """,
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: tidal effects
    # remark: weak fields
    lk.remark(
        r"""
        This is only approximately correct.

        > $\leadsto$ &nbsp; accurate for “weak” gravitational fields.
        """
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: tidal effects
    # theorem: geodesic deviation equation
    lk.theorem(
        r"""
        On any $(\mathcal{M},g)$, given neighboring geodesics $\gamma_1(t)=\varphi^{-1}(x_1^\mu(t)\,e_\mu)$ and $\gamma_2(t)=\varphi^{-1}(x_2^\mu(t)\,e_\mu)$,

        > $\Longrightarrow$ &nbsp; $\delta(t)\overset{\varphi}{=}\big(x_2^\mu(t)-x_1^\mu(t)\big)\,\partial_\mu|_{\gamma_1(t)}$ satisfies, to first order in $\delta$,

        $$
        \Big(\frac{D}{dt}\frac{D}{dt}\delta\Big)^\mu\approx -R^\mu{}_{\nu\rho\sigma}\,\dot x_1^\nu\,\delta^\rho\,\dot x_1^\sigma.
        $$
        """,
        title="Geodesic Deviation Equation",
        label="thm-deviation",
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: Poisson
    # section
    lk.section("Matter as the source of curvature")
    return


@app.cell(hide_code=True)
def _(lk):
    # module: Poisson
    # lead-in: matter is the source of gravity
    lk.prose(
        r"""
        For Newton: matter is the source of gravity

        $$
        \begin{aligned}
        \text{point source:}\quad\Phi(x)&=-\frac{M}{\lVert x\rVert},\\
        \text{extended source:}\quad\Phi(x)&=-\int_{\mathbb R^3}\frac{\rho(y)}{\lVert x-y\rVert}\,dV(y)
        \end{aligned}
        $$

        ($\rho$ = mass density).

        $$
        \begin{aligned}
        \Longrightarrow\quad&\underbrace{\int_{\partial V}(-\nabla\Phi)\cdot dA}_{\mathclap{\footnotesize\begin{array}{c}\text{flux of gravitational field}\\\text{through a surface}\end{array}}}=-4\pi\underbrace{\int_V\rho\,dV}_{\mathclap{\footnotesize\text{mass inside }V}}, && (\text{gravitational Gauss' law})\\[1.6em]
        \Longrightarrow\quad&\Delta\Phi(x)=4\pi\rho. && (\text{Poisson equation})
        \end{aligned}
        $$
        """
    )
    return


@app.cell(hide_code=True)
def _(lk):
    # module: Poisson
    # computation: Poisson in terms of curvature
    lk.prose(
        r"""
        In terms of curvature:

        $$
        \begin{aligned}
        4\pi\rho=\Delta\Phi&=\nabla\cdot\nabla\Phi\\
        &=\nabla^i\partial_i\Phi=R^i{}_{tit}
        \end{aligned}
        $$

        ($\nabla\cdot$ = divergence, sum over $i$).
        """
    )
    return


if __name__ == "__main__":
    app.run()
