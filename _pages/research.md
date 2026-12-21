---
layout: page
title: Research
permalink: /research/
description: Current and past research projects
nav: true
nav_order: 2
display_categories: [Current, Past]
horizontal: false
---

My research spans the theoretical, computational, and applied mechanics of materials and structures, with applications in manufacturing, energy absorption and harvesting, and biomedical devices. I use continuum theories, develop constitutive models, and employ finite element methods to investigate the response of polymeric materials and structures under extreme thermomechanical and chemo-mechanical loading conditions.

My current research focuses on developing and applying multiphysics frameworks and numerical methods to model the behavior of additively manufactured polymers and heterogeneous polymer composites in extreme environments.

Previously, I developed multiphysics theories and numerical frameworks to investigate the electro-chemo-mechanical response of hydrogels under varying environmental conditions. In addition to developing a fundamental understanding of hydrogel mechanics, I explored how their stimuli-responsive behavior could be harnessed to develop devices for soft sensing and actuation.

I will update the pages for individual projects soon (I promise)!

<!-- pages/projects.md -->
<div class="projects">
{% if site.enable_project_categories and page.display_categories %}
  <!-- Display categorized projects -->
  {% for category in page.display_categories %}
  <a id="{{ category }}" href=".#{{ category }}">
    <h2 class="category">{{ category }}</h2>
  </a>
  {% assign categorized_projects = site.projects | where: "category", category %}
  {% assign sorted_projects = categorized_projects | sort: "importance" %}
  <!-- Generate cards for each project -->
  {% if page.horizontal %}
  <div class="container">
    <div class="row row-cols-2">
    {% for project in sorted_projects %}
      {% include projects_horizontal.liquid %}
    {% endfor %}
    </div>
  </div>
  {% else %}
  <div class="grid">
    {% for project in sorted_projects %}
      {% include projects.liquid %}
    {% endfor %}
  </div>
  {% endif %}
  {% endfor %}

{% else %}

<!-- Display projects without categories -->

{% assign sorted_projects = site.projects | sort: "importance" %}

  <!-- Generate cards for each project -->

{% if page.horizontal %}

  <div class="container">
    <div class="row row-cols-2">
    {% for project in sorted_projects %}
      {% include projects_horizontal.liquid %}
    {% endfor %}
    </div>
  </div>
  {% else %}
  <div class="grid">
    {% for project in sorted_projects %}
      {% include projects.liquid %}
    {% endfor %}
  </div>
  {% endif %}
{% endif %}
</div>
