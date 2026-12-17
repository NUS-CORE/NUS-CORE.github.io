---
layout: page
title: "Multi-Agent & Modular Systems"
description: "Teams of robots that coordinate safely, and drone modules that dock into one machine and reconfigure on the fly."
importance: 4
img: assets/img/lab/modular.jpg
video: modular.mp4
theme_key: multiagent
---

<div class="lab-theme-hero"><video autoplay muted loop playsinline poster="{{ '/assets/img/lab/modular.jpg' | relative_url }}"><source src="{{ '/assets/video/lab/modular.mp4' | relative_url }}" type="video/mp4"></video></div>

We study systems made of many robots, whether they fly as a team or physically connect into one machine.

## Multi-robot coordination

When many robots share a cluttered space, collision avoidance and goal reaching compete. We combine
**Hamilton-Jacobi-Bellman reachability**, **constrained learning** and **graph neural networks** to obtain multi-agent
navigation policies that stay safe without becoming overly conservative, validated on drone swarms
([RSS 2026](/assets/standalone/HJB-GNN/)). We also develop **differentiable coordination** for distributed multi-agent
trajectory optimization, distributed learning and control for **cooperative load transportation** with multiple
quadrotors, and parallel collaborative motion planning. The same expertise powers our team's drone-swarm competition
results.

<div class="row justify-content-center my-3">
  <div class="col-md-8">
    <video class="img-fluid rounded" autoplay muted loop playsinline poster="{{ '/assets/img/publication_preview/hjb_gnn.jpg' | relative_url }}">
      <source src="{{ '/assets/video/lab/hjb_gnn.mp4' | relative_url }}" type="video/mp4">
    </video>
    <p class="text-center text-muted small mt-1">Safe multi-agent navigation with constrained HJB-informed learning on real drones.</p>
  </div>
</div>

## Modular aerial robots

A Modular Aerial Robot System (MARS) is built from independent drone units that **dock** into larger assemblies and
**separate** again, adapting to the mission and surviving hardware faults. We design single-servo mechanisms for
passive docking, detection-free locking and active separation; **fault-tolerant control allocation** that works for any
number and arrangement of units; **self-reconfiguration** that recovers from rotor failures in arbitrarily shaped
assemblies (TransforMARS, ICRA 2026); and **agile trajectory planning** for the whole assembly
([MARS-FTCP](/assets/standalone/MARS-FTCP/), [MARS-Dragonfly](/assets/standalone/MARS2/)).

## Publications

<div class="publications">
{% bibliography --group_by none --query @*[themes~=multiagent] %}
</div>
