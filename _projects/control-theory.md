---
layout: page
title: "Control Theory"
description: "Nonlinear, robust and data-driven control with guarantees, and the theory behind learning-based controllers."
importance: 2
img: assets/img/publication_preview/axxbxu.jpg
video: axxbxu.mp4
theme_key: control
---

<div class="lab-theme-hero"><video autoplay muted loop playsinline poster="{{ '/assets/img/publication_preview/axxbxu.jpg' | relative_url }}"><source src="{{ '/assets/video/lab/axxbxu.mp4' | relative_url }}" type="video/mp4"></video></div>

Control theory is the foundation of everything we build. Our theoretical work, published in venues such as
IEEE TAC, Automatica, CDC and ACC, covers:

- **Nonlinear and robust control**: tracking control of MIMO nonlinear systems with actuator faults and unified
  performance specifications, neuroadaptive control of constrained uncertain systems, and robust smooth transfer
  for switched systems.
- **Safe and resilient control**: safe stabilization of switched nonlinear systems under denial-of-service attacks.
- **Data-driven control**: stabilization of unknown nonlinear systems from state-dependent representations, moving
  from model-based to direct data-driven designs ([project page](/assets/standalone/AxxBxu/)).
- **Learning-based control with guarantees**: policy iteration and Q-value iteration for unknown systems with
  stability and performance guarantees, and safe RL for control of mixed traffic flows.
- **Optimization landscape of policy gradient**: when gradient methods for static and dynamic output-feedback LQR
  converge, which tells us when learned controllers can be found reliably.

## Publications

<div class="publications">
{% bibliography --group_by none --query @*[themes~=control] %}
</div>
