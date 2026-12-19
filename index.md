---
layout: default
title: Home
---
{% assign ed = site.data.editions | where: "year", 2027 | first %}
<section class="hero">
  <img class="hero-logo" src="{{ '/assets/img/logo.svg' | relative_url }}" alt="Finite Element Fonda logo: a triangulated copihue">
  <div class="kicker">First edition · {{ ed.date_text }}</div>
  <h1>Finite Element Fonda</h1>
  <p>A one-day, low-cost workshop on finite elements and numerical analysis of PDEs, held in Chile. The Fonda is a place for students to give talks, for young and senior researchers to meet, and for the Chilean numerical analysis community to get together once a year.</p>
</section>

<div class="card">
  <dl>
    <dt>When</dt><dd>{{ ed.date_text }}</dd>
    <dt>Where</dt><dd>{{ ed.host }}, {{ ed.venue }}</dd>
    <dt>Room</dt><dd>{{ ed.room }}</dd>
    <dt>Registration</dt><dd>Free of charge</dd>
    <dt>Organizers</dt><dd>{{ ed.organizers | join: ", " }}</dd>
  </dl>
  <p style="margin-top:1rem"><a class="button" href="{{ '/editions/2027/' | relative_url }}">Details and registration</a></p>
</div>

## Why a "Fonda"?

In Chile, a *fonda* is a simple, welcoming place where people sit at the same table, share a meal and talk. That is the spirit of this meeting: an informal, one-day gathering with no fees and no formalities, where students and researchers working on finite elements can present their ideas and get to know each other.

The format follows similar informal meetings such as the Finite Element Circus, the Finite Element Rodeo and the European Finite Element Fair. [Read the history](history/).

## How it works

- **One day**, once a year, hosted by a different Chilean university when possible.
- **Talks by students first.** Graduate and advanced undergraduate students are especially encouraged to speak.
- **Short talks, strict clock.** New ideas and unfinished work are welcome.
- **Free of charge.** No registration fee, no proceedings.

[More about the format](about/)
