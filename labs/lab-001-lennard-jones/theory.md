# Governing model

In reduced units (epsilon = sigma = mass = 1):

- Pair potential: U(r) = 4(r^-12 - r^-6).
- Pair displacement d = x_1 - x_2, distance r = ||d||.
- F_1 = 24(2r^-14 - r^-8)d and F_2 = -F_1.
- Acceleration equals force for unit mass.
- Total energy E = 0.5 sum_i ||v_i||^2 + U(r).
- Total momentum P = sum_i v_i.

The equilibrium separation is 2^(1/6), with U = -1. A zero of the potential occurs at r = 1. Force is repulsive below equilibrium and attractive above it.

Velocity Verlet:
1. x_new = x + dt*v + 0.5*dt^2*F(x).
2. Compute F_new from x_new.
3. v_new = v + 0.5*dt*(F(x) + F_new).

Initial positions (-0.675, 0) and (+0.675, 0); zero velocities. Duration 10 reduced time units. Reduced time unit is sigma*sqrt(m/epsilon).

## References

- J. E. Jones (1924), On the determination of molecular fields. II. From the equation of state of a gas, Proc. R. Soc. A 106, 463–477. https://doi.org/10.1098/rspa.1924.0082
- L. Verlet (1967), Computer "Experiments" on Classical Fluids. I. Thermodynamical Properties of Lennard-Jones Molecules, Phys. Rev. 159, 98–103. https://doi.org/10.1103/PhysRev.159.98
- W. C. Swope et al. (1982), J. Chem. Phys. 76, 637–649 (velocity-form algorithm). https://doi.org/10.1063/1.442716
