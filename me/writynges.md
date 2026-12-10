---
layout: page
ref: publications
title: Writynges
permalink: /me/writynges/
description: Bokes, chapitres, articles and reuiewes of Nicolás Vaughan.
---

{% for group in site.data.publications %}
## {{ site.data.i18n.me.sections[group.section] | default: group.section }}

<ol class="publications">
  {% for pub in group.items %}
    {% include publication.html pub=pub %}
  {% endfor %}
</ol>
{% endfor %}

See eek my leues on [Google Scholar](https://scholar.google.com/citations?user={{ site.google_scholar_id }}), [ORCID](https://orcid.org/{{ site.orcid_id }}) and [Academia]({{ site.academia_url }}).
