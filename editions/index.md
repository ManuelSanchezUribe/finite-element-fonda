---
layout: default
title: Editions
permalink: /editions/
---
# Editions

<ul class="timeline">
{% for ed in site.data.editions %}
  <li><a href="{{ '/editions/' | append: ed.year | append: '/' | relative_url }}"><strong>{{ ed.year }}</strong></a> · Fonda #{{ ed.number }} · {{ ed.date_text }} · {{ ed.host }}, {{ ed.venue }}</li>
{% endfor %}
</ul>
