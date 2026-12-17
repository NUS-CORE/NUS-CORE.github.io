---
layout: page
title: "Navigation"
description: "Drones that explore unknown spaces and find their goal from onboard vision alone."
importance: 1
img: assets/img/publication_preview/sign.jpg
video: sign.mp4
theme_key: navigation
---

<div class="lab-theme-hero"><video autoplay muted loop playsinline poster="{{ '/assets/img/publication_preview/sign.jpg' | relative_url }}"><source src="{{ '/assets/video/lab/sign.mp4' | relative_url }}" type="video/mp4"></video></div>

We teach aerial robots to navigate unknown, cluttered environments using only onboard sensing and computing.
Our sim-to-real reinforcement learning frameworks let a drone reach the place shown in a goal image (SIGN, and Omni-IGN
with omnidirectional vision), search for objects indoors with dual-policy RL (AION), and explore efficiently by learning
multi-task context representations (MacroNav). AERO-MPPI brings sampling-based trajectory optimization to agile
mapless flight, and we extend navigation to teams of robots and to language-conditioned instructions.

## Publications

<div class="publications">
{% bibliography --group_by none --query @*[themes~=navigation] %}
</div>
