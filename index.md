---
title: Awesome Wetlands
---
{% capture list %}{% include_relative README.md %}{% endcapture %}
{% assign before = list | split: '<a href=' | first | replace: '**[Search the list on the site](https://beisekenovnail.github.io/awesome-wetlands/)**', '' %}
{% assign after = list | split: 'width="640"></a>' | last %}
{{ before }}
{{ after }}
