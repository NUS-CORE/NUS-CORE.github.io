---
layout: page
title: "Agile Flight"
description: "Pushing aerial robots to fly fast and aggressively, through gates, gaps and clutter."
importance: 3
img: assets/img/publication_preview/mars_ftcp.jpg
video: mars_ftcp.mp4
theme_key: agile
---

<div class="lab-theme-hero"><video autoplay muted loop playsinline poster="{{ '/assets/img/publication_preview/mars_ftcp.jpg' | relative_url }}"><source src="{{ '/assets/video/lab/mars_ftcp.mp4' | relative_url }}" type="video/mp4"></video></div>

Agile flight demands planning and control that work at the limits of the vehicle. We learn agile maneuvers with
**deep SE(3) motion planning and control**, traverse gates and narrow gaps using **analytical policy gradients** and
**differentiable simulation**, and fly mapless through clutter with ensemble trajectory optimization (AERO-MPPI).
For **modular aerial robot systems**, we combine fault-tolerant control with agile trajectory planning so that
multi-module assemblies can fly dynamically rather than only hover (MARS-FTCP, MARS-Dragonfly).
Robust, learned state estimation keeps these maneuvers accurate under disturbances.

## Publications

<div class="publications">
{% bibliography --group_by none --query @*[themes~=agile] %}
</div>
