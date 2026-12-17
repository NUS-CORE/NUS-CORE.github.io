---
layout: page
title: "Embodied AI"
description: "Foundation models that see, understand language and act, from aerial manipulation to world generation."
importance: 5
img: assets/img/publication_preview/worldslider.jpg
video: worldslider.mp4
theme_key: embodied
---

<div class="lab-theme-hero"><video autoplay muted loop playsinline poster="{{ '/assets/img/publication_preview/worldslider.jpg' | relative_url }}"><source src="{{ '/assets/video/lab/worldslider.mp4' | relative_url }}" type="video/mp4"></video></div>

We bring vision-language-action (VLA) models and generative world models to robots that move in 3D.
Recent work scales **aerial manipulation** with RL-generated demonstrations (AeroManip-VLA), diagnoses and closes the
**language gap** in VLA models (LangGap), teaches contact-rich manipulation from cameras alone, and generates
**parallel worlds of a flight** with video models conditioned on a drawn path
([WorldSlider](/assets/standalone/WorldSlider/)). We also survey vision-and-language navigation and study legged
manipulation with policy-aware MPC.

## Publications

<div class="publications">
{% bibliography --group_by none --query @*[themes~=embodied] %}
</div>
