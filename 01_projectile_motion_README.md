# Project 01: Projectile Motion Simulation and Numerical Convergence Analysis

**Author:** Okezie S. Chukwuemeka, PhD  
**Field:** Computational Physics | Scientific Computing | Numerical Methods  
**Tools:** Python, NumPy, Pandas, Matplotlib, Google Colab

## 1. Project Overview

This project investigates projectile motion using analytical mechanics and numerical simulation in Python. It examines how launch angle affects projectile trajectories and how the time-step size influences the accuracy of numerical integration using the forward Euler method.

The project combines mathematical formulation, computational modelling, graphical visualization, numerical error analysis, and convergence testing.

## 2. Objectives

The main objectives are to:

- Model ideal projectile motion under uniform gravitational acceleration.
- Calculate horizontal and vertical velocity components.
- Determine flight time, maximum height, and horizontal range.
- Visualize trajectories at different launch angles.
- Implement the forward Euler numerical integration method.
- Compare numerical results with analytical solutions.
- Investigate numerical error as the integration time step decreases.

## 3. Mathematical Formulation

Projectile motion is modelled under constant gravitational acceleration, neglecting air resistance.

The initial velocity components are:

\[
u_x=u\cos(\theta)
\]

\[
u_y=u\sin(\theta)
\]

where:

- \(u\) is the initial launch speed.
- \(\theta\) is the launch angle.
- \(u_x\) is the horizontal velocity component.
- \(u_y\) is the vertical velocity component.

The equations of motion are:

\[
x(t)=u\cos(\theta)t
\]

\[
y(t)=u\sin(\theta)t-\frac{1}{2}gt^2
\]

The gravitational acceleration is:

\[
g=9.81\ \text{m/s}^2
\]

## 4. Analytical Reference Solutions

For a projectile launched and landing at the same elevation, the theoretical flight time is:

\[
T=\frac{2u\sin(\theta)}{g}
\]

The maximum height is:

\[
H_{\max}=\frac{u^2\sin^2(\theta)}{2g}
\]

The horizontal range is:

\[
R=\frac{u^2\sin(2\theta)}{g}
\]

These analytical expressions provide reference values for evaluating the numerical simulation.

## 5. Simulation Parameters

The simulation uses the following initial conditions:

| Parameter | Value |
|---|---:|
| Initial velocity | 20.0 m/s |
| Gravitational acceleration | 9.81 m/s² |
| Reference launch angle | 45° |
| Physical model | Ideal projectile motion |
| Numerical integration | Forward Euler method |

Additional trajectory comparisons are performed at launch angles of 15°, 30°, 45°, 60°, and 75°.

## 6. Numerical Method: Forward Euler Integration

The forward Euler method approximates the equations of motion using discrete time steps.

The numerical update equations are:

\[
x_{n+1}=x_n+v_{x,n}\Delta t
\]

\[
y_{n+1}=y_n+v_{y,n}\Delta t
\]

\[
v_{y,n+1}=v_{y,n}-g\Delta t
\]

where \(\Delta t\) is the integration time step.

The numerical trajectory is calculated iteratively until the projectile reaches ground level. The estimated landing range is then compared with the analytical reference solution.

## 7. Projectile Trajectory Visualization

The simulation generates trajectory plots for different launch angles.

The visualizations demonstrate how launch angle influences:

- Maximum vertical height.
- Horizontal displacement.
- Flight duration.
- Overall projectile trajectory.

The results illustrate the relationship between launch angle and projectile range under idealized conditions.

## 8. Numerical Convergence Analysis

A convergence experiment was performed to investigate how the integration time step affects numerical accuracy.

The analytical horizontal range for the reference 45° launch is approximately:

\[
R_{\text{analytical}}=40.7747\ \text{m}
\]

The numerical results are summarized below.

| Time step (s) | Numerical range (m) | Absolute error (m) |
|---:|---:|---:|
| 0.100 | 42.182159 | 1.407439 |
| 0.050 | 41.479123 | 0.704403 |
| 0.010 | 40.916035 | 0.141315 |
| 0.001 | 40.788861 | 0.014141 |

The absolute numerical error is calculated as:

\[
E=\left|R_{\text{numerical}}-R_{\text{analytical}}\right|
\]

The results demonstrate that reducing the time-step size improves the accuracy of the forward Euler approximation.

A log-log plot is also used to visualize the relationship between integration time step and absolute numerical error.

## 9. Results and Discussion

The simulation demonstrates that projectile trajectories depend strongly on the launch angle.

For the reference 45° launch, the analytical horizontal range is approximately 40.7747 m.

The convergence experiment shows that reducing the time step from 0.1 s to 0.001 s decreases the absolute error from approximately 1.4074 m to 0.0141 m.

This behavior is consistent with the first-order convergence characteristics of the forward Euler method.

The results also demonstrate the trade-off between numerical accuracy and computational effort: smaller time steps generally require more integration steps.

## 10. Conclusion

This project demonstrates the application of Python-based computational modelling to classical mechanics.

By combining analytical solutions with numerical integration, the study evaluates projectile trajectories and investigates the numerical accuracy of the forward Euler method.

The convergence analysis confirms that reducing the integration time step improves the numerical approximation of the analytical solution.

The project provides a practical foundation for further studies involving numerical methods, computational physics, simulation accuracy, and scientific programming.

## 11. Future Improvements

Potential extensions include:

1. Incorporating air resistance and drag forces.
2. Implementing higher-order numerical integration methods, such as the fourth-order Runge-Kutta method.
3. Comparing different numerical integration schemes.
4. Extending the model to three-dimensional projectile motion.
5. Performing sensitivity analysis on initial velocity and launch angle.
6. Developing animated projectile trajectory visualizations.

## 12. Software and Computational Tools

- **Python:** Numerical computation and simulation.
- **NumPy:** Mathematical and numerical operations.
- **Pandas:** Organization and analysis of numerical results.
- **Matplotlib:** Graphical visualization.
- **Google Colab:** Interactive computational development.

## Project File

The accompanying Jupyter Notebook contains the Python implementation, simulation outputs, trajectory plots, numerical error analysis, and convergence visualizations.

**Notebook:** `01_projectile_motion.ipynb`
