## {{ section.title }}
{% for item in section.cvitems %}
* __{{ item.name }}:__ {{ item.value }}
{% endfor %}

\section{((( section.title )))}
((= Simple lists with two entries =))
((* for item in section.cvitems *))
\cvitem{((( item.name|escape_tex )))}{((( item.value|escape_tex )))}
((* endfor *))

