---
layout: page
permalink: /people/
title: People
description: The researchers and students of CORE Lab.
# Member data lives in _data/people.yml
nav: true
nav_order: 3
---

{% assign pi = site.data.people.pi %}

<div class="lab-pi" id="pi">
  <div>{% include lab_avatar.liquid person=pi %}</div>
  <div>
    <h2>Prof. {{ pi.name }}</h2>
    <div class="lab-pi-title">{{ pi.title }}, Principal Investigator</div>
    <p>{{ pi.affiliation }}</p>
    <div class="lab-links">
      <a href="mailto:{{ pi.email }}"><i class="fa-solid fa-envelope"></i> {{ pi.email }}</a>
      <a href="{{ pi.scholar }}"><i class="ai ai-google-scholar"></i> Google Scholar</a>
      <a href="{{ pi.orcid }}"><i class="ai ai-orcid"></i> ORCID</a>
      <a href="{{ pi.homepage }}"><i class="fa-solid fa-house"></i> Homepage</a>
    </div>
    <p>{{ pi.bio }}</p>
    <h6>Honors</h6>
    <ul>
      {% for h in pi.honors %}<li>{{ h }}</li>{% endfor %}
    </ul>
    <h6>Service</h6>
    <ul>
      {% for s in pi.service %}<li>{{ s }}</li>{% endfor %}
    </ul>
  </div>
</div>

{% for group in site.data.people.groups %}

<section class="lab-people-group">
  <h2>{{ group.title }}</h2>
  <div class="lab-people-grid">
    {% for p in group.members %}
      <div class="lab-person">
        {% include lab_avatar.liquid person=p %}
        <p class="lab-person-name">
          {% if p.homepage %}<a href="{{ p.homepage }}">{{ p.name }}</a>{% else %}{{ p.name }}{% endif %}
        </p>
        <p class="lab-person-meta">
          {% if p.role %}{{ p.role }}{% if p.since %}, {% endif %}{% endif %}{% if p.since %}since {{ p.since }}{% endif %}
        </p>
        {% if p.research %}<p class="lab-person-meta">{{ p.research }}</p>{% endif %}
        {% if p.scholar or p.github or p.email %}
          <div class="lab-person-links">
            {% if p.email %}<a href="mailto:{{ p.email }}" aria-label="email"><i class="fa-solid fa-envelope"></i></a>{% endif %}
            {% if p.scholar %}<a href="{{ p.scholar }}" aria-label="Google Scholar"><i class="ai ai-google-scholar"></i></a>{% endif %}
            {% if p.github %}<a href="https://github.com/{{ p.github }}" aria-label="GitHub"><i class="fa-brands fa-github"></i></a>{% endif %}
          </div>
        {% endif %}
      </div>
    {% endfor %}
  </div>
</section>
{% endfor %}

<section class="lab-people-group">
  <h2>Alumni</h2>
  <ul class="lab-alumni">
    {% for p in site.data.people.alumni %}
      <li>
        <strong>{{ p.name }}</strong>
        <span class="lab-person-meta">
          &middot; {{ p.role }}{% if p.since %} (joined {{ p.since }}){% endif %}{% if p.now %} &rarr; {{ p.now }}{% endif %}
        </span>
      </li>
    {% endfor %}
  </ul>
</section>
