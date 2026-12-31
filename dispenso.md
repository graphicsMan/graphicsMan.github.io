---
layout: page
title: dispenso
permalink: /dispenso/
---

[dispenso](https://github.com/dispenso-cpp/dispenso) is an MIT-licensed C++ library for parallel
work: a work-stealing thread pool, `parallel_for`, futures, task graphs, pipelines, coroutines and
concurrent containers. These posts cover its releases and the design and optimization work behind
them.

[Code](https://github.com/dispenso-cpp/dispenso) ·
[Documentation](https://dispenso-cpp.github.io/dispenso/) ·
[Benchmarks](https://dispenso-cpp.github.io/dispenso/benchmarks/) ·
[Feed of dispenso posts]({{ "/feed/dispenso.xml" | relative_url }})

<ul class="post-list">
{%- for post in site.categories.dispenso -%}
  <li>
    <span class="post-meta">{{ post.date | date: site.minima.date_format }}</span>
    <h3><a class="post-link" href="{{ post.url | relative_url }}">{{ post.title | escape }}</a></h3>
    {%- if post.description %}<p>{{ post.description }}</p>{% endif -%}
  </li>
{%- endfor -%}
</ul>
