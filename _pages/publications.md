---
layout: page
permalink: /publications/
title: Publications
description: Papers from CORE Lab, newest first.
nav: true
nav_order: 4
---

<!-- _pages/publications.md -->

For the full and most up-to-date list, see Prof. Zhao's [Google Scholar](https://scholar.google.com/citations?user=091lFhYAAAAJ) page.

<!-- Bibsearch Feature -->

{% include bib_search.liquid %}

<!-- Sections come from the `category` field in _bibliography/papers.bib: control / robotics / learning. -->
<nav class="lab-pub-nav">
  <a class="lab-btn" href="#control" data-section="control">Control</a>
  <a class="lab-btn" href="#robotics" data-section="robotics">Robotics</a>
  <a class="lab-btn" href="#learning" data-section="learning">Learning</a>
</nav>

<script>
  // al-folio's bib search treats the URL hash as a filter term, so scroll without touching the hash.
  document.querySelectorAll(".lab-pub-nav [data-section]").forEach((link) => {
    link.addEventListener("click", (event) => {
      event.preventDefault();
      document.getElementById(link.dataset.section).scrollIntoView({ behavior: "smooth" });
    });
  });
</script>

<section class="lab-pub-section" id="control">
  <h2 class="lab-pub-heading">Control</h2>
  <p class="lab-pub-desc">Control theory: nonlinear, robust, switched and data-driven control, and the optimization landscape of learning-based controllers.</p>
  <div class="publications">
    {% bibliography --query @*[category=control] %}
  </div>
</section>

<section class="lab-pub-section" id="robotics">
  <h2 class="lab-pub-heading">Robotics</h2>
  <p class="lab-pub-desc">Aerial and embodied robotics: agile flight, modular aerial robots, multi-robot navigation, state estimation and vision-language-action models.</p>
  <div class="publications">
    {% bibliography --query @*[category=robotics] %}
  </div>
</section>

<section class="lab-pub-section" id="learning">
  <h2 class="lab-pub-heading">Learning</h2>
  <p class="lab-pub-desc">Reinforcement learning theory and algorithms: finite-time analysis of actor-critic and Q-learning, and offline RL.</p>
  <div class="publications">
    {% bibliography --query @*[category=learning] %}
  </div>
</section>
