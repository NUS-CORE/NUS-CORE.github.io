---
layout: page
title: Research
permalink: /research/
description: We bring control theory, optimization and machine learning together to make aerial robots agile, safe and intelligent.
nav: true
nav_order: 2
---

<div class="lab-themes">
  {% assign themes = site.projects | sort: 'importance' %}
  {% for t in themes %}
    <a class="lab-card" href="{{ t.url | relative_url }}">
      <div class="lab-card-media">
        {% if t.video %}
          <video autoplay muted loop playsinline preload="none" poster="{{ t.img | prepend: '/' | relative_url }}">
            <source src="{{ t.video | prepend: '/assets/video/lab/' | relative_url }}" type="video/mp4">
          </video>
        {% else %}
          <img src="{{ t.img | prepend: '/' | relative_url }}" alt="{{ t.title }}" loading="lazy">
        {% endif %}
      </div>
      <div class="lab-card-body">
        <h3>{{ t.title }}</h3>
        <p>{{ t.description }}</p>
      </div>
    </a>
  {% endfor %}
</div>

## Project pages

Interactive pages with videos, code and data for recent papers:

- [WorldSlider: Generating Parallel Worlds of a Flight](/assets/standalone/WorldSlider/)
- [Safe Multi-Agent Navigation via Constrained HJB-Informed Learning](/assets/standalone/HJB-GNN/) (RSS 2026)
- [VIPO: Value Function Inconsistency Penalized Offline RL](/assets/standalone/vipo/) (ICML 2026)
- [SIGN: Safety-Aware Image-Goal Navigation for Autonomous Drones](/assets/standalone/SIGN/) (RA-L 2025)
- [MARS-FTCP: Robust Fault-Tolerant Control and Agile Trajectory Planning for MARS](/assets/standalone/MARS-FTCP/) (IROS 2025)
- [MARS-Dragonfly: Agile and Robust Flight Control of Modular Aerial Robot Systems](/assets/standalone/MARS2/)
- [Stabilization of Nonlinear Systems with State-Dependent Representation](/assets/standalone/AxxBxu/)
