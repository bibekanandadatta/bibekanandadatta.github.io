---
layout: page
permalink: /publications/
title: Publications
nav: true
nav_order: 3
---

<nav aria-label="Publication sections">
  <a href="#papers">Articles and papers</a> ·
  <a href="#reports">Reports and tutorials</a> ·
  <a href="#patents">Patents</a>
</nav>

<div class="publications">
  <section aria-labelledby="papers">
    <h2 id="papers">Articles and papers</h2>
    {% bibliography --group_by none --query @article,@inproceedings,@misc[publisher=arXiv] %}
  </section>

  <section aria-labelledby="reports">
    <h2 id="reports">Reports and tutorials</h2>
    {% bibliography --group_by none --query @misc[publisher=Zenodo],@techreport %}
  </section>

  <section aria-labelledby="patents">
    <h2 id="patents">Patents</h2>
    {% bibliography --group_by none --query @patent %}
  </section>

</div>
