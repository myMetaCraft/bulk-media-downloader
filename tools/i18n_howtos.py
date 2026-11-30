"""How-to guide translations for the eight wave-1 locales.

Twelve per-network bulk-download guides, with the same facts as the English
originals: no Stories or Highlights, no login, mixed-network batches, one ZIP,
ads currently off, Dailymotion often 288p, Wikimedia current file only.
"""

HOWTOS = {'es': {'/how-to/youtube/': {'title': 'Cómo descargar muchos vídeos de YouTube a la vez',
                             'desc': 'Descargue muchos vídeos o Shorts públicos de YouTube a la vez. Pegue hasta '
                                     '33 enlaces, mezcle otras redes y guarde un ZIP.',
                             'h1': 'Cómo descargar muchos vídeos de YouTube a la vez',
                             'lead': 'Esta página es un descargador en lote de YouTube: pega una lista de vídeos o '
                                     'Shorts públicos, hasta 33 enlaces, y guarda un ZIP. También puede añadir '
                                     'Instagram, TikTok u otras redes al mismo trabajo. No es un convertidor de un '
                                     'solo enlace ni una página solo de TikTok.',
                             'crumb': 'YouTube',
                             'tool': True,
                             'howto': [('Copie cada enlace de YouTube',
                                        'Copie una dirección watch, youtu.be o Shorts de cada vídeo público. Un '
                                        'enlace de lista de reproducción guarda solo ese vídeo.'),
                                       ('Monte la lista',
                                        'Pegue hasta 33 enlaces en el descargador de YouTube o en la página de '
                                        'inicio. Puede mezclar otras redes admitidas.'),
                                       ('Descargue un ZIP',
                                        'Elija Auto, MP4 o MP3. Pulse Descargar y no cierre la pestaña hasta que '
                                        'el navegador guarde el ZIP.')],
                             'sections': [['Qué enlaces de YouTube puede pegar',
                                           'Copie el enlace de un vídeo público. Valen youtube.com/watch?v=…, la '
                                           'forma corta youtu.be/… y youtube.com/shorts/…. Puede mezclar vídeos '
                                           'horizontales y Shorts verticales en la misma lista. También se acepta '
                                           'un enlace de inserción de youtube-nocookie.com si apunta a un vídeo '
                                           'público.',
                                           'Un enlace que abre una lista de reproducción, un canal o la portada de '
                                           'YouTube no es un solo archivo. Si la dirección es un vídeo dentro de '
                                           'una lista (sigue teniendo un id watch?v=), solo se guarda ese vídeo, '
                                           'no el resto. Para bajar varios de una lista, copie cada enlace y '
                                           'añádalo en su fila, hasta 33 en la página gratuita.',
                                           'Este sitio nunca inicia sesión en Google. No se pueden guardar vídeos '
                                           'privados, solo para miembros, películas compradas ni los que piden '
                                           '«iniciar sesión para confirmar la edad». Una retransmisión en directo '
                                           'que no ha terminado, o un vídeo que el autor ha quitado, falla solo en '
                                           'esa fila.'],
                                          ['Monte una lista en lugar de repetir una descarga',
                                           'Abra el <a href="/youtube-downloader/">descargador de YouTube</a> o la '
                                           '<a href="/">página de inicio</a>. Pegue el primer enlace en el primer '
                                           'campo. Pulse Añadir enlace por cada dirección más, o pegue un bloque '
                                           'en un campo: se separan en filas solas. La página gratuita admite 33 '
                                           'filas en un lote. Luego pulse Descargar una vez y no cierre la pestaña '
                                           'hasta que el navegador guarde un ZIP.',
                                           'Esa es la idea de un descargador en lote. Una página típica de '
                                           '«YouTube a MP4» toma una dirección, le da un archivo y le pide que '
                                           'empiece otra vez. Si tiene una carpeta de clases, un conjunto de '
                                           'Shorts o una mezcla de YouTube y TikTok, la lista de este sitio es el '
                                           'camino más corto.'],
                                          ['Calidad, duración y Shorts',
                                           'En la página gratuita el vídeo llega hasta 720p. El tope es el lado '
                                           'más corto, así que un vídeo horizontal puede ser 1280×720 y un Short '
                                           'vertical 720×1280. Premium permite hasta 1080p. El sitio prefiere MP4 '
                                           'normales cuando YouTube los ofrece.',
                                           'Una descarga gratuita se detiene a unos 10 minutos (600 segundos). '
                                           'Premium permite unos 60 minutos. Un vídeo más largo se rechaza en esa '
                                           'fila; el resto de la lista termina igual. Desde una dirección puede '
                                           'iniciar unos 120 enlaces por hora. Premium con sesión (y el tope '
                                           'mensual con sesión en general) incluye 500 enlaces cada mes natural, '
                                           'contados en UTC. Tras ese tope, las descargas siguen con los límites '
                                           'gratuitos hasta que el mes se reinicie.',
                                           'Elija Auto o Vídeo (MP4) para conservar la imagen. Elija Audio (MP3) '
                                           'para quedar solo con el sonido, a 192 kbps; vea <a '
                                           'href="/youtube-to-mp3/">YouTube a MP3</a>. Auto es la opción correcta '
                                           'si la misma lista incluye fotos de Instagram u otras imágenes, porque '
                                           'el modo MP3 omite las fotos.'],
                                          ['Mezclar YouTube con otras redes',
                                           'Puede poner enlaces de YouTube en el mismo lote que Reels de '
                                           'Instagram, vídeos de TikTok, Facebook, posts de X, clips de Reddit, '
                                           'Vimeo, Dailymotion o imágenes de Imgur, Flickr o Wikimedia. Auto deja '
                                           'cada elemento en un formato sensato: YouTube como MP4, las fotos como '
                                           'imágenes. Sigue llegando un ZIP al navegador. Ese ZIP de varias redes '
                                           'es la diferencia principal frente a una herramienta solo de YouTube o '
                                           'solo de TikTok.'],
                                          ['Cuando falla una fila de YouTube',
                                           'Lea el mensaje de esa fila. También se copia en failures.txt dentro '
                                           'del ZIP. Casos habituales: el vídeo es privado o con restricción de '
                                           'edad; es más largo que su plan; YouTube pide confirmar que no es un '
                                           'robot (espere y reintente ese enlace); o no se encontró nada público '
                                           '(reintente una vez: a veces hay un fallo breve). Una fila fallida no '
                                           'cancela los demás enlaces.',
                                           'Relacionado: <a href="/youtube-downloader/">descargador de '
                                           'YouTube</a>, <a href="/youtube-shorts-downloader/">Shorts</a>, <a '
                                           'href="/troubleshooting/">errores de descarga</a>, <a '
                                           'href="/limits/">límites</a>.']],
                             'faq': [('¿Un enlace de lista de reproducción descarga todos los vídeos?',
                                      'No. Si el enlace es un vídeo dentro de una lista, solo se guarda ese vídeo. '
                                      'Copie cada vídeo que quiera, hasta 33 en la página gratuita.'),
                                     ('¿Los Shorts se guardan en 720p?',
                                      'Sí, hasta 720×1280 en la página gratuita, porque el tope es el lado más '
                                      'corto. Premium permite hasta 1080p.'),
                                     ('¿Puedo mezclar enlaces de TikTok o Instagram con YouTube?',
                                      'Sí. Un lote mezclado sigue produciendo un solo ZIP.'),
                                     ('¿Por qué falló un vídeo y los demás no?',
                                      'Cada enlace se trata por separado. Lea esa fila y failures.txt. Las causas '
                                      'habituales son un vídeo privado, con restricción de edad o más largo que el '
                                      'plan.')]},
        '/how-to/instagram/': {'title': 'Cómo descargar muchos vídeos de Instagram a la vez',
                               'desc': 'Descargue muchos Reels, publicaciones y carruseles públicos de Instagram a '
                                       'la vez. Hasta 33 enlaces, otras redes mezcladas y un ZIP.',
                               'h1': 'Cómo descargar muchos vídeos de Instagram a la vez',
                               'lead': 'Esta página guarda Reels, vídeos, fotos y carruseles públicos de Instagram '
                                       'en lote: hasta 33 enlaces y un ZIP. Puede mezclar YouTube, TikTok u otras '
                                       'redes en la misma lista. No inicia sesión, así que no descarga Stories, '
                                       'Highlights ni cuentas privadas.',
                               'crumb': 'Instagram',
                               'tool': True,
                               'howto': [('Copie cada publicación pública',
                                          'En Instagram, abra el post, pulse el avión o los tres puntos y elija '
                                          'Copiar enlace. Sirve también un enlace corto.'),
                                         ('Añada hasta 33 enlaces',
                                          'Péguelos en el descargador de Instagram o en la página de inicio. Puede '
                                          'mezclar Reels, fotos y otras redes.'),
                                         ('Descargue un ZIP',
                                          'Deje Auto. Pulse Descargar y no cierre la pestaña hasta que el '
                                          'navegador guarde el ZIP.')],
                               'sections': [['Qué enlaces de Instagram funcionan',
                                             'Copie el enlace de una publicación o Reel públicos. Valen las '
                                             'direcciones completas de instagram.com y los enlaces cortos que '
                                             'Instagram muestra en Compartir. Un perfil, un hashtag o la pestaña '
                                             'de etiquetas no es un archivo: este sitio no recorre una cuenta para '
                                             'armar la lista por usted.',
                                             'Un carrusel se guarda como un archivo por diapositiva, en orden. Una '
                                             'diapositiva de vídeo va como MP4 junto a las fotos. Las Stories y '
                                             'los Highlights no están admitidos, porque el sitio no inicia sesión '
                                             'en Instagram.'],
                                            ['Reels, fotos y carruseles en una lista',
                                             'Puede mezclar Reels, publicaciones de vídeo, fotos y carruseles en '
                                             'el mismo lote. Auto deja los Reels y los vídeos como MP4 y las fotos '
                                             'como imágenes. Si elige Audio (MP3), se extrae el sonido de los '
                                             'vídeos a 192 kbps y se omiten las fotos; use Auto si la lista '
                                             'también tiene imágenes.',
                                             'Abra el <a href="/instagram-downloader/">descargador de '
                                             'Instagram</a> o la <a href="/">página de inicio</a>, pegue los '
                                             'enlaces y pulse Descargar una vez.'],
                                            ['Por qué importa una lista en Instagram',
                                             'La mayoría de las herramientas de Instagram toman un solo enlace y '
                                             'le devuelven un archivo. Si quiere veinte Reels y unas fotos, '
                                             'repetiría los mismos pasos una y otra vez. Aquí el trabajo es la '
                                             'lista: hasta 33 filas en la página gratuita, un ZIP, y las filas que '
                                             'fallan no cancelan el resto.'],
                                            ['Mezclar Instagram con otras redes',
                                             'En el mismo lote puede añadir vídeos de YouTube, TikTok, Facebook u '
                                             'otras redes admitidas. Auto mantiene cada tipo de archivo en su '
                                             'sitio. Ese ZIP mezclado es lo que un descargador solo de Instagram '
                                             'no hace.'],
                                            ['En el teléfono y en el ordenador',
                                             'En la app, abra la publicación pública, pulse el avión de papel o '
                                             'los tres puntos y elija Copiar enlace. En el ordenador, abra el post '
                                             'en instagram.com y copie la barra de direcciones. Si Instagram pide '
                                             'iniciar sesión antes de mostrar el contenido, este sitio tampoco '
                                             'podrá abrirlo: pruebe el enlace en una ventana privada sin cuenta.'],
                                            ['Un lote mezclado realista',
                                             'Por ejemplo: diez Reels, cinco carruseles, unos Shorts de YouTube y '
                                             'dos TikToks, hasta 33 en total. Auto guarda cada Reel como MP4, cada '
                                             'diapositiva del carrusel como archivo y los vídeos de otras redes '
                                             'como vídeo. Si Instagram limita algunas filas, reintente solo esas, '
                                             'no toda la lista.'],
                                            ['Lo que no debe esperar',
                                             'Esta página no inicia sesión, no descarga Stories ni Highlights y no '
                                             'convierte un perfil en la lista de todos sus posts. Si Instagram '
                                             'ralentiza las peticiones («el sitio está limitando las descargas '
                                             'ahora mismo»), espere unos minutos y reintente solo las filas '
                                             'fallidas; no reenvíe el lote entero o también alcanzará el tope '
                                             'horario.',
                                             'Relacionado: <a href="/instagram-downloader/">descargador de '
                                             'Instagram</a>, <a href="/instagram-reels-downloader/">Reels</a>, <a '
                                             'href="/instagram-carousel-downloader/">carruseles</a>, <a '
                                             'href="/troubleshooting/">errores de descarga</a>.']],
                               'faq': [('¿Puedo descargar Stories o Highlights?',
                                        'No. El sitio no inicia sesión en Instagram, así que se omiten.'),
                                       ('¿Por qué falló Instagram después de unos Reels?',
                                        'Instagram a veces limita las direcciones de centros de datos. Espere unos '
                                        'minutos y reintente solo las filas fallidas.'),
                                       ('¿Están admitidos los carruseles?',
                                        'Sí. Cada diapositiva se guarda como su propio archivo, en orden.'),
                                       ('¿Puedo mezclar enlaces de YouTube con Reels?',
                                        'Sí. Los lotes mezclados están admitidos y siguen produciendo un ZIP.')]},
        '/how-to/tiktok/': {'title': 'Cómo descargar muchos vídeos de TikTok a la vez',
                            'desc': 'Descargue muchos vídeos públicos de TikTok a la vez, casi siempre sin marca '
                                    'de agua, o mézclelos con YouTube e Instagram en un ZIP.',
                            'h1': 'Cómo descargar muchos vídeos de TikTok a la vez',
                            'lead': 'Esta página guarda muchos vídeos públicos de TikTok de una vez, hasta 33 '
                                    'enlaces, en un ZIP. El archivo suele ir sin marca de agua cuando TikTok sirve '
                                    'esa versión. Puede mezclar YouTube o Instagram en el mismo lote. No es un '
                                    'sitio solo de TikTok.',
                            'crumb': 'TikTok',
                            'tool': True,
                            'howto': [('Copie cada TikTok público',
                                       'En la app, pulse Compartir y luego Copiar enlace. También vale un enlace '
                                       'corto vm.tiktok.com.'),
                                      ('Pegue una lista',
                                       'Añada hasta 33 enlaces en el descargador de TikTok o en la página de '
                                       'inicio. Puede mezclar otras redes.'),
                                      ('Descargue un ZIP',
                                       'Deje Auto, o elija MP3 si solo quiere el sonido. Pulse Descargar y no '
                                       'cierre la pestaña.')],
                            'sections': [['Copiar un enlace público de TikTok',
                                          'En la app, abra el vídeo público, pulse Compartir y luego Copiar '
                                          'enlace. Un enlace corto vm.tiktok.com de ese menú sirve. En el '
                                          'ordenador, abra el vídeo en tiktok.com y copie la barra de direcciones. '
                                          'Si TikTok pide iniciar sesión antes de reproducirlo, este descargador '
                                          'tampoco podrá abrirlo.'],
                                         ['Muchos TikToks, un solo clic en Descargar',
                                          'Abra el <a href="/tiktok-downloader/">descargador de TikTok</a> o la <a '
                                          'href="/">página de inicio</a>, pegue hasta 33 enlaces y pulse Descargar '
                                          'una vez. Un sitio solo de TikTok le haría repetir el mismo gesto por '
                                          'cada dirección. Aquí la lista es el trabajo, y las filas que fallan no '
                                          'cancelan el resto.'],
                                         ['Fotos, MP3 y lotes mezclados',
                                          'Los pases de fotos públicos se guardan como imágenes, una por '
                                          'diapositiva, si deja Auto. Audio (MP3) extrae el sonido de los vídeos a '
                                          '192 kbps y omite las fotos; vea también <a '
                                          'href="/tiktok-to-mp3/">TikTok a MP3</a>. Puede añadir YouTube, '
                                          'Instagram u otras redes al mismo ZIP. Auto deja cada tipo de archivo en '
                                          'su sitio.'],
                                         ['Límites y fallos',
                                          'En la página gratuita: 33 enlaces, vídeo hasta 720p y unos 10 minutos. '
                                          'Premium (28 $ al mes o 120 $ al año) permite 100 enlaces, 1080p y unos '
                                          '60 minutos, con 500 enlaces cada mes natural en la cuenta con sesión. '
                                          'Las Stories de TikTok no están admitidas. Una fila fallida queda en '
                                          'failures.txt; el resto termina.',
                                          'Si un vídeo no está disponible sin iniciar sesión, esa fila falla. '
                                          'Reintente solo ese enlace tras comprobarlo en una ventana privada.'],
                                         ['En el teléfono y en el ordenador',
                                          'En el teléfono use Compartir y Copiar enlace. En el ordenador copie la '
                                          'dirección de tiktok.com. No hace falta extensión. Mantenga la pestaña '
                                          'abierta hasta que el navegador guarde el ZIP; en iPhone, mire en '
                                          'Archivos.'],
                                         ['Un lote mezclado realista',
                                          'Por ejemplo: quince TikToks, cinco Reels y unos Shorts, hasta 33 en '
                                          'total. Auto guarda cada vídeo como MP4 y un pase de fotos como '
                                          'imágenes. El ZIP llega al navegador; si TikTok omite una fila, '
                                          'reintente solo esa.'],
                                         ['Lo que no debe esperar',
                                          'Esta página no es un sitio solo de TikTok y no inicia sesión, así que '
                                          'no abre vídeos privados ni Stories. La marca de agua desaparece cuando '
                                          'TikTok sirve un archivo sin ella; no podemos prometérselo en todos los '
                                          'casos. Descargue solo lo que tiene derecho a guardar.',
                                          'Relacionado: <a href="/tiktok-downloader/">descargador de TikTok</a>, '
                                          '<a href="/tiktok-to-mp3/">TikTok a MP3</a>, <a '
                                          'href="/compare-downloaders/">comparar descargadores</a>, <a '
                                          'href="/troubleshooting/">errores de descarga</a>.']],
                            'faq': [('¿Esto es un sitio solo de TikTok?',
                                     'No. TikTok es una de las doce redes documentadas, y puede mezclarlas en un '
                                     'mismo lote.'),
                                    ('¿Se quita la marca de agua?',
                                     'Casi siempre, cuando TikTok sirve ese archivo sin marca. No está garantizado '
                                     'en todos los vídeos.'),
                                    ('¿Puedo descargar Stories de TikTok?',
                                     'No. El sitio no inicia sesión, así que las Stories se omiten.'),
                                    ('¿Puedo pasar muchos TikToks a MP3 a la vez?',
                                     'Sí. Elija Audio (MP3); el sonido se guarda a 192 kbps, hasta 33 enlaces en '
                                     'la página gratuita.')]},
        '/how-to/facebook/': {'title': 'Cómo descargar muchos vídeos de Facebook a la vez',
                              'desc': 'Descargue muchos vídeos o fotos públicos de Facebook a la vez. Pegue hasta '
                                      '33 enlaces, mezcle otras redes y guarde un ZIP.',
                              'h1': 'Cómo descargar muchos vídeos de Facebook a la vez',
                              'lead': 'Esta página guarda vídeos y fotos públicos de Facebook en lote: hasta 33 '
                                      'enlaces y un ZIP. De cada vídeo se guarda un solo archivo, en HD si '
                                      'Facebook lo ofrece. Puede mezclar Instagram o YouTube en la misma lista. No '
                                      'inicia sesión.',
                              'crumb': 'Facebook',
                              'tool': True,
                              'howto': [('Copie cada publicación pública',
                                         'Abra el post público y copie el enlace (Compartir y Copiar enlace, o la '
                                         'barra: facebook.com o fb.watch).'),
                                        ('Añada hasta 33 enlaces',
                                         'Péguelos en el descargador de Facebook o en la página de inicio. Puede '
                                         'mezclar otras redes.'),
                                        ('Descargue un ZIP',
                                         'Deje Auto. Pulse Descargar y no cierre la pestaña hasta que el navegador '
                                         'guarde el ZIP.')],
                              'sections': [['Copiar un enlace público de Facebook',
                                            'Abra el vídeo o la foto públicos y copie el enlace. Sirven las '
                                            'direcciones de facebook.com y los enlaces cortos fb.watch. Pruebe el '
                                            'enlace en una ventana privada: si Facebook pide iniciar sesión, este '
                                            'sitio tampoco podrá abrirlo. Los posts solo para amigos o de un grupo '
                                            'cerrado se omiten.'],
                                           ['Un archivo por vídeo, en un lote',
                                            'De cada vídeo público se guarda un solo archivo: el mejor que '
                                            'Facebook ofrece al público, en HD cuando existe. No se entregan una '
                                            'copia SD y otra HD del mismo vídeo. Las fotos públicas se guardan '
                                            'como imágenes si deja Auto.',
                                            'Abra el <a href="/facebook-downloader/">descargador de Facebook</a> o '
                                            'la <a href="/">página de inicio</a>, pegue hasta 33 enlaces y pulse '
                                            'Descargar una vez.'],
                                           ['Por qué usar una lista',
                                            'Una herramienta de un solo enlace le haría repetir el mismo gesto por '
                                            'cada post. Aquí monta la lista una vez, mezcla redes si quiere, y '
                                            'obtiene un ZIP. Las filas que fallan se anotan; el resto termina.'],
                                           ['Límites y fallos habituales',
                                            'Valen los límites de este sitio: 33 enlaces y 720p en la página '
                                            'gratuita, 100 y 1080p con Premium, unos 10 o 60 minutos, unos 120 '
                                            'enlaces por hora, y 500 al mes en la cuenta con sesión. Una fila de '
                                            'Facebook suele fallar porque el post es solo para amigos, está en un '
                                            'grupo cerrado o pide inicio de sesión. Compruébelo en una ventana '
                                            'privada antes de reintentar.'],
                                           ['En el teléfono y en el ordenador',
                                            'En la app use Compartir y Copiar enlace. En el ordenador copie la '
                                            'barra de direcciones. No instale ninguna extensión. Mantenga la '
                                            'pestaña abierta hasta que se guarde el ZIP.'],
                                           ['Un lote mezclado realista',
                                            'Por ejemplo: ocho vídeos públicos de Facebook, unas fotos, unos Reels '
                                            'y un par de vídeos de YouTube. Auto deja cada vídeo como un MP4 (el '
                                            'mejor archivo público) y las fotos como imágenes, en un ZIP.'],
                                           ['Lo que no debe esperar',
                                            'Esta página no inicia sesión en Facebook, no abre posts solo para '
                                            'amigos o de un grupo y no devuelve un archivo SD y otro HD del mismo '
                                            'vídeo. Los perfiles privados se omiten. Descargue solo lo que tiene '
                                            'derecho a guardar.'],
                                           ['Si una fila falla, y qué hay en el ZIP',
                                            'Si el post es público y aun así falla, espere unos minutos y '
                                            'reintente solo esa dirección; el resto puede estar ya en el primer '
                                            'ZIP. failures.txt lista las direcciones que no funcionaron.',
                                            'El ZIP lleva un MP4 por vídeo público (el mejor archivo, HD si '
                                            'existe) y una imagen por foto pública. No incluye una segunda copia '
                                            'de menor calidad, ni comentarios ni el perfil del autor.',
                                            'Relacionado: <a href="/facebook-downloader/">descargador de '
                                            'Facebook</a>, <a href="/facebook-photo-downloader/">fotos de '
                                            'Facebook</a>, <a href="/troubleshooting/">errores de descarga</a>, <a '
                                            'href="/limits/">límites</a>.']],
                              'faq': [('¿Obtengo SD y HD a la vez?',
                                       'No. Solo se guarda el mejor archivo público, en HD cuando Facebook lo '
                                       'ofrece.'),
                                      ('¿Puedo descargar un vídeo privado?',
                                       'No. El sitio no inicia sesión en Facebook.'),
                                      ('¿Puedo mezclar enlaces de Instagram o YouTube?',
                                       'Sí. Los lotes mezclados están admitidos y siguen produciendo un ZIP.'),
                                      ('¿Y las fotos de Facebook?',
                                       'Las publicaciones de fotos públicas se guardan como imágenes si deja '
                                       'Auto.')]},
        '/how-to/x/': {'title': 'Cómo descargar muchos vídeos de X a la vez',
                       'desc': 'Descargue muchos vídeos e imágenes públicos de X (Twitter) a la vez. Hasta 33 '
                               'enlaces, otras redes mezcladas y un ZIP.',
                       'h1': 'Cómo descargar muchos vídeos de X a la vez',
                       'lead': 'Esta página guarda vídeos e imágenes públicos de X (Twitter) en lote: hasta 33 '
                               'enlaces y un ZIP. Valen las direcciones de x.com y de twitter.com. Puede mezclar '
                               'TikTok o YouTube en la misma lista. No inicia sesión.',
                       'crumb': 'X',
                       'tool': True,
                       'howto': [('Copie cada estado público',
                                  'En la app, pulse Compartir y luego Copiar enlace, o copie la dirección de x.com '
                                  'o twitter.com.'),
                                 ('Monte la lista',
                                  'Pegue hasta 33 enlaces en el descargador de X o en la página de inicio. Puede '
                                  'mezclar otras redes.'),
                                 ('Descargue un ZIP',
                                  'Deje Auto. Pulse Descargar y no cierre la pestaña hasta que el navegador guarde '
                                  'el ZIP.')],
                       'sections': [['Copiar un post público',
                                     'En la app de X, abra el post público, pulse Compartir y luego Copiar enlace. '
                                     'En el ordenador, copie la dirección del estado en x.com o twitter.com. Ambos '
                                     'dominios valen. Si un navegador sin sesión no puede abrir el post, este '
                                     'descargador tampoco podrá.'],
                                    ['Una lista de posts, un ZIP',
                                     'Abra el <a href="/twitter-downloader/">descargador de X</a> o la <a '
                                     'href="/">página de inicio</a>, añada hasta 33 enlaces y pulse Descargar una '
                                     'vez. Si un post tiene varias imágenes, cada una se guarda como su propio '
                                     'archivo. Un hilo o un perfil no se recorre entero: copie cada estado que '
                                     'quiera.'],
                                    ['Mezclar redes y límites',
                                     'Puede añadir TikTok, YouTube u otras redes al mismo lote. Valen los límites '
                                     'de este sitio (33 o 100 enlaces, 720p o 1080p, unos 10 o 60 minutos, 500 al '
                                     'mes con sesión). Auto deja los vídeos como MP4 y las fotos como imágenes. '
                                     'Audio (MP3) omite las fotos.'],
                                    ['En el teléfono y en el ordenador',
                                     'En el teléfono use Compartir y Copiar enlace. En el ordenador copie la barra '
                                     'de direcciones. No hace falta extensión. Mantenga la pestaña abierta hasta '
                                     'que se guarde el ZIP; en iPhone, mire en Archivos.'],
                                    ['Un lote mezclado realista',
                                     'Por ejemplo: diez estados de X con vídeo o fotos, unos TikToks y un par de '
                                     'vídeos de YouTube. Auto guarda cada archivo en el formato adecuado, en un '
                                     'ZIP.'],
                                    ['Lo que no debe esperar',
                                     'Esta página no inicia sesión, no abre cuentas protegidas y no descarga un '
                                     'perfil o un hilo entero a partir de un solo enlace. Descargue solo lo que '
                                     'tiene derecho a guardar.'],
                                    ['Si una fila falla, y qué hay en el ZIP',
                                     'Una fila de X suele fallar porque el post es de una cuenta protegida, se ha '
                                     'borrado o pide inicio de sesión. Compruébelo en una ventana privada. '
                                     'failures.txt lista las direcciones que no funcionaron. El ZIP lleva los '
                                     'vídeos y las imágenes públicos, no los comentarios ni el perfil.',
                                     'Relacionado: <a href="/twitter-downloader/">descargador de X</a>, <a '
                                     'href="/twitter-photo-downloader/">fotos de X</a>, <a '
                                     'href="/troubleshooting/">errores de descarga</a>.']],
                       'faq': [('¿Valen los enlaces de x.com y de twitter.com?',
                                'Sí. Ambos apuntan al mismo post público y se aceptan.'),
                               ('¿Puedo descargar una cuenta protegida?',
                                'No. El sitio no inicia sesión, así que solo se guardan los posts que se abren sin '
                                'cuenta.'),
                               ('¿Puedo mezclar TikTok o YouTube en el mismo ZIP?',
                                'Sí. Los lotes mezclados están admitidos y siguen produciendo un ZIP.'),
                               ('¿Qué ocurre si un post tiene varias imágenes?',
                                'Cada imagen pública se guarda como su propio archivo, dentro del ZIP.')]},
        '/how-to/pinterest/': {'title': 'Cómo descargar muchos pines de Pinterest a la vez',
                               'desc': 'Descargue muchos pines públicos de Pinterest a la vez: fotos, carruseles o '
                                       'vídeos, hasta 33 enlaces, otras redes y un ZIP.',
                               'h1': 'Cómo descargar muchos pines de Pinterest a la vez',
                               'lead': 'Esta página guarda pines públicos de Pinterest en lote: una imagen, las '
                                       'diapositivas de un carrusel o un vídeo, hasta 33 enlaces y un ZIP. Un '
                                       'enlace de tablero o de perfil no descarga todos los pines. Puede mezclar '
                                       'Flickr o Imgur en la misma lista.',
                               'crumb': 'Pinterest',
                               'tool': True,
                               'howto': [('Copie cada enlace del pin',
                                          'Abra el pin público y copie la dirección, no el enlace del tablero o '
                                          'del perfil.'),
                                         ('Añada hasta 33 enlaces',
                                          'Péguelos en el descargador de Pinterest o en la página de inicio. Puede '
                                          'mezclar otras redes.'),
                                         ('Descargue un ZIP',
                                          'Deje Auto. Pulse Descargar y no cierre la pestaña hasta que el '
                                          'navegador guarde el ZIP.')],
                               'sections': [['Copiar un pin público',
                                             'Abra el pin y copie el enlace de esa página. Un tablero, un perfil o '
                                             'una búsqueda no se recorre: copie cada pin que quiera, hasta 33 en '
                                             'la página gratuita. Si Pinterest pide iniciar sesión para ver el '
                                             'pin, este sitio tampoco lo abrirá.'],
                                            ['Muchos pines en un trabajo',
                                             'Abra el <a href="/pinterest-downloader/">descargador de '
                                             'Pinterest</a> o la <a href="/">página de inicio</a>, pegue la lista '
                                             'y pulse Descargar una vez. Un pin de foto se guarda como imagen, un '
                                             'carrusel como un archivo por diapositiva y un pin de vídeo como MP4 '
                                             'si deja Auto.'],
                                            ['Límites y derechos',
                                             'Valen los límites de este sitio. Un pin público sigue siendo de su '
                                             'autor: «público» no es permiso para republicarlo. Descargue solo lo '
                                             'que tiene derecho a guardar. Vea también los <a '
                                             'href="/terms/">términos</a>.'],
                                            ['En el teléfono y en el ordenador',
                                             'En la app, abra el pin y use Compartir o copie el enlace. En el '
                                             'ordenador copie la barra de direcciones de pinterest.com. Mantenga '
                                             'la pestaña abierta hasta que se guarde el ZIP.'],
                                            ['Un lote mezclado realista',
                                             'Por ejemplo: doce pines de foto, unos pines de vídeo, tres fotos de '
                                             'Flickr y un par de imágenes de Imgur. Auto deja cada archivo en su '
                                             'tipo, en un ZIP.'],
                                            ['Lo que no debe esperar',
                                             'Esta página no inicia sesión, no descarga un tablero entero con un '
                                             'solo enlace y no le otorga derechos de reutilización que no tenga '
                                             'ya.'],
                                            ['Si una fila falla, y qué hay en el ZIP',
                                             'Un pin suele omitirse porque es privado, se ha borrado o el enlace '
                                             'era de un tablero en lugar de un pin. Divida el tablero en un enlace '
                                             'por pin. failures.txt lista lo que no funcionó. El ZIP lleva los '
                                             'archivos de los pines públicos, no el tablero entero.',
                                             'Relacionado: <a href="/pinterest-downloader/">descargador de '
                                             'Pinterest</a>, <a href="/pinterest-video-downloader/">vídeos de '
                                             'Pinterest</a>, <a href="/troubleshooting/">errores de '
                                             'descarga</a>.']],
                               'faq': [('¿Puedo descargar un tablero entero con un enlace?',
                                        'No. Añada el enlace de cada pin público, hasta 33 en la página gratuita.'),
                                       ('¿Están admitidos los pines de vídeo?',
                                        'Sí. Se guardan como MP4 si deja Auto, o como MP3 si elige Audio.'),
                                       ('¿Puedo mezclar enlaces de Flickr o Imgur?',
                                        'Sí. Deje Auto para que las fotos sigan siendo imágenes y los vídeos, '
                                        'MP4.'),
                                       ('¿Por qué se omitió un pin?',
                                        'Puede ser privado, estar borrado o ser un enlace de tablero. Lea esa fila '
                                        'y failures.txt.')]},
        '/how-to/reddit/': {'title': 'Cómo descargar muchos vídeos de Reddit a la vez',
                            'desc': 'Descargue muchos vídeos, imágenes y galerías públicos de Reddit a la vez, sin '
                                    'iniciar sesión, hasta 33 enlaces y un ZIP.',
                            'h1': 'Cómo descargar muchos vídeos de Reddit a la vez',
                            'lead': 'Esta página guarda vídeos, imágenes y galerías públicos de Reddit en lote, '
                                    'sin iniciar sesión: hasta 33 enlaces y un ZIP. Los posts solo de texto no '
                                    'tienen archivo. Puede mezclar YouTube o Imgur en la misma lista.',
                            'crumb': 'Reddit',
                            'tool': True,
                            'howto': [('Copie cada post público',
                                       'Abra el post público y copie la dirección de reddit.com (o el enlace corto '
                                       'que Reddit muestre).'),
                                      ('Monte la lista',
                                       'Pegue hasta 33 enlaces en el descargador de Reddit o en la página de '
                                       'inicio. Puede mezclar otras redes.'),
                                      ('Descargue un ZIP',
                                       'Deje Auto. Pulse Descargar y no cierre la pestaña hasta que el navegador '
                                       'guarde el ZIP.')],
                            'sections': [['Copiar un post público',
                                          'Abra el post y copie el enlace. Sirven las direcciones de reddit.com y, '
                                          'cuando apuntan a un post público, los enlaces de vídeo v.redd.it. Un '
                                          'subreddit o la portada no es un archivo: copie cada post que quiera. No '
                                          'hace falta una cuenta de Reddit.'],
                                         ['Vídeos, galerías y una lista',
                                          'Abra el <a href="/reddit-downloader/">descargador de Reddit</a> o la <a '
                                          'href="/">página de inicio</a>, pegue hasta 33 enlaces y pulse Descargar '
                                          'una vez. Un vídeo se guarda como MP4, una imagen como foto y una '
                                          'galería como un archivo por elemento, si deja Auto. Un post solo de '
                                          'texto no produce archivo y esa fila se anota en failures.txt.'],
                                         ['Límites y fallos',
                                          'Valen los límites de este sitio. Una fila suele fallar porque el post '
                                          'es de un subreddit privado, se ha borrado, es solo texto o Reddit pide '
                                          'inicio de sesión. Compruébelo en una ventana privada. El resto del lote '
                                          'termina.'],
                                         ['En el teléfono y en el ordenador',
                                          'En la app, use Compartir y Copiar enlace. En el ordenador copie la '
                                          'barra de direcciones. Mantenga la pestaña abierta hasta que se guarde '
                                          'el ZIP.'],
                                         ['Un lote mezclado realista',
                                          'Por ejemplo: diez vídeos de Reddit, un par de galerías, unos vídeos de '
                                          'YouTube y tres imágenes de Imgur. Auto deja cada tipo en su sitio, en '
                                          'un ZIP.'],
                                         ['Lo que no debe esperar',
                                          'Esta página no inicia sesión en Reddit, no recorre un subreddit entero '
                                          'y no guarda los comentarios. Descargue solo lo que tiene derecho a '
                                          'guardar.'],
                                         ['Si una fila falla, y qué hay en el ZIP',
                                          'Reintente solo las direcciones de failures.txt. El ZIP lleva los '
                                          'vídeos, las imágenes y las diapositivas de galería públicos, no el hilo '
                                          'de comentarios.',
                                          'Relacionado: <a href="/reddit-downloader/">descargador de Reddit</a>, '
                                          '<a href="/reddit-image-downloader/">imágenes de Reddit</a>, <a '
                                          'href="/troubleshooting/">errores de descarga</a>.']],
                            'faq': [('¿Necesito una cuenta de Reddit?',
                                     'No. Solo se guardan los posts que se abren sin iniciar sesión.'),
                                    ('¿Qué ocurre con un post de galería?',
                                     'Cada imagen o vídeo de la galería pública se guarda como su propio archivo.'),
                                    ('¿Puedo mezclar enlaces de YouTube o Imgur?',
                                     'Sí. Deje Auto para que cada tipo de archivo se conserve bien, en un ZIP.'),
                                    ('¿Y si el post es solo de texto?',
                                     'No hay archivo que guardar. Esa fila se anota en failures.txt y el resto '
                                     'termina.')]},
        '/how-to/vimeo/': {'title': 'Cómo descargar muchos vídeos de Vimeo a la vez',
                           'desc': 'Descargue muchos vídeos públicos de Vimeo a la vez, en MP4 o MP3. Hasta 33 '
                                   'enlaces, otras redes mezcladas y un ZIP.',
                           'h1': 'Cómo descargar muchos vídeos de Vimeo a la vez',
                           'lead': 'Esta página guarda vídeos públicos de Vimeo en lote, en MP4 o MP3: hasta 33 '
                                   'enlaces y un ZIP. Los vídeos privados o con contraseña se omiten, porque el '
                                   'sitio no inicia sesión. Puede mezclar YouTube en la misma lista.',
                           'crumb': 'Vimeo',
                           'tool': True,
                           'howto': [('Copie cada enlace público de Vimeo',
                                      'Abra el vídeo público y copie la dirección de vimeo.com.'),
                                     ('Añada hasta 33 enlaces',
                                      'Péguelos en el descargador de Vimeo o en la página de inicio. Puede mezclar '
                                      'otras redes.'),
                                     ('Descargue un ZIP',
                                      'Elija Auto, MP4 o MP3. Pulse Descargar y no cierre la pestaña.')],
                           'sections': [['Copiar un enlace público de Vimeo',
                                         'Abra el vídeo en vimeo.com y copie la barra de direcciones. Si Vimeo '
                                         'pide iniciar sesión o una contraseña, este sitio no podrá abrirlo. Un '
                                         'canal o un showreel no se recorre: copie cada vídeo que quiera.'],
                                        ['Una lista de vídeos de Vimeo, y listas mezcladas',
                                         'Abra el <a href="/vimeo-downloader/">descargador de Vimeo</a> o la <a '
                                         'href="/">página de inicio</a>, pegue hasta 33 enlaces y pulse Descargar '
                                         'una vez. Auto o Vídeo (MP4) guarda la imagen; Audio (MP3) deja solo el '
                                         'sonido a 192 kbps. Puede añadir YouTube u otras redes al mismo ZIP. Esta '
                                         'página no exporta una imagen fija de un vídeo de Vimeo.'],
                                        ['Límites',
                                         'Valen los límites de este sitio: 33 o 100 enlaces, 720p o 1080p, unos 10 '
                                         'o 60 minutos, 500 al mes con sesión. La calidad es la del archivo '
                                         'público que Vimeo ofrece sin iniciar sesión. Premium no inventa una '
                                         'resolución que esa página no muestre.'],
                                        ['En el teléfono y en el ordenador',
                                         'Copie el enlace del vídeo público y péguelo aquí. No hace falta '
                                         'extensión. Mantenga la pestaña abierta hasta que el navegador guarde el '
                                         'ZIP.'],
                                        ['Un lote mezclado realista',
                                         'Por ejemplo: seis vídeos públicos de Vimeo y unos enlaces de YouTube '
                                         'para mayor calidad en la misma carpeta. Auto guarda ambos como MP4 en un '
                                         'ZIP.'],
                                        ['Lo que no debe esperar',
                                         'Esta página no abre vídeos privados ni protegidos con contraseña y no '
                                         'inicia sesión en Vimeo. Descargue solo lo que tiene derecho a guardar.'],
                                        ['Si una fila falla, y qué hay en el ZIP',
                                         'Una fila de Vimeo suele fallar porque el vídeo es privado, tiene '
                                         'contraseña o se ha quitado. failures.txt lista esas direcciones. El ZIP '
                                         'lleva los MP4 (o MP3) públicos, no los comentarios ni la página del '
                                         'canal.',
                                         'Relacionado: <a href="/vimeo-downloader/">descargador de Vimeo</a>, <a '
                                         'href="/vimeo-to-mp3/">Vimeo a MP3</a>, <a '
                                         'href="/troubleshooting/">errores de descarga</a>.']],
                           'faq': [('¿Puedo descargar un Vimeo privado o con contraseña?',
                                    'No. El sitio no inicia sesión y no pide contraseñas.'),
                                   ('¿Puedo mezclar enlaces de YouTube?',
                                    'Sí. Los lotes mezclados están admitidos y siguen produciendo un ZIP.'),
                                   ('¿Hay exportación de imagen fija?',
                                    'No. Esta página guarda el vídeo como MP4 o solo el sonido como MP3.'),
                                   ('¿Qué calidad obtengo?',
                                    'La del archivo público que Vimeo ofrece sin iniciar sesión, hasta 720p en la '
                                    'página gratuita o 1080p con Premium.')]},
        '/how-to/dailymotion/': {'title': 'Cómo descargar muchos vídeos de Dailymotion a la vez',
                                 'desc': 'Descargue muchos vídeos públicos de Dailymotion a la vez. Hasta 33 '
                                         'enlaces y un ZIP. Sin iniciar sesión, la calidad suele ser 288p.',
                                 'h1': 'Cómo descargar muchos vídeos de Dailymotion a la vez',
                                 'lead': 'Esta página guarda vídeos públicos de Dailymotion en lote: hasta 33 '
                                         'enlaces y un ZIP. Sin iniciar sesión, el archivo público suele ser de '
                                         '288p. Premium no sube esa calidad de origen. Puede mezclar YouTube en el '
                                         'mismo lote si quiere archivos más nítidos junto a esos clips.',
                                 'crumb': 'Dailymotion',
                                 'tool': True,
                                 'howto': [('Copie cada enlace público',
                                            'Abra el vídeo público y copie la dirección de dailymotion.com o el '
                                            'enlace corto dai.ly.'),
                                           ('Monte la lista',
                                            'Pegue hasta 33 enlaces en el descargador de Dailymotion o en la '
                                            'página de inicio. Puede mezclar otras redes.'),
                                           ('Descargue un ZIP',
                                            'Pulse Descargar y no cierre la pestaña hasta que el navegador guarde '
                                            'el ZIP.')],
                                 'sections': [['Copiar un enlace público de Dailymotion',
                                               'Abra el vídeo y copie la barra de direcciones. También valen los '
                                               'enlaces cortos dai.ly cuando apuntan a un vídeo público. Si '
                                               'Dailymotion pide iniciar sesión, este sitio tampoco lo abrirá.'],
                                              ['Descarga en lote, con una nota honesta sobre la calidad',
                                               'Abra el <a href="/dailymotion-downloader/">descargador de '
                                               'Dailymotion</a> o la <a href="/">página de inicio</a>, pegue la '
                                               'lista y pulse Descargar una vez. El archivo público, sin iniciar '
                                               'sesión en Dailymotion, suele ser solo 288p. Eso es un límite de '
                                               'esa red, no un interruptor que falte en Premium. Si necesita más '
                                               'nitidez, añada al mismo ZIP enlaces de YouTube u otras redes que '
                                               'sí ofrezcan 720p o 1080p; esos archivos no harán más nítido el '
                                               'clip de Dailymotion.'],
                                              ['Límites y fallos',
                                               'Valen los límites de este sitio en número de enlaces y duración. '
                                               'Una fila suele fallar porque el vídeo se ha quitado, es privado o '
                                               'Dailymotion limita la petición. Reintente solo esa dirección. El '
                                               'resto termina.'],
                                              ['En el teléfono y en el ordenador',
                                               'Copie el enlace público y péguelo aquí. No hace falta extensión. '
                                               'Mantenga la pestaña abierta hasta que se guarde el ZIP.'],
                                              ['Un lote mezclado realista',
                                               'Por ejemplo: cinco clips de Dailymotion que acepta en 288p y diez '
                                               'vídeos de YouTube en 720p, en un solo ZIP, para no repetir la '
                                               'descarga uno a uno.'],
                                              ['Lo que no debe esperar',
                                               'Esta página no inicia sesión en Dailymotion y no convierte un '
                                               'archivo de 288p en 720p o 1080p. Premium no inventa una calidad de '
                                               'origen que esa red no ofrezca al público.'],
                                              ['Cuándo saltarse Dailymotion',
                                               'Si le hace falta un archivo nítido y Dailymotion solo ofrece 288p '
                                               'sin iniciar sesión, use otra fuente pública del mismo contenido '
                                               'cuando exista, o acepte esa resolución. Mezclar redes en el lote '
                                               'no cambia el archivo de Dailymotion; solo añade los otros enlaces '
                                               'al mismo ZIP.'],
                                              ['Si una fila falla, y qué hay en el ZIP',
                                               'failures.txt lista las direcciones que no funcionaron. El ZIP '
                                               'lleva los MP4 públicos (a menudo en 288p) de las filas que sí '
                                               'terminaron.',
                                               'Relacionado: <a href="/dailymotion-downloader/">descargador de '
                                               'Dailymotion</a>, <a href="/limits/">límites</a>, <a '
                                               'href="/troubleshooting/">errores de descarga</a>.']],
                                 'faq': [('¿Por qué el archivo es de 288p?',
                                          'Sin iniciar sesión en Dailymotion, el archivo público suele ser de '
                                          '288p. Es un límite de esa red.'),
                                         ('¿Premium corrige la calidad de Dailymotion?',
                                          'No. Premium no inventa una resolución más nítida si Dailymotion no la '
                                          'ofrece al público.'),
                                         ('¿Puedo mezclar enlaces de YouTube para más calidad?',
                                          'Sí, en el mismo ZIP. Los vídeos de YouTube pueden ir en 720p o 1080p; '
                                          'eso no mejora el archivo de Dailymotion.'),
                                         ('¿Están admitidos los enlaces cortos dai.ly?',
                                          'Sí, cuando apuntan a un vídeo público.')]},
        '/how-to/wikimedia/': {'title': 'Cómo descargar muchos archivos de Wikimedia a la vez',
                               'desc': 'Descargue muchos archivos públicos de Wikimedia Commons o Wikipedia a la '
                                       'vez. Solo el archivo actual, hasta 33 enlaces y un ZIP.',
                               'h1': 'Cómo descargar muchos archivos de Wikimedia a la vez',
                               'lead': 'Esta página guarda el archivo actual de páginas de archivo públicas de '
                                       'Wikimedia Commons o Wikipedia, no las revisiones antiguas: hasta 33 '
                                       'enlaces y un ZIP. Puede mezclar YouTube o Imgur en la misma lista. Respete '
                                       'la licencia de cada archivo.',
                               'crumb': 'Wikimedia',
                               'tool': True,
                               'howto': [('Copie cada página de archivo',
                                          'Abra la página del archivo (por ejemplo File: en Commons) y copie ese '
                                          'enlace, no una miniatura suelta ni una dirección /archive/.'),
                                         ('Añada hasta 33 enlaces',
                                          'Péguelos en el descargador de Wikimedia o en la página de inicio. Puede '
                                          'mezclar otras redes.'),
                                         ('Descargue un ZIP',
                                          'Deje Auto. Pulse Descargar y no cierre la pestaña.')],
                               'sections': [['Copie la página del archivo, no una revisión antigua',
                                             'Copie la página que describe el archivo, por ejemplo en Commons o en '
                                             'Wikipedia. Un enlace directo al archivo actual puede valer; una '
                                             'dirección /archive/ de una revisión vieja se ignora. El enlace de un '
                                             'artículo, y no el de un archivo, no es una descarga de archivo. Solo '
                                             'se guarda la versión actual, no el historial.'],
                                            ['Descarga en lote y licencias',
                                             'Abra el <a href="/wikimedia-downloader/">descargador de '
                                             'Wikimedia</a> o la <a href="/">página de inicio</a>, pegue hasta 33 '
                                             'enlaces y pulse Descargar una vez. Muchos archivos de Commons tienen '
                                             'licencia libre, pero usted sigue siendo responsable de usarlos solo '
                                             'como permite esa licencia. Vea los <a href="/terms/">términos</a>.'],
                                            ['Límites',
                                             'Valen los límites de este sitio. Una categoría, una galería o un '
                                             'artículo no se recorre: copie cada página de archivo que quiera.'],
                                            ['En el teléfono y en el ordenador',
                                             'Abra la página del archivo y copie la barra de direcciones. Mantenga '
                                             'la pestaña abierta hasta que se guarde el ZIP.'],
                                            ['Un lote mezclado realista',
                                             'Por ejemplo: diez páginas de archivo de Commons, tres de Wikipedia y '
                                             'un par de vídeos de YouTube o imágenes de Imgur, en un ZIP, con '
                                             'Auto.'],
                                            ['Lo que no debe esperar',
                                             'Esta página no empaqueta todas las revisiones antiguas, no descarga '
                                             'un artículo entero y no recorre una categoría. Solo devuelve el '
                                             'archivo actual de cada enlace de archivo.'],
                                            ['La licencia en la práctica',
                                             '«Público» o «en Commons» no significa que pueda republicar el '
                                             'archivo sin mirar la licencia. Lea la página del archivo y conserve '
                                             'la atribución cuando haga falta. Usted responde del uso.'],
                                            ['Si una fila falla, y qué hay en el ZIP',
                                             'Una fila suele fallar porque el enlace era un artículo, una revisión '
                                             'de archivo o una página que ya no existe. failures.txt lista esas '
                                             'direcciones. El ZIP lleva solo los archivos actuales que '
                                             'funcionaron.',
                                             'Relacionado: <a href="/wikimedia-downloader/">descargador de '
                                             'Wikimedia</a>, <a href="/bulk-download-guide/">guía en lote</a>, <a '
                                             'href="/terms/">términos</a>.']],
                               'faq': [('¿Se incluyen las subidas anteriores?',
                                        'No. Solo se guarda el archivo actual, no las versiones antiguas del '
                                        'historial.'),
                                       ('¿Puedo descargar una categoría o un artículo entero?',
                                        'No. Pegue enlaces a páginas de archivo (imagen o vídeo), no a artículos '
                                        'ni a categorías.'),
                                       ('¿Puedo mezclar enlaces de YouTube o Imgur?',
                                        'Sí. Los lotes mezclados están admitidos y siguen produciendo un ZIP.'),
                                       ('¿Quién responde de la licencia?',
                                        'Usted. Muchos archivos de Commons son de licencia libre, pero debe '
                                        'usarlos solo como permite esa licencia.')]},
        '/how-to/imgur/': {'title': 'Cómo descargar muchos archivos de Imgur a la vez',
                           'desc': 'Descargue muchas imágenes, álbumes y vídeos públicos de Imgur a la vez. Hasta '
                                   '33 enlaces, otras redes mezcladas y un ZIP.',
                           'h1': 'Cómo descargar muchos archivos de Imgur a la vez',
                           'lead': 'Esta página guarda imágenes, álbumes y vídeos públicos de Imgur en lote: hasta '
                                   '33 enlaces y un ZIP. Un álbum se convierte en un archivo por imagen. No hace '
                                   'falta una cuenta de Imgur. Puede mezclar YouTube o Flickr en la misma lista.',
                           'crumb': 'Imgur',
                           'tool': True,
                           'howto': [('Copie cada enlace público de Imgur',
                                      'Abra la imagen, el álbum o el vídeo públicos y copie la dirección.'),
                                     ('Monte la lista',
                                      'Pegue hasta 33 enlaces en el descargador de Imgur o en la página de inicio. '
                                      'Puede mezclar otras redes.'),
                                     ('Descargue un ZIP', 'Deje Auto. Pulse Descargar y no cierre la pestaña.')],
                           'sections': [['Copiar un enlace público de Imgur',
                                         'Abra la imagen, el álbum o el vídeo y copie la barra de direcciones, o '
                                         'use Compartir si Imgur lo muestra. Las imágenes privadas o no publicadas '
                                         'no se pueden abrir, porque este sitio no inicia sesión.'],
                                        ['Una lista de enlaces de Imgur, y listas mezcladas',
                                         'Abra el <a href="/imgur-downloader/">descargador de Imgur</a> o la <a '
                                         'href="/">página de inicio</a>, pegue hasta 33 enlaces y pulse Descargar '
                                         'una vez. Un álbum público se guarda como un archivo por imagen, en '
                                         'orden. Un vídeo que Imgur muestra sin iniciar sesión se guarda como MP4. '
                                         'Puede añadir YouTube o Flickr al mismo ZIP.'],
                                        ['Límites y derechos',
                                         'Valen los límites de este sitio. Si Imgur limita la petición, esa fila '
                                         'muestra el motivo; espere unos minutos y reintente solo ese enlace. '
                                         'Descargue solo los archivos que ha creado o que tiene derecho a '
                                         'guardar.'],
                                        ['En el teléfono y en el ordenador',
                                         'Copie el enlace público y péguelo aquí. No hace falta extensión. '
                                         'Mantenga la pestaña abierta hasta que se guarde el ZIP.'],
                                        ['Un lote mezclado realista',
                                         'Por ejemplo: un álbum de Imgur, unas imágenes sueltas, tres fotos de '
                                         'Flickr y un vídeo de YouTube. Auto deja las fotos como imágenes y el '
                                         'vídeo como MP4, en un ZIP.'],
                                        ['Lo que no debe esperar',
                                         'Esta página no inicia sesión y no abre imágenes no publicadas. Un enlace '
                                         'de álbum sí recorre las imágenes públicas de ese álbum, una por archivo, '
                                         'pero no convierte una cuenta entera en una lista.'],
                                        ['Si una fila falla, y qué hay en el ZIP',
                                         'Si Imgur devuelve un error, lea esa fila y failures.txt, espere un poco '
                                         'y reintente solo ese enlace. El ZIP lleva las imágenes y los vídeos '
                                         'públicos que sí funcionaron.',
                                         'Relacionado: <a href="/imgur-downloader/">descargador de Imgur</a>, <a '
                                         'href="/flickr-downloader/">Flickr</a>, <a '
                                         'href="/troubleshooting/">errores de descarga</a>.']],
                           'faq': [('¿Un enlace de álbum trae todas las imágenes?',
                                    'Sí, las imágenes públicas del álbum se guardan como un archivo cada una, en '
                                    'orden.'),
                                   ('¿Qué hago si Imgur devuelve un error?',
                                    'Esa fila se anota en failures.txt. Espere unos minutos y reintente solo ese '
                                    'enlace. El resto del lote termina.'),
                                   ('¿Puedo mezclar enlaces de YouTube o Flickr?',
                                    'Sí. Deje Auto para que las fotos sigan siendo imágenes y los vídeos, MP4.'),
                                   ('¿Necesito una cuenta de Imgur?',
                                    'No. Solo se guardan las páginas públicas que se abren sin iniciar sesión.')]},
        '/how-to/flickr/': {'title': 'Cómo descargar muchas fotos de Flickr a la vez',
                            'desc': 'Descargue muchas fotos públicas de Flickr a la vez. Hasta 33 enlaces, también '
                                    'flic.kr, otras redes mezcladas y un ZIP.',
                            'h1': 'Cómo descargar muchas fotos de Flickr a la vez',
                            'lead': 'Esta página guarda fotos públicas de Flickr en lote: hasta 33 enlaces, '
                                    'también los cortos flic.kr, y un ZIP. Un álbum o un photostream no se '
                                    'descarga con un solo enlace. Puede mezclar Instagram o YouTube en la misma '
                                    'lista. No inicia sesión.',
                            'crumb': 'Flickr',
                            'tool': True,
                            'howto': [('Copie cada foto pública',
                                       'Abra la página de la foto y copie el enlace, también si es un flic.kr '
                                       'corto.'),
                                      ('Añada hasta 33 enlaces',
                                       'Péguelos en el descargador de Flickr o en la página de inicio. Puede '
                                       'mezclar otras redes.'),
                                      ('Descargue un ZIP', 'Deje Auto. Pulse Descargar y no cierre la pestaña.')],
                            'sections': [['Copiar una foto pública',
                                          'Abra la foto y copie la barra de direcciones. Los enlaces cortos '
                                          'flic.kr valen cuando apuntan a una foto pública. Un photostream, un '
                                          'álbum o un perfil no se recorre: copie cada foto que quiera.'],
                                         ['Una lista de fotos, y listas mezcladas',
                                          'Abra el <a href="/flickr-downloader/">descargador de Flickr</a> o la <a '
                                          'href="/">página de inicio</a>, pegue hasta 33 enlaces y pulse Descargar '
                                          'una vez. Auto guarda la imagen que Flickr muestra a un visitante sin '
                                          'sesión. Puede añadir Instagram o YouTube al mismo ZIP; Auto deja las '
                                          'fotos como imágenes y los vídeos como MP4.'],
                                         ['Límites y derechos',
                                          'Valen los límites de este sitio. Las fotos se guardan en el tamaño '
                                          'público que Flickr ofrece sin iniciar sesión. Premium no inventa un '
                                          'original más grande si Flickr no lo mostró. Una foto pública sigue '
                                          'siendo de su autor: «pública» no es permiso para republicarla. Vea los '
                                          '<a href="/terms/">términos</a>.'],
                                         ['En el teléfono y en el ordenador',
                                          'Copie el enlace de la foto pública, también un flic.kr, y péguelo aquí. '
                                          'Mantenga la pestaña abierta hasta que se guarde el ZIP.'],
                                         ['Un lote mezclado realista',
                                          'Por ejemplo: quince fotos de Flickr, unas imágenes de Instagram y un '
                                          'par de vídeos de YouTube. Auto deja cada tipo en su sitio, en un ZIP.'],
                                         ['Lo que no debe esperar',
                                          'Esta página no inicia sesión, no expande un photostream o un álbum a '
                                          'partir de una sola URL y no le otorga derechos de reutilización que no '
                                          'tenga ya. Descargue solo las fotos que tiene derecho a guardar.'],
                                         ['Si una fila falla, y qué hay en el ZIP',
                                          'Una fila de Flickr suele fallar porque la foto es privada, solo para '
                                          'amigos, se ha borrado, o porque la dirección era un photostream o un '
                                          'álbum. Divida el álbum en un enlace de foto pública por imagen. '
                                          'failures.txt lista lo que no funcionó. El ZIP lleva las fotos públicas '
                                          'que sí se guardaron, no una miniatura del flujo.',
                                          'Relacionado: <a href="/flickr-downloader/">descargador de Flickr</a>, '
                                          '<a href="/imgur-downloader/">Imgur</a>, <a '
                                          'href="/wikimedia-downloader/">Wikimedia</a>, <a '
                                          'href="/terms/">términos</a>.']],
                            'faq': [('¿Un enlace de álbum descarga todas las fotos?',
                                     'No. Añada el enlace de cada foto pública, hasta 33 en la página gratuita.'),
                                    ('¿Valen los enlaces cortos flic.kr?',
                                     'Sí, cuando apuntan a una foto pública.'),
                                    ('¿Puedo mezclar enlaces de Instagram o YouTube?',
                                     'Sí. Deje Auto para que las fotos sigan siendo imágenes y los vídeos, MP4.'),
                                    ('¿Necesito una cuenta de Flickr?',
                                     'No. Solo se guardan las fotos que se abren sin iniciar sesión.')]}},
 'pt': {'/how-to/youtube/': {'title': 'Como baixar muitos vídeos do YouTube de uma vez',
                             'desc': 'Baixe muitos vídeos ou Shorts públicos do YouTube de uma vez. Cole até 33 '
                                     'links, misture outras redes e salve um ZIP.',
                             'h1': 'Como baixar muitos vídeos do YouTube de uma vez',
                             'lead': 'Esta página é um downloader em lote do YouTube: você cola uma lista de '
                                     'vídeos ou Shorts públicos, até 33 links, e salva um ZIP. Também pode '
                                     'acrescentar Instagram, TikTok ou outras redes no mesmo trabalho. Não é um '
                                     'conversor de um link só nem uma página só de TikTok.',
                             'crumb': 'YouTube',
                             'tool': True,
                             'howto': [('Copie cada link do YouTube',
                                        'Copie um endereço watch, youtu.be ou Shorts de cada vídeo público. Um '
                                        'link de playlist salva só esse vídeo.'),
                                       ('Monte a lista',
                                        'Cole até 33 links no downloader do YouTube ou na página inicial. Você '
                                        'pode misturar outras redes suportadas.'),
                                       ('Baixe um ZIP',
                                        'Escolha Auto, MP4 ou MP3. Toque em Baixar e mantenha a aba aberta até o '
                                        'navegador salvar o ZIP.')],
                             'sections': [['Quais links do YouTube você pode colar',
                                           'Copie o link de um vídeo público. Funcionam youtube.com/watch?v=…, a '
                                           'forma curta youtu.be/… e youtube.com/shorts/…. Você pode misturar '
                                           'vídeos horizontais e Shorts verticais na mesma lista. Também vale um '
                                           'link de incorporação youtube-nocookie.com se apontar para um vídeo '
                                           'público.',
                                           'Um link que abre uma playlist, um canal ou a página inicial do YouTube '
                                           'não é um arquivo só. Se o endereço é um vídeo dentro de uma playlist '
                                           '(ainda tem um id watch?v=), só esse vídeo é salvo, não o resto. Para '
                                           'baixar vários de uma playlist, copie cada link e acrescente numa '
                                           'linha, até 33 na página gratuita.',
                                           'Este site nunca entra no Google. Não dá para salvar vídeos privados, '
                                           'só para membros, filmes comprados nem os que pedem “entre para '
                                           'confirmar sua idade”. Uma transmissão ao vivo que ainda não terminou, '
                                           'ou um vídeo que o autor tirou do ar, falha só nessa linha.'],
                                          ['Monte uma lista em vez de repetir um download',
                                           'Abra o <a href="/youtube-downloader/">downloader do YouTube</a> ou a '
                                           '<a href="/">página inicial</a>. Cole o primeiro link no primeiro '
                                           'campo. Toque em Adicionar link para cada endereço a mais, ou cole um '
                                           'bloco num campo: eles se separam em linhas sozinhos. A página gratuita '
                                           'aceita 33 linhas num lote. Depois toque em Baixar uma vez e mantenha a '
                                           'aba aberta até o navegador salvar um ZIP.',
                                           'É essa a ideia de um downloader em lote. Uma página típica de “YouTube '
                                           'para MP4” pega um endereço, entrega um arquivo e pede para você '
                                           'começar de novo. Se você tem uma pasta de aulas, um conjunto de Shorts '
                                           'ou uma mistura de YouTube e TikTok, a lista neste site é o caminho '
                                           'mais curto.'],
                                          ['Qualidade, duração e Shorts',
                                           'Na página gratuita o vídeo vai até 720p. O teto é o lado mais curto, '
                                           'então um vídeo horizontal pode ser 1280×720 e um Short vertical '
                                           '720×1280. O Premium permite até 1080p. O site prefere MP4 comuns '
                                           'quando o YouTube os oferece.',
                                           'Um download gratuito para por volta de 10 minutos (600 segundos). O '
                                           'Premium permite cerca de 60 minutos. Um vídeo mais longo é recusado '
                                           'nessa linha; o resto da lista termina do mesmo jeito. De um endereço '
                                           'você pode iniciar cerca de 120 links por hora. O Premium com login (e '
                                           'o teto mensal com login em geral) inclui 500 links em cada mês civil, '
                                           'contados em UTC. Depois desse teto, os downloads seguem nos limites '
                                           'gratuitos até o mês reiniciar.',
                                           'Escolha Auto ou Vídeo (MP4) para guardar a imagem. Escolha Áudio (MP3) '
                                           'para ficar só com o som, a 192 kbps; veja <a '
                                           'href="/youtube-to-mp3/">YouTube para MP3</a>. Auto é a escolha certa '
                                           'se a mesma lista também tem fotos do Instagram ou outras imagens, '
                                           'porque o modo MP3 pula as fotos.'],
                                          ['Misturar YouTube com outras redes',
                                           'Você pode colocar links do YouTube no mesmo lote que Reels do '
                                           'Instagram, vídeos do TikTok, Facebook, posts do X, clipes do Reddit, '
                                           'Vimeo, Dailymotion ou imagens do Imgur, Flickr ou Wikimedia. O Auto '
                                           'deixa cada item num formato razoável: YouTube como MP4, fotos como '
                                           'imagens. Continua chegando um ZIP no navegador. Esse ZIP de várias '
                                           'redes é a principal diferença em relação a uma ferramenta só de '
                                           'YouTube ou só de TikTok.'],
                                          ['Quando uma linha do YouTube falha',
                                           'Leia a mensagem dessa linha. Ela também é copiada para o failures.txt '
                                           'dentro do ZIP. Casos comuns: o vídeo é privado ou com restrição de '
                                           'idade; é mais longo que o seu plano; o YouTube pede para confirmar que '
                                           'você não é um robô (espere e tente de novo esse link); ou nada público '
                                           'foi encontrado (tente uma vez: às vezes há uma falha curta). Uma linha '
                                           'com erro não cancela os outros links.',
                                           'Relacionado: <a href="/youtube-downloader/">downloader do YouTube</a>, '
                                           '<a href="/youtube-shorts-downloader/">Shorts</a>, <a '
                                           'href="/troubleshooting/">erros de download</a>, <a '
                                           'href="/limits/">limites</a>.']],
                             'faq': [('Um link de playlist baixa todos os vídeos?',
                                      'Não. Se o link é um vídeo dentro de uma playlist, só esse vídeo é salvo. '
                                      'Copie cada vídeo que você quiser, até 33 na página gratuita.'),
                                     ('Os Shorts são salvos em 720p?',
                                      'Sim, até 720×1280 na página gratuita, porque o teto é o lado mais curto. O '
                                      'Premium permite até 1080p.'),
                                     ('Posso misturar links do TikTok ou do Instagram com YouTube?',
                                      'Sim. Um lote misturado ainda produz um único ZIP.'),
                                     ('Por que um vídeo falhou e os outros não?',
                                      'Cada link é tratado sozinho. Leia essa linha e o failures.txt. As causas '
                                      'comuns são um vídeo privado, com restrição de idade ou mais longo que o '
                                      'plano.')]},
        '/how-to/instagram/': {'title': 'Como baixar muitos vídeos do Instagram de uma vez',
                               'desc': 'Baixe muitos Reels, posts e carrosséis públicos do Instagram de uma vez. '
                                       'Até 33 links, outras redes misturadas e um ZIP.',
                               'h1': 'Como baixar muitos vídeos do Instagram de uma vez',
                               'lead': 'Esta página guarda Reels, vídeos, fotos e carrosséis públicos do Instagram '
                                       'em lote: até 33 links e um ZIP. Você pode misturar YouTube, TikTok ou '
                                       'outras redes na mesma lista. O site não faz login, então não baixa '
                                       'Stories, Highlights nem contas privadas.',
                               'crumb': 'Instagram',
                               'tool': True,
                               'howto': [('Copie cada post público',
                                          'No Instagram, abra o post, toque no avião ou nos três pontos e escolha '
                                          'Copiar link. Um link curto também vale.'),
                                         ('Adicione até 33 links',
                                          'Cole-os no downloader do Instagram ou na página inicial. Você pode '
                                          'misturar Reels, fotos e outras redes.'),
                                         ('Baixe um ZIP',
                                          'Deixe Auto. Toque em Baixar e mantenha a aba aberta até o navegador '
                                          'salvar o ZIP.')],
                               'sections': [['Quais links do Instagram funcionam',
                                             'Copie o link de um post ou Reel público. Valem endereços completos '
                                             'de instagram.com e os links curtos que o Instagram mostra em '
                                             'Compartilhar. Um perfil, um hashtag ou a aba de marcações não é um '
                                             'arquivo: este site não percorre uma conta para montar a lista por '
                                             'você.',
                                             'Um carrossel é salvo como um arquivo por slide, na ordem. Um slide '
                                             'de vídeo vai como MP4 junto com as fotos. Stories e Highlights não '
                                             'são suportados, porque o site não entra no Instagram.'],
                                            ['Reels, fotos e carrosséis numa lista',
                                             'Você pode misturar Reels, posts de vídeo, fotos e carrosséis no '
                                             'mesmo lote. O Auto deixa Reels e vídeos como MP4 e fotos como '
                                             'imagens. Se escolher Audio (MP3), o som dos vídeos sai a 192 kbps e '
                                             'as fotos são puladas; use Auto se a lista também tiver imagens.',
                                             'Abra o <a href="/instagram-downloader/">downloader do Instagram</a> '
                                             'ou a <a href="/">página inicial</a>, cole os links e toque em Baixar '
                                             'uma vez.'],
                                            ['Por que uma lista importa no Instagram',
                                             'A maioria das ferramentas de Instagram pega um link só e devolve um '
                                             'arquivo. Se você quer vinte Reels e algumas fotos, repetiria os '
                                             'mesmos passos o tempo todo. Aqui o trabalho é a lista: até 33 linhas '
                                             'na página gratuita, um ZIP, e as linhas que falham não cancelam o '
                                             'resto.'],
                                            ['Misturar Instagram com outras redes',
                                             'No mesmo lote você pode acrescentar vídeos do YouTube, TikTok, '
                                             'Facebook ou outras redes suportadas. O Auto mantém cada tipo de '
                                             'arquivo no lugar. Esse ZIP misturado é o que um downloader só de '
                                             'Instagram não faz.'],
                                            ['No telefone e no computador',
                                             'No app, abra o post público, toque no avião de papel ou nos três '
                                             'pontos e escolha Copiar link. No computador, abra o post em '
                                             'instagram.com e copie a barra de endereços. Se o Instagram pedir '
                                             'login antes de mostrar o conteúdo, este site também não conseguirá '
                                             'abri-lo: teste o link numa janela anônima, sem conta.'],
                                            ['Um lote misturado realista',
                                             'Por exemplo: dez Reels, cinco carrosséis, alguns Shorts do YouTube e '
                                             'dois TikToks, até 33 no total. O Auto guarda cada Reel como MP4, '
                                             'cada slide do carrossel como arquivo e os vídeos de outras redes '
                                             'como vídeo. Se o Instagram limitar algumas linhas, tente de novo só '
                                             'essas, não a lista inteira.'],
                                            ['O que você não deve esperar',
                                             'Esta página não faz login, não baixa Stories nem Highlights e não '
                                             'transforma um perfil na lista de todos os posts. Se o Instagram '
                                             'atrasar os pedidos (“o site está limitando os downloads agora”), '
                                             'espere alguns minutos e tente de novo só as linhas que falharam; não '
                                             'reenvie o lote inteiro ou você também bate no teto por hora.',
                                             'Relacionado: <a href="/instagram-downloader/">downloader do '
                                             'Instagram</a>, <a href="/instagram-reels-downloader/">Reels</a>, <a '
                                             'href="/instagram-carousel-downloader/">carrosséis</a>, <a '
                                             'href="/troubleshooting/">erros de download</a>.']],
                               'faq': [('Posso baixar Stories ou Highlights?',
                                        'Não. O site não entra no Instagram, então eles são pulados.'),
                                       ('Por que o Instagram falhou depois de alguns Reels?',
                                        'O Instagram às vezes limita endereços de data center. Espere alguns '
                                        'minutos e tente de novo só as linhas que falharam.'),
                                       ('Carrosséis são suportados?',
                                        'Sim. Cada slide é salvo como o próprio arquivo, na ordem.'),
                                       ('Posso misturar links do YouTube com Reels?',
                                        'Sim. Lotes misturados são suportados e ainda produzem um ZIP.')]},
        '/how-to/tiktok/': {'title': 'Como baixar muitos vídeos do TikTok de uma vez',
                            'desc': 'Baixe muitos vídeos públicos do TikTok de uma vez, em geral sem marca d’água, '
                                    'ou misture com YouTube e Instagram num ZIP.',
                            'h1': 'Como baixar muitos vídeos do TikTok de uma vez',
                            'lead': 'Esta página guarda muitos vídeos públicos do TikTok de uma vez, até 33 links, '
                                    'num ZIP. O arquivo em geral vem sem marca d’água quando o TikTok serve essa '
                                    'versão. Você pode misturar YouTube ou Instagram no mesmo lote. Não é um site '
                                    'só de TikTok.',
                            'crumb': 'TikTok',
                            'tool': True,
                            'howto': [('Copie cada TikTok público',
                                       'No app, toque em Compartilhar e depois em Copiar link. Um link curto '
                                       'vm.tiktok.com também vale.'),
                                      ('Cole uma lista',
                                       'Adicione até 33 links no downloader do TikTok ou na página inicial. Você '
                                       'pode misturar outras redes.'),
                                      ('Baixe um ZIP',
                                       'Deixe Auto, ou escolha MP3 se quiser só o som. Toque em Baixar e mantenha '
                                       'a aba aberta.')],
                            'sections': [['Copiar um link público do TikTok',
                                          'No app, abra o vídeo público, toque em Compartilhar e depois em Copiar '
                                          'link. Um link curto vm.tiktok.com desse menu vale. No computador, abra '
                                          'o vídeo em tiktok.com e copie a barra de endereços. Se o TikTok pedir '
                                          'login antes de reproduzir, este downloader também não conseguirá '
                                          'abri-lo.'],
                                         ['Muitos TikToks, um toque em Baixar',
                                          'Abra o <a href="/tiktok-downloader/">downloader do TikTok</a> ou a <a '
                                          'href="/">página inicial</a>, cole até 33 links e toque em Baixar uma '
                                          'vez. Um site só de TikTok faria você repetir o mesmo gesto em cada '
                                          'endereço. Aqui o trabalho é a lista, e as linhas que falham não '
                                          'cancelam o resto.'],
                                         ['Fotos, MP3 e lotes misturados',
                                          'Sequências de fotos públicas são salvas como imagens, uma por slide, se '
                                          'você deixar Auto. Audio (MP3) extrai o som dos vídeos a 192 kbps e pula '
                                          'as fotos; veja também <a href="/tiktok-to-mp3/">TikTok para MP3</a>. '
                                          'Você pode acrescentar YouTube, Instagram ou outras redes no mesmo ZIP. '
                                          'O Auto deixa cada tipo de arquivo no lugar.'],
                                         ['Limites e falhas',
                                          'Na página gratuita: 33 links, vídeo até 720p e cerca de 10 minutos. O '
                                          'Premium (US$ 28 por mês ou US$ 120 por ano) permite 100 links, 1080p e '
                                          'cerca de 60 minutos, com 500 links em cada mês civil na conta com '
                                          'login. Stories do TikTok não são suportados. Uma linha com erro fica no '
                                          'failures.txt; o resto termina.',
                                          'Se um vídeo não estiver disponível sem login, essa linha falha. Tente '
                                          'de novo só esse link depois de conferi-lo numa janela anônima.'],
                                         ['No telefone e no computador',
                                          'No telefone use Compartilhar e Copiar link. No computador copie o '
                                          'endereço de tiktok.com. Não é preciso extensão. Mantenha a aba aberta '
                                          'até o navegador salvar o ZIP; no iPhone, olhe em Arquivos.'],
                                         ['Um lote misturado realista',
                                          'Por exemplo: quinze TikToks, cinco Reels e alguns Shorts, até 33 no '
                                          'total. O Auto guarda cada vídeo como MP4 e uma sequência de fotos como '
                                          'imagens. O ZIP chega no navegador; se o TikTok pular uma linha, tente '
                                          'de novo só essa.'],
                                         ['O que você não deve esperar',
                                          'Esta página não é um site só de TikTok e não faz login, então não abre '
                                          'vídeos privados nem Stories. A marca d’água some quando o TikTok serve '
                                          'um arquivo sem ela; não podemos garantir isso em todos os casos. Baixe '
                                          'só o que você tem o direito de guardar.',
                                          'Relacionado: <a href="/tiktok-downloader/">downloader do TikTok</a>, <a '
                                          'href="/tiktok-to-mp3/">TikTok para MP3</a>, <a '
                                          'href="/compare-downloaders/">comparar downloaders</a>, <a '
                                          'href="/troubleshooting/">erros de download</a>.']],
                            'faq': [('Isto é um site só de TikTok?',
                                     'Não. O TikTok é uma das doze redes documentadas, e você pode misturá-las no '
                                     'mesmo lote.'),
                                    ('A marca d’água é removida?',
                                     'Na maior parte das vezes, quando o TikTok serve esse arquivo sem marca. Não '
                                     'é garantido em todos os vídeos.'),
                                    ('Posso baixar Stories do TikTok?',
                                     'Não. O site não faz login, então as Stories são puladas.'),
                                    ('Posso passar muitos TikToks para MP3 de uma vez?',
                                     'Sim. Escolha Audio (MP3); o som é salvo a 192 kbps, até 33 links na página '
                                     'gratuita.')]},
        '/how-to/facebook/': {'title': 'Como baixar muitos vídeos do Facebook de uma vez',
                              'desc': 'Baixe muitos vídeos ou fotos públicos do Facebook de uma vez. Cole até 33 '
                                      'links, misture outras redes e salve um ZIP.',
                              'h1': 'Como baixar muitos vídeos do Facebook de uma vez',
                              'lead': 'Esta página guarda vídeos e fotos públicos do Facebook em lote: até 33 '
                                      'links e um ZIP. De cada vídeo é salvo um arquivo só, em HD se o Facebook '
                                      'oferecer. Você pode misturar Instagram ou YouTube na mesma lista. O site '
                                      'não faz login.',
                              'crumb': 'Facebook',
                              'tool': True,
                              'howto': [('Copie cada post público',
                                         'Abra o post público e copie o link (Compartilhar e Copiar link, ou a '
                                         'barra: facebook.com ou fb.watch).'),
                                        ('Adicione até 33 links',
                                         'Cole-os no downloader do Facebook ou na página inicial. Você pode '
                                         'misturar outras redes.'),
                                        ('Baixe um ZIP',
                                         'Deixe Auto. Toque em Baixar e mantenha a aba aberta até o navegador '
                                         'salvar o ZIP.')],
                              'sections': [['Copiar um link público do Facebook',
                                            'Abra o vídeo ou a foto públicos e copie o link. Valem endereços de '
                                            'facebook.com e os links curtos fb.watch. Teste o link numa janela '
                                            'anônima: se o Facebook pedir login, este site também não conseguirá '
                                            'abri-lo. Posts só para amigos ou de um grupo fechado são pulados.'],
                                           ['Um arquivo por vídeo, num lote',
                                            'De cada vídeo público é salvo um arquivo só: o melhor que o Facebook '
                                            'oferece ao público, em HD quando existe. Não são entregues uma cópia '
                                            'SD e outra HD do mesmo vídeo. Fotos públicas são salvas como imagens '
                                            'se você deixar Auto.',
                                            'Abra o <a href="/facebook-downloader/">downloader do Facebook</a> ou '
                                            'a <a href="/">página inicial</a>, cole até 33 links e toque em Baixar '
                                            'uma vez.'],
                                           ['Por que usar uma lista',
                                            'Uma ferramenta de um link só faria você repetir o mesmo gesto em cada '
                                            'post. Aqui você monta a lista uma vez, mistura redes se quiser e '
                                            'recebe um ZIP. As linhas que falham são anotadas; o resto termina.'],
                                           ['Limites e falhas comuns',
                                            'Valem os limites deste site: 33 links e 720p na página gratuita, 100 '
                                            'e 1080p com Premium, cerca de 10 ou 60 minutos, cerca de 120 links '
                                            'por hora, e 500 por mês na conta com login. Uma linha do Facebook '
                                            'costuma falhar porque o post é só para amigos, está num grupo fechado '
                                            'ou pede login. Confira numa janela anônima antes de tentar de novo.'],
                                           ['No telefone e no computador',
                                            'No app use Compartilhar e Copiar link. No computador copie a barra de '
                                            'endereços. Não instale extensão. Mantenha a aba aberta até o ZIP ser '
                                            'salvo.'],
                                           ['Um lote misturado realista',
                                            'Por exemplo: oito vídeos públicos do Facebook, algumas fotos, alguns '
                                            'Reels e um par de vídeos do YouTube. O Auto deixa cada vídeo como um '
                                            'MP4 (o melhor arquivo público) e as fotos como imagens, num ZIP.'],
                                           ['O que você não deve esperar',
                                            'Esta página não entra no Facebook, não abre posts só para amigos ou '
                                            'de um grupo e não devolve um arquivo SD e outro HD do mesmo vídeo. '
                                            'Perfis privados são pulados. Baixe só o que você tem o direito de '
                                            'guardar.'],
                                           ['Se uma linha falha, e o que vai no ZIP',
                                            'Se o post é público e ainda assim falha, espere alguns minutos e '
                                            'tente de novo só esse endereço; o resto já pode estar no primeiro '
                                            'ZIP. O failures.txt lista os endereços que não funcionaram.',
                                            'O ZIP leva um MP4 por vídeo público (o melhor arquivo, HD se existir) '
                                            'e uma imagem por foto pública. Não inclui uma segunda cópia de '
                                            'qualidade menor, nem comentários nem o perfil do autor.',
                                            'Relacionado: <a href="/facebook-downloader/">downloader do '
                                            'Facebook</a>, <a href="/facebook-photo-downloader/">fotos do '
                                            'Facebook</a>, <a href="/troubleshooting/">erros de download</a>, <a '
                                            'href="/limits/">limites</a>.']],
                              'faq': [('Eu recebo SD e HD ao mesmo tempo?',
                                       'Não. Só é salvo o melhor arquivo público, em HD quando o Facebook '
                                       'oferece.'),
                                      ('Posso baixar um vídeo privado?', 'Não. O site não entra no Facebook.'),
                                      ('Posso misturar links do Instagram ou do YouTube?',
                                       'Sim. Lotes misturados são suportados e ainda produzem um ZIP.'),
                                      ('E as fotos do Facebook?',
                                       'Posts de fotos públicos são salvos como imagens se você deixar Auto.')]},
        '/how-to/x/': {'title': 'Como baixar muitos vídeos do X de uma vez',
                       'desc': 'Baixe muitos vídeos e imagens públicos do X (Twitter) de uma vez. Até 33 links, '
                               'outras redes misturadas e um ZIP.',
                       'h1': 'Como baixar muitos vídeos do X de uma vez',
                       'lead': 'Esta página guarda vídeos e imagens públicos do X (Twitter) em lote: até 33 links '
                               'e um ZIP. Valem endereços de x.com e de twitter.com. Você pode misturar TikTok ou '
                               'YouTube na mesma lista. O site não faz login.',
                       'crumb': 'X',
                       'tool': True,
                       'howto': [('Copie cada status público',
                                  'No app, toque em Compartilhar e depois em Copiar link, ou copie o endereço de '
                                  'x.com ou twitter.com.'),
                                 ('Monte a lista',
                                  'Cole até 33 links no downloader do X ou na página inicial. Você pode misturar '
                                  'outras redes.'),
                                 ('Baixe um ZIP',
                                  'Deixe Auto. Toque em Baixar e mantenha a aba aberta até o navegador salvar o '
                                  'ZIP.')],
                       'sections': [['Copiar um post público',
                                     'No app do X, abra o post público, toque em Compartilhar e depois em Copiar '
                                     'link. No computador, copie o endereço do status em x.com ou twitter.com. Os '
                                     'dois domínios valem. Se um navegador sem login não abrir o post, este '
                                     'downloader também não conseguirá.'],
                                    ['Uma lista de posts, um ZIP',
                                     'Abra o <a href="/twitter-downloader/">downloader do X</a> ou a <a '
                                     'href="/">página inicial</a>, adicione até 33 links e toque em Baixar uma '
                                     'vez. Se um post tem várias imagens, cada uma é salva como o próprio arquivo. '
                                     'Um fio ou um perfil não é percorrido inteiro: copie cada status que você '
                                     'quiser.'],
                                    ['Misturar redes e limites',
                                     'Você pode acrescentar TikTok, YouTube ou outras redes no mesmo lote. Valem '
                                     'os limites deste site (33 ou 100 links, 720p ou 1080p, cerca de 10 ou 60 '
                                     'minutos, 500 por mês com login). O Auto deixa os vídeos como MP4 e as fotos '
                                     'como imagens. Audio (MP3) pula as fotos.'],
                                    ['No telefone e no computador',
                                     'No telefone use Compartilhar e Copiar link. No computador copie a barra de '
                                     'endereços. Não é preciso extensão. Mantenha a aba aberta até o ZIP ser '
                                     'salvo; no iPhone, olhe em Arquivos.'],
                                    ['Um lote misturado realista',
                                     'Por exemplo: dez status do X com vídeo ou fotos, alguns TikToks e um par de '
                                     'vídeos do YouTube. O Auto guarda cada arquivo no formato certo, num ZIP.'],
                                    ['O que você não deve esperar',
                                     'Esta página não faz login, não abre contas protegidas e não baixa um perfil '
                                     'ou um fio inteiro a partir de um link só. Baixe só o que você tem o direito '
                                     'de guardar.'],
                                    ['Se uma linha falha, e o que vai no ZIP',
                                     'Uma linha do X costuma falhar porque o post é de uma conta protegida, foi '
                                     'apagado ou pede login. Confira numa janela anônima. O failures.txt lista os '
                                     'endereços que não funcionaram. O ZIP leva os vídeos e as imagens públicos, '
                                     'não os comentários nem o perfil.',
                                     'Relacionado: <a href="/twitter-downloader/">downloader do X</a>, <a '
                                     'href="/twitter-photo-downloader/">fotos do X</a>, <a '
                                     'href="/troubleshooting/">erros de download</a>.']],
                       'faq': [('Links de x.com e de twitter.com valem?',
                                'Sim. Os dois apontam para o mesmo post público e são aceitos.'),
                               ('Posso baixar uma conta protegida?',
                                'Não. O site não faz login, então só são salvos os posts que abrem sem conta.'),
                               ('Posso misturar TikTok ou YouTube no mesmo ZIP?',
                                'Sim. Lotes misturados são suportados e ainda produzem um ZIP.'),
                               ('E se um post tem várias imagens?',
                                'Cada imagem pública é salva como o próprio arquivo, dentro do ZIP.')]},
        '/how-to/pinterest/': {'title': 'Como baixar muitos pins do Pinterest de uma vez',
                               'desc': 'Baixe muitos pins públicos do Pinterest de uma vez: fotos, carrosséis ou '
                                       'vídeos, até 33 links, outras redes e um ZIP.',
                               'h1': 'Como baixar muitos pins do Pinterest de uma vez',
                               'lead': 'Esta página guarda pins públicos do Pinterest em lote: uma imagem, os '
                                       'slides de um carrossel ou um vídeo, até 33 links e um ZIP. Um link de '
                                       'board ou de perfil não baixa todos os pins. Você pode misturar Flickr ou '
                                       'Imgur na mesma lista.',
                               'crumb': 'Pinterest',
                               'tool': True,
                               'howto': [('Copie cada link do pin',
                                          'Abra o pin público e copie o endereço, não o link do board ou do '
                                          'perfil.'),
                                         ('Adicione até 33 links',
                                          'Cole-os no downloader do Pinterest ou na página inicial. Você pode '
                                          'misturar outras redes.'),
                                         ('Baixe um ZIP',
                                          'Deixe Auto. Toque em Baixar e mantenha a aba aberta até o navegador '
                                          'salvar o ZIP.')],
                               'sections': [['Copiar um pin público',
                                             'Abra o pin e copie o link dessa página. Um board, um perfil ou uma '
                                             'busca não é percorrido: copie cada pin que você quiser, até 33 na '
                                             'página gratuita. Se o Pinterest pedir login para ver o pin, este '
                                             'site também não o abrirá.'],
                                            ['Muitos pins num trabalho',
                                             'Abra o <a href="/pinterest-downloader/">downloader do Pinterest</a> '
                                             'ou a <a href="/">página inicial</a>, cole a lista e toque em Baixar '
                                             'uma vez. Um pin de foto é salvo como imagem, um carrossel como um '
                                             'arquivo por slide e um pin de vídeo como MP4 se você deixar Auto.'],
                                            ['Limites e direitos',
                                             'Valem os limites deste site. Um pin público continua sendo do autor: '
                                             '“público” não é permissão para republicá-lo. Baixe só o que você tem '
                                             'o direito de guardar. Veja também os <a href="/terms/">termos</a>.'],
                                            ['No telefone e no computador',
                                             'No app, abra o pin e use Compartilhar ou copie o link. No computador '
                                             'copie a barra de endereços de pinterest.com. Mantenha a aba aberta '
                                             'até o ZIP ser salvo.'],
                                            ['Um lote misturado realista',
                                             'Por exemplo: doze pins de foto, alguns pins de vídeo, três fotos do '
                                             'Flickr e um par de imagens do Imgur. O Auto deixa cada arquivo no '
                                             'seu tipo, num ZIP.'],
                                            ['O que você não deve esperar',
                                             'Esta página não faz login, não baixa um board inteiro com um link só '
                                             'e não lhe dá direitos de reutilização que você ainda não tenha.'],
                                            ['Se uma linha falha, e o que vai no ZIP',
                                             'Um pin costuma ser pulado porque é privado, foi apagado ou o link '
                                             'era de um board em vez de um pin. Divida o board num link por pin. O '
                                             'failures.txt lista o que não funcionou. O ZIP leva os arquivos dos '
                                             'pins públicos, não o board inteiro.',
                                             'Relacionado: <a href="/pinterest-downloader/">downloader do '
                                             'Pinterest</a>, <a href="/pinterest-video-downloader/">vídeos do '
                                             'Pinterest</a>, <a href="/troubleshooting/">erros de download</a>.']],
                               'faq': [('Posso baixar um board inteiro com um link?',
                                        'Não. Adicione o link de cada pin público, até 33 na página gratuita.'),
                                       ('Pins de vídeo são suportados?',
                                        'Sim. São salvos como MP4 se você deixar Auto, ou como MP3 se escolher '
                                        'Audio.'),
                                       ('Posso misturar links do Flickr ou do Imgur?',
                                        'Sim. Deixe Auto para que as fotos continuem imagens e os vídeos, MP4.'),
                                       ('Por que um pin foi pulado?',
                                        'Pode ser privado, ter sido apagado ou ser um link de board. Leia essa '
                                        'linha e o failures.txt.')]},
        '/how-to/reddit/': {'title': 'Como baixar muitos vídeos do Reddit de uma vez',
                            'desc': 'Baixe muitos vídeos, imagens e galerias públicos do Reddit de uma vez, sem '
                                    'login, até 33 links e um ZIP.',
                            'h1': 'Como baixar muitos vídeos do Reddit de uma vez',
                            'lead': 'Esta página guarda vídeos, imagens e galerias públicos do Reddit em lote, sem '
                                    'fazer login: até 33 links e um ZIP. Posts só de texto não têm arquivo. Você '
                                    'pode misturar YouTube ou Imgur na mesma lista.',
                            'crumb': 'Reddit',
                            'tool': True,
                            'howto': [('Copie cada post público',
                                       'Abra o post público e copie o endereço de reddit.com (ou o link curto que '
                                       'o Reddit mostrar).'),
                                      ('Monte a lista',
                                       'Cole até 33 links no downloader do Reddit ou na página inicial. Você pode '
                                       'misturar outras redes.'),
                                      ('Baixe um ZIP',
                                       'Deixe Auto. Toque em Baixar e mantenha a aba aberta até o navegador salvar '
                                       'o ZIP.')],
                            'sections': [['Copiar um post público',
                                          'Abra o post e copie o link. Valem endereços de reddit.com e, quando '
                                          'apontam para um post público, os links de vídeo v.redd.it. Um subreddit '
                                          'ou a página inicial não é um arquivo: copie cada post que você quiser. '
                                          'Não é preciso uma conta do Reddit.'],
                                         ['Vídeos, galerias e uma lista',
                                          'Abra o <a href="/reddit-downloader/">downloader do Reddit</a> ou a <a '
                                          'href="/">página inicial</a>, cole até 33 links e toque em Baixar uma '
                                          'vez. Um vídeo é salvo como MP4, uma imagem como foto e uma galeria como '
                                          'um arquivo por item, se você deixar Auto. Um post só de texto não gera '
                                          'arquivo e essa linha vai para o failures.txt.'],
                                         ['Limites e falhas',
                                          'Valem os limites deste site. Uma linha costuma falhar porque o post é '
                                          'de um subreddit privado, foi apagado, é só texto ou o Reddit pede '
                                          'login. Confira numa janela anônima. O resto do lote termina.'],
                                         ['No telefone e no computador',
                                          'No app, use Compartilhar e Copiar link. No computador copie a barra de '
                                          'endereços. Mantenha a aba aberta até o ZIP ser salvo.'],
                                         ['Um lote misturado realista',
                                          'Por exemplo: dez vídeos do Reddit, um par de galerias, alguns vídeos do '
                                          'YouTube e três imagens do Imgur. O Auto deixa cada tipo no lugar, num '
                                          'ZIP.'],
                                         ['O que você não deve esperar',
                                          'Esta página não entra no Reddit, não percorre um subreddit inteiro e '
                                          'não guarda os comentários. Baixe só o que você tem o direito de '
                                          'guardar.'],
                                         ['Se uma linha falha, e o que vai no ZIP',
                                          'Tente de novo só os endereços do failures.txt. O ZIP leva os vídeos, as '
                                          'imagens e os slides de galeria públicos, não o fio de comentários.',
                                          'Relacionado: <a href="/reddit-downloader/">downloader do Reddit</a>, <a '
                                          'href="/reddit-image-downloader/">imagens do Reddit</a>, <a '
                                          'href="/troubleshooting/">erros de download</a>.']],
                            'faq': [('Preciso de uma conta do Reddit?',
                                     'Não. Só são salvos os posts que abrem sem login.'),
                                    ('E um post de galeria?',
                                     'Cada imagem ou vídeo da galeria pública é salvo como o próprio arquivo.'),
                                    ('Posso misturar links do YouTube ou do Imgur?',
                                     'Sim. Deixe Auto para que cada tipo de arquivo se conserve bem, num ZIP.'),
                                    ('E se o post for só de texto?',
                                     'Não há arquivo para guardar. Essa linha vai para o failures.txt e o resto '
                                     'termina.')]},
        '/how-to/vimeo/': {'title': 'Como baixar muitos vídeos do Vimeo de uma vez',
                           'desc': 'Baixe muitos vídeos públicos do Vimeo de uma vez, em MP4 ou MP3. Até 33 links, '
                                   'outras redes misturadas e um ZIP.',
                           'h1': 'Como baixar muitos vídeos do Vimeo de uma vez',
                           'lead': 'Esta página guarda vídeos públicos do Vimeo em lote, em MP4 ou MP3: até 33 '
                                   'links e um ZIP. Vídeos privados ou com senha são pulados, porque o site não '
                                   'faz login. Você pode misturar YouTube na mesma lista.',
                           'crumb': 'Vimeo',
                           'tool': True,
                           'howto': [('Copie cada link público do Vimeo',
                                      'Abra o vídeo público e copie o endereço de vimeo.com.'),
                                     ('Adicione até 33 links',
                                      'Cole-os no downloader do Vimeo ou na página inicial. Você pode misturar '
                                      'outras redes.'),
                                     ('Baixe um ZIP',
                                      'Escolha Auto, MP4 ou MP3. Toque em Baixar e mantenha a aba aberta.')],
                           'sections': [['Copiar um link público do Vimeo',
                                         'Abra o vídeo em vimeo.com e copie a barra de endereços. Se o Vimeo pedir '
                                         'login ou uma senha, este site não conseguirá abri-lo. Um canal ou um '
                                         'showreel não é percorrido: copie cada vídeo que você quiser.'],
                                        ['Uma lista de vídeos do Vimeo, e listas misturadas',
                                         'Abra o <a href="/vimeo-downloader/">downloader do Vimeo</a> ou a <a '
                                         'href="/">página inicial</a>, cole até 33 links e toque em Baixar uma '
                                         'vez. Auto ou Vídeo (MP4) guarda a imagem; Audio (MP3) deixa só o som a '
                                         '192 kbps. Você pode acrescentar YouTube ou outras redes no mesmo ZIP. '
                                         'Esta página não exporta uma imagem fixa de um vídeo do Vimeo.'],
                                        ['Limites',
                                         'Valem os limites deste site: 33 ou 100 links, 720p ou 1080p, cerca de 10 '
                                         'ou 60 minutos, 500 por mês com login. A qualidade é a do arquivo público '
                                         'que o Vimeo oferece sem login. O Premium não inventa uma resolução que '
                                         'essa página não mostre.'],
                                        ['No telefone e no computador',
                                         'Copie o link do vídeo público e cole aqui. Não é preciso extensão. '
                                         'Mantenha a aba aberta até o navegador salvar o ZIP.'],
                                        ['Um lote misturado realista',
                                         'Por exemplo: seis vídeos públicos do Vimeo e alguns links do YouTube '
                                         'para qualidade maior na mesma pasta. O Auto guarda os dois como MP4 num '
                                         'ZIP.'],
                                        ['O que você não deve esperar',
                                         'Esta página não abre vídeos privados nem protegidos por senha e não '
                                         'entra no Vimeo. Baixe só o que você tem o direito de guardar.'],
                                        ['Se uma linha falha, e o que vai no ZIP',
                                         'Uma linha do Vimeo costuma falhar porque o vídeo é privado, tem senha ou '
                                         'foi tirado do ar. O failures.txt lista esses endereços. O ZIP leva os '
                                         'MP4 (ou MP3) públicos, não os comentários nem a página do canal.',
                                         'Relacionado: <a href="/vimeo-downloader/">downloader do Vimeo</a>, <a '
                                         'href="/vimeo-to-mp3/">Vimeo para MP3</a>, <a '
                                         'href="/troubleshooting/">erros de download</a>.']],
                           'faq': [('Posso baixar um Vimeo privado ou com senha?',
                                    'Não. O site não faz login e não pede senhas.'),
                                   ('Posso misturar links do YouTube?',
                                    'Sim. Lotes misturados são suportados e ainda produzem um ZIP.'),
                                   ('Há exportação de imagem fixa?',
                                    'Não. Esta página guarda o vídeo como MP4 ou só o som como MP3.'),
                                   ('Que qualidade eu obtenho?',
                                    'A do arquivo público que o Vimeo oferece sem login, até 720p na página '
                                    'gratuita ou 1080p com Premium.')]},
        '/how-to/dailymotion/': {'title': 'Como baixar muitos vídeos do Dailymotion de uma vez',
                                 'desc': 'Baixe muitos vídeos públicos do Dailymotion de uma vez. Até 33 links e '
                                         'um ZIP. Sem login, a qualidade costuma ser 288p.',
                                 'h1': 'Como baixar muitos vídeos do Dailymotion de uma vez',
                                 'lead': 'Esta página guarda vídeos públicos do Dailymotion em lote: até 33 links '
                                         'e um ZIP. Sem login, o arquivo público costuma ser 288p. O Premium não '
                                         'sobe essa qualidade de origem. Você pode misturar YouTube no mesmo lote '
                                         'se quiser arquivos mais nítidos junto desses clipes.',
                                 'crumb': 'Dailymotion',
                                 'tool': True,
                                 'howto': [('Copie cada link público',
                                            'Abra o vídeo público e copie o endereço de dailymotion.com ou o link '
                                            'curto dai.ly.'),
                                           ('Monte a lista',
                                            'Cole até 33 links no downloader do Dailymotion ou na página inicial. '
                                            'Você pode misturar outras redes.'),
                                           ('Baixe um ZIP',
                                            'Toque em Baixar e mantenha a aba aberta até o navegador salvar o '
                                            'ZIP.')],
                                 'sections': [['Copiar um link público do Dailymotion',
                                               'Abra o vídeo e copie a barra de endereços. Também valem os links '
                                               'curtos dai.ly quando apontam para um vídeo público. Se o '
                                               'Dailymotion pedir login, este site também não o abrirá.'],
                                              ['Download em lote, com uma nota honesta sobre a qualidade',
                                               'Abra o <a href="/dailymotion-downloader/">downloader do '
                                               'Dailymotion</a> ou a <a href="/">página inicial</a>, cole a lista '
                                               'e toque em Baixar uma vez. O arquivo público, sem login no '
                                               'Dailymotion, costuma ser só 288p. Isso é um limite dessa rede, não '
                                               'um ajuste que falte no Premium. Se você precisa de mais nitidez, '
                                               'acrescente no mesmo ZIP links do YouTube ou de outras redes que '
                                               'ofereçam 720p ou 1080p; esses arquivos não deixam o clipe do '
                                               'Dailymotion mais nítido.'],
                                              ['Limites e falhas',
                                               'Valem os limites deste site no número de links e na duração. Uma '
                                               'linha costuma falhar porque o vídeo foi tirado do ar, é privado ou '
                                               'o Dailymotion limita o pedido. Tente de novo só esse endereço. O '
                                               'resto termina.'],
                                              ['No telefone e no computador',
                                               'Copie o link público e cole aqui. Não é preciso extensão. Mantenha '
                                               'a aba aberta até o ZIP ser salvo.'],
                                              ['Um lote misturado realista',
                                               'Por exemplo: cinco clipes do Dailymotion que você aceita em 288p e '
                                               'dez vídeos do YouTube em 720p, num único ZIP, para não repetir o '
                                               'download um a um.'],
                                              ['O que você não deve esperar',
                                               'Esta página não entra no Dailymotion e não transforma um arquivo '
                                               'de 288p em 720p ou 1080p. O Premium não inventa uma qualidade de '
                                               'origem que essa rede não ofereça ao público.'],
                                              ['Quando pular o Dailymotion',
                                               'Se você precisa de um arquivo nítido e o Dailymotion só oferece '
                                               '288p sem login, use outra fonte pública do mesmo conteúdo quando '
                                               'existir, ou aceite essa resolução. Misturar redes no lote não muda '
                                               'o arquivo do Dailymotion; só acrescenta os outros links ao mesmo '
                                               'ZIP.'],
                                              ['Se uma linha falha, e o que vai no ZIP',
                                               'O failures.txt lista os endereços que não funcionaram. O ZIP leva '
                                               'os MP4 públicos (muitas vezes em 288p) das linhas que terminaram.',
                                               'Relacionado: <a href="/dailymotion-downloader/">downloader do '
                                               'Dailymotion</a>, <a href="/limits/">limites</a>, <a '
                                               'href="/troubleshooting/">erros de download</a>.']],
                                 'faq': [('Por que o arquivo é 288p?',
                                          'Sem login no Dailymotion, o arquivo público costuma ser 288p. É um '
                                          'limite dessa rede.'),
                                         ('O Premium corrige a qualidade do Dailymotion?',
                                          'Não. O Premium não inventa uma resolução mais nítida se o Dailymotion '
                                          'não a oferece ao público.'),
                                         ('Posso misturar links do YouTube para mais qualidade?',
                                          'Sim, no mesmo ZIP. Os vídeos do YouTube podem ir em 720p ou 1080p; isso '
                                          'não melhora o arquivo do Dailymotion.'),
                                         ('Os links curtos dai.ly são suportados?',
                                          'Sim, quando apontam para um vídeo público.')]},
        '/how-to/wikimedia/': {'title': 'Como baixar muitos arquivos do Wikimedia de uma vez',
                               'desc': 'Baixe muitos arquivos públicos do Wikimedia Commons ou da Wikipedia de uma '
                                       'vez. Só o arquivo atual, até 33 links e um ZIP.',
                               'h1': 'Como baixar muitos arquivos do Wikimedia de uma vez',
                               'lead': 'Esta página guarda o arquivo atual de páginas de arquivo públicas do '
                                       'Wikimedia Commons ou da Wikipedia, não as revisões antigas: até 33 links e '
                                       'um ZIP. Você pode misturar YouTube ou Imgur na mesma lista. Respeite a '
                                       'licença de cada arquivo.',
                               'crumb': 'Wikimedia',
                               'tool': True,
                               'howto': [('Copie cada página de arquivo',
                                          'Abra a página do arquivo (por exemplo File: no Commons) e copie esse '
                                          'link, não uma miniatura solta nem um endereço /archive/.'),
                                         ('Adicione até 33 links',
                                          'Cole-os no downloader do Wikimedia ou na página inicial. Você pode '
                                          'misturar outras redes.'),
                                         ('Baixe um ZIP', 'Deixe Auto. Toque em Baixar e mantenha a aba aberta.')],
                               'sections': [['Copie a página do arquivo, não uma revisão antiga',
                                             'Copie a página que descreve o arquivo, por exemplo no Commons ou na '
                                             'Wikipedia. Um link direto para o arquivo atual pode valer; um '
                                             'endereço /archive/ de uma revisão antiga é ignorado. O link de um '
                                             'artigo, e não o de um arquivo, não é um download de arquivo. Só a '
                                             'versão atual é salva, não o histórico.'],
                                            ['Download em lote e licenças',
                                             'Abra o <a href="/wikimedia-downloader/">downloader do Wikimedia</a> '
                                             'ou a <a href="/">página inicial</a>, cole até 33 links e toque em '
                                             'Baixar uma vez. Muitos arquivos do Commons têm licença livre, mas '
                                             'você continua responsável por usá-los só como essa licença permite. '
                                             'Veja os <a href="/terms/">termos</a>.'],
                                            ['Limites',
                                             'Valem os limites deste site. Uma categoria, uma galeria ou um artigo '
                                             'não é percorrido: copie cada página de arquivo que você quiser.'],
                                            ['No telefone e no computador',
                                             'Abra a página do arquivo e copie a barra de endereços. Mantenha a '
                                             'aba aberta até o ZIP ser salvo.'],
                                            ['Um lote misturado realista',
                                             'Por exemplo: dez páginas de arquivo do Commons, três da Wikipedia e '
                                             'um par de vídeos do YouTube ou imagens do Imgur, num ZIP, com Auto.'],
                                            ['O que você não deve esperar',
                                             'Esta página não empacota todas as revisões antigas, não baixa um '
                                             'artigo inteiro e não percorre uma categoria. Só devolve o arquivo '
                                             'atual de cada link de arquivo.'],
                                            ['A licença na prática',
                                             '“Público” ou “no Commons” não significa que você possa republicar o '
                                             'arquivo sem olhar a licença. Leia a página do arquivo e conserve a '
                                             'atribuição quando for preciso. Você responde pelo uso.'],
                                            ['Se uma linha falha, e o que vai no ZIP',
                                             'Uma linha costuma falhar porque o link era um artigo, uma revisão de '
                                             'arquivo ou uma página que já não existe. O failures.txt lista esses '
                                             'endereços. O ZIP leva só os arquivos atuais que funcionaram.',
                                             'Relacionado: <a href="/wikimedia-downloader/">downloader do '
                                             'Wikimedia</a>, <a href="/bulk-download-guide/">guia em lote</a>, <a '
                                             'href="/terms/">termos</a>.']],
                               'faq': [('As subidas anteriores entram?',
                                        'Não. Só é salvo o arquivo atual, não as versões antigas do histórico.'),
                                       ('Posso baixar uma categoria ou um artigo inteiro?',
                                        'Não. Cole links para páginas de arquivo (imagem ou vídeo), não para '
                                        'artigos nem categorias.'),
                                       ('Posso misturar links do YouTube ou do Imgur?',
                                        'Sim. Lotes misturados são suportados e ainda produzem um ZIP.'),
                                       ('Quem responde pela licença?',
                                        'Você. Muitos arquivos do Commons têm licença livre, mas devem ser usados '
                                        'só como essa licença permite.')]},
        '/how-to/imgur/': {'title': 'Como baixar muitos arquivos do Imgur de uma vez',
                           'desc': 'Baixe muitas imagens, álbuns e vídeos públicos do Imgur de uma vez. Até 33 '
                                   'links, outras redes misturadas e um ZIP.',
                           'h1': 'Como baixar muitos arquivos do Imgur de uma vez',
                           'lead': 'Esta página guarda imagens, álbuns e vídeos públicos do Imgur em lote: até 33 '
                                   'links e um ZIP. Um álbum vira um arquivo por imagem. Não é preciso uma conta '
                                   'do Imgur. Você pode misturar YouTube ou Flickr na mesma lista.',
                           'crumb': 'Imgur',
                           'tool': True,
                           'howto': [('Copie cada link público do Imgur',
                                      'Abra a imagem, o álbum ou o vídeo públicos e copie o endereço.'),
                                     ('Monte a lista',
                                      'Cole até 33 links no downloader do Imgur ou na página inicial. Você pode '
                                      'misturar outras redes.'),
                                     ('Baixe um ZIP', 'Deixe Auto. Toque em Baixar e mantenha a aba aberta.')],
                           'sections': [['Copiar um link público do Imgur',
                                         'Abra a imagem, o álbum ou o vídeo e copie a barra de endereços, ou use '
                                         'Compartilhar se o Imgur mostrar. Imagens privadas ou não publicadas não '
                                         'podem ser abertas, porque este site não faz login.'],
                                        ['Uma lista de links do Imgur, e listas misturadas',
                                         'Abra o <a href="/imgur-downloader/">downloader do Imgur</a> ou a <a '
                                         'href="/">página inicial</a>, cole até 33 links e toque em Baixar uma '
                                         'vez. Um álbum público é salvo como um arquivo por imagem, na ordem. Um '
                                         'vídeo que o Imgur mostra sem login é salvo como MP4. Você pode '
                                         'acrescentar YouTube ou Flickr no mesmo ZIP.'],
                                        ['Limites e direitos',
                                         'Valem os limites deste site. Se o Imgur limitar o pedido, essa linha '
                                         'mostra o motivo; espere alguns minutos e tente de novo só esse link. '
                                         'Baixe só os arquivos que você criou ou tem o direito de guardar.'],
                                        ['No telefone e no computador',
                                         'Copie o link público e cole aqui. Não é preciso extensão. Mantenha a aba '
                                         'aberta até o ZIP ser salvo.'],
                                        ['Um lote misturado realista',
                                         'Por exemplo: um álbum do Imgur, algumas imagens soltas, três fotos do '
                                         'Flickr e um vídeo do YouTube. O Auto deixa as fotos como imagens e o '
                                         'vídeo como MP4, num ZIP.'],
                                        ['O que você não deve esperar',
                                         'Esta página não faz login e não abre imagens não publicadas. Um link de '
                                         'álbum percorre as imagens públicas desse álbum, uma por arquivo, mas não '
                                         'transforma uma conta inteira numa lista.'],
                                        ['Se uma linha falha, e o que vai no ZIP',
                                         'Se o Imgur devolver um erro, leia essa linha e o failures.txt, espere um '
                                         'pouco e tente de novo só esse link. O ZIP leva as imagens e os vídeos '
                                         'públicos que funcionaram.',
                                         'Relacionado: <a href="/imgur-downloader/">downloader do Imgur</a>, <a '
                                         'href="/flickr-downloader/">Flickr</a>, <a href="/troubleshooting/">erros '
                                         'de download</a>.']],
                           'faq': [('Um link de álbum traz todas as imagens?',
                                    'Sim, as imagens públicas do álbum são salvas como um arquivo cada uma, na '
                                    'ordem.'),
                                   ('O que faço se o Imgur devolver um erro?',
                                    'Essa linha vai para o failures.txt. Espere alguns minutos e tente de novo só '
                                    'esse link. O resto do lote termina.'),
                                   ('Posso misturar links do YouTube ou do Flickr?',
                                    'Sim. Deixe Auto para que as fotos continuem imagens e os vídeos, MP4.'),
                                   ('Preciso de uma conta do Imgur?',
                                    'Não. Só são salvas as páginas públicas que abrem sem login.')]},
        '/how-to/flickr/': {'title': 'Como baixar muitas fotos do Flickr de uma vez',
                            'desc': 'Baixe muitas fotos públicas do Flickr de uma vez. Até 33 links, inclusive '
                                    'flic.kr, outras redes misturadas e um ZIP.',
                            'h1': 'Como baixar muitas fotos do Flickr de uma vez',
                            'lead': 'Esta página guarda fotos públicas do Flickr em lote: até 33 links, inclusive '
                                    'os curtos flic.kr, e um ZIP. Um álbum ou um photostream não é baixado com um '
                                    'link só. Você pode misturar Instagram ou YouTube na mesma lista. O site não '
                                    'faz login.',
                            'crumb': 'Flickr',
                            'tool': True,
                            'howto': [('Copie cada foto pública',
                                       'Abra a página da foto e copie o link, inclusive se for um flic.kr curto.'),
                                      ('Adicione até 33 links',
                                       'Cole-os no downloader do Flickr ou na página inicial. Você pode misturar '
                                       'outras redes.'),
                                      ('Baixe um ZIP', 'Deixe Auto. Toque em Baixar e mantenha a aba aberta.')],
                            'sections': [['Copiar uma foto pública',
                                          'Abra a foto e copie a barra de endereços. Os links curtos flic.kr valem '
                                          'quando apontam para uma foto pública. Um photostream, um álbum ou um '
                                          'perfil não é percorrido: copie cada foto que você quiser.'],
                                         ['Uma lista de fotos, e listas misturadas',
                                          'Abra o <a href="/flickr-downloader/">downloader do Flickr</a> ou a <a '
                                          'href="/">página inicial</a>, cole até 33 links e toque em Baixar uma '
                                          'vez. O Auto guarda a imagem que o Flickr mostra a um visitante sem '
                                          'login. Você pode acrescentar Instagram ou YouTube no mesmo ZIP; o Auto '
                                          'deixa as fotos como imagens e os vídeos como MP4.'],
                                         ['Limites e direitos',
                                          'Valem os limites deste site. As fotos são salvas no tamanho público que '
                                          'o Flickr oferece sem login. O Premium não inventa um original maior se '
                                          'o Flickr não o mostrou. Uma foto pública continua sendo do autor: '
                                          '“pública” não é permissão para republicá-la. Veja os <a '
                                          'href="/terms/">termos</a>.'],
                                         ['No telefone e no computador',
                                          'Copie o link da foto pública, inclusive um flic.kr, e cole aqui. '
                                          'Mantenha a aba aberta até o ZIP ser salvo.'],
                                         ['Um lote misturado realista',
                                          'Por exemplo: quinze fotos do Flickr, algumas imagens do Instagram e um '
                                          'par de vídeos do YouTube. O Auto deixa cada tipo no lugar, num ZIP.'],
                                         ['O que você não deve esperar',
                                          'Esta página não faz login, não expande um photostream ou um álbum a '
                                          'partir de uma URL só e não lhe dá direitos de reutilização que você '
                                          'ainda não tenha. Baixe só as fotos que você tem o direito de guardar.'],
                                         ['Se uma linha falha, e o que vai no ZIP',
                                          'Uma linha do Flickr costuma falhar porque a foto é privada, só para '
                                          'amigos, foi apagada, ou porque o endereço era um photostream ou um '
                                          'álbum. Divida o álbum num link de foto pública por imagem. O '
                                          'failures.txt lista o que não funcionou. O ZIP leva as fotos públicas '
                                          'que foram salvas, não uma miniatura do fluxo.',
                                          'Relacionado: <a href="/flickr-downloader/">downloader do Flickr</a>, <a '
                                          'href="/imgur-downloader/">Imgur</a>, <a '
                                          'href="/wikimedia-downloader/">Wikimedia</a>, <a '
                                          'href="/terms/">termos</a>.']],
                            'faq': [('Um link de álbum baixa todas as fotos?',
                                     'Não. Adicione o link de cada foto pública, até 33 na página gratuita.'),
                                    ('Os links curtos flic.kr valem?',
                                     'Sim, quando apontam para uma foto pública.'),
                                    ('Posso misturar links do Instagram ou do YouTube?',
                                     'Sim. Deixe Auto para que as fotos continuem imagens e os vídeos, MP4.'),
                                    ('Preciso de uma conta do Flickr?',
                                     'Não. Só são salvas as fotos que abrem sem login.')]}},
 'fr': {'/how-to/youtube/': {'title': 'Comment télécharger plusieurs vidéos YouTube à la fois',
                             'desc': 'Téléchargez plusieurs vidéos ou Shorts YouTube publics à la fois. Collez '
                                     'jusqu’à 33 liens, mélangez d’autres réseaux et enregistrez un ZIP.',
                             'h1': 'Comment télécharger plusieurs vidéos YouTube à la fois',
                             'lead': 'Cette page est un téléchargeur YouTube par lots : vous collez une liste de '
                                     'vidéos ou de Shorts publics, jusqu’à 33 liens, et enregistrez un ZIP. Vous '
                                     'pouvez aussi ajouter Instagram, TikTok ou d’autres réseaux au même travail. '
                                     'Ce n’est pas un convertisseur à un lien, ni une page réservée à TikTok.',
                             'crumb': 'YouTube',
                             'tool': True,
                             'howto': [('Copiez chaque lien YouTube',
                                        'Copiez une adresse watch, youtu.be ou Shorts pour chaque vidéo publique. '
                                        'Un lien de playlist n’enregistre que cette vidéo.'),
                                       ('Constituez la liste',
                                        'Collez jusqu’à 33 liens dans le téléchargeur YouTube ou sur la page '
                                        'd’accueil. Vous pouvez mélanger d’autres réseaux pris en charge.'),
                                       ('Téléchargez un ZIP',
                                        'Choisissez Auto, MP4 ou MP3. Appuyez sur Télécharger et laissez l’onglet '
                                        'ouvert jusqu’à ce que le navigateur enregistre le ZIP.')],
                             'sections': [['Quels liens YouTube vous pouvez coller',
                                           'Copiez le lien d’une vidéo publique. Fonctionnent '
                                           'youtube.com/watch?v=…, la forme courte youtu.be/… et '
                                           'youtube.com/shorts/…. Vous pouvez mélanger des vidéos horizontales et '
                                           'des Shorts verticaux dans la même liste. Un lien d’intégration '
                                           'youtube-nocookie.com qui pointe encore vers une vidéo publique est '
                                           'aussi accepté.',
                                           'Un lien qui ouvre une playlist, une chaîne ou la page d’accueil '
                                           'YouTube n’est pas un fichier unique. Si l’adresse est une vidéo dans '
                                           'une playlist (elle a encore un identifiant watch?v=), seule cette '
                                           'vidéo est enregistrée, pas le reste. Pour en télécharger plusieurs, '
                                           'copiez chaque lien et ajoutez-le sur sa ligne, jusqu’à 33 sur la page '
                                           'gratuite.',
                                           'Ce site ne se connecte jamais à Google. Les vidéos privées, réservées '
                                           'aux membres, les films achetés et celles qui demandent de « se '
                                           'connecter pour confirmer votre âge » ne peuvent pas être enregistrées. '
                                           'Un direct qui n’est pas terminé, ou une vidéo retirée par l’auteur, '
                                           'échoue seulement sur cette ligne.'],
                                          ['Constituez une liste plutôt que de répéter un téléchargement',
                                           'Ouvrez le <a href="/youtube-downloader/">téléchargeur YouTube</a> ou '
                                           'la <a href="/">page d’accueil</a>. Collez le premier lien dans le '
                                           'premier champ. Appuyez sur Ajouter un lien pour chaque adresse de '
                                           'plus, ou collez un bloc dans un champ : ils se séparent tout seuls en '
                                           'lignes. La page gratuite accepte 33 lignes dans un lot. Puis appuyez '
                                           'une fois sur Télécharger et laissez l’onglet ouvert jusqu’à ce que le '
                                           'navigateur enregistre un ZIP.',
                                           'C’est le principe d’un téléchargeur par lots. Une page typique « '
                                           'YouTube vers MP4 » prend une adresse, vous remet un fichier et vous '
                                           'demande de recommencer. Si vous avez un dossier de cours, une série de '
                                           'Shorts ou un mélange YouTube et TikTok, la liste de ce site est le '
                                           'chemin le plus court.'],
                                          ['Qualité, durée et Shorts',
                                           'Sur la page gratuite, la vidéo s’arrête à 720p. Le plafond porte sur '
                                           'le petit côté, donc une vidéo horizontale peut faire 1280×720 et un '
                                           'Short vertical 720×1280. Premium permet jusqu’en 1080p. Le site '
                                           'préfère des MP4 ordinaires lorsque YouTube les propose.',
                                           'Un téléchargement gratuit s’arrête vers 10 minutes (600 secondes). '
                                           'Premium permet environ 60 minutes. Une vidéo plus longue est refusée '
                                           'sur cette ligne ; le reste de la liste se termine quand même. Depuis '
                                           'une adresse, vous pouvez lancer environ 120 liens par heure. Premium '
                                           'avec connexion (et le plafond mensuel avec connexion en général) '
                                           'inclut 500 liens par mois civil, comptés en UTC. Après ce plafond, les '
                                           'téléchargements continuent aux limites gratuites jusqu’au changement '
                                           'de mois.',
                                           'Choisissez Auto ou Vidéo (MP4) pour garder l’image. Choisissez Audio '
                                           '(MP3) pour ne garder que le son, à 192 kbps ; voir <a '
                                           'href="/youtube-to-mp3/">YouTube vers MP3</a>. Auto est le bon choix si '
                                           'la même liste contient aussi des photos Instagram ou d’autres images, '
                                           'car le mode MP3 ignore les photos.'],
                                          ['Mélanger YouTube avec d’autres réseaux',
                                           'Vous pouvez mettre des liens YouTube dans le même lot que des Reels '
                                           'Instagram, des vidéos TikTok, Facebook, des posts X, des extraits '
                                           'Reddit, Vimeo, Dailymotion ou des images Imgur, Flickr ou Wikimedia. '
                                           'Auto laisse chaque élément dans un format raisonnable : YouTube en '
                                           'MP4, les photos en images. Un ZIP arrive toujours dans le navigateur. '
                                           'Ce ZIP multi-réseaux est la principale différence avec un outil '
                                           'réservé à YouTube ou à TikTok.'],
                                          ['Quand une ligne YouTube échoue',
                                           'Lisez le message de cette ligne. Il est aussi copié dans failures.txt, '
                                           'à l’intérieur du ZIP. Cas fréquents : la vidéo est privée ou à '
                                           'restriction d’âge ; elle dépasse votre formule ; YouTube demande de '
                                           'confirmer que vous n’êtes pas un robot (attendez et réessayez ce lien) '
                                           '; ou rien de public n’a été trouvé (réessayez une fois : un court '
                                           'incident peut arriver). Une ligne en échec n’annule pas les autres '
                                           'liens.',
                                           'Voir aussi : <a href="/youtube-downloader/">téléchargeur YouTube</a>, '
                                           '<a href="/youtube-shorts-downloader/">Shorts</a>, <a '
                                           'href="/troubleshooting/">erreurs de téléchargement</a>, <a '
                                           'href="/limits/">limites</a>.']],
                             'faq': [('Un lien de playlist télécharge-t-il toutes les vidéos ?',
                                      'Non. Si le lien est une vidéo dans une playlist, seule cette vidéo est '
                                      'enregistrée. Copiez chaque vidéo voulue, jusqu’à 33 sur la page gratuite.'),
                                     ('Les Shorts sont-ils enregistrés en 720p ?',
                                      'Oui, jusqu’à 720×1280 sur la page gratuite, car le plafond porte sur le '
                                      'petit côté. Premium permet jusqu’en 1080p.'),
                                     ('Puis-je mélanger des liens TikTok ou Instagram avec YouTube ?',
                                      'Oui. Un lot mélangé produit toujours un seul ZIP.'),
                                     ('Pourquoi une vidéo a-t-elle échoué et pas les autres ?',
                                      'Chaque lien est traité à part. Lisez cette ligne et failures.txt. Les '
                                      'causes habituelles sont une vidéo privée, à restriction d’âge ou plus '
                                      'longue que la formule.')]},
        '/how-to/instagram/': {'title': 'Comment télécharger plusieurs vidéos Instagram à la fois',
                               'desc': 'Téléchargez plusieurs Reels, publications et carrousels Instagram publics '
                                       'à la fois. Jusqu’à 33 liens, d’autres réseaux et un ZIP.',
                               'h1': 'Comment télécharger plusieurs vidéos Instagram à la fois',
                               'lead': 'Cette page enregistre des Reels, des vidéos, des photos et des carrousels '
                                       'Instagram publics par lots : jusqu’à 33 liens et un ZIP. Vous pouvez '
                                       'mélanger YouTube, TikTok ou d’autres réseaux dans la même liste. Le site '
                                       'ne se connecte pas, donc il ne télécharge ni Stories, ni Highlights, ni '
                                       'comptes privés.',
                               'crumb': 'Instagram',
                               'tool': True,
                               'howto': [('Copiez chaque publication publique',
                                          'Dans Instagram, ouvrez le post, appuyez sur l’avion ou les trois '
                                          'points, puis Copier le lien. Un lien court convient aussi.'),
                                         ('Ajoutez jusqu’à 33 liens',
                                          'Collez-les dans le téléchargeur Instagram ou sur la page d’accueil. '
                                          'Vous pouvez mélanger Reels, photos et d’autres réseaux.'),
                                         ('Téléchargez un ZIP',
                                          'Laissez Auto. Appuyez sur Télécharger et laissez l’onglet ouvert '
                                          'jusqu’à ce que le navigateur enregistre le ZIP.')],
                               'sections': [['Quels liens Instagram fonctionnent',
                                             'Copiez le lien d’une publication ou d’un Reel publics. Les adresses '
                                             'instagram.com et les liens courts du menu Partager conviennent. Un '
                                             'profil, un hashtag ou l’onglet des identifications n’est pas un '
                                             'fichier : ce site ne parcourt pas un compte pour constituer la liste '
                                             'à votre place.',
                                             'Un carrousel est enregistré comme un fichier par diapositive, dans '
                                             'l’ordre. Une diapositive vidéo devient un MP4 à côté des photos. Les '
                                             'Stories et les Highlights ne sont pas pris en charge, car le site ne '
                                             'se connecte pas à Instagram.'],
                                            ['Reels, photos et carrousels dans une liste',
                                             'Vous pouvez mélanger Reels, publications vidéo, photos et carrousels '
                                             'dans le même lot. Auto laisse les Reels et les vidéos en MP4 et les '
                                             'photos en images. Si vous choisissez Audio (MP3), le son des vidéos '
                                             'est extrait à 192 kbps et les photos sont ignorées ; utilisez Auto '
                                             'si la liste contient aussi des images.',
                                             'Ouvrez le <a href="/instagram-downloader/">téléchargeur '
                                             'Instagram</a> ou la <a href="/">page d’accueil</a>, collez les liens '
                                             'et appuyez une fois sur Télécharger.'],
                                            ['Pourquoi une liste compte sur Instagram',
                                             'La plupart des outils Instagram prennent un seul lien et vous '
                                             'rendent un fichier. Pour vingt Reels et quelques photos, vous '
                                             'répéteriez les mêmes gestes. Ici, le travail c’est la liste : '
                                             'jusqu’à 33 lignes sur la page gratuite, un ZIP, et les lignes en '
                                             'échec n’annulent pas le reste.'],
                                            ['Mélanger Instagram avec d’autres réseaux',
                                             'Dans le même lot, vous pouvez ajouter des vidéos YouTube, TikTok, '
                                             'Facebook ou d’autres réseaux pris en charge. Auto garde chaque type '
                                             'de fichier à sa place. Ce ZIP mélangé est ce qu’un téléchargeur '
                                             'réservé à Instagram ne fait pas.'],
                                            ['Sur le téléphone et sur l’ordinateur',
                                             'Dans l’application, ouvrez la publication publique, appuyez sur '
                                             'l’avion en papier ou les trois points, puis Copier le lien. Sur '
                                             'l’ordinateur, ouvrez le post sur instagram.com et copiez la barre '
                                             'd’adresse. Si Instagram demande une connexion avant d’afficher le '
                                             'contenu, ce site ne pourra pas l’ouvrir non plus : testez le lien '
                                             'dans une fenêtre de navigation privée, sans compte.'],
                                            ['Un lot mélangé réaliste',
                                             'Par exemple : dix Reels, cinq carrousels, quelques Shorts YouTube et '
                                             'deux TikTok, jusqu’à 33 au total. Auto enregistre chaque Reel en '
                                             'MP4, chaque diapositive du carrousel comme fichier, et les vidéos '
                                             'des autres réseaux comme vidéo. Si Instagram limite certaines '
                                             'lignes, réessayez seulement celles-là, pas toute la liste.'],
                                            ['Ce qu’il ne faut pas attendre',
                                             'Cette page ne se connecte pas, ne télécharge ni Stories ni '
                                             'Highlights, et ne transforme pas un profil en liste de tous ses '
                                             'posts. Si Instagram ralentit les demandes (« le site limite les '
                                             'téléchargements en ce moment »), attendez quelques minutes et '
                                             'réessayez seulement les lignes en échec ; ne renvoyez pas tout le '
                                             'lot, sinon vous atteindrez aussi le plafond horaire.',
                                             'Voir aussi : <a href="/instagram-downloader/">téléchargeur '
                                             'Instagram</a>, <a href="/instagram-reels-downloader/">Reels</a>, <a '
                                             'href="/instagram-carousel-downloader/">carrousels</a>, <a '
                                             'href="/troubleshooting/">erreurs de téléchargement</a>.']],
                               'faq': [('Puis-je télécharger des Stories ou des Highlights ?',
                                        'Non. Le site ne se connecte pas à Instagram, donc ils sont ignorés.'),
                                       ('Pourquoi Instagram a-t-il échoué après quelques Reels ?',
                                        'Instagram limite parfois les adresses de centres de données. Attendez '
                                        'quelques minutes et réessayez seulement les lignes en échec.'),
                                       ('Les carrousels sont-ils pris en charge ?',
                                        'Oui. Chaque diapositive est enregistrée comme son propre fichier, dans '
                                        'l’ordre.'),
                                       ('Puis-je mélanger des liens YouTube avec des Reels ?',
                                        'Oui. Les lots mélangés sont pris en charge et produisent toujours un '
                                        'ZIP.')]},
        '/how-to/tiktok/': {'title': 'Comment télécharger plusieurs vidéos TikTok à la fois',
                            'desc': 'Téléchargez plusieurs vidéos TikTok publiques à la fois, en général sans '
                                    'filigrane, ou mélangez-les avec YouTube et Instagram dans un ZIP.',
                            'h1': 'Comment télécharger plusieurs vidéos TikTok à la fois',
                            'lead': 'Cette page enregistre plusieurs vidéos TikTok publiques à la fois, jusqu’à 33 '
                                    'liens, dans un ZIP. Le fichier est en général sans filigrane lorsque TikTok '
                                    'sert cette version. Vous pouvez mélanger YouTube ou Instagram dans le même '
                                    'lot. Ce n’est pas un site réservé à TikTok.',
                            'crumb': 'TikTok',
                            'tool': True,
                            'howto': [('Copiez chaque TikTok public',
                                       'Dans l’application, appuyez sur Partager puis Copier le lien. Un lien '
                                       'court vm.tiktok.com convient aussi.'),
                                      ('Collez une liste',
                                       'Ajoutez jusqu’à 33 liens dans le téléchargeur TikTok ou sur la page '
                                       'd’accueil. Vous pouvez mélanger d’autres réseaux.'),
                                      ('Téléchargez un ZIP',
                                       'Laissez Auto, ou choisissez MP3 si vous voulez seulement le son. Appuyez '
                                       'sur Télécharger et laissez l’onglet ouvert.')],
                            'sections': [['Copier un lien TikTok public',
                                          'Dans l’application, ouvrez la vidéo publique, appuyez sur Partager puis '
                                          'Copier le lien. Un lien court vm.tiktok.com de ce menu convient. Sur '
                                          'l’ordinateur, ouvrez la vidéo sur tiktok.com et copiez la barre '
                                          'd’adresse. Si TikTok demande une connexion avant la lecture, ce '
                                          'téléchargeur ne pourra pas l’ouvrir non plus.'],
                                         ['Plusieurs TikTok, un seul clic sur Télécharger',
                                          'Ouvrez le <a href="/tiktok-downloader/">téléchargeur TikTok</a> ou la '
                                          '<a href="/">page d’accueil</a>, collez jusqu’à 33 liens et appuyez une '
                                          'fois sur Télécharger. Un site réservé à TikTok vous ferait répéter le '
                                          'même geste pour chaque adresse. Ici, le travail c’est la liste, et les '
                                          'lignes en échec n’annulent pas le reste.'],
                                         ['Photos, MP3 et lots mélangés',
                                          'Les diaporamas photo publics sont enregistrés comme images, une par '
                                          'diapositive, si vous laissez Auto. Audio (MP3) extrait le son des '
                                          'vidéos à 192 kbps et ignore les photos ; voir aussi <a '
                                          'href="/tiktok-to-mp3/">TikTok vers MP3</a>. Vous pouvez ajouter '
                                          'YouTube, Instagram ou d’autres réseaux dans le même ZIP. Auto laisse '
                                          'chaque type de fichier à sa place.'],
                                         ['Limites et échecs',
                                          'Sur la page gratuite : 33 liens, vidéo jusqu’en 720p et environ 10 '
                                          'minutes. Premium (28 $ par mois ou 120 $ par an) permet 100 liens, la '
                                          '1080p et environ 60 minutes, avec 500 liens par mois civil pour le '
                                          'compte connecté. Les Stories TikTok ne sont pas prises en charge. Une '
                                          'ligne en échec est écrite dans failures.txt ; le reste se termine.',
                                          'Si une vidéo n’est pas disponible sans connexion, cette ligne échoue. '
                                          'Réessayez seulement ce lien après l’avoir vérifié dans une fenêtre de '
                                          'navigation privée.'],
                                         ['Sur le téléphone et sur l’ordinateur',
                                          'Sur le téléphone, utilisez Partager et Copier le lien. Sur '
                                          'l’ordinateur, copiez l’adresse tiktok.com. Aucune extension n’est '
                                          'nécessaire. Laissez l’onglet ouvert jusqu’à ce que le navigateur '
                                          'enregistre le ZIP ; sur iPhone, cherchez dans Fichiers.'],
                                         ['Un lot mélangé réaliste',
                                          'Par exemple : quinze TikTok, cinq Reels et quelques Shorts, jusqu’à 33 '
                                          'au total. Auto enregistre chaque vidéo en MP4 et un diaporama photo '
                                          'comme images. Le ZIP arrive dans le navigateur ; si TikTok ignore une '
                                          'ligne, réessayez seulement celle-là.'],
                                         ['Ce qu’il ne faut pas attendre',
                                          'Cette page n’est pas un site réservé à TikTok et ne se connecte pas, '
                                          'donc elle n’ouvre ni les vidéos privées ni les Stories. Le filigrane '
                                          'disparaît lorsque TikTok sert un fichier sans filigrane ; nous ne '
                                          'pouvons pas le promettre dans tous les cas. Ne téléchargez que ce que '
                                          'vous avez le droit d’enregistrer.',
                                          'Voir aussi : <a href="/tiktok-downloader/">téléchargeur TikTok</a>, <a '
                                          'href="/tiktok-to-mp3/">TikTok vers MP3</a>, <a '
                                          'href="/compare-downloaders/">comparer les téléchargeurs</a>, <a '
                                          'href="/troubleshooting/">erreurs de téléchargement</a>.']],
                            'faq': [('Est-ce un site réservé à TikTok ?',
                                     'Non. TikTok est l’un des douze réseaux documentés, et vous pouvez les '
                                     'mélanger dans un même lot.'),
                                    ('Le filigrane est-il retiré ?',
                                     'Le plus souvent, lorsque TikTok sert ce fichier sans filigrane. Ce n’est pas '
                                     'garanti pour toutes les vidéos.'),
                                    ('Puis-je télécharger des Stories TikTok ?',
                                     'Non. Le site ne se connecte pas, donc les Stories sont ignorées.'),
                                    ('Puis-je convertir plusieurs TikTok en MP3 à la fois ?',
                                     'Oui. Choisissez Audio (MP3) ; le son est enregistré à 192 kbps, jusqu’à 33 '
                                     'liens sur la page gratuite.')]},
        '/how-to/facebook/': {'title': 'Comment télécharger plusieurs vidéos Facebook à la fois',
                              'desc': 'Téléchargez plusieurs vidéos ou photos Facebook publiques à la fois. Collez '
                                      'jusqu’à 33 liens, mélangez d’autres réseaux et enregistrez un ZIP.',
                              'h1': 'Comment télécharger plusieurs vidéos Facebook à la fois',
                              'lead': 'Cette page enregistre des vidéos et des photos Facebook publiques par lots '
                                      ': jusqu’à 33 liens et un ZIP. Pour chaque vidéo, un seul fichier est '
                                      'enregistré, en HD si Facebook le propose. Vous pouvez mélanger Instagram ou '
                                      'YouTube dans la même liste. Le site ne se connecte pas.',
                              'crumb': 'Facebook',
                              'tool': True,
                              'howto': [('Copiez chaque publication publique',
                                         'Ouvrez le post public et copiez le lien (Partager puis Copier le lien, '
                                         'ou la barre : facebook.com ou fb.watch).'),
                                        ('Ajoutez jusqu’à 33 liens',
                                         'Collez-les dans le téléchargeur Facebook ou sur la page d’accueil. Vous '
                                         'pouvez mélanger d’autres réseaux.'),
                                        ('Téléchargez un ZIP',
                                         'Laissez Auto. Appuyez sur Télécharger et laissez l’onglet ouvert jusqu’à '
                                         'ce que le navigateur enregistre le ZIP.')],
                              'sections': [['Copier un lien Facebook public',
                                            'Ouvrez la vidéo ou la photo publiques et copiez le lien. Les adresses '
                                            'facebook.com et les liens courts fb.watch conviennent. Testez le lien '
                                            'dans une fenêtre de navigation privée : si Facebook demande une '
                                            'connexion, ce site ne pourra pas l’ouvrir non plus. Les posts '
                                            'réservés aux amis ou à un groupe fermé sont ignorés.'],
                                           ['Un fichier par vidéo, dans un lot',
                                            'Pour chaque vidéo publique, un seul fichier est enregistré : le '
                                            'meilleur que Facebook offre au public, en HD lorsqu’il existe. Une '
                                            'copie SD et une copie HD de la même vidéo ne sont pas livrées. Les '
                                            'photos publiques sont enregistrées comme images si vous laissez Auto.',
                                            'Ouvrez le <a href="/facebook-downloader/">téléchargeur Facebook</a> '
                                            'ou la <a href="/">page d’accueil</a>, collez jusqu’à 33 liens et '
                                            'appuyez une fois sur Télécharger.'],
                                           ['Pourquoi utiliser une liste',
                                            'Un outil à un seul lien vous ferait répéter le même geste pour chaque '
                                            'post. Ici, vous constituez la liste une fois, vous mélangez les '
                                            'réseaux si vous voulez, et vous obtenez un ZIP. Les lignes en échec '
                                            'sont notées ; le reste se termine.'],
                                           ['Limites et échecs fréquents',
                                            'Les limites de ce site s’appliquent : 33 liens et 720p sur la page '
                                            'gratuite, 100 et 1080p avec Premium, environ 10 ou 60 minutes, '
                                            'environ 120 liens par heure, et 500 par mois pour le compte connecté. '
                                            'Une ligne Facebook échoue souvent parce que le post est réservé aux '
                                            'amis, se trouve dans un groupe fermé ou demande une connexion. '
                                            'Vérifiez-le dans une fenêtre privée avant de réessayer.'],
                                           ['Sur le téléphone et sur l’ordinateur',
                                            'Dans l’application, utilisez Partager et Copier le lien. Sur '
                                            'l’ordinateur, copiez la barre d’adresse. N’ajoutez pas d’extension. '
                                            'Laissez l’onglet ouvert jusqu’à l’enregistrement du ZIP.'],
                                           ['Un lot mélangé réaliste',
                                            'Par exemple : huit vidéos Facebook publiques, quelques photos, '
                                            'quelques Reels et deux vidéos YouTube. Auto laisse chaque vidéo comme '
                                            'un MP4 (le meilleur fichier public) et les photos comme images, dans '
                                            'un ZIP.'],
                                           ['Ce qu’il ne faut pas attendre',
                                            'Cette page ne se connecte pas à Facebook, n’ouvre pas les posts '
                                            'réservés aux amis ou à un groupe, et ne renvoie pas un fichier SD et '
                                            'un fichier HD de la même vidéo. Les profils privés sont ignorés. Ne '
                                            'téléchargez que ce que vous avez le droit d’enregistrer.'],
                                           ['Si une ligne échoue, et ce que contient le ZIP',
                                            'Si le post est public et échoue quand même, attendez quelques minutes '
                                            'et réessayez seulement cette adresse ; le reste peut déjà être dans '
                                            'le premier ZIP. failures.txt liste les adresses qui n’ont pas '
                                            'fonctionné.',
                                            'Le ZIP contient un MP4 par vidéo publique (le meilleur fichier, HD '
                                            's’il existe) et une image par photo publique. Il n’inclut pas une '
                                            'seconde copie de moindre qualité, ni les commentaires, ni le profil '
                                            'de l’auteur.',
                                            'Voir aussi : <a href="/facebook-downloader/">téléchargeur '
                                            'Facebook</a>, <a href="/facebook-photo-downloader/">photos '
                                            'Facebook</a>, <a href="/troubleshooting/">erreurs de '
                                            'téléchargement</a>, <a href="/limits/">limites</a>.']],
                              'faq': [('Est-ce que je reçois le SD et le HD ?',
                                       'Non. Seul le meilleur fichier public est enregistré, en HD lorsque '
                                       'Facebook le propose.'),
                                      ('Puis-je télécharger une vidéo privée ?',
                                       'Non. Le site ne se connecte pas à Facebook.'),
                                      ('Puis-je mélanger des liens Instagram ou YouTube ?',
                                       'Oui. Les lots mélangés sont pris en charge et produisent toujours un ZIP.'),
                                      ('Et les photos Facebook ?',
                                       'Les publications photo publiques sont enregistrées comme images si vous '
                                       'laissez Auto.')]},
        '/how-to/x/': {'title': 'Comment télécharger plusieurs vidéos X à la fois',
                       'desc': 'Téléchargez plusieurs vidéos et images X (Twitter) publiques à la fois. Jusqu’à 33 '
                               'liens, d’autres réseaux mélangés et un ZIP.',
                       'h1': 'Comment télécharger plusieurs vidéos X à la fois',
                       'lead': 'Cette page enregistre des vidéos et des images X (Twitter) publiques par lots : '
                               'jusqu’à 33 liens et un ZIP. Les adresses x.com et twitter.com conviennent. Vous '
                               'pouvez mélanger TikTok ou YouTube dans la même liste. Le site ne se connecte pas.',
                       'crumb': 'X',
                       'tool': True,
                       'howto': [('Copiez chaque statut public',
                                  'Dans l’application, appuyez sur Partager puis Copier le lien, ou copiez '
                                  'l’adresse x.com ou twitter.com.'),
                                 ('Constituez la liste',
                                  'Collez jusqu’à 33 liens dans le téléchargeur X ou sur la page d’accueil. Vous '
                                  'pouvez mélanger d’autres réseaux.'),
                                 ('Téléchargez un ZIP',
                                  'Laissez Auto. Appuyez sur Télécharger et laissez l’onglet ouvert jusqu’à ce que '
                                  'le navigateur enregistre le ZIP.')],
                       'sections': [['Copier un post public',
                                     'Dans l’application X, ouvrez le post public, appuyez sur Partager puis '
                                     'Copier le lien. Sur l’ordinateur, copiez l’adresse du statut sur x.com ou '
                                     'twitter.com. Les deux domaines conviennent. Si un navigateur non connecté '
                                     'n’ouvre pas le post, ce téléchargeur ne le pourra pas non plus.'],
                                    ['Une liste de posts, un ZIP',
                                     'Ouvrez le <a href="/twitter-downloader/">téléchargeur X</a> ou la <a '
                                     'href="/">page d’accueil</a>, ajoutez jusqu’à 33 liens et appuyez une fois '
                                     'sur Télécharger. Si un post a plusieurs images, chacune est enregistrée '
                                     'comme son propre fichier. Un fil ou un profil n’est pas parcouru en entier : '
                                     'copiez chaque statut voulu.'],
                                    ['Mélanger les réseaux et les limites',
                                     'Vous pouvez ajouter TikTok, YouTube ou d’autres réseaux dans le même lot. '
                                     'Les limites de ce site s’appliquent (33 ou 100 liens, 720p ou 1080p, environ '
                                     '10 ou 60 minutes, 500 par mois avec connexion). Auto laisse les vidéos en '
                                     'MP4 et les photos en images. Audio (MP3) ignore les photos.'],
                                    ['Sur le téléphone et sur l’ordinateur',
                                     'Sur le téléphone, utilisez Partager et Copier le lien. Sur l’ordinateur, '
                                     'copiez la barre d’adresse. Aucune extension n’est nécessaire. Laissez '
                                     'l’onglet ouvert jusqu’à l’enregistrement du ZIP ; sur iPhone, cherchez dans '
                                     'Fichiers.'],
                                    ['Un lot mélangé réaliste',
                                     'Par exemple : dix statuts X avec vidéo ou photos, quelques TikTok et deux '
                                     'vidéos YouTube. Auto enregistre chaque fichier dans le bon format, dans un '
                                     'ZIP.'],
                                    ['Ce qu’il ne faut pas attendre',
                                     'Cette page ne se connecte pas, n’ouvre pas les comptes protégés et ne '
                                     'télécharge pas un profil ou un fil entier à partir d’un seul lien. Ne '
                                     'téléchargez que ce que vous avez le droit d’enregistrer.'],
                                    ['Si une ligne échoue, et ce que contient le ZIP',
                                     'Une ligne X échoue souvent parce que le post vient d’un compte protégé, a '
                                     'été supprimé ou demande une connexion. Vérifiez-le dans une fenêtre privée. '
                                     'failures.txt liste les adresses qui n’ont pas fonctionné. Le ZIP contient '
                                     'les vidéos et les images publiques, pas les commentaires ni le profil.',
                                     'Voir aussi : <a href="/twitter-downloader/">téléchargeur X</a>, <a '
                                     'href="/twitter-photo-downloader/">photos X</a>, <a '
                                     'href="/troubleshooting/">erreurs de téléchargement</a>.']],
                       'faq': [('Les liens x.com et twitter.com fonctionnent-ils ?',
                                'Oui. Les deux pointent vers le même post public et sont acceptés.'),
                               ('Puis-je télécharger un compte protégé ?',
                                'Non. Le site ne se connecte pas, donc seuls les posts qui s’ouvrent sans compte '
                                'sont enregistrés.'),
                               ('Puis-je mélanger TikTok ou YouTube dans le même ZIP ?',
                                'Oui. Les lots mélangés sont pris en charge et produisent toujours un ZIP.'),
                               ('Et si un post a plusieurs images ?',
                                'Chaque image publique est enregistrée comme son propre fichier, dans le ZIP.')]},
        '/how-to/pinterest/': {'title': 'Comment télécharger plusieurs épingles Pinterest à la fois',
                               'desc': 'Téléchargez plusieurs épingles Pinterest publiques à la fois : photos, '
                                       'carrousels ou vidéos, jusqu’à 33 liens, d’autres réseaux et un ZIP.',
                               'h1': 'Comment télécharger plusieurs épingles Pinterest à la fois',
                               'lead': 'Cette page enregistre des épingles Pinterest publiques par lots : une '
                                       'image, les diapositives d’un carrousel ou une vidéo, jusqu’à 33 liens et '
                                       'un ZIP. Un lien de tableau ou de profil ne télécharge pas toutes les '
                                       'épingles. Vous pouvez mélanger Flickr ou Imgur dans la même liste.',
                               'crumb': 'Pinterest',
                               'tool': True,
                               'howto': [('Copiez chaque lien d’épingle',
                                          'Ouvrez l’épingle publique et copiez l’adresse, pas le lien du tableau '
                                          'ou du profil.'),
                                         ('Ajoutez jusqu’à 33 liens',
                                          'Collez-les dans le téléchargeur Pinterest ou sur la page d’accueil. '
                                          'Vous pouvez mélanger d’autres réseaux.'),
                                         ('Téléchargez un ZIP',
                                          'Laissez Auto. Appuyez sur Télécharger et laissez l’onglet ouvert '
                                          'jusqu’à ce que le navigateur enregistre le ZIP.')],
                               'sections': [['Copier une épingle publique',
                                             'Ouvrez l’épingle et copiez le lien de cette page. Un tableau, un '
                                             'profil ou une recherche n’est pas parcouru : copiez chaque épingle '
                                             'voulue, jusqu’à 33 sur la page gratuite. Si Pinterest demande une '
                                             'connexion pour voir l’épingle, ce site ne l’ouvrira pas non plus.'],
                                            ['Plusieurs épingles dans un travail',
                                             'Ouvrez le <a href="/pinterest-downloader/">téléchargeur '
                                             'Pinterest</a> ou la <a href="/">page d’accueil</a>, collez la liste '
                                             'et appuyez une fois sur Télécharger. Une épingle photo est '
                                             'enregistrée comme image, un carrousel comme un fichier par '
                                             'diapositive, et une épingle vidéo comme MP4 si vous laissez Auto.'],
                                            ['Limites et droits',
                                             'Les limites de ce site s’appliquent. Une épingle publique appartient '
                                             'toujours à son auteur : « public » n’est pas une autorisation de '
                                             'republication. Ne téléchargez que ce que vous avez le droit '
                                             'd’enregistrer. Voir aussi les <a href="/terms/">conditions</a>.'],
                                            ['Sur le téléphone et sur l’ordinateur',
                                             'Dans l’application, ouvrez l’épingle et utilisez Partager ou copiez '
                                             'le lien. Sur l’ordinateur, copiez la barre d’adresse de '
                                             'pinterest.com. Laissez l’onglet ouvert jusqu’à l’enregistrement du '
                                             'ZIP.'],
                                            ['Un lot mélangé réaliste',
                                             'Par exemple : douze épingles photo, quelques épingles vidéo, trois '
                                             'photos Flickr et deux images Imgur. Auto laisse chaque fichier dans '
                                             'son type, dans un ZIP.'],
                                            ['Ce qu’il ne faut pas attendre',
                                             'Cette page ne se connecte pas, ne télécharge pas un tableau entier '
                                             'avec un seul lien et ne vous donne pas des droits de réutilisation '
                                             'que vous n’avez pas déjà.'],
                                            ['Si une ligne échoue, et ce que contient le ZIP',
                                             'Une épingle est souvent ignorée parce qu’elle est privée, a été '
                                             'supprimée, ou parce que le lien était celui d’un tableau plutôt que '
                                             'd’une épingle. Découpez le tableau en un lien par épingle. '
                                             'failures.txt liste ce qui n’a pas fonctionné. Le ZIP contient les '
                                             'fichiers des épingles publiques, pas le tableau entier.',
                                             'Voir aussi : <a href="/pinterest-downloader/">téléchargeur '
                                             'Pinterest</a>, <a href="/pinterest-video-downloader/">vidéos '
                                             'Pinterest</a>, <a href="/troubleshooting/">erreurs de '
                                             'téléchargement</a>.']],
                               'faq': [('Puis-je télécharger un tableau entier avec un lien ?',
                                        'Non. Ajoutez le lien de chaque épingle publique, jusqu’à 33 sur la page '
                                        'gratuite.'),
                                       ('Les épingles vidéo sont-elles prises en charge ?',
                                        'Oui. Elles sont enregistrées en MP4 si vous laissez Auto, ou en MP3 si '
                                        'vous choisissez Audio.'),
                                       ('Puis-je mélanger des liens Flickr ou Imgur ?',
                                        'Oui. Laissez Auto pour que les photos restent des images et les vidéos '
                                        'des MP4.'),
                                       ('Pourquoi une épingle a-t-elle été ignorée ?',
                                        'Elle peut être privée, supprimée, ou le lien était celui d’un tableau. '
                                        'Lisez cette ligne et failures.txt.')]},
        '/how-to/reddit/': {'title': 'Comment télécharger plusieurs vidéos Reddit à la fois',
                            'desc': 'Téléchargez plusieurs vidéos, images et galeries Reddit publiques à la fois, '
                                    'sans connexion, jusqu’à 33 liens et un ZIP.',
                            'h1': 'Comment télécharger plusieurs vidéos Reddit à la fois',
                            'lead': 'Cette page enregistre des vidéos, des images et des galeries Reddit publiques '
                                    'par lots, sans connexion : jusqu’à 33 liens et un ZIP. Les posts uniquement '
                                    'textuels n’ont pas de fichier. Vous pouvez mélanger YouTube ou Imgur dans la '
                                    'même liste.',
                            'crumb': 'Reddit',
                            'tool': True,
                            'howto': [('Copiez chaque post public',
                                       'Ouvrez le post public et copiez l’adresse reddit.com (ou le lien court '
                                       'affiché par Reddit).'),
                                      ('Constituez la liste',
                                       'Collez jusqu’à 33 liens dans le téléchargeur Reddit ou sur la page '
                                       'd’accueil. Vous pouvez mélanger d’autres réseaux.'),
                                      ('Téléchargez un ZIP',
                                       'Laissez Auto. Appuyez sur Télécharger et laissez l’onglet ouvert jusqu’à '
                                       'ce que le navigateur enregistre le ZIP.')],
                            'sections': [['Copier un post public',
                                          'Ouvrez le post et copiez le lien. Les adresses reddit.com et, '
                                          'lorsqu’ils pointent vers un post public, les liens vidéo v.redd.it '
                                          'conviennent. Un subreddit ou la page d’accueil n’est pas un fichier : '
                                          'copiez chaque post voulu. Aucun compte Reddit n’est nécessaire.'],
                                         ['Vidéos, galeries et une liste',
                                          'Ouvrez le <a href="/reddit-downloader/">téléchargeur Reddit</a> ou la '
                                          '<a href="/">page d’accueil</a>, collez jusqu’à 33 liens et appuyez une '
                                          'fois sur Télécharger. Une vidéo est enregistrée en MP4, une image comme '
                                          'photo, et une galerie comme un fichier par élément, si vous laissez '
                                          'Auto. Un post uniquement textuel ne produit pas de fichier et cette '
                                          'ligne est écrite dans failures.txt.'],
                                         ['Limites et échecs',
                                          'Les limites de ce site s’appliquent. Une ligne échoue souvent parce que '
                                          'le post vient d’un subreddit privé, a été supprimé, est uniquement '
                                          'textuel, ou que Reddit demande une connexion. Vérifiez-le dans une '
                                          'fenêtre privée. Le reste du lot se termine.'],
                                         ['Sur le téléphone et sur l’ordinateur',
                                          'Dans l’application, utilisez Partager et Copier le lien. Sur '
                                          'l’ordinateur, copiez la barre d’adresse. Laissez l’onglet ouvert '
                                          'jusqu’à l’enregistrement du ZIP.'],
                                         ['Un lot mélangé réaliste',
                                          'Par exemple : dix vidéos Reddit, deux galeries, quelques vidéos YouTube '
                                          'et trois images Imgur. Auto laisse chaque type à sa place, dans un '
                                          'ZIP.'],
                                         ['Ce qu’il ne faut pas attendre',
                                          'Cette page ne se connecte pas à Reddit, ne parcourt pas un subreddit '
                                          'entier et n’enregistre pas les commentaires. Ne téléchargez que ce que '
                                          'vous avez le droit d’enregistrer.'],
                                         ['Si une ligne échoue, et ce que contient le ZIP',
                                          'Réessayez seulement les adresses de failures.txt. Le ZIP contient les '
                                          'vidéos, les images et les diapositives de galerie publiques, pas le fil '
                                          'de commentaires.',
                                          'Voir aussi : <a href="/reddit-downloader/">téléchargeur Reddit</a>, <a '
                                          'href="/reddit-image-downloader/">images Reddit</a>, <a '
                                          'href="/troubleshooting/">erreurs de téléchargement</a>.']],
                            'faq': [('Faut-il un compte Reddit ?',
                                     'Non. Seuls les posts qui s’ouvrent sans connexion sont enregistrés.'),
                                    ('Et un post de galerie ?',
                                     'Chaque image ou vidéo de la galerie publique est enregistrée comme son '
                                     'propre fichier.'),
                                    ('Puis-je mélanger des liens YouTube ou Imgur ?',
                                     'Oui. Laissez Auto pour que chaque type de fichier soit conservé '
                                     'correctement, dans un ZIP.'),
                                    ('Et si le post est uniquement textuel ?',
                                     'Il n’y a pas de fichier à enregistrer. Cette ligne est écrite dans '
                                     'failures.txt et le reste se termine.')]},
        '/how-to/vimeo/': {'title': 'Comment télécharger plusieurs vidéos Vimeo à la fois',
                           'desc': 'Téléchargez plusieurs vidéos Vimeo publiques à la fois, en MP4 ou MP3. Jusqu’à '
                                   '33 liens, d’autres réseaux mélangés et un ZIP.',
                           'h1': 'Comment télécharger plusieurs vidéos Vimeo à la fois',
                           'lead': 'Cette page enregistre des vidéos Vimeo publiques par lots, en MP4 ou MP3 : '
                                   'jusqu’à 33 liens et un ZIP. Les vidéos privées ou protégées par mot de passe '
                                   'sont ignorées, car le site ne se connecte pas. Vous pouvez mélanger YouTube '
                                   'dans la même liste.',
                           'crumb': 'Vimeo',
                           'tool': True,
                           'howto': [('Copiez chaque lien Vimeo public',
                                      'Ouvrez la vidéo publique et copiez l’adresse vimeo.com.'),
                                     ('Ajoutez jusqu’à 33 liens',
                                      'Collez-les dans le téléchargeur Vimeo ou sur la page d’accueil. Vous pouvez '
                                      'mélanger d’autres réseaux.'),
                                     ('Téléchargez un ZIP',
                                      'Choisissez Auto, MP4 ou MP3. Appuyez sur Télécharger et laissez l’onglet '
                                      'ouvert.')],
                           'sections': [['Copier un lien Vimeo public',
                                         'Ouvrez la vidéo sur vimeo.com et copiez la barre d’adresse. Si Vimeo '
                                         'demande une connexion ou un mot de passe, ce site ne pourra pas '
                                         'l’ouvrir. Une chaîne ou un showreel n’est pas parcouru : copiez chaque '
                                         'vidéo voulue.'],
                                        ['Une liste de vidéos Vimeo, et des listes mélangées',
                                         'Ouvrez le <a href="/vimeo-downloader/">téléchargeur Vimeo</a> ou la <a '
                                         'href="/">page d’accueil</a>, collez jusqu’à 33 liens et appuyez une fois '
                                         'sur Télécharger. Auto ou Vidéo (MP4) garde l’image ; Audio (MP3) ne '
                                         'laisse que le son à 192 kbps. Vous pouvez ajouter YouTube ou d’autres '
                                         'réseaux dans le même ZIP. Cette page n’exporte pas une image fixe d’une '
                                         'vidéo Vimeo.'],
                                        ['Limites',
                                         'Les limites de ce site s’appliquent : 33 ou 100 liens, 720p ou 1080p, '
                                         'environ 10 ou 60 minutes, 500 par mois avec connexion. La qualité est '
                                         'celle du fichier public que Vimeo offre sans connexion. Premium '
                                         'n’invente pas une résolution que cette page n’affiche pas.'],
                                        ['Sur le téléphone et sur l’ordinateur',
                                         'Copiez le lien de la vidéo publique et collez-le ici. Aucune extension '
                                         'n’est nécessaire. Laissez l’onglet ouvert jusqu’à ce que le navigateur '
                                         'enregistre le ZIP.'],
                                        ['Un lot mélangé réaliste',
                                         'Par exemple : six vidéos Vimeo publiques et quelques liens YouTube pour '
                                         'une meilleure qualité dans le même dossier. Auto les enregistre toutes '
                                         'en MP4 dans un ZIP.'],
                                        ['Ce qu’il ne faut pas attendre',
                                         'Cette page n’ouvre pas les vidéos privées ni celles protégées par mot de '
                                         'passe, et ne se connecte pas à Vimeo. Ne téléchargez que ce que vous '
                                         'avez le droit d’enregistrer.'],
                                        ['Si une ligne échoue, et ce que contient le ZIP',
                                         'Une ligne Vimeo échoue souvent parce que la vidéo est privée, a un mot '
                                         'de passe ou a été retirée. failures.txt liste ces adresses. Le ZIP '
                                         'contient les MP4 (ou MP3) publics, pas les commentaires ni la page de la '
                                         'chaîne.',
                                         'Voir aussi : <a href="/vimeo-downloader/">téléchargeur Vimeo</a>, <a '
                                         'href="/vimeo-to-mp3/">Vimeo vers MP3</a>, <a '
                                         'href="/troubleshooting/">erreurs de téléchargement</a>.']],
                           'faq': [('Puis-je télécharger une vidéo Vimeo privée ou protégée ?',
                                    'Non. Le site ne se connecte pas et ne demande pas de mot de passe.'),
                                   ('Puis-je mélanger des liens YouTube ?',
                                    'Oui. Les lots mélangés sont pris en charge et produisent toujours un ZIP.'),
                                   ('Y a-t-il une exportation d’image fixe ?',
                                    'Non. Cette page enregistre la vidéo en MP4 ou seulement le son en MP3.'),
                                   ('Quelle qualité est-ce que j’obtiens ?',
                                    'Celle du fichier public que Vimeo offre sans connexion, jusqu’en 720p sur la '
                                    'page gratuite ou 1080p avec Premium.')]},
        '/how-to/dailymotion/': {'title': 'Télécharger plusieurs vidéos Dailymotion à la fois',
                                 'desc': 'Téléchargez plusieurs vidéos Dailymotion publiques à la fois. Jusqu’à 33 '
                                         'liens et un ZIP. Sans connexion, la qualité est souvent de 288p.',
                                 'h1': 'Comment télécharger plusieurs vidéos Dailymotion à la fois',
                                 'lead': 'Cette page enregistre des vidéos Dailymotion publiques par lots : '
                                         'jusqu’à 33 liens et un ZIP. Sans connexion, le fichier public est '
                                         'souvent en 288p. Premium n’élève pas cette qualité d’origine. Vous '
                                         'pouvez mélanger YouTube dans le même lot si vous voulez des fichiers '
                                         'plus nets à côté de ces extraits.',
                                 'crumb': 'Dailymotion',
                                 'tool': True,
                                 'howto': [('Copiez chaque lien public',
                                            'Ouvrez la vidéo publique et copiez l’adresse dailymotion.com ou le '
                                            'lien court dai.ly.'),
                                           ('Constituez la liste',
                                            'Collez jusqu’à 33 liens dans le téléchargeur Dailymotion ou sur la '
                                            'page d’accueil. Vous pouvez mélanger d’autres réseaux.'),
                                           ('Téléchargez un ZIP',
                                            'Appuyez sur Télécharger et laissez l’onglet ouvert jusqu’à ce que le '
                                            'navigateur enregistre le ZIP.')],
                                 'sections': [['Copier un lien Dailymotion public',
                                               'Ouvrez la vidéo et copiez la barre d’adresse. Les liens courts '
                                               'dai.ly conviennent aussi lorsqu’ils pointent vers une vidéo '
                                               'publique. Si Dailymotion demande une connexion, ce site ne '
                                               'l’ouvrira pas non plus.'],
                                              ['Téléchargement par lots, avec une note honnête sur la qualité',
                                               'Ouvrez le <a href="/dailymotion-downloader/">téléchargeur '
                                               'Dailymotion</a> ou la <a href="/">page d’accueil</a>, collez la '
                                               'liste et appuyez une fois sur Télécharger. Le fichier public, sans '
                                               'connexion à Dailymotion, est souvent seulement en 288p. C’est une '
                                               'limite de ce réseau, pas un réglage manquant de Premium. Si vous '
                                               'avez besoin de plus de netteté, ajoutez dans le même ZIP des liens '
                                               'YouTube ou d’autres réseaux qui offrent du 720p ou du 1080p ; ces '
                                               'fichiers ne rendront pas l’extrait Dailymotion plus net.'],
                                              ['Limites et échecs',
                                               'Les limites de ce site s’appliquent pour le nombre de liens et la '
                                               'durée. Une ligne échoue souvent parce que la vidéo a été retirée, '
                                               'est privée, ou que Dailymotion limite la demande. Réessayez '
                                               'seulement cette adresse. Le reste se termine.'],
                                              ['Sur le téléphone et sur l’ordinateur',
                                               'Copiez le lien public et collez-le ici. Aucune extension n’est '
                                               'nécessaire. Laissez l’onglet ouvert jusqu’à l’enregistrement du '
                                               'ZIP.'],
                                              ['Un lot mélangé réaliste',
                                               'Par exemple : cinq extraits Dailymotion que vous acceptez en 288p '
                                               'et dix vidéos YouTube en 720p, dans un seul ZIP, pour ne pas '
                                               'répéter le téléchargement un par un.'],
                                              ['Ce qu’il ne faut pas attendre',
                                               'Cette page ne se connecte pas à Dailymotion et ne transforme pas '
                                               'un fichier 288p en 720p ou 1080p. Premium n’invente pas une '
                                               'qualité d’origine que ce réseau n’offre pas au public.'],
                                              ['Quand ignorer Dailymotion',
                                               'S’il vous faut un fichier net et que Dailymotion n’offre que du '
                                               '288p sans connexion, utilisez une autre source publique du même '
                                               'contenu lorsqu’elle existe, ou acceptez cette résolution. Mélanger '
                                               'les réseaux dans le lot ne change pas le fichier Dailymotion ; '
                                               'cela ajoute seulement les autres liens au même ZIP.'],
                                              ['Si une ligne échoue, et ce que contient le ZIP',
                                               'failures.txt liste les adresses qui n’ont pas fonctionné. Le ZIP '
                                               'contient les MP4 publics (souvent en 288p) des lignes qui se sont '
                                               'terminées.',
                                               'Voir aussi : <a href="/dailymotion-downloader/">téléchargeur '
                                               'Dailymotion</a>, <a href="/limits/">limites</a>, <a '
                                               'href="/troubleshooting/">erreurs de téléchargement</a>.']],
                                 'faq': [('Pourquoi le fichier est-il en 288p ?',
                                          'Sans connexion à Dailymotion, le fichier public est souvent en 288p. '
                                          'C’est une limite de ce réseau.'),
                                         ('Premium corrige-t-il la qualité Dailymotion ?',
                                          'Non. Premium n’invente pas une résolution plus nette si Dailymotion ne '
                                          'l’offre pas au public.'),
                                         ('Puis-je mélanger des liens YouTube pour plus de qualité ?',
                                          'Oui, dans le même ZIP. Les vidéos YouTube peuvent être en 720p ou 1080p '
                                          '; cela n’améliore pas le fichier Dailymotion.'),
                                         ('Les liens courts dai.ly sont-ils pris en charge ?',
                                          'Oui, lorsqu’ils pointent vers une vidéo publique.')]},
        '/how-to/wikimedia/': {'title': 'Télécharger plusieurs fichiers Wikimedia à la fois',
                               'desc': 'Téléchargez plusieurs fichiers publics de Wikimedia Commons ou Wikipédia à '
                                       'la fois. Fichier actuel uniquement, jusqu’à 33 liens et un ZIP.',
                               'h1': 'Comment télécharger plusieurs fichiers Wikimedia à la fois',
                               'lead': 'Cette page enregistre le fichier actuel des pages de fichier publiques de '
                                       'Wikimedia Commons ou de Wikipédia, pas les anciennes révisions : jusqu’à '
                                       '33 liens et un ZIP. Vous pouvez mélanger YouTube ou Imgur dans la même '
                                       'liste. Respectez la licence de chaque fichier.',
                               'crumb': 'Wikimedia',
                               'tool': True,
                               'howto': [('Copiez chaque page de fichier',
                                          'Ouvrez la page du fichier (par exemple File: sur Commons) et copiez ce '
                                          'lien, pas une miniature isolée ni une adresse /archive/.'),
                                         ('Ajoutez jusqu’à 33 liens',
                                          'Collez-les dans le téléchargeur Wikimedia ou sur la page d’accueil. '
                                          'Vous pouvez mélanger d’autres réseaux.'),
                                         ('Téléchargez un ZIP',
                                          'Laissez Auto. Appuyez sur Télécharger et laissez l’onglet ouvert.')],
                               'sections': [['Copiez la page du fichier, pas une ancienne révision',
                                             'Copiez la page qui décrit le fichier, par exemple sur Commons ou '
                                             'Wikipédia. Un lien direct vers le fichier actuel peut convenir ; une '
                                             'adresse /archive/ d’une ancienne révision est ignorée. Le lien d’un '
                                             'article, et non d’un fichier, n’est pas un téléchargement de '
                                             'fichier. Seule la version actuelle est enregistrée, pas '
                                             'l’historique.'],
                                            ['Téléchargement par lots et licences',
                                             'Ouvrez le <a href="/wikimedia-downloader/">téléchargeur '
                                             'Wikimedia</a> ou la <a href="/">page d’accueil</a>, collez jusqu’à '
                                             '33 liens et appuyez une fois sur Télécharger. Beaucoup de fichiers '
                                             'Commons ont une licence libre, mais vous restez responsable de les '
                                             'utiliser uniquement comme cette licence le permet. Voir les <a '
                                             'href="/terms/">conditions</a>.'],
                                            ['Limites',
                                             'Les limites de ce site s’appliquent. Une catégorie, une galerie ou '
                                             'un article n’est pas parcouru : copiez chaque page de fichier '
                                             'voulue.'],
                                            ['Sur le téléphone et sur l’ordinateur',
                                             'Ouvrez la page du fichier et copiez la barre d’adresse. Laissez '
                                             'l’onglet ouvert jusqu’à l’enregistrement du ZIP.'],
                                            ['Un lot mélangé réaliste',
                                             'Par exemple : dix pages de fichier Commons, trois de Wikipédia et '
                                             'deux vidéos YouTube ou images Imgur, dans un ZIP, avec Auto.'],
                                            ['Ce qu’il ne faut pas attendre',
                                             'Cette page n’emballe pas toutes les anciennes révisions, ne '
                                             'télécharge pas un article entier et ne parcourt pas une catégorie. '
                                             'Elle ne renvoie que le fichier actuel de chaque lien de fichier.'],
                                            ['La licence en pratique',
                                             '« Public » ou « sur Commons » ne signifie pas que vous pouvez '
                                             'republier le fichier sans lire la licence. Lisez la page du fichier '
                                             'et conservez l’attribution lorsque c’est requis. Vous êtes '
                                             'responsable de l’usage.'],
                                            ['Si une ligne échoue, et ce que contient le ZIP',
                                             'Une ligne échoue souvent parce que le lien était un article, une '
                                             'révision d’archive ou une page qui n’existe plus. failures.txt liste '
                                             'ces adresses. Le ZIP ne contient que les fichiers actuels qui ont '
                                             'fonctionné.',
                                             'Voir aussi : <a href="/wikimedia-downloader/">téléchargeur '
                                             'Wikimedia</a>, <a href="/bulk-download-guide/">guide par lots</a>, '
                                             '<a href="/terms/">conditions</a>.']],
                               'faq': [('Les envois précédents sont-ils inclus ?',
                                        'Non. Seul le fichier actuel est enregistré, pas les anciennes versions de '
                                        'l’historique.'),
                                       ('Puis-je télécharger une catégorie ou un article entier ?',
                                        'Non. Collez des liens vers des pages de fichier (image ou vidéo), pas '
                                        'vers des articles ni des catégories.'),
                                       ('Puis-je mélanger des liens YouTube ou Imgur ?',
                                        'Oui. Les lots mélangés sont pris en charge et produisent toujours un '
                                        'ZIP.'),
                                       ('Qui est responsable de la licence ?',
                                        'Vous. Beaucoup de fichiers Commons ont une licence libre, mais vous devez '
                                        'les utiliser uniquement comme cette licence le permet.')]},
        '/how-to/imgur/': {'title': 'Comment télécharger plusieurs fichiers Imgur à la fois',
                           'desc': 'Téléchargez plusieurs images, albums et vidéos Imgur publics à la fois. '
                                   'Jusqu’à 33 liens, d’autres réseaux mélangés et un ZIP.',
                           'h1': 'Comment télécharger plusieurs fichiers Imgur à la fois',
                           'lead': 'Cette page enregistre des images, des albums et des vidéos Imgur publics par '
                                   'lots : jusqu’à 33 liens et un ZIP. Un album devient un fichier par image. '
                                   'Aucun compte Imgur n’est nécessaire. Vous pouvez mélanger YouTube ou Flickr '
                                   'dans la même liste.',
                           'crumb': 'Imgur',
                           'tool': True,
                           'howto': [('Copiez chaque lien Imgur public',
                                      'Ouvrez l’image, l’album ou la vidéo publics et copiez l’adresse.'),
                                     ('Constituez la liste',
                                      'Collez jusqu’à 33 liens dans le téléchargeur Imgur ou sur la page '
                                      'd’accueil. Vous pouvez mélanger d’autres réseaux.'),
                                     ('Téléchargez un ZIP',
                                      'Laissez Auto. Appuyez sur Télécharger et laissez l’onglet ouvert.')],
                           'sections': [['Copier un lien Imgur public',
                                         'Ouvrez l’image, l’album ou la vidéo et copiez la barre d’adresse, ou '
                                         'utilisez Partager si Imgur l’affiche. Les images privées ou non publiées '
                                         'ne peuvent pas être ouvertes, car ce site ne se connecte pas.'],
                                        ['Une liste de liens Imgur, et des listes mélangées',
                                         'Ouvrez le <a href="/imgur-downloader/">téléchargeur Imgur</a> ou la <a '
                                         'href="/">page d’accueil</a>, collez jusqu’à 33 liens et appuyez une fois '
                                         'sur Télécharger. Un album public est enregistré comme un fichier par '
                                         'image, dans l’ordre. Une vidéo qu’Imgur montre sans connexion est '
                                         'enregistrée en MP4. Vous pouvez ajouter YouTube ou Flickr dans le même '
                                         'ZIP.'],
                                        ['Limites et droits',
                                         'Les limites de ce site s’appliquent. Si Imgur limite la demande, cette '
                                         'ligne en donne la raison ; attendez quelques minutes et réessayez '
                                         'seulement ce lien. Ne téléchargez que les fichiers que vous avez créés '
                                         'ou que vous avez le droit d’enregistrer.'],
                                        ['Sur le téléphone et sur l’ordinateur',
                                         'Copiez le lien public et collez-le ici. Aucune extension n’est '
                                         'nécessaire. Laissez l’onglet ouvert jusqu’à l’enregistrement du ZIP.'],
                                        ['Un lot mélangé réaliste',
                                         'Par exemple : un album Imgur, quelques images isolées, trois photos '
                                         'Flickr et une vidéo YouTube. Auto laisse les photos comme images et la '
                                         'vidéo en MP4, dans un ZIP.'],
                                        ['Ce qu’il ne faut pas attendre',
                                         'Cette page ne se connecte pas et n’ouvre pas les images non publiées. Un '
                                         'lien d’album parcourt bien les images publiques de cet album, un fichier '
                                         'chacune, mais ne transforme pas un compte entier en liste.'],
                                        ['Si une ligne échoue, et ce que contient le ZIP',
                                         'Si Imgur renvoie une erreur, lisez cette ligne et failures.txt, attendez '
                                         'un peu et réessayez seulement ce lien. Le ZIP contient les images et les '
                                         'vidéos publiques qui ont fonctionné.',
                                         'Voir aussi : <a href="/imgur-downloader/">téléchargeur Imgur</a>, <a '
                                         'href="/flickr-downloader/">Flickr</a>, <a '
                                         'href="/troubleshooting/">erreurs de téléchargement</a>.']],
                           'faq': [('Un lien d’album donne-t-il toutes les images ?',
                                    'Oui, les images publiques de l’album sont enregistrées comme un fichier '
                                    'chacune, dans l’ordre.'),
                                   ('Que faire si Imgur renvoie une erreur ?',
                                    'Cette ligne est écrite dans failures.txt. Attendez quelques minutes et '
                                    'réessayez seulement ce lien. Le reste du lot se termine.'),
                                   ('Puis-je mélanger des liens YouTube ou Flickr ?',
                                    'Oui. Laissez Auto pour que les photos restent des images et les vidéos des '
                                    'MP4.'),
                                   ('Faut-il un compte Imgur ?',
                                    'Non. Seules les pages publiques qui s’ouvrent sans connexion sont '
                                    'enregistrées.')]},
        '/how-to/flickr/': {'title': 'Comment télécharger plusieurs photos Flickr à la fois',
                            'desc': 'Téléchargez plusieurs photos Flickr publiques à la fois. Jusqu’à 33 liens, y '
                                    'compris flic.kr, d’autres réseaux mélangés et un ZIP.',
                            'h1': 'Comment télécharger plusieurs photos Flickr à la fois',
                            'lead': 'Cette page enregistre des photos Flickr publiques par lots : jusqu’à 33 '
                                    'liens, y compris les liens courts flic.kr, et un ZIP. Un album ou un '
                                    'photostream ne se télécharge pas avec un seul lien. Vous pouvez mélanger '
                                    'Instagram ou YouTube dans la même liste. Le site ne se connecte pas.',
                            'crumb': 'Flickr',
                            'tool': True,
                            'howto': [('Copiez chaque photo publique',
                                       'Ouvrez la page de la photo et copiez le lien, y compris s’il s’agit d’un '
                                       'court flic.kr.'),
                                      ('Ajoutez jusqu’à 33 liens',
                                       'Collez-les dans le téléchargeur Flickr ou sur la page d’accueil. Vous '
                                       'pouvez mélanger d’autres réseaux.'),
                                      ('Téléchargez un ZIP',
                                       'Laissez Auto. Appuyez sur Télécharger et laissez l’onglet ouvert.')],
                            'sections': [['Copier une photo publique',
                                          'Ouvrez la photo et copiez la barre d’adresse. Les liens courts flic.kr '
                                          'conviennent lorsqu’ils pointent vers une photo publique. Un '
                                          'photostream, un album ou un profil n’est pas parcouru : copiez chaque '
                                          'photo voulue.'],
                                         ['Une liste de photos, et des listes mélangées',
                                          'Ouvrez le <a href="/flickr-downloader/">téléchargeur Flickr</a> ou la '
                                          '<a href="/">page d’accueil</a>, collez jusqu’à 33 liens et appuyez une '
                                          'fois sur Télécharger. Auto enregistre l’image que Flickr montre à un '
                                          'visiteur non connecté. Vous pouvez ajouter Instagram ou YouTube dans le '
                                          'même ZIP ; Auto laisse les photos comme images et les vidéos en MP4.'],
                                         ['Limites et droits',
                                          'Les limites de ce site s’appliquent. Les photos sont enregistrées dans '
                                          'la taille publique que Flickr offre sans connexion. Premium n’invente '
                                          'pas un original plus grand si Flickr ne l’a pas montré. Une photo '
                                          'publique appartient toujours à son auteur : « public » n’est pas une '
                                          'autorisation de republication. Voir les <a '
                                          'href="/terms/">conditions</a>.'],
                                         ['Sur le téléphone et sur l’ordinateur',
                                          'Copiez le lien de la photo publique, y compris un flic.kr, et collez-le '
                                          'ici. Laissez l’onglet ouvert jusqu’à l’enregistrement du ZIP.'],
                                         ['Un lot mélangé réaliste',
                                          'Par exemple : quinze photos Flickr, quelques images Instagram et deux '
                                          'vidéos YouTube. Auto laisse chaque type à sa place, dans un ZIP.'],
                                         ['Ce qu’il ne faut pas attendre',
                                          'Cette page ne se connecte pas, n’étend pas un photostream ou un album à '
                                          'partir d’une seule URL, et ne vous donne pas des droits de '
                                          'réutilisation que vous n’avez pas déjà. Ne téléchargez que les photos '
                                          'que vous avez le droit d’enregistrer.'],
                                         ['Si une ligne échoue, et ce que contient le ZIP',
                                          'Une ligne Flickr échoue souvent parce que la photo est privée, réservée '
                                          'aux amis, a été supprimée, ou parce que l’adresse était un photostream '
                                          'ou un album. Découpez l’album en un lien de photo publique par image. '
                                          'failures.txt liste ce qui n’a pas fonctionné. Le ZIP contient les '
                                          'photos publiques qui ont été enregistrées, pas une miniature du flux.',
                                          'Voir aussi : <a href="/flickr-downloader/">téléchargeur Flickr</a>, <a '
                                          'href="/imgur-downloader/">Imgur</a>, <a '
                                          'href="/wikimedia-downloader/">Wikimedia</a>, <a '
                                          'href="/terms/">conditions</a>.']],
                            'faq': [('Un lien d’album télécharge-t-il toutes les photos ?',
                                     'Non. Ajoutez le lien de chaque photo publique, jusqu’à 33 sur la page '
                                     'gratuite.'),
                                    ('Les liens courts flic.kr fonctionnent-ils ?',
                                     'Oui, lorsqu’ils pointent vers une photo publique.'),
                                    ('Puis-je mélanger des liens Instagram ou YouTube ?',
                                     'Oui. Laissez Auto pour que les photos restent des images et les vidéos des '
                                     'MP4.'),
                                    ('Faut-il un compte Flickr ?',
                                     'Non. Seules les photos qui s’ouvrent sans connexion sont enregistrées.')]}},
 'de': {'/how-to/youtube/': {'title': 'Viele YouTube-Videos auf einmal herunterladen',
                             'desc': 'Laden Sie viele öffentliche YouTube-Videos oder Shorts auf einmal herunter. '
                                     'Bis zu 33 Links, gemischte Netze, eine ZIP.',
                             'h1': 'Viele YouTube-Videos auf einmal herunterladen',
                             'lead': 'Diese Seite ist ein Sammel-Downloader für YouTube: Sie fügen eine Liste '
                                     'öffentlicher Videos oder Shorts ein, bis zu 33 Links, und speichern eine '
                                     'ZIP. Instagram, TikTok oder andere Netze können in denselben Auftrag. Es ist '
                                     'kein Einzellink-Konverter und keine reine TikTok-Seite.',
                             'crumb': 'YouTube',
                             'tool': True,
                             'howto': [('Jeden YouTube-Link kopieren',
                                        'Kopieren Sie eine watch-, youtu.be- oder Shorts-Adresse für jedes '
                                        'öffentliche Video. Ein Playlist-Link speichert nur dieses Video.'),
                                       ('Die Liste aufbauen',
                                        'Fügen Sie bis zu 33 Links im YouTube-Downloader oder auf der Startseite '
                                        'ein. Andere unterstützte Netze dürfen dabei sein.'),
                                       ('Eine ZIP herunterladen',
                                        'Wählen Sie Auto, MP4 oder MP3. Tippen Sie auf Herunterladen und lassen '
                                        'Sie den Tab offen, bis der Browser die ZIP speichert.')],
                             'sections': [['Welche YouTube-Links Sie einfügen können',
                                           'Kopieren Sie den Link zu einem öffentlichen Video. Es funktionieren '
                                           'youtube.com/watch?v=…, die kurze Form youtu.be/… und '
                                           'youtube.com/shorts/…. Normale Querformat-Videos und Hochformat-Shorts '
                                           'dürfen in derselben Liste stehen. Auch ein '
                                           'youtube-nocookie.com-Einbettungslink, der auf ein öffentliches Video '
                                           'zeigt, wird akzeptiert.',
                                           'Ein Link, der eine Playlist, einen Kanal oder die YouTube-Startseite '
                                           'öffnet, ist keine einzelne Datei. Ist die Adresse ein Video innerhalb '
                                           'einer Playlist (sie hat weiter eine watch?v=-ID), wird nur dieses '
                                           'Video gespeichert, nicht der Rest. Für mehrere Videos aus einer '
                                           'Playlist kopieren Sie jeden Link in eine eigene Zeile, bis zu 33 auf '
                                           'der kostenlosen Seite.',
                                           'Diese Seite meldet sich nie bei Google an. Private Videos, '
                                           'Mitglieder-Videos, gekaufte Filme und altersbeschränkte Videos mit '
                                           '„Anmelden, um das Alter zu bestätigen“ können nicht gespeichert '
                                           'werden. Ein Livestream, der noch nicht beendet ist, oder ein vom '
                                           'Uploader entferntes Video scheitert nur in dieser Zeile.'],
                                          ['Eine Liste bauen, statt einen Download zu wiederholen',
                                           'Öffnen Sie den <a href="/youtube-downloader/">YouTube-Downloader</a> '
                                           'oder die <a href="/">Startseite</a>. Fügen Sie den ersten Link in das '
                                           'erste Feld ein. Tippen Sie für jede weitere Adresse auf Link '
                                           'hinzufügen, oder fügen Sie einen Block in ein Feld ein — er teilt sich '
                                           'selbst in Zeilen. Die kostenlose Seite erlaubt 33 Zeilen in einem '
                                           'Auftrag. Tippen Sie dann einmal auf Herunterladen und lassen Sie den '
                                           'Tab offen, bis der Browser eine ZIP speichert.',
                                           'Das ist der Sinn eines Sammel-Downloaders. Eine typische „YouTube zu '
                                           'MP4“-Seite nimmt eine Adresse, gibt eine Datei und verlangt, dass Sie '
                                           'von vorn beginnen. Für einen Ordner mit Vorlesungen, eine Reihe Shorts '
                                           'oder eine Mischung aus YouTube und TikTok ist die Liste auf dieser '
                                           'Seite der kürzere Weg.'],
                                          ['Qualität, Dauer und Shorts',
                                           'Auf der kostenlosen Seite endet Video bei 720p. Die Kappe gilt für die '
                                           'kürzere Seite, daher kann ein Querformat 1280×720 und ein '
                                           'Hochformat-Short 720×1280 sein. Premium erlaubt bis 1080p. Die Seite '
                                           'bevorzugt gewöhnliche MP4-Dateien, wenn YouTube sie anbietet.',
                                           'Ein kostenloser Download stoppt bei etwa 10 Minuten (600 Sekunden). '
                                           'Premium erlaubt etwa 60 Minuten. Ein längeres Video wird in dieser '
                                           'Zeile abgelehnt; der Rest der Liste wird trotzdem fertig. Von einer '
                                           'Adresse aus können Sie etwa 120 Links pro Stunde starten. Premium mit '
                                           'Anmeldung (und die monatliche Kappe mit Anmeldung generell) umfasst '
                                           '500 Links je Kalendermonat, gezählt in UTC. Nach dieser Kappe laufen '
                                           'Downloads zu den kostenlosen Limits weiter, bis der Monat neu beginnt.',
                                           'Wählen Sie Auto oder Video (MP4), um das Bild zu behalten. Wählen Sie '
                                           'Audio (MP3), um nur den Ton zu behalten, mit 192 kbps; siehe <a '
                                           'href="/youtube-to-mp3/">YouTube zu MP3</a>. Auto ist die richtige '
                                           'Wahl, wenn dieselbe Liste auch Instagram-Fotos oder andere Stillbilder '
                                           'enthält, denn der MP3-Modus überspringt Fotos.'],
                                          ['YouTube mit anderen Netzen mischen',
                                           'Sie können YouTube-Links im selben Auftrag mit öffentlichen '
                                           'Instagram-Reels, TikTok-Videos, Facebook, X-Beiträgen, Reddit-Clips, '
                                           'Vimeo, Dailymotion oder Bildern von Imgur, Flickr oder Wikimedia '
                                           'kombinieren. Auto lässt jedes Element in einem sinnvollen Format: '
                                           'YouTube als MP4, Fotos als Bilder. Eine ZIP kommt trotzdem im Browser '
                                           'an. Diese gemischte ZIP ist der Hauptunterschied zu einem reinen '
                                           'YouTube- oder TikTok-Tool.'],
                                          ['Wenn eine YouTube-Zeile scheitert',
                                           'Lesen Sie die Meldung in dieser Zeile. Sie wird auch in failures.txt '
                                           'in der ZIP kopiert. Häufige Fälle: Das Video ist privat oder '
                                           'altersbeschränkt; es ist länger als Ihr Tarif; YouTube bittet zu '
                                           'bestätigen, dass Sie kein Bot sind (warten und den Link erneut '
                                           'versuchen); oder es wurde nichts Öffentliches gefunden (einmal erneut '
                                           'versuchen — eine kurze Störung kommt vor). Eine fehlgeschlagene Zeile '
                                           'bricht die anderen Links nicht ab.',
                                           'Siehe auch: <a href="/youtube-downloader/">YouTube-Downloader</a>, <a '
                                           'href="/youtube-shorts-downloader/">Shorts</a>, <a '
                                           'href="/troubleshooting/">Download-Fehler</a>, <a '
                                           'href="/limits/">Limits</a>.']],
                             'faq': [('Lädt ein Playlist-Link jedes Video herunter?',
                                      'Nein. Ist der Link ein Video in einer Playlist, wird nur dieses Video '
                                      'gespeichert. Kopieren Sie jedes gewünschte Video, bis zu 33 auf der '
                                      'kostenlosen Seite.'),
                                     ('Werden Shorts in 720p gespeichert?',
                                      'Ja, bis zu 720×1280 auf der kostenlosen Seite, weil die Kappe auf der '
                                      'kürzeren Seite liegt. Premium erlaubt bis 1080p.'),
                                     ('Kann ich TikTok- oder Instagram-Links mit YouTube mischen?',
                                      'Ja. Ein gemischter Auftrag erzeugt trotzdem eine ZIP.'),
                                     ('Warum ist ein Video gescheitert, die anderen nicht?',
                                      'Jeder Link wird für sich behandelt. Lesen Sie diese Zeile und failures.txt. '
                                      'Häufige Ursachen sind ein privates, altersbeschränktes oder zu langes '
                                      'Video.')]},
        '/how-to/instagram/': {'title': 'Viele Instagram-Videos auf einmal herunterladen',
                               'desc': 'Laden Sie viele öffentliche Instagram-Reels, Beiträge und Karussells auf '
                                       'einmal herunter. Bis zu 33 Links, gemischte Netze, eine ZIP.',
                               'h1': 'Viele Instagram-Videos auf einmal herunterladen',
                               'lead': 'Diese Seite speichert öffentliche Instagram-Reels, Videos, Fotos und '
                                       'Karussells in einem Auftrag: bis zu 33 Links und eine ZIP. YouTube, TikTok '
                                       'oder andere Netze dürfen in derselben Liste stehen. Die Seite meldet sich '
                                       'nicht an, deshalb werden weder Stories noch Highlights noch private Konten '
                                       'heruntergeladen.',
                               'crumb': 'Instagram',
                               'tool': True,
                               'howto': [('Jeden öffentlichen Beitrag kopieren',
                                          'Öffnen Sie in Instagram den Beitrag, tippen Sie auf das Flugzeug oder '
                                          'die drei Punkte und wählen Sie Link kopieren. Ein kurzer Link gilt '
                                          'ebenfalls.'),
                                         ('Bis zu 33 Links hinzufügen',
                                          'Fügen Sie sie im Instagram-Downloader oder auf der Startseite ein. '
                                          'Reels, Fotos und andere Netze dürfen gemischt werden.'),
                                         ('Eine ZIP herunterladen',
                                          'Lassen Sie Auto. Tippen Sie auf Herunterladen und lassen Sie den Tab '
                                          'offen, bis der Browser die ZIP speichert.')],
                               'sections': [['Welche Instagram-Links funktionieren',
                                             'Kopieren Sie den Link zu einem öffentlichen Beitrag oder Reel. Volle '
                                             'instagram.com-Adressen und die kurzen Links aus dem Teilen-Menü '
                                             'gelten. Ein Profil, ein Hashtag oder der Markierungen-Tab ist keine '
                                             'Datei: Diese Seite durchsucht kein Konto, um die Liste für Sie zu '
                                             'bauen.',
                                             'Ein Karussell wird als eine Datei je Folie gespeichert, in der '
                                             'Reihenfolge. Eine Video-Folie wird als MP4 neben den Fotos '
                                             'gespeichert. Stories und Highlights werden nicht unterstützt, weil '
                                             'sich die Seite nicht bei Instagram anmeldet.'],
                                            ['Reels, Fotos und Karussells in einer Liste',
                                             'Sie können Reels, Videobeiträge, Fotos und Karussells im selben '
                                             'Auftrag mischen. Auto lässt Reels und Videos als MP4 und Fotos als '
                                             'Bilder. Wenn Sie Audio (MP3) wählen, wird der Ton der Videos mit 192 '
                                             'kbps extrahiert und Fotos werden übersprungen; nutzen Sie Auto, wenn '
                                             'die Liste auch Bilder enthält.',
                                             'Öffnen Sie den <a '
                                             'href="/instagram-downloader/">Instagram-Downloader</a> oder die <a '
                                             'href="/">Startseite</a>, fügen Sie die Links ein und tippen Sie '
                                             'einmal auf Herunterladen.'],
                                            ['Warum eine Liste bei Instagram zählt',
                                             'Die meisten Instagram-Tools nehmen einen einzelnen Link und geben '
                                             'eine Datei zurück. Für zwanzig Reels und ein paar Fotos würden Sie '
                                             'dieselben Schritte immer wiederholen. Hier ist die Liste die '
                                             'Aufgabe: bis zu 33 Zeilen auf der kostenlosen Seite, eine ZIP, und '
                                             'fehlgeschlagene Zeilen brechen den Rest nicht ab.'],
                                            ['Instagram mit anderen Netzen mischen',
                                             'Im selben Auftrag können Sie YouTube-, TikTok-, Facebook- oder '
                                             'andere unterstützte Videos hinzufügen. Auto behält jeden Dateityp '
                                             'bei. Diese gemischte ZIP kann ein reiner Instagram-Downloader nicht '
                                             'liefern.'],
                                            ['Am Telefon und am Computer',
                                             'In der App öffnen Sie den öffentlichen Beitrag, tippen auf das '
                                             'Papierflugzeug oder die drei Punkte und wählen Link kopieren. Am '
                                             'Computer öffnen Sie den Beitrag auf instagram.com und kopieren die '
                                             'Adressleiste. Wenn Instagram vor der Anzeige eine Anmeldung '
                                             'verlangt, kann diese Seite den Beitrag ebenfalls nicht öffnen: '
                                             'Prüfen Sie den Link in einem privaten Fenster ohne Konto.'],
                                            ['Ein realistischer gemischter Auftrag',
                                             'Zum Beispiel: zehn Reels, fünf Karussells, ein paar YouTube-Shorts '
                                             'und zwei TikToks, insgesamt bis zu 33. Auto speichert jedes Reel als '
                                             'MP4, jede Karussell-Folie als Datei und Videos anderer Netze als '
                                             'Video. Wenn Instagram einige Zeilen drosselt, versuchen Sie nur '
                                             'diese erneut, nicht die ganze Liste.'],
                                            ['Was Sie nicht erwarten sollten',
                                             'Diese Seite meldet sich nicht an, lädt keine Stories oder Highlights '
                                             'und macht aus einem Profil keine Liste aller Beiträge. Wenn '
                                             'Instagram Anfragen verlangsamt („Die Seite begrenzt Downloads '
                                             'gerade“), warten Sie ein paar Minuten und versuchen Sie nur die '
                                             'fehlgeschlagenen Zeilen erneut; senden Sie nicht den ganzen Auftrag '
                                             'noch einmal, sonst erreichen Sie auch die Stundenkappe.',
                                             'Siehe auch: <a '
                                             'href="/instagram-downloader/">Instagram-Downloader</a>, <a '
                                             'href="/instagram-reels-downloader/">Reels</a>, <a '
                                             'href="/instagram-carousel-downloader/">Karussells</a>, <a '
                                             'href="/troubleshooting/">Download-Fehler</a>.']],
                               'faq': [('Kann ich Stories oder Highlights herunterladen?',
                                        'Nein. Die Seite meldet sich nicht bei Instagram an, deshalb werden sie '
                                        'übersprungen.'),
                                       ('Warum ist Instagram nach ein paar Reels gescheitert?',
                                        'Instagram drosselt manchmal Rechenzentrumsadressen. Warten Sie ein paar '
                                        'Minuten und versuchen Sie nur die fehlgeschlagenen Zeilen erneut.'),
                                       ('Werden Karussells unterstützt?',
                                        'Ja. Jede Folie wird als eigene Datei gespeichert, in der Reihenfolge.'),
                                       ('Kann ich YouTube-Links mit Reels mischen?',
                                        'Ja. Gemischte Aufträge werden unterstützt und erzeugen trotzdem eine '
                                        'ZIP.')]},
        '/how-to/tiktok/': {'title': 'Viele TikTok-Videos auf einmal herunterladen',
                            'desc': 'Laden Sie viele öffentliche TikTok-Videos auf einmal herunter, meist ohne '
                                    'Wasserzeichen, oder mischen Sie sie mit YouTube und Instagram in einer ZIP.',
                            'h1': 'Viele TikTok-Videos auf einmal herunterladen',
                            'lead': 'Diese Seite speichert viele öffentliche TikTok-Videos auf einmal, bis zu 33 '
                                    'Links, in einer ZIP. Die Datei kommt meist ohne Wasserzeichen, wenn TikTok '
                                    'diese Version ausliefert. YouTube oder Instagram dürfen im selben Auftrag '
                                    'stehen. Es ist keine reine TikTok-Seite.',
                            'crumb': 'TikTok',
                            'tool': True,
                            'howto': [('Jedes öffentliche TikTok kopieren',
                                       'Tippen Sie in der App auf Teilen und dann auf Link kopieren. Ein kurzer '
                                       'vm.tiktok.com-Link gilt ebenfalls.'),
                                      ('Eine Liste einfügen',
                                       'Fügen Sie bis zu 33 Links im TikTok-Downloader oder auf der Startseite '
                                       'hinzu. Andere Netze dürfen dabei sein.'),
                                      ('Eine ZIP herunterladen',
                                       'Lassen Sie Auto, oder wählen Sie MP3, wenn Sie nur den Ton wollen. Tippen '
                                       'Sie auf Herunterladen und lassen Sie den Tab offen.')],
                            'sections': [['Einen öffentlichen TikTok-Link kopieren',
                                          'Öffnen Sie in der App das öffentliche Video, tippen Sie auf Teilen und '
                                          'dann auf Link kopieren. Ein kurzer vm.tiktok.com-Link aus diesem Menü '
                                          'gilt. Am Computer öffnen Sie das Video auf tiktok.com und kopieren die '
                                          'Adressleiste. Wenn TikTok vor der Wiedergabe eine Anmeldung verlangt, '
                                          'kann dieser Downloader es ebenfalls nicht öffnen.'],
                                         ['Viele TikToks, ein Tipp auf Herunterladen',
                                          'Öffnen Sie den <a href="/tiktok-downloader/">TikTok-Downloader</a> oder '
                                          'die <a href="/">Startseite</a>, fügen Sie bis zu 33 Links ein und '
                                          'tippen Sie einmal auf Herunterladen. Eine reine TikTok-Seite würde Sie '
                                          'denselben Schritt für jede Adresse wiederholen lassen. Hier ist die '
                                          'Liste die Aufgabe, und fehlgeschlagene Zeilen brechen den Rest nicht '
                                          'ab.'],
                                         ['Fotos, MP3 und gemischte Aufträge',
                                          'Öffentliche Foto-Diashows werden als Bilder gespeichert, eine Datei je '
                                          'Folie, wenn Sie Auto lassen. Audio (MP3) extrahiert den Ton der Videos '
                                          'mit 192 kbps und überspringt Fotos; siehe auch <a '
                                          'href="/tiktok-to-mp3/">TikTok zu MP3</a>. Sie können YouTube, Instagram '
                                          'oder andere Netze in dieselbe ZIP aufnehmen. Auto behält jeden Dateityp '
                                          'bei.'],
                                         ['Limits und Fehler',
                                          'Auf der kostenlosen Seite: 33 Links, Video bis 720p und etwa 10 '
                                          'Minuten. Premium (28 $ im Monat oder 120 $ im Jahr) erlaubt 100 Links, '
                                          '1080p und etwa 60 Minuten, mit 500 Links je Kalendermonat für das '
                                          'angemeldete Konto. TikTok-Stories werden nicht unterstützt. Eine '
                                          'fehlgeschlagene Zeile steht in failures.txt; der Rest wird fertig.',
                                          'Wenn ein Video ohne Anmeldung nicht verfügbar ist, scheitert diese '
                                          'Zeile. Versuchen Sie nur diesen Link erneut, nachdem Sie ihn in einem '
                                          'privaten Fenster geprüft haben.'],
                                         ['Am Telefon und am Computer',
                                          'Am Telefon nutzen Sie Teilen und Link kopieren. Am Computer kopieren '
                                          'Sie die tiktok.com-Adresse. Es ist keine Erweiterung nötig. Lassen Sie '
                                          'den Tab offen, bis der Browser die ZIP speichert; auf dem iPhone '
                                          'schauen Sie in Dateien.'],
                                         ['Ein realistischer gemischter Auftrag',
                                          'Zum Beispiel: fünfzehn TikToks, fünf Reels und ein paar Shorts, '
                                          'insgesamt bis zu 33. Auto speichert jedes Video als MP4 und eine '
                                          'Foto-Diashow als Bilder. Die ZIP kommt im Browser an; wenn TikTok eine '
                                          'Zeile überspringt, versuchen Sie nur diese erneut.'],
                                         ['Was Sie nicht erwarten sollten',
                                          'Diese Seite ist keine reine TikTok-Seite und meldet sich nicht an, '
                                          'öffnet also weder private Videos noch Stories. Das Wasserzeichen '
                                          'entfällt, wenn TikTok eine Datei ohne Wasserzeichen ausliefert; das '
                                          'können wir nicht für jedes Video versprechen. Laden Sie nur herunter, '
                                          'was Sie speichern dürfen.',
                                          'Siehe auch: <a href="/tiktok-downloader/">TikTok-Downloader</a>, <a '
                                          'href="/tiktok-to-mp3/">TikTok zu MP3</a>, <a '
                                          'href="/compare-downloaders/">Downloader vergleichen</a>, <a '
                                          'href="/troubleshooting/">Download-Fehler</a>.']],
                            'faq': [('Ist das eine reine TikTok-Seite?',
                                     'Nein. TikTok ist eines von zwölf dokumentierten Netzen, und Sie können sie '
                                     'in einem Auftrag mischen.'),
                                    ('Wird das Wasserzeichen entfernt?',
                                     'Meistens, wenn TikTok diese Datei ohne Wasserzeichen ausliefert. Das ist '
                                     'nicht bei jedem Video garantiert.'),
                                    ('Kann ich TikTok-Stories herunterladen?',
                                     'Nein. Die Seite meldet sich nicht an, deshalb werden Stories übersprungen.'),
                                    ('Kann ich viele TikToks auf einmal als MP3 speichern?',
                                     'Ja. Wählen Sie Audio (MP3); der Ton wird mit 192 kbps gespeichert, bis zu 33 '
                                     'Links auf der kostenlosen Seite.')]},
        '/how-to/facebook/': {'title': 'Viele Facebook-Videos auf einmal herunterladen',
                              'desc': 'Laden Sie viele öffentliche Facebook-Videos oder Fotos auf einmal herunter. '
                                      'Bis zu 33 Links, gemischte Netze und eine ZIP.',
                              'h1': 'Viele Facebook-Videos auf einmal herunterladen',
                              'lead': 'Diese Seite speichert öffentliche Facebook-Videos und Fotos in einem '
                                      'Auftrag: bis zu 33 Links und eine ZIP. Pro Video wird nur eine Datei '
                                      'gespeichert, in HD wenn Facebook sie anbietet. Instagram oder YouTube '
                                      'dürfen in derselben Liste stehen. Die Seite meldet sich nicht an.',
                              'crumb': 'Facebook',
                              'tool': True,
                              'howto': [('Jeden öffentlichen Beitrag kopieren',
                                         'Öffnen Sie den öffentlichen Beitrag und kopieren Sie den Link (Teilen '
                                         'und Link kopieren, oder die Leiste: facebook.com oder fb.watch).'),
                                        ('Bis zu 33 Links hinzufügen',
                                         'Fügen Sie sie im Facebook-Downloader oder auf der Startseite ein. Andere '
                                         'Netze dürfen dabei sein.'),
                                        ('Eine ZIP herunterladen',
                                         'Lassen Sie Auto. Tippen Sie auf Herunterladen und lassen Sie den Tab '
                                         'offen, bis der Browser die ZIP speichert.')],
                              'sections': [['Einen öffentlichen Facebook-Link kopieren',
                                            'Öffnen Sie das öffentliche Video oder Foto und kopieren Sie den Link. '
                                            'Adressen von facebook.com und kurze fb.watch-Links gelten. Prüfen Sie '
                                            'den Link in einem privaten Fenster: Wenn Facebook eine Anmeldung '
                                            'verlangt, kann diese Seite ihn ebenfalls nicht öffnen. Beiträge nur '
                                            'für Freunde oder in einer geschlossenen Gruppe werden übersprungen.'],
                                           ['Eine Datei pro Video, in einem Auftrag',
                                            'Für jedes öffentliche Video wird nur eine Datei gespeichert: die '
                                            'beste, die Facebook der Öffentlichkeit anbietet, in HD wenn sie '
                                            'existiert. Es werden nicht eine SD- und eine HD-Kopie desselben '
                                            'Videos geliefert. Öffentliche Fotos werden als Bilder gespeichert, '
                                            'wenn Sie Auto lassen.',
                                            'Öffnen Sie den <a '
                                            'href="/facebook-downloader/">Facebook-Downloader</a> oder die <a '
                                            'href="/">Startseite</a>, fügen Sie bis zu 33 Links ein und tippen Sie '
                                            'einmal auf Herunterladen.'],
                                           ['Warum eine Liste sinnvoll ist',
                                            'Ein Einzellink-Tool würde Sie denselben Schritt für jeden Beitrag '
                                            'wiederholen lassen. Hier bauen Sie die Liste einmal, mischen Netze '
                                            'wenn Sie wollen, und erhalten eine ZIP. Fehlgeschlagene Zeilen werden '
                                            'vermerkt; der Rest wird fertig.'],
                                           ['Limits und typische Fehler',
                                            'Es gelten die Limits dieser Seite: 33 Links und 720p auf der '
                                            'kostenlosen Seite, 100 und 1080p mit Premium, etwa 10 oder 60 '
                                            'Minuten, etwa 120 Links pro Stunde, und 500 im Monat für das '
                                            'angemeldete Konto. Eine Facebook-Zeile scheitert oft, weil der '
                                            'Beitrag nur für Freunde ist, in einer geschlossenen Gruppe liegt oder '
                                            'eine Anmeldung verlangt. Prüfen Sie das in einem privaten Fenster, '
                                            'bevor Sie es erneut versuchen.'],
                                           ['Am Telefon und am Computer',
                                            'In der App nutzen Sie Teilen und Link kopieren. Am Computer kopieren '
                                            'Sie die Adressleiste. Installieren Sie keine Erweiterung. Lassen Sie '
                                            'den Tab offen, bis die ZIP gespeichert ist.'],
                                           ['Ein realistischer gemischter Auftrag',
                                            'Zum Beispiel: acht öffentliche Facebook-Videos, ein paar Fotos, ein '
                                            'paar Reels und zwei YouTube-Videos. Auto lässt jedes Video als ein '
                                            'MP4 (die beste öffentliche Datei) und Fotos als Bilder, in einer '
                                            'ZIP.'],
                                           ['Was Sie nicht erwarten sollten',
                                            'Diese Seite meldet sich nicht bei Facebook an, öffnet keine Beiträge '
                                            'nur für Freunde oder Gruppen und liefert nicht eine SD- und eine '
                                            'HD-Datei desselben Videos. Private Profile werden übersprungen. Laden '
                                            'Sie nur herunter, was Sie speichern dürfen.'],
                                           ['Wenn eine Zeile scheitert, und was in der ZIP liegt',
                                            'Ist der Beitrag öffentlich und scheitert trotzdem, warten Sie ein '
                                            'paar Minuten und versuchen Sie nur diese Adresse erneut; der Rest '
                                            'kann schon in der ersten ZIP sein. failures.txt listet die Adressen, '
                                            'die nicht funktioniert haben.',
                                            'Die ZIP enthält ein MP4 je öffentlichem Video (die beste Datei, HD '
                                            'wenn vorhanden) und ein Bild je öffentlichem Foto. Eine zweite, '
                                            'schlechtere Kopie, Kommentare und das Profil der Person sind nicht '
                                            'enthalten.',
                                            'Siehe auch: <a href="/facebook-downloader/">Facebook-Downloader</a>, '
                                            '<a href="/facebook-photo-downloader/">Facebook-Fotos</a>, <a '
                                            'href="/troubleshooting/">Download-Fehler</a>, <a '
                                            'href="/limits/">Limits</a>.']],
                              'faq': [('Bekomme ich SD und HD zusammen?',
                                       'Nein. Es wird nur die beste öffentliche Datei gespeichert, in HD wenn '
                                       'Facebook sie anbietet.'),
                                      ('Kann ich ein privates Video herunterladen?',
                                       'Nein. Die Seite meldet sich nicht bei Facebook an.'),
                                      ('Kann ich Instagram- oder YouTube-Links mischen?',
                                       'Ja. Gemischte Aufträge werden unterstützt und erzeugen trotzdem eine ZIP.'),
                                      ('Und Facebook-Fotos?',
                                       'Öffentliche Fotobeiträge werden als Bilder gespeichert, wenn Sie Auto '
                                       'lassen.')]},
        '/how-to/x/': {'title': 'Viele X-Videos auf einmal herunterladen',
                       'desc': 'Laden Sie viele öffentliche X-Videos und -Bilder (Twitter) auf einmal herunter. '
                               'Bis zu 33 Links, gemischte Netze und eine ZIP.',
                       'h1': 'Viele X-Videos auf einmal herunterladen',
                       'lead': 'Diese Seite speichert öffentliche X-Videos und -Bilder (Twitter) in einem Auftrag: '
                               'bis zu 33 Links und eine ZIP. Adressen von x.com und twitter.com gelten. TikTok '
                               'oder YouTube dürfen in derselben Liste stehen. Die Seite meldet sich nicht an.',
                       'crumb': 'X',
                       'tool': True,
                       'howto': [('Jeden öffentlichen Status kopieren',
                                  'Tippen Sie in der App auf Teilen und dann auf Link kopieren, oder kopieren Sie '
                                  'die Adresse von x.com oder twitter.com.'),
                                 ('Die Liste aufbauen',
                                  'Fügen Sie bis zu 33 Links im X-Downloader oder auf der Startseite ein. Andere '
                                  'Netze dürfen dabei sein.'),
                                 ('Eine ZIP herunterladen',
                                  'Lassen Sie Auto. Tippen Sie auf Herunterladen und lassen Sie den Tab offen, bis '
                                  'der Browser die ZIP speichert.')],
                       'sections': [['Einen öffentlichen Beitrag kopieren',
                                     'Öffnen Sie in der X-App den öffentlichen Beitrag, tippen Sie auf Teilen und '
                                     'dann auf Link kopieren. Am Computer kopieren Sie die Status-Adresse auf '
                                     'x.com oder twitter.com. Beide Domains gelten. Wenn ein Browser ohne '
                                     'Anmeldung den Beitrag nicht öffnet, kann dieser Downloader es ebenfalls '
                                     'nicht.'],
                                    ['Eine Liste von Beiträgen, eine ZIP',
                                     'Öffnen Sie den <a href="/twitter-downloader/">X-Downloader</a> oder die <a '
                                     'href="/">Startseite</a>, fügen Sie bis zu 33 Links hinzu und tippen Sie '
                                     'einmal auf Herunterladen. Hat ein Beitrag mehrere Bilder, wird jedes als '
                                     'eigene Datei gespeichert. Ein Thread oder ein Profil wird nicht vollständig '
                                     'durchlaufen: Kopieren Sie jeden gewünschten Status.'],
                                    ['Netze mischen und Limits',
                                     'Sie können TikTok, YouTube oder andere Netze im selben Auftrag hinzufügen. '
                                     'Es gelten die Limits dieser Seite (33 oder 100 Links, 720p oder 1080p, etwa '
                                     '10 oder 60 Minuten, 500 im Monat mit Anmeldung). Auto lässt Videos als MP4 '
                                     'und Fotos als Bilder. Audio (MP3) überspringt Fotos.'],
                                    ['Am Telefon und am Computer',
                                     'Am Telefon nutzen Sie Teilen und Link kopieren. Am Computer kopieren Sie die '
                                     'Adressleiste. Es ist keine Erweiterung nötig. Lassen Sie den Tab offen, bis '
                                     'die ZIP gespeichert ist; auf dem iPhone schauen Sie in Dateien.'],
                                    ['Ein realistischer gemischter Auftrag',
                                     'Zum Beispiel: zehn X-Status mit Video oder Fotos, ein paar TikToks und zwei '
                                     'YouTube-Videos. Auto speichert jede Datei im passenden Format, in einer '
                                     'ZIP.'],
                                    ['Was Sie nicht erwarten sollten',
                                     'Diese Seite meldet sich nicht an, öffnet keine geschützten Konten und lädt '
                                     'kein Profil und keinen ganzen Thread aus einem einzelnen Link. Laden Sie nur '
                                     'herunter, was Sie speichern dürfen.'],
                                    ['Wenn eine Zeile scheitert, und was in der ZIP liegt',
                                     'Eine X-Zeile scheitert oft, weil der Beitrag von einem geschützten Konto '
                                     'stammt, gelöscht wurde oder eine Anmeldung verlangt. Prüfen Sie das in einem '
                                     'privaten Fenster. failures.txt listet die Adressen, die nicht funktioniert '
                                     'haben. Die ZIP enthält die öffentlichen Videos und Bilder, nicht die '
                                     'Kommentare und nicht das Profil.',
                                     'Siehe auch: <a href="/twitter-downloader/">X-Downloader</a>, <a '
                                     'href="/twitter-photo-downloader/">X-Fotos</a>, <a '
                                     'href="/troubleshooting/">Download-Fehler</a>.']],
                       'faq': [('Gelten Links von x.com und twitter.com?',
                                'Ja. Beide zeigen auf denselben öffentlichen Beitrag und werden akzeptiert.'),
                               ('Kann ich ein geschütztes Konto herunterladen?',
                                'Nein. Die Seite meldet sich nicht an, deshalb werden nur Beiträge gespeichert, '
                                'die ohne Konto öffnen.'),
                               ('Kann ich TikTok oder YouTube in derselben ZIP mischen?',
                                'Ja. Gemischte Aufträge werden unterstützt und erzeugen trotzdem eine ZIP.'),
                               ('Was ist, wenn ein Beitrag mehrere Bilder hat?',
                                'Jedes öffentliche Bild wird als eigene Datei in der ZIP gespeichert.')]},
        '/how-to/pinterest/': {'title': 'Viele Pinterest-Pins auf einmal herunterladen',
                               'desc': 'Laden Sie viele öffentliche Pinterest-Pins auf einmal herunter: Fotos, '
                                       'Karussells oder Videos, bis zu 33 Links, gemischte Netze, eine ZIP.',
                               'h1': 'Viele Pinterest-Pins auf einmal herunterladen',
                               'lead': 'Diese Seite speichert öffentliche Pinterest-Pins in einem Auftrag: ein '
                                       'Bild, die Folien eines Karussells oder ein Video, bis zu 33 Links und eine '
                                       'ZIP. Ein Board- oder Profil-Link lädt nicht alle Pins herunter. Flickr '
                                       'oder Imgur dürfen in derselben Liste stehen.',
                               'crumb': 'Pinterest',
                               'tool': True,
                               'howto': [('Jeden Pin-Link kopieren',
                                          'Öffnen Sie den öffentlichen Pin und kopieren Sie die Adresse, nicht den '
                                          'Link des Boards oder des Profils.'),
                                         ('Bis zu 33 Links hinzufügen',
                                          'Fügen Sie sie im Pinterest-Downloader oder auf der Startseite ein. '
                                          'Andere Netze dürfen dabei sein.'),
                                         ('Eine ZIP herunterladen',
                                          'Lassen Sie Auto. Tippen Sie auf Herunterladen und lassen Sie den Tab '
                                          'offen, bis der Browser die ZIP speichert.')],
                               'sections': [['Einen öffentlichen Pin kopieren',
                                             'Öffnen Sie den Pin und kopieren Sie den Link dieser Seite. Ein '
                                             'Board, ein Profil oder eine Suche wird nicht durchlaufen: Kopieren '
                                             'Sie jeden gewünschten Pin, bis zu 33 auf der kostenlosen Seite. Wenn '
                                             'Pinterest eine Anmeldung verlangt, um den Pin zu sehen, öffnet diese '
                                             'Seite ihn ebenfalls nicht.'],
                                            ['Viele Pins in einem Auftrag',
                                             'Öffnen Sie den <a '
                                             'href="/pinterest-downloader/">Pinterest-Downloader</a> oder die <a '
                                             'href="/">Startseite</a>, fügen Sie die Liste ein und tippen Sie '
                                             'einmal auf Herunterladen. Ein Foto-Pin wird als Bild gespeichert, '
                                             'ein Karussell als eine Datei je Folie und ein Video-Pin als MP4, '
                                             'wenn Sie Auto lassen.'],
                                            ['Limits und Rechte',
                                             'Es gelten die Limits dieser Seite. Ein öffentlicher Pin gehört '
                                             'weiter seiner Urheberin oder seinem Urheber: „öffentlich“ ist keine '
                                             'Erlaubnis zur Weiterveröffentlichung. Laden Sie nur herunter, was '
                                             'Sie speichern dürfen. Siehe auch die <a '
                                             'href="/terms/">Nutzungsbedingungen</a>.'],
                                            ['Am Telefon und am Computer',
                                             'In der App öffnen Sie den Pin und nutzen Teilen oder kopieren den '
                                             'Link. Am Computer kopieren Sie die Adressleiste von pinterest.com. '
                                             'Lassen Sie den Tab offen, bis die ZIP gespeichert ist.'],
                                            ['Ein realistischer gemischter Auftrag',
                                             'Zum Beispiel: zwölf Foto-Pins, ein paar Video-Pins, drei '
                                             'Flickr-Fotos und zwei Imgur-Bilder. Auto lässt jede Datei in ihrem '
                                             'Typ, in einer ZIP.'],
                                            ['Was Sie nicht erwarten sollten',
                                             'Diese Seite meldet sich nicht an, lädt kein ganzes Board mit einem '
                                             'einzigen Link und gibt Ihnen keine Nutzungsrechte, die Sie nicht '
                                             'schon haben.'],
                                            ['Wenn eine Zeile scheitert, und was in der ZIP liegt',
                                             'Ein Pin wird oft übersprungen, weil er privat ist, gelöscht wurde '
                                             'oder der Link zu einem Board statt zu einem Pin führte. Teilen Sie '
                                             'das Board in einen Link je Pin. failures.txt listet, was nicht '
                                             'funktioniert hat. Die ZIP enthält die Dateien der öffentlichen Pins, '
                                             'nicht das ganze Board.',
                                             'Siehe auch: <a '
                                             'href="/pinterest-downloader/">Pinterest-Downloader</a>, <a '
                                             'href="/pinterest-video-downloader/">Pinterest-Videos</a>, <a '
                                             'href="/troubleshooting/">Download-Fehler</a>.']],
                               'faq': [('Kann ich ein ganzes Board mit einem Link laden?',
                                        'Nein. Fügen Sie den Link jedes öffentlichen Pins hinzu, bis zu 33 auf der '
                                        'kostenlosen Seite.'),
                                       ('Werden Video-Pins unterstützt?',
                                        'Ja. Sie werden als MP4 gespeichert, wenn Sie Auto lassen, oder als MP3, '
                                        'wenn Sie Audio wählen.'),
                                       ('Kann ich Flickr- oder Imgur-Links mischen?',
                                        'Ja. Lassen Sie Auto, damit Fotos Bilder bleiben und Videos MP4.'),
                                       ('Warum wurde ein Pin übersprungen?',
                                        'Er kann privat oder gelöscht sein, oder der Link führte zu einem Board. '
                                        'Lesen Sie diese Zeile und failures.txt.')]},
        '/how-to/reddit/': {'title': 'Viele Reddit-Videos auf einmal herunterladen',
                            'desc': 'Laden Sie viele öffentliche Reddit-Videos, Bilder und Galerien auf einmal '
                                    'herunter, ohne Anmeldung, bis zu 33 Links und eine ZIP.',
                            'h1': 'Viele Reddit-Videos auf einmal herunterladen',
                            'lead': 'Diese Seite speichert öffentliche Reddit-Videos, Bilder und Galerien in einem '
                                    'Auftrag, ohne Anmeldung: bis zu 33 Links und eine ZIP. Reine Textbeiträge '
                                    'haben keine Datei. YouTube oder Imgur dürfen in derselben Liste stehen.',
                            'crumb': 'Reddit',
                            'tool': True,
                            'howto': [('Jeden öffentlichen Beitrag kopieren',
                                       'Öffnen Sie den öffentlichen Beitrag und kopieren Sie die '
                                       'reddit.com-Adresse (oder den kurzen Link, den Reddit anzeigt).'),
                                      ('Die Liste aufbauen',
                                       'Fügen Sie bis zu 33 Links im Reddit-Downloader oder auf der Startseite '
                                       'ein. Andere Netze dürfen dabei sein.'),
                                      ('Eine ZIP herunterladen',
                                       'Lassen Sie Auto. Tippen Sie auf Herunterladen und lassen Sie den Tab '
                                       'offen, bis der Browser die ZIP speichert.')],
                            'sections': [['Einen öffentlichen Beitrag kopieren',
                                          'Öffnen Sie den Beitrag und kopieren Sie den Link. reddit.com-Adressen '
                                          'und, wenn sie auf einen öffentlichen Beitrag zeigen, '
                                          'v.redd.it-Videolinks gelten. Ein Subreddit oder die Startseite ist '
                                          'keine Datei: Kopieren Sie jeden gewünschten Beitrag. Ein Reddit-Konto '
                                          'ist nicht nötig.'],
                                         ['Videos, Galerien und eine Liste',
                                          'Öffnen Sie den <a href="/reddit-downloader/">Reddit-Downloader</a> oder '
                                          'die <a href="/">Startseite</a>, fügen Sie bis zu 33 Links ein und '
                                          'tippen Sie einmal auf Herunterladen. Ein Video wird als MP4 '
                                          'gespeichert, ein Bild als Foto und eine Galerie als eine Datei je '
                                          'Element, wenn Sie Auto lassen. Ein reiner Textbeitrag erzeugt keine '
                                          'Datei, und diese Zeile landet in failures.txt.'],
                                         ['Limits und Fehler',
                                          'Es gelten die Limits dieser Seite. Eine Zeile scheitert oft, weil der '
                                          'Beitrag aus einem privaten Subreddit stammt, gelöscht wurde, nur Text '
                                          'ist oder Reddit eine Anmeldung verlangt. Prüfen Sie das in einem '
                                          'privaten Fenster. Der Rest des Auftrags wird fertig.'],
                                         ['Am Telefon und am Computer',
                                          'In der App nutzen Sie Teilen und Link kopieren. Am Computer kopieren '
                                          'Sie die Adressleiste. Lassen Sie den Tab offen, bis die ZIP gespeichert '
                                          'ist.'],
                                         ['Ein realistischer gemischter Auftrag',
                                          'Zum Beispiel: zehn Reddit-Videos, zwei Galerien, ein paar '
                                          'YouTube-Videos und drei Imgur-Bilder. Auto behält jeden Typ bei, in '
                                          'einer ZIP.'],
                                         ['Was Sie nicht erwarten sollten',
                                          'Diese Seite meldet sich nicht bei Reddit an, durchläuft kein ganzes '
                                          'Subreddit und speichert keine Kommentare. Laden Sie nur herunter, was '
                                          'Sie speichern dürfen.'],
                                         ['Wenn eine Zeile scheitert, und was in der ZIP liegt',
                                          'Versuchen Sie nur die Adressen aus failures.txt erneut. Die ZIP enthält '
                                          'die öffentlichen Videos, Bilder und Galerie-Folien, nicht den '
                                          'Kommentar-Thread.',
                                          'Siehe auch: <a href="/reddit-downloader/">Reddit-Downloader</a>, <a '
                                          'href="/reddit-image-downloader/">Reddit-Bilder</a>, <a '
                                          'href="/troubleshooting/">Download-Fehler</a>.']],
                            'faq': [('Brauche ich ein Reddit-Konto?',
                                     'Nein. Es werden nur Beiträge gespeichert, die ohne Anmeldung öffnen.'),
                                    ('Was ist mit einem Galerie-Beitrag?',
                                     'Jedes Bild oder Video der öffentlichen Galerie wird als eigene Datei '
                                     'gespeichert.'),
                                    ('Kann ich YouTube- oder Imgur-Links mischen?',
                                     'Ja. Lassen Sie Auto, damit jeder Dateityp richtig erhalten bleibt, in einer '
                                     'ZIP.'),
                                    ('Und wenn der Beitrag nur Text ist?',
                                     'Dann gibt es keine Datei zu speichern. Diese Zeile landet in failures.txt, '
                                     'der Rest wird fertig.')]},
        '/how-to/vimeo/': {'title': 'Viele Vimeo-Videos auf einmal herunterladen',
                           'desc': 'Laden Sie viele öffentliche Vimeo-Videos auf einmal als MP4 oder MP3 herunter. '
                                   'Bis zu 33 Links, gemischte Netze und eine ZIP.',
                           'h1': 'Viele Vimeo-Videos auf einmal herunterladen',
                           'lead': 'Diese Seite speichert öffentliche Vimeo-Videos in einem Auftrag, als MP4 oder '
                                   'MP3: bis zu 33 Links und eine ZIP. Private oder passwortgeschützte Videos '
                                   'werden übersprungen, weil sich die Seite nicht anmeldet. YouTube darf in '
                                   'derselben Liste stehen.',
                           'crumb': 'Vimeo',
                           'tool': True,
                           'howto': [('Jeden öffentlichen Vimeo-Link kopieren',
                                      'Öffnen Sie das öffentliche Video und kopieren Sie die vimeo.com-Adresse.'),
                                     ('Bis zu 33 Links hinzufügen',
                                      'Fügen Sie sie im Vimeo-Downloader oder auf der Startseite ein. Andere Netze '
                                      'dürfen dabei sein.'),
                                     ('Eine ZIP herunterladen',
                                      'Wählen Sie Auto, MP4 oder MP3. Tippen Sie auf Herunterladen und lassen Sie '
                                      'den Tab offen.')],
                           'sections': [['Einen öffentlichen Vimeo-Link kopieren',
                                         'Öffnen Sie das Video auf vimeo.com und kopieren Sie die Adressleiste. '
                                         'Wenn Vimeo eine Anmeldung oder ein Passwort verlangt, kann diese Seite '
                                         'das Video nicht öffnen. Ein Kanal oder Showreel wird nicht durchlaufen: '
                                         'Kopieren Sie jedes gewünschte Video.'],
                                        ['Eine Liste von Vimeo-Videos und gemischte Listen',
                                         'Öffnen Sie den <a href="/vimeo-downloader/">Vimeo-Downloader</a> oder '
                                         'die <a href="/">Startseite</a>, fügen Sie bis zu 33 Links ein und tippen '
                                         'Sie einmal auf Herunterladen. Auto oder Video (MP4) behält das Bild; '
                                         'Audio (MP3) behält nur den Ton mit 192 kbps. Sie können YouTube oder '
                                         'andere Netze in dieselbe ZIP aufnehmen. Diese Seite exportiert kein '
                                         'Standbild aus einem Vimeo-Video.'],
                                        ['Limits',
                                         'Es gelten die Limits dieser Seite: 33 oder 100 Links, 720p oder 1080p, '
                                         'etwa 10 oder 60 Minuten, 500 im Monat mit Anmeldung. Die Qualität '
                                         'entspricht der öffentlichen Datei, die Vimeo ohne Anmeldung anbietet. '
                                         'Premium erfindet keine Auflösung, die diese Seite nicht zeigt.'],
                                        ['Am Telefon und am Computer',
                                         'Kopieren Sie den Link des öffentlichen Videos und fügen Sie ihn hier '
                                         'ein. Es ist keine Erweiterung nötig. Lassen Sie den Tab offen, bis der '
                                         'Browser die ZIP speichert.'],
                                        ['Ein realistischer gemischter Auftrag',
                                         'Zum Beispiel: sechs öffentliche Vimeo-Videos und ein paar YouTube-Links '
                                         'für höhere Qualität im selben Ordner. Auto speichert beide als MP4 in '
                                         'einer ZIP.'],
                                        ['Was Sie nicht erwarten sollten',
                                         'Diese Seite öffnet keine privaten oder passwortgeschützten Videos und '
                                         'meldet sich nicht bei Vimeo an. Laden Sie nur herunter, was Sie '
                                         'speichern dürfen.'],
                                        ['Wenn eine Zeile scheitert, und was in der ZIP liegt',
                                         'Eine Vimeo-Zeile scheitert oft, weil das Video privat ist, ein Passwort '
                                         'hat oder entfernt wurde. failures.txt listet diese Adressen. Die ZIP '
                                         'enthält die öffentlichen MP4- (oder MP3-)Dateien, nicht die Kommentare '
                                         'und nicht die Kanalseite.',
                                         'Siehe auch: <a href="/vimeo-downloader/">Vimeo-Downloader</a>, <a '
                                         'href="/vimeo-to-mp3/">Vimeo zu MP3</a>, <a '
                                         'href="/troubleshooting/">Download-Fehler</a>.']],
                           'faq': [('Kann ich ein privates oder passwortgeschütztes Vimeo-Video laden?',
                                    'Nein. Die Seite meldet sich nicht an und fragt nicht nach Passwörtern.'),
                                   ('Kann ich YouTube-Links mischen?',
                                    'Ja. Gemischte Aufträge werden unterstützt und erzeugen trotzdem eine ZIP.'),
                                   ('Gibt es einen Standbild-Export?',
                                    'Nein. Diese Seite speichert das Video als MP4 oder nur den Ton als MP3.'),
                                   ('Welche Qualität bekomme ich?',
                                    'Die der öffentlichen Datei, die Vimeo ohne Anmeldung anbietet, bis 720p auf '
                                    'der kostenlosen Seite oder 1080p mit Premium.')]},
        '/how-to/dailymotion/': {'title': 'Viele Dailymotion-Videos auf einmal herunterladen',
                                 'desc': 'Laden Sie viele öffentliche Dailymotion-Videos auf einmal herunter. Bis '
                                         'zu 33 Links und eine ZIP. Ohne Anmeldung oft nur 288p.',
                                 'h1': 'Viele Dailymotion-Videos auf einmal herunterladen',
                                 'lead': 'Diese Seite speichert öffentliche Dailymotion-Videos in einem Auftrag: '
                                         'bis zu 33 Links und eine ZIP. Ohne Anmeldung ist die öffentliche Datei '
                                         'oft nur 288p. Premium hebt diese Ausgangsqualität nicht an. YouTube darf '
                                         'im selben Auftrag stehen, wenn Sie neben diesen Clips schärfere Dateien '
                                         'wollen.',
                                 'crumb': 'Dailymotion',
                                 'tool': True,
                                 'howto': [('Jeden öffentlichen Link kopieren',
                                            'Öffnen Sie das öffentliche Video und kopieren Sie die '
                                            'dailymotion.com-Adresse oder den kurzen dai.ly-Link.'),
                                           ('Die Liste aufbauen',
                                            'Fügen Sie bis zu 33 Links im Dailymotion-Downloader oder auf der '
                                            'Startseite ein. Andere Netze dürfen dabei sein.'),
                                           ('Eine ZIP herunterladen',
                                            'Tippen Sie auf Herunterladen und lassen Sie den Tab offen, bis der '
                                            'Browser die ZIP speichert.')],
                                 'sections': [['Einen öffentlichen Dailymotion-Link kopieren',
                                               'Öffnen Sie das Video und kopieren Sie die Adressleiste. Kurze '
                                               'dai.ly-Links gelten ebenfalls, wenn sie auf ein öffentliches Video '
                                               'zeigen. Wenn Dailymotion eine Anmeldung verlangt, öffnet diese '
                                               'Seite das Video ebenfalls nicht.'],
                                              ['Sammeldownload mit ehrlichem Hinweis zur Qualität',
                                               'Öffnen Sie den <a '
                                               'href="/dailymotion-downloader/">Dailymotion-Downloader</a> oder '
                                               'die <a href="/">Startseite</a>, fügen Sie die Liste ein und tippen '
                                               'Sie einmal auf Herunterladen. Die öffentliche Datei ohne '
                                               'Dailymotion-Anmeldung ist oft nur 288p. Das ist ein Limit dieses '
                                               'Netzes, kein fehlender Premium-Schalter. Wenn Sie mehr Schärfe '
                                               'brauchen, nehmen Sie YouTube- oder andere Links mit 720p oder '
                                               '1080p in dieselbe ZIP auf; diese Dateien machen den '
                                               'Dailymotion-Clip nicht schärfer.'],
                                              ['Limits und Fehler',
                                               'Es gelten die Limits dieser Seite für Linkanzahl und Dauer. Eine '
                                               'Zeile scheitert oft, weil das Video entfernt wurde, privat ist '
                                               'oder Dailymotion die Anfrage drosselt. Versuchen Sie nur diese '
                                               'Adresse erneut. Der Rest wird fertig.'],
                                              ['Am Telefon und am Computer',
                                               'Kopieren Sie den öffentlichen Link und fügen Sie ihn hier ein. Es '
                                               'ist keine Erweiterung nötig. Lassen Sie den Tab offen, bis die ZIP '
                                               'gespeichert ist.'],
                                              ['Ein realistischer gemischter Auftrag',
                                               'Zum Beispiel: fünf Dailymotion-Clips, die Sie in 288p akzeptieren, '
                                               'und zehn YouTube-Videos in 720p, in einer einzigen ZIP, damit Sie '
                                               'nicht jeden Download einzeln wiederholen.'],
                                              ['Was Sie nicht erwarten sollten',
                                               'Diese Seite meldet sich nicht bei Dailymotion an und macht aus '
                                               'einer 288p-Datei keine 720p- oder 1080p-Datei. Premium erfindet '
                                               'keine Ausgangsqualität, die dieses Netz der Öffentlichkeit nicht '
                                               'anbietet.'],
                                              ['Wann Sie Dailymotion auslassen sollten',
                                               'Wenn Sie eine scharfe Datei brauchen und Dailymotion ohne '
                                               'Anmeldung nur 288p anbietet, nutzen Sie eine andere öffentliche '
                                               'Quelle desselben Inhalts, falls es sie gibt, oder akzeptieren Sie '
                                               'diese Auflösung. Das Mischen von Netzen im Auftrag ändert die '
                                               'Dailymotion-Datei nicht; es fügt nur die anderen Links zur selben '
                                               'ZIP hinzu.'],
                                              ['Wenn eine Zeile scheitert, und was in der ZIP liegt',
                                               'failures.txt listet die Adressen, die nicht funktioniert haben. '
                                               'Die ZIP enthält die öffentlichen MP4-Dateien (oft in 288p) der '
                                               'Zeilen, die fertig wurden.',
                                               'Siehe auch: <a '
                                               'href="/dailymotion-downloader/">Dailymotion-Downloader</a>, <a '
                                               'href="/limits/">Limits</a>, <a '
                                               'href="/troubleshooting/">Download-Fehler</a>.']],
                                 'faq': [('Warum ist die Datei 288p?',
                                          'Ohne Dailymotion-Anmeldung ist die öffentliche Datei oft 288p. Das ist '
                                          'ein Limit dieses Netzes.'),
                                         ('Behebt Premium die Dailymotion-Qualität?',
                                          'Nein. Premium erfindet keine schärfere Auflösung, wenn Dailymotion sie '
                                          'der Öffentlichkeit nicht anbietet.'),
                                         ('Kann ich YouTube-Links für mehr Qualität mischen?',
                                          'Ja, in derselben ZIP. YouTube-Videos können in 720p oder 1080p kommen; '
                                          'das verbessert die Dailymotion-Datei nicht.'),
                                         ('Werden kurze dai.ly-Links unterstützt?',
                                          'Ja, wenn sie auf ein öffentliches Video zeigen.')]},
        '/how-to/imgur/': {'title': 'Viele Imgur-Bilder auf einmal herunterladen',
                           'desc': 'Laden Sie viele öffentliche Imgur-Bilder und -Alben auf einmal herunter: ein '
                                   'Datei je Bild, bis zu 33 Links und eine ZIP.',
                           'h1': 'Viele Imgur-Bilder auf einmal herunterladen',
                           'lead': 'Diese Seite speichert öffentliche Imgur-Bilder in einem Auftrag: bis zu 33 '
                                   'Links und eine ZIP. Bei einem öffentlichen Album wird jedes Bild als eigene '
                                   'Datei gespeichert. Ein Imgur-Konto ist nicht nötig. Flickr oder Reddit dürfen '
                                   'in derselben Liste stehen.',
                           'crumb': 'Imgur',
                           'tool': True,
                           'howto': [('Jeden öffentlichen Link kopieren',
                                      'Kopieren Sie die Adresse des Bildes oder des öffentlichen Albums auf '
                                      'imgur.com.'),
                                     ('Die Liste aufbauen',
                                      'Fügen Sie bis zu 33 Links im Imgur-Downloader oder auf der Startseite ein. '
                                      'Andere Netze dürfen dabei sein.'),
                                     ('Eine ZIP herunterladen',
                                      'Lassen Sie Auto. Tippen Sie auf Herunterladen und lassen Sie den Tab offen, '
                                      'bis der Browser die ZIP speichert.')],
                           'sections': [['Einen öffentlichen Imgur-Link kopieren',
                                         'Öffnen Sie das Bild oder das öffentliche Album und kopieren Sie die '
                                         'Adresse. Einzelbilder und Alben gelten. Bei einem Album wird jede '
                                         'öffentliche Datei gespeichert (eine je Bild), solange die Summe der '
                                         'Dateien im Auftrag die Limits dieser Seite nicht überschreitet. Ein '
                                         'Konto ist nicht nötig.'],
                                        ['Viele Bilder in einem Auftrag',
                                         'Öffnen Sie den <a href="/imgur-downloader/">Imgur-Downloader</a> oder '
                                         'die <a href="/">Startseite</a>, fügen Sie die Liste ein und tippen Sie '
                                         'einmal auf Herunterladen. Auto behält Bilder als Bilder. Videos, falls '
                                         'das Album welche enthält, werden als MP4 gespeichert. Sie können Flickr, '
                                         'Reddit oder andere Fotoseiten in dieselbe ZIP aufnehmen.'],
                                        ['Limits und typische Fehler',
                                         'Es gelten die Limits dieser Seite. Wenn Imgur die Anfrage drosselt, '
                                         'warten Sie ein paar Minuten und versuchen Sie nur die fehlgeschlagenen '
                                         'Adressen erneut; der Rest kann schon in der ersten ZIP sein. Ein '
                                         'privates oder gelöschtes Album wird übersprungen.'],
                                        ['Am Telefon und am Computer',
                                         'Kopieren Sie den Link der öffentlichen Seite und fügen Sie ihn hier ein. '
                                         'Es ist keine Erweiterung nötig. Lassen Sie den Tab offen, bis die ZIP '
                                         'gespeichert ist.'],
                                        ['Ein realistischer gemischter Auftrag',
                                         'Zum Beispiel: drei Imgur-Alben, ein paar einzelne Bilder, Flickr-Fotos '
                                         'und Reddit-Galerien. Auto lässt jedes Netz in seinem Format, in einer '
                                         'ZIP.'],
                                        ['Was Sie nicht erwarten sollten',
                                         'Diese Seite meldet sich nicht bei Imgur an und öffnet keine privaten '
                                         'Alben. Ein öffentliches Bild zu speichern gibt Ihnen nicht das Recht, es '
                                         'neu zu veröffentlichen. Laden Sie nur herunter, was Sie speichern '
                                         'dürfen.'],
                                        ['Wenn eine Zeile scheitert, und was in der ZIP liegt',
                                         'failures.txt listet die Adressen, die nicht funktioniert haben. Die ZIP '
                                         'enthält eine Datei je öffentlichem Bild (und je öffentlichem Video, '
                                         'falls vorhanden). Kommentare und die Profilseite sind nicht enthalten.',
                                         'Siehe auch: <a href="/imgur-downloader/">Imgur-Downloader</a>, <a '
                                         'href="/troubleshooting/">Download-Fehler</a>, <a '
                                         'href="/limits/">Limits</a>.']],
                           'faq': [('Was ist mit einem Album-Link?',
                                    'Jedes öffentliche Bild des Albums wird als eigene Datei in der ZIP '
                                    'gespeichert.'),
                                   ('Brauche ich ein Imgur-Konto?',
                                    'Nein. Es werden nur Bilder und Alben gespeichert, die ohne Anmeldung öffnen.'),
                                   ('Was tun, wenn Imgur drosselt?',
                                    'Warten Sie ein paar Minuten und versuchen Sie nur die Adressen aus '
                                    'failures.txt erneut.'),
                                   ('Kann ich Flickr oder Reddit mischen?',
                                    'Ja. Lassen Sie Auto, damit Fotos Bilder bleiben, in einer ZIP.')]},
        '/how-to/flickr/': {'title': 'Viele Flickr-Fotos auf einmal herunterladen',
                            'desc': 'Laden Sie viele öffentliche Flickr-Fotos auf einmal herunter. Bis zu 33 '
                                    'Links, gemischte Netze und eine ZIP. Kurze flic.kr-Links gelten.',
                            'h1': 'Viele Flickr-Fotos auf einmal herunterladen',
                            'lead': 'Diese Seite speichert öffentliche Flickr-Fotos in einem Auftrag: bis zu 33 '
                                    'Links und eine ZIP. Kurze flic.kr-Adressen gelten. Ein Photostream- oder '
                                    'Album-Link lädt nicht alle Fotos herunter. Die gespeicherte Größe ist die, '
                                    'die Flickr einem nicht angemeldeten Besucher zeigt.',
                            'crumb': 'Flickr',
                            'tool': True,
                            'howto': [('Jeden öffentlichen Foto-Link kopieren',
                                       'Öffnen Sie das öffentliche Foto und kopieren Sie die flickr.com- oder '
                                       'flic.kr-Adresse, nicht den Photostream oder das Album.'),
                                      ('Bis zu 33 Links hinzufügen',
                                       'Fügen Sie sie im Flickr-Downloader oder auf der Startseite ein. Andere '
                                       'Netze dürfen dabei sein.'),
                                      ('Eine ZIP herunterladen',
                                       'Lassen Sie Auto. Tippen Sie auf Herunterladen und lassen Sie den Tab '
                                       'offen, bis der Browser die ZIP speichert.')],
                            'sections': [['Einen öffentlichen Flickr-Link kopieren',
                                          'Öffnen Sie die Fotoseite und kopieren Sie den Link. flickr.com- und '
                                          'kurze flic.kr-Adressen gelten, wenn sie auf ein öffentliches Foto '
                                          'zeigen. Ein Photostream, ein Album oder ein Profil wird nicht '
                                          'durchlaufen: Kopieren Sie jedes gewünschte Foto, bis zu 33 auf der '
                                          'kostenlosen Seite.'],
                                         ['Viele Fotos in einem Auftrag',
                                          'Öffnen Sie den <a href="/flickr-downloader/">Flickr-Downloader</a> oder '
                                          'die <a href="/">Startseite</a>, fügen Sie die Liste ein und tippen Sie '
                                          'einmal auf Herunterladen. Auto speichert jedes öffentliche Foto als '
                                          'Bild. Die Größe ist die, die Flickr einem nicht angemeldeten Besucher '
                                          'anbietet; diese Seite fordert keine größere Datei an, die nur nach '
                                          'einer Anmeldung sichtbar wäre. Imgur oder Pinterest dürfen in derselben '
                                          'ZIP stehen.'],
                                         ['Lizenz und Limits',
                                          '„Öffentlich“ bedeutet nicht, dass Sie das Foto neu veröffentlichen '
                                          'dürfen. Die Lizenz steht auf der Flickr-Seite, und Sie bleiben dafür '
                                          'verantwortlich. Es gelten die Limits dieser Seite. Laden Sie nur '
                                          'herunter, was Sie speichern dürfen, und prüfen Sie die Bedingungen von '
                                          'Flickr und dieser Seite.'],
                                         ['Am Telefon und am Computer',
                                          'Kopieren Sie den Link des öffentlichen Fotos und fügen Sie ihn hier '
                                          'ein. Es ist keine Erweiterung nötig. Lassen Sie den Tab offen, bis die '
                                          'ZIP gespeichert ist.'],
                                         ['Ein realistischer gemischter Auftrag',
                                          'Zum Beispiel: fünfzehn öffentliche Flickr-Fotos, ein paar Imgur-Bilder '
                                          'und drei Pinterest-Pins. Auto behält jedes als Bild, in einer ZIP.'],
                                         ['Was Sie nicht erwarten sollten',
                                          'Diese Seite meldet sich nicht bei Flickr an, lädt keinen Photostream '
                                          'mit einem einzigen Link und gibt Ihnen keine Nutzungsrechte, die Sie '
                                          'nicht schon haben.'],
                                         ['Wenn eine Zeile scheitert, und was in der ZIP liegt',
                                          'Ein Foto wird oft übersprungen, weil es privat ist, eingeschränkt ist '
                                          'oder der Link zu einem Album statt zu einem Foto führte. failures.txt '
                                          'listet diese Adressen. Die ZIP enthält die öffentlichen Bilder, nicht '
                                          'das Album und nicht die Profilseite.',
                                          'Siehe auch: <a href="/flickr-downloader/">Flickr-Downloader</a>, <a '
                                          'href="/troubleshooting/">Download-Fehler</a>, <a '
                                          'href="/terms/">Nutzungsbedingungen</a>.']],
                            'faq': [('Kann ich ein ganzes Album mit einem Link laden?',
                                     'Nein. Fügen Sie den Link jedes öffentlichen Fotos hinzu. Ein Photostream '
                                     'oder Album wird nicht durchlaufen.'),
                                    ('Gelten kurze flic.kr-Links?',
                                     'Ja, wenn sie auf ein öffentliches Foto zeigen.'),
                                    ('Welche Größe wird gespeichert?',
                                     'Die Größe, die Flickr einem nicht angemeldeten Besucher anbietet.'),
                                    ('Darf ich das Foto neu veröffentlichen?',
                                     'Nicht unbedingt. Öffentlich heißt nicht, dass Sie die Rechte haben. Prüfen '
                                     'Sie die Lizenz auf Flickr.')]},
        '/how-to/wikimedia/': {'title': 'Mehrere Wikimedia-Dateien auf einmal laden',
                               'desc': 'Laden Sie die aktuelle Version mehrerer öffentlicher Wikimedia-Dateien auf '
                                       'einmal herunter: bis zu 33 Links und eine ZIP. Keine alten Revisionen.',
                               'h1': 'Mehrere Wikimedia-Dateien auf einmal herunterladen',
                               'lead': 'Diese Seite speichert die aktuelle Version öffentlicher Dateien von '
                                       'Wikimedia Commons in einem Auftrag: bis zu 33 Links und eine ZIP. Es '
                                       'werden nur Dateiseiten gespeichert, keine Artikel, Kategorien oder '
                                       'Archive. Alte Revisionen werden nicht mitgeliefert. Sie bleiben für die '
                                       'Lizenz verantwortlich.',
                               'crumb': 'Wikimedia',
                               'tool': True,
                               'howto': [('Jeden Dateiseiten-Link kopieren',
                                          'Öffnen Sie die Dateiseite auf Wikimedia Commons (File:…), nicht den '
                                          'Artikel und nicht /archive/.'),
                                         ('Die Liste aufbauen',
                                          'Fügen Sie bis zu 33 Links im Wikimedia-Downloader oder auf der '
                                          'Startseite ein. Andere Netze dürfen dabei sein.'),
                                         ('Eine ZIP herunterladen',
                                          'Tippen Sie auf Herunterladen und lassen Sie den Tab offen, bis der '
                                          'Browser die ZIP speichert.')],
                               'sections': [['Einen Wikimedia-Dateilink kopieren',
                                             'Öffnen Sie die Dateiseite (die URL enthält typischerweise File: oder '
                                             'Datei:) und kopieren Sie diese Adresse. Ein Wikipedia-Artikel, eine '
                                             'Kategorie oder ein Link zu /archive/ ist keine Datei zum Speichern. '
                                             'Es wird nur die aktuelle Version gespeichert, nicht die alten '
                                             'Revisionen der Datei.'],
                                            ['Viele Dateien in einem Auftrag',
                                             'Öffnen Sie den <a '
                                             'href="/wikimedia-downloader/">Wikimedia-Downloader</a> oder die <a '
                                             'href="/">Startseite</a>, fügen Sie die Liste ein und tippen Sie '
                                             'einmal auf Herunterladen. Auto behält den Typ der aktuellen Datei: '
                                             'Bild, Ton oder Video. Sie können Flickr oder Imgur in dieselbe ZIP '
                                             'aufnehmen, wenn Sie Dateien aus mehreren öffentlichen Quellen '
                                             'sammeln.'],
                                            ['Lizenz und Verantwortung',
                                             'Viele Wikimedia-Dateien stehen unter freien Lizenzen, aber nicht '
                                             'alle Bedingungen sind gleich, und manche Dateien haben '
                                             'Einschränkungen. Diese Seite prüft die Lizenz nicht für Sie. Sie '
                                             'bleiben dafür verantwortlich, die Bedingungen auf der Dateiseite zu '
                                             'lesen, bevor Sie die Datei verwenden. Siehe auch die <a '
                                             'href="/terms/">Nutzungsbedingungen</a>.'],
                                            ['Limits',
                                             'Es gelten die Limits dieser Seite: 33 oder 100 Links, Größe und '
                                             'Dauer, 500 im Monat mit Anmeldung. Eine Zeile scheitert oft, weil '
                                             'der Link zu einem Artikel oder einer Kategorie statt zur Dateiseite '
                                             'führte.'],
                                            ['Am Telefon und am Computer',
                                             'Kopieren Sie den Link der Dateiseite und fügen Sie ihn hier ein. Es '
                                             'ist keine Erweiterung nötig. Lassen Sie den Tab offen, bis die ZIP '
                                             'gespeichert ist.'],
                                            ['Ein realistischer gemischter Auftrag',
                                             'Zum Beispiel: zehn aktuelle Wikimedia-Dateien, ein paar Flickr-Fotos '
                                             'und zwei Imgur-Bilder, in einer ZIP, um sie vor der Prüfung der '
                                             'Lizenzen zu sammeln.'],
                                            ['Was Sie nicht erwarten sollten',
                                             'Diese Seite speichert keine Wikipedia-Artikel, durchläuft keine '
                                             'Kategorien, liefert keine alten Revisionen und ersetzt nicht Ihre '
                                             'Prüfung der Lizenz.'],
                                            ['Wenn eine Zeile scheitert, und was in der ZIP liegt',
                                             'failures.txt listet die Adressen, die nicht funktioniert haben. Die '
                                             'ZIP enthält nur die aktuelle Version jeder öffentlichen Datei, nicht '
                                             'die Revisionsgeschichte.',
                                             'Siehe auch: <a '
                                             'href="/wikimedia-downloader/">Wikimedia-Downloader</a>, <a '
                                             'href="/troubleshooting/">Download-Fehler</a>, <a '
                                             'href="/limits/">Limits</a>.']],
                               'faq': [('Werden alte Revisionen gespeichert?',
                                        'Nein. Es wird nur die aktuelle Version der Datei gespeichert.'),
                                       ('Kann ich einen Wikipedia-Artikel oder eine Kategorie laden?',
                                        'Nein. Kopieren Sie den Link der Dateiseite, nicht den des Artikels, der '
                                        'Kategorie oder des Archivs.'),
                                       ('Prüft die Seite die Lizenz für mich?',
                                        'Nein. Sie bleiben dafür verantwortlich, die Bedingungen auf jeder '
                                        'Dateiseite zu lesen.'),
                                       ('Kann ich Flickr- oder Imgur-Links mischen?',
                                        'Ja. Lassen Sie Auto, damit jeder Dateityp erhalten bleibt, in einer '
                                        'ZIP.')]}},
 'it': {'/how-to/youtube/': {'title': 'Scaricare molti video di YouTube in una volta',
                             'desc': 'Scarica molti video o Shorts pubblici di YouTube in una volta. Fino a 33 '
                                     'link, reti miste e un solo ZIP.',
                             'h1': 'Scaricare molti video di YouTube in una volta',
                             'lead': 'Questo sito è un downloader in blocco per YouTube: incolli un elenco di '
                                     'video o Shorts pubblici, fino a 33 link, e salvi un solo ZIP. Instagram, '
                                     'TikTok o altre reti possono stare nello stesso lavoro. Non è un convertitore '
                                     'da un link alla volta e non è un sito solo per TikTok.',
                             'crumb': 'YouTube',
                             'tool': True,
                             'howto': [('Copia ogni link di YouTube',
                                        'Copia un indirizzo watch, youtu.be o Shorts per ogni video pubblico. Un '
                                        'link di playlist salva solo quel video.'),
                                       ('Crea l’elenco',
                                        'Incolla fino a 33 link nel downloader di YouTube o nella home. Possono '
                                        'esserci anche altre reti supportate.'),
                                       ('Scarica un solo ZIP',
                                        'Scegli Auto, MP4 o MP3. Tocca Scarica e lascia la scheda aperta finché il '
                                        'browser non salva lo ZIP.')],
                             'sections': [['Quali link di YouTube puoi incollare',
                                           'Copia il link di un video pubblico. Funzionano youtube.com/watch?v=…, '
                                           'la forma breve youtu.be/… e youtube.com/shorts/…. Video orizzontali '
                                           'normali e Shorts verticali possono stare nello stesso elenco. Viene '
                                           'accettato anche un link di incorporamento youtube-nocookie.com che '
                                           'punta a un video pubblico.',
                                           'Un link che apre una playlist, un canale o la home di YouTube non è un '
                                           'singolo file. Se l’indirizzo è un video dentro una playlist (ha ancora '
                                           'un ID watch?v=), viene salvato solo quel video, non il resto. Per più '
                                           'video di una playlist copia ogni link in una riga a sé, fino a 33 '
                                           'nella versione gratuita.',
                                           'Il sito non accede mai a Google. Video privati, per i membri, film '
                                           'acquistati e video con limite di età che chiedono “Accedi per '
                                           'confermare la tua età” non si possono salvare. Una diretta non ancora '
                                           'finita o un video rimosso dall’autore fallisce solo in quella riga.'],
                                          ['Crea un elenco invece di ripetere un download',
                                           'Apri il <a href="/youtube-downloader/">downloader di YouTube</a> o la '
                                           '<a href="/">home</a>. Incolla il primo link nel primo campo. Tocca '
                                           'Aggiungi link per ogni indirizzo in più, oppure incolla un blocco in '
                                           'un campo: si divide da solo in righe. La versione gratuita permette 33 '
                                           'righe in un lavoro. Poi tocca una volta Scarica e lascia la scheda '
                                           'aperta finché il browser non salva lo ZIP.',
                                           'È questo il senso di un downloader in blocco. Una tipica pagina '
                                           '“YouTube in MP4” prende un indirizzo, restituisce un file e ti fa '
                                           'ricominciare da capo per il successivo.'],
                                          ['Qualità, durata e Shorts',
                                           'Nella versione gratuita il video arriva fino a 720p. Il limite vale '
                                           'per il lato più corto, quindi un video orizzontale può essere 1280×720 '
                                           'e uno Short verticale 720×1280. Premium permette fino a 1080p. Il sito '
                                           'preferisce normali file MP4 quando YouTube li offre.',
                                           'Un download gratuito si ferma a circa 10 minuti (600 secondi). Premium '
                                           'permette circa 60 minuti. Un video più lungo viene rifiutato in quella '
                                           'riga; il resto dell’elenco finisce lo stesso. Da un indirizzo puoi '
                                           'avviare circa 120 link all’ora. Premium costa 28 $ al mese o 120 $ '
                                           'all’anno e include 100 link per lavoro e 500 link al mese di '
                                           'calendario per l’account connesso.'],
                                          ['Mescolare YouTube con altre reti',
                                           'Puoi combinare link di YouTube nello stesso lavoro con Reel pubblici '
                                           'di Instagram, video di TikTok, Facebook, post di X, clip di Reddit, '
                                           'Vimeo, Dailymotion o immagini da Imgur, Flickr o Wikimedia. Auto '
                                           'lascia ogni elemento in un formato sensato: YouTube come MP4, foto '
                                           'come immagini. Al browser arriva comunque un solo ZIP. Questo ZIP '
                                           'misto è la differenza principale rispetto a uno strumento solo per '
                                           'YouTube o solo per TikTok.'],
                                          ['Se una riga di YouTube fallisce',
                                           'Leggi il messaggio in quella riga. Viene copiato anche in failures.txt '
                                           'dentro lo ZIP. Casi comuni: il video è privato o con limite di età; è '
                                           'più lungo del tuo piano; YouTube chiede di confermare che non sei un '
                                           'bot (aspetta e riprova il link); oppure non è stato trovato nulla di '
                                           'pubblico (riprova una volta: un breve disturbo capita). Una riga '
                                           'fallita non interrompe gli altri link.',
                                           'Vedi anche: <a href="/youtube-downloader/">downloader di YouTube</a>, '
                                           '<a href="/youtube-shorts-downloader/">Shorts</a>, <a '
                                           'href="/troubleshooting/">errori di download</a>, <a '
                                           'href="/limits/">limiti</a>.']],
                             'faq': [('Un link di playlist scarica tutti i video?',
                                      'No. Se il link è un video in una playlist, viene salvato solo quel video. '
                                      'Copia ogni video che vuoi, fino a 33 nella versione gratuita.'),
                                     ('Gli Shorts vengono salvati in 720p?',
                                      'Sì, fino a 720×1280 nella versione gratuita, perché il limite vale per il '
                                      'lato più corto. Premium permette fino a 1080p.'),
                                     ('Posso mescolare link di TikTok o Instagram con YouTube?',
                                      'Sì. Un lavoro misto produce comunque un solo ZIP.'),
                                     ('Perché un video è fallito e gli altri no?',
                                      'Ogni link viene gestito da solo. Leggi quella riga e failures.txt. Le cause '
                                      'comuni sono un video privato, con limite di età o troppo lungo.')]},
        '/how-to/instagram/': {'title': 'Scaricare molti Reel di Instagram in una volta',
                               'desc': 'Scarica molti Reel, video, foto e caroselli pubblici di Instagram in una '
                                       'volta. Fino a 33 link, reti miste e un solo ZIP.',
                               'h1': 'Scaricare molti Reel di Instagram in una volta',
                               'lead': 'Questo sito salva Reel, video, foto e caroselli pubblici di Instagram in '
                                       'un solo lavoro: fino a 33 link e un solo ZIP. YouTube, TikTok o altre reti '
                                       'possono stare nello stesso elenco. Il sito non accede a Instagram, quindi '
                                       'non scarica Storie, Storie in evidenza né account privati.',
                               'crumb': 'Instagram',
                               'tool': True,
                               'howto': [('Copia ogni post pubblico',
                                          'Nell’app tocca l’aeroplanino o i tre puntini e scegli Copia link. Sul '
                                          'computer copia l’indirizzo di instagram.com.'),
                                         ('Crea l’elenco',
                                          'Incolla fino a 33 link nel downloader di Instagram o nella home. '
                                          'Possono esserci anche altre reti.'),
                                         ('Scarica un solo ZIP',
                                          'Lascia Auto. Tocca Scarica e lascia la scheda aperta finché il browser '
                                          'non salva lo ZIP.')],
                               'sections': [['Quali link di Instagram funzionano',
                                             'Copia il link di un post o Reel pubblico. Valgono gli indirizzi '
                                             'completi di instagram.com e i link brevi del menu Condividi. Un '
                                             'profilo, un hashtag o la scheda dei tag non è un file: il sito non '
                                             'esplora un account per creare l’elenco al posto tuo.',
                                             'Un carosello viene salvato come un file per slide, in ordine. Una '
                                             'slide video viene salvata come MP4 accanto alle foto. Storie e '
                                             'Storie in evidenza non sono supportate, perché il sito non accede a '
                                             'Instagram.'],
                                            ['Reel, foto e caroselli in un elenco',
                                             'Puoi mescolare Reel, post video, foto e caroselli nello stesso '
                                             'lavoro. Auto lascia Reel e video come MP4 e foto come immagini. Se '
                                             'scegli Audio (MP3), l’audio dei video viene estratto a 192 kbps e le '
                                             'foto vengono saltate; usa Auto se l’elenco contiene anche immagini.',
                                             'Apri il <a href="/instagram-downloader/">downloader di Instagram</a> '
                                             'o la <a href="/">home</a>, incolla i link e tocca una volta '
                                             'Scarica.'],
                                            ['Perché un elenco conta su Instagram',
                                             'La maggior parte degli strumenti per Instagram prende un solo link e '
                                             'restituisce un file. Per venti Reel e qualche foto ripeteresti '
                                             'sempre gli stessi passi. Qui il lavoro è l’elenco: fino a 33 righe '
                                             'nella versione gratuita, un solo ZIP, e le righe fallite non '
                                             'interrompono il resto.'],
                                            ['Mescolare Instagram con altre reti',
                                             'Nello stesso lavoro puoi aggiungere video di YouTube, TikTok, '
                                             'Facebook o di altre reti supportate. Auto mantiene ogni tipo di '
                                             'file. Uno ZIP misto così non può darlo un downloader solo per '
                                             'Instagram.'],
                                            ['Sul telefono e sul computer',
                                             'Nell’app apri il post pubblico, tocca l’aeroplanino o i tre puntini '
                                             'e scegli Copia link. Sul computer apri il post su instagram.com e '
                                             'copia la barra degli indirizzi. Se Instagram chiede di accedere '
                                             'prima di mostrarlo, nemmeno questo sito può aprire il post: '
                                             'controlla il link in una finestra privata senza account.'],
                                            ['Un lavoro misto realistico',
                                             'Per esempio: dieci Reel, cinque caroselli, qualche Short di YouTube '
                                             'e due TikTok, fino a 33 in tutto. Auto salva ogni Reel come MP4, '
                                             'ogni slide del carosello come file e i video delle altre reti come '
                                             'video. Se Instagram rallenta alcune righe, riprova solo quelle, non '
                                             'l’intero elenco.'],
                                            ['Cosa non aspettarti',
                                             'Il sito non accede, non scarica Storie o Storie in evidenza e non '
                                             'trasforma un profilo in un elenco di tutti i post. Se Instagram '
                                             'rallenta le richieste (“Il sito sta limitando i download in questo '
                                             'momento”), aspetta qualche minuto e riprova solo le righe fallite; '
                                             'non rinviare tutto il lavoro, altrimenti raggiungi anche il limite '
                                             'orario.',
                                             'Vedi anche: <a href="/instagram-downloader/">downloader di '
                                             'Instagram</a>, <a href="/instagram-reels-downloader/">Reel</a>, <a '
                                             'href="/troubleshooting/">errori di download</a>.']],
                               'faq': [('Posso scaricare Storie o Storie in evidenza?',
                                        'No. Il sito non accede a Instagram, quindi vengono saltate.'),
                                       ('Perché Instagram è fallito dopo qualche Reel?',
                                        'Instagram a volte rallenta gli indirizzi dei data center. Aspetta qualche '
                                        'minuto e riprova solo le righe fallite.'),
                                       ('I caroselli sono supportati?',
                                        'Sì. Ogni slide viene salvata come file a sé, in ordine.'),
                                       ('Posso mescolare link di YouTube con i Reel?',
                                        'Sì. I lavori misti sono supportati e producono comunque un solo ZIP.')]},
        '/how-to/tiktok/': {'title': 'Scaricare molti video di TikTok in una volta',
                            'desc': 'Scarica molti video pubblici di TikTok in una volta, fino a 33 link e un solo '
                                    'ZIP. Senza filigrana quando TikTok offre quel file.',
                            'h1': 'Scaricare molti video di TikTok in una volta',
                            'lead': 'Questo sito salva molti video pubblici di TikTok in una volta, fino a 33 '
                                    'link, in un solo ZIP. Il file arriva di solito senza filigrana, quando TikTok '
                                    'fornisce quella versione. YouTube o Instagram possono stare nello stesso '
                                    'lavoro. Non è un sito solo per TikTok.',
                            'crumb': 'TikTok',
                            'tool': True,
                            'howto': [('Copia ogni video pubblico',
                                       'Nell’app tocca Condividi e poi Copia link. Vale anche un link breve '
                                       'vm.tiktok.com.'),
                                      ('Crea l’elenco',
                                       'Incolla fino a 33 link nel downloader di TikTok o nella home. Possono '
                                       'esserci anche altre reti.'),
                                      ('Scarica un solo ZIP',
                                       'Scegli Auto o MP3. Tocca Scarica e lascia la scheda aperta finché il '
                                       'browser non salva lo ZIP.')],
                            'sections': [['Copiare un link pubblico di TikTok',
                                          'Nell’app apri il video pubblico, tocca Condividi e poi Copia link. Un '
                                          'link breve vm.tiktok.com da quel menu va bene. Sul computer apri il '
                                          'video su tiktok.com e copia la barra degli indirizzi. Se TikTok chiede '
                                          'di accedere prima della riproduzione, nemmeno questo downloader può '
                                          'aprirlo.'],
                                         ['Tanti TikTok, un solo tocco su Scarica',
                                          'Apri il <a href="/tiktok-downloader/">downloader di TikTok</a> o la <a '
                                          'href="/">home</a>, incolla fino a 33 link e tocca una volta Scarica. Un '
                                          'sito solo per TikTok ti farebbe ripetere lo stesso passo per ogni '
                                          'indirizzo. Qui il lavoro è l’elenco, e le righe fallite non '
                                          'interrompono il resto.'],
                                         ['Foto, MP3 e lavori misti',
                                          'Le presentazioni di foto pubbliche vengono salvate come immagini, un '
                                          'file per slide, se lasci Auto. Audio (MP3) estrae l’audio dei video a '
                                          '192 kbps e salta le foto; vedi anche <a href="/tiktok-to-mp3/">TikTok '
                                          'in MP3</a>. Puoi aggiungere YouTube, Instagram o altre reti nello '
                                          'stesso ZIP. Auto mantiene ogni tipo di file.'],
                                         ['Limiti ed errori',
                                          'Nella versione gratuita: 33 link, video fino a 720p e circa 10 minuti. '
                                          'Premium (28 $ al mese o 120 $ all’anno) permette 100 link, 1080p e '
                                          'circa 60 minuti, con 500 link al mese di calendario per l’account '
                                          'connesso. Le Storie di TikTok non sono supportate. Una riga fallita '
                                          'finisce in failures.txt; il resto viene completato. Se un video non è '
                                          'disponibile senza accesso, quella riga fallisce. Riprova solo quel link '
                                          'dopo averlo controllato in una finestra privata.'],
                                         ['Sul telefono e sul computer',
                                          'Sul telefono usa Condividi e Copia link. Sul computer copia l’indirizzo '
                                          'di tiktok.com. Non serve nessuna estensione. Lascia la scheda aperta '
                                          'finché il browser non salva lo ZIP; su iPhone guarda in File.'],
                                         ['Un lavoro misto realistico',
                                          'Per esempio: quindici TikTok, cinque Reel e qualche Short, fino a 33 in '
                                          'tutto. Auto salva ogni video come MP4 e una presentazione di foto come '
                                          'immagini. Lo ZIP arriva nel browser; se TikTok salta una riga, riprova '
                                          'solo quella.'],
                                         ['Cosa non aspettarti',
                                          'Il sito non è solo per TikTok e non accede, quindi non apre video '
                                          'privati né Storie. La filigrana manca quando TikTok fornisce un file '
                                          'senza filigrana; non possiamo prometterlo per ogni video. Scarica solo '
                                          'ciò che hai il diritto di salvare.',
                                          'Vedi anche: <a href="/tiktok-downloader/">downloader di TikTok</a>, <a '
                                          'href="/tiktok-to-mp3/">TikTok in MP3</a>, <a '
                                          'href="/compare-downloaders/">confronto dei downloader</a>, <a '
                                          'href="/troubleshooting/">errori di download</a>.']],
                            'faq': [('È un sito solo per TikTok?',
                                     'No. TikTok è una delle dodici reti documentate e puoi mescolarle in un solo '
                                     'lavoro.'),
                                    ('La filigrana viene rimossa?',
                                     'Di solito sì, quando TikTok fornisce quel file senza filigrana. Non è '
                                     'garantito per ogni video.'),
                                    ('Posso scaricare le Storie di TikTok?',
                                     'No. Il sito non accede, quindi le Storie vengono saltate.'),
                                    ('Posso salvare tanti TikTok in MP3 in una volta?',
                                     'Sì. Scegli Audio (MP3); l’audio viene salvato a 192 kbps, fino a 33 link '
                                     'nella versione gratuita.')]},
        '/how-to/facebook/': {'title': 'Scaricare molti video di Facebook in una volta',
                              'desc': 'Scarica molti video o foto pubblici di Facebook in una volta. Fino a 33 '
                                      'link, reti miste e un solo ZIP.',
                              'h1': 'Scaricare molti video di Facebook in una volta',
                              'lead': 'Questo sito salva video e foto pubblici di Facebook in un solo lavoro: fino '
                                      'a 33 link e un solo ZIP. Per ogni video viene salvato un solo file, in HD '
                                      'se Facebook lo offre. Instagram o YouTube possono stare nello stesso '
                                      'elenco. Il sito non accede.',
                              'crumb': 'Facebook',
                              'tool': True,
                              'howto': [('Copia ogni post pubblico',
                                         'Apri il post pubblico e copia il link (Condividi e Copia link, oppure la '
                                         'barra: facebook.com o fb.watch).'),
                                        ('Aggiungi fino a 33 link',
                                         'Incollali nel downloader di Facebook o nella home. Possono esserci anche '
                                         'altre reti.'),
                                        ('Scarica un solo ZIP',
                                         'Lascia Auto. Tocca Scarica e lascia la scheda aperta finché il browser '
                                         'non salva lo ZIP.')],
                              'sections': [['Copiare un link pubblico di Facebook',
                                            'Apri il video o la foto pubblica e copia il link. Valgono gli '
                                            'indirizzi di facebook.com e i link brevi fb.watch. Controlla il link '
                                            'in una finestra privata: se Facebook chiede di accedere, nemmeno '
                                            'questo sito può aprirlo. I post solo per amici o in un gruppo chiuso '
                                            'vengono saltati.'],
                                           ['Un file per video, in un solo lavoro',
                                            'Per ogni video pubblico viene salvato un solo file: il migliore che '
                                            'Facebook offre al pubblico, in HD quando esiste. Non ricevi una copia '
                                            'SD e una HD dello stesso video. Le foto pubbliche vengono salvate '
                                            'come immagini se lasci Auto.',
                                            'Apri il <a href="/facebook-downloader/">downloader di Facebook</a> o '
                                            'la <a href="/">home</a>, incolla fino a 33 link e tocca una volta '
                                            'Scarica.'],
                                           ['Perché un elenco ha senso',
                                            'Uno strumento da un link alla volta ti farebbe ripetere lo stesso '
                                            'passo per ogni post. Qui crei l’elenco una volta, mescoli le reti se '
                                            'vuoi e ricevi un solo ZIP. Le righe fallite vengono segnalate; il '
                                            'resto viene completato.'],
                                           ['Limiti ed errori tipici',
                                            'Valgono i limiti del sito: 33 link e 720p nella versione gratuita, '
                                            '100 e 1080p con Premium, circa 10 o 60 minuti, circa 120 link all’ora '
                                            'e 500 al mese per l’account connesso. Una riga di Facebook fallisce '
                                            'spesso perché il post è solo per amici, sta in un gruppo chiuso o '
                                            'richiede l’accesso. Controllalo in una finestra privata prima di '
                                            'riprovare.'],
                                           ['Sul telefono e sul computer',
                                            'Nell’app usa Condividi e Copia link. Sul computer copia la barra '
                                            'degli indirizzi. Non installare estensioni. Lascia la scheda aperta '
                                            'finché lo ZIP non è salvato.'],
                                           ['Un lavoro misto realistico',
                                            'Per esempio: otto video pubblici di Facebook, qualche foto, qualche '
                                            'Reel e due video di YouTube. Auto lascia ogni video come un MP4 (il '
                                            'miglior file pubblico) e le foto come immagini, in un solo ZIP.'],
                                           ['Cosa non aspettarti',
                                            'Il sito non accede a Facebook, non apre post solo per amici o di '
                                            'gruppi e non consegna un file SD e uno HD dello stesso video. I '
                                            'profili privati vengono saltati. Scarica solo ciò che hai il diritto '
                                            'di salvare.'],
                                           ['Se una riga fallisce, e cosa c’è nello ZIP',
                                            'Se il post è pubblico e fallisce lo stesso, aspetta qualche minuto e '
                                            'riprova solo quell’indirizzo; il resto può essere già nel primo ZIP. '
                                            'failures.txt elenca gli indirizzi che non hanno funzionato.',
                                            'Lo ZIP contiene un MP4 per ogni video pubblico (il file migliore, HD '
                                            'se c’è) e un’immagine per ogni foto pubblica. Non contiene una '
                                            'seconda copia peggiore, i commenti o il profilo della persona.',
                                            'Vedi anche: <a href="/facebook-downloader/">downloader di '
                                            'Facebook</a>, <a href="/facebook-photo-downloader/">foto di '
                                            'Facebook</a>, <a href="/troubleshooting/">errori di download</a>, <a '
                                            'href="/limits/">limiti</a>.']],
                              'faq': [('Ricevo SD e HD insieme?',
                                       'No. Viene salvato solo il miglior file pubblico, in HD se Facebook lo '
                                       'offre.'),
                                      ('Posso scaricare un video privato?', 'No. Il sito non accede a Facebook.'),
                                      ('Posso mescolare link di Instagram o YouTube?',
                                       'Sì. I lavori misti sono supportati e producono comunque un solo ZIP.'),
                                      ('E le foto di Facebook?',
                                       'I post con foto pubbliche vengono salvati come immagini se lasci Auto.')]},
        '/how-to/x/': {'title': 'Scaricare molti video di X in una volta',
                       'desc': 'Scarica molti video e immagini pubblici di X (Twitter) in una volta. Fino a 33 '
                               'link, reti miste e un solo ZIP.',
                       'h1': 'Scaricare molti video di X in una volta',
                       'lead': 'Questo sito salva video e immagini pubblici di X (Twitter) in un solo lavoro: fino '
                               'a 33 link e un solo ZIP. Valgono gli indirizzi x.com e twitter.com. TikTok o '
                               'YouTube possono stare nello stesso elenco. Il sito non accede.',
                       'crumb': 'X',
                       'tool': True,
                       'howto': [('Copia ogni post pubblico',
                                  'Nell’app tocca Condividi e poi Copia link, oppure copia l’indirizzo di x.com o '
                                  'twitter.com.'),
                                 ('Crea l’elenco',
                                  'Incolla fino a 33 link nel downloader di X o nella home. Possono esserci anche '
                                  'altre reti.'),
                                 ('Scarica un solo ZIP',
                                  'Lascia Auto. Tocca Scarica e lascia la scheda aperta finché il browser non '
                                  'salva lo ZIP.')],
                       'sections': [['Copiare un post pubblico',
                                     'Nell’app di X apri il post pubblico, tocca Condividi e poi Copia link. Sul '
                                     'computer copia l’indirizzo dello stato su x.com o twitter.com. Valgono '
                                     'entrambi i domini. Se un browser senza accesso non apre il post, nemmeno '
                                     'questo downloader può farlo.'],
                                    ['Un elenco di post, un solo ZIP',
                                     'Apri il <a href="/twitter-downloader/">downloader di X</a> o la <a '
                                     'href="/">home</a>, aggiungi fino a 33 link e tocca una volta Scarica. Se un '
                                     'post ha più immagini, ognuna viene salvata come file a sé. Un thread o un '
                                     'profilo non viene esplorato per intero: copia ogni stato che vuoi.'],
                                    ['Mescolare le reti e limiti',
                                     'Puoi aggiungere TikTok, YouTube o altre reti nello stesso lavoro. Valgono i '
                                     'limiti del sito (33 o 100 link, 720p o 1080p, circa 10 o 60 minuti, 500 al '
                                     'mese con accesso). Auto lascia i video come MP4 e le foto come immagini. '
                                     'Audio (MP3) salta le foto.'],
                                    ['Sul telefono e sul computer',
                                     'Sul telefono usa Condividi e Copia link. Sul computer copia la barra degli '
                                     'indirizzi. Non serve nessuna estensione. Lascia la scheda aperta finché lo '
                                     'ZIP non è salvato; su iPhone guarda in File.'],
                                    ['Un lavoro misto realistico',
                                     'Per esempio: dieci stati di X con video o foto, qualche TikTok e due video '
                                     'di YouTube. Auto salva ogni file nel formato adatto, in un solo ZIP.'],
                                    ['Cosa non aspettarti',
                                     'Il sito non accede, non apre account protetti e non scarica un profilo o un '
                                     'intero thread da un solo link. Scarica solo ciò che hai il diritto di '
                                     'salvare.'],
                                    ['Se una riga fallisce, e cosa c’è nello ZIP',
                                     'Una riga di X fallisce spesso perché il post viene da un account protetto, è '
                                     'stato eliminato o richiede l’accesso. Controllalo in una finestra privata. '
                                     'failures.txt elenca gli indirizzi che non hanno funzionato. Lo ZIP contiene '
                                     'i video e le immagini pubblici, non i commenti e non il profilo.',
                                     'Vedi anche: <a href="/twitter-downloader/">downloader di X</a>, <a '
                                     'href="/twitter-photo-downloader/">foto di X</a>, <a '
                                     'href="/troubleshooting/">errori di download</a>.']],
                       'faq': [('Valgono i link di x.com e twitter.com?',
                                'Sì. Entrambi puntano allo stesso post pubblico e vengono accettati.'),
                               ('Posso scaricare da un account protetto?',
                                'No. Il sito non accede, quindi salva solo i post che si aprono senza account.'),
                               ('Posso mescolare TikTok o YouTube nello stesso ZIP?',
                                'Sì. I lavori misti sono supportati e producono comunque un solo ZIP.'),
                               ('E se un post ha più immagini?',
                                'Ogni immagine pubblica viene salvata come file a sé nello ZIP.')]},
        '/how-to/pinterest/': {'title': 'Scaricare molti Pin di Pinterest in una volta',
                               'desc': 'Scarica molti Pin pubblici di Pinterest in una volta: foto, caroselli o '
                                       'video, fino a 33 link, reti miste e un solo ZIP.',
                               'h1': 'Scaricare molti Pin di Pinterest in una volta',
                               'lead': 'Questo sito salva Pin pubblici di Pinterest in un solo lavoro: '
                                       'un’immagine, le slide di un carosello o un video, fino a 33 link e un solo '
                                       'ZIP. Il link di una bacheca o di un profilo non scarica tutti i Pin. '
                                       'Flickr o Imgur possono stare nello stesso elenco.',
                               'crumb': 'Pinterest',
                               'tool': True,
                               'howto': [('Copia il link di ogni Pin',
                                          'Apri il Pin pubblico e copia il suo indirizzo, non il link della '
                                          'bacheca o del profilo.'),
                                         ('Aggiungi fino a 33 link',
                                          'Incollali nel downloader di Pinterest o nella home. Possono esserci '
                                          'anche altre reti.'),
                                         ('Scarica un solo ZIP',
                                          'Lascia Auto. Tocca Scarica e lascia la scheda aperta finché il browser '
                                          'non salva lo ZIP.')],
                               'sections': [['Copiare un Pin pubblico',
                                             'Apri il Pin e copia il link di quella pagina. Una bacheca, un '
                                             'profilo o una ricerca non vengono esplorati: copia ogni Pin che '
                                             'vuoi, fino a 33 nella versione gratuita. Se Pinterest chiede di '
                                             'accedere per vedere il Pin, nemmeno questo sito lo apre.'],
                                            ['Tanti Pin in un solo lavoro',
                                             'Apri il <a href="/pinterest-downloader/">downloader di Pinterest</a> '
                                             'o la <a href="/">home</a>, incolla l’elenco e tocca una volta '
                                             'Scarica. Un Pin foto viene salvato come immagine, un carosello come '
                                             'un file per slide e un Pin video come MP4, se lasci Auto.'],
                                            ['Limiti e diritti',
                                             'Valgono i limiti del sito. Un Pin pubblico resta di chi l’ha creato: '
                                             '“pubblico” non è un permesso di ripubblicare. Scarica solo ciò che '
                                             'hai il diritto di salvare. Vedi anche i <a '
                                             'href="/terms/">termini</a>.'],
                                            ['Sul telefono e sul computer',
                                             'Nell’app apri il Pin e usa Condividi o copia il link. Sul computer '
                                             'copia la barra degli indirizzi di pinterest.com. Lascia la scheda '
                                             'aperta finché lo ZIP non è salvato.'],
                                            ['Un lavoro misto realistico',
                                             'Per esempio: dodici Pin foto, qualche Pin video, tre foto di Flickr '
                                             'e due immagini di Imgur. Auto lascia ogni file nel suo tipo, in un '
                                             'solo ZIP.'],
                                            ['Cosa non aspettarti',
                                             'Il sito non accede, non scarica un’intera bacheca con un solo link e '
                                             'non ti dà diritti d’uso che non hai già.'],
                                            ['Se una riga fallisce, e cosa c’è nello ZIP',
                                             'Un Pin viene spesso saltato perché è privato, è stato eliminato o il '
                                             'link portava a una bacheca invece che a un Pin. Dividi la bacheca in '
                                             'un link per Pin. failures.txt elenca ciò che non ha funzionato. Lo '
                                             'ZIP contiene i file dei Pin pubblici, non l’intera bacheca.',
                                             'Vedi anche: <a href="/pinterest-downloader/">downloader di '
                                             'Pinterest</a>, <a href="/pinterest-video-downloader/">video di '
                                             'Pinterest</a>, <a href="/troubleshooting/">errori di download</a>.']],
                               'faq': [('Posso scaricare un’intera bacheca con un link?',
                                        'No. Aggiungi il link di ogni Pin pubblico, fino a 33 nella versione '
                                        'gratuita.'),
                                       ('I Pin video sono supportati?',
                                        'Sì. Vengono salvati come MP4 se lasci Auto, o come MP3 se scegli Audio.'),
                                       ('Posso mescolare link di Flickr o Imgur?',
                                        'Sì. Lascia Auto, così le foto restano immagini e i video MP4.'),
                                       ('Perché un Pin è stato saltato?',
                                        'Può essere privato o eliminato, oppure il link portava a una bacheca. '
                                        'Leggi quella riga e failures.txt.')]},
        '/how-to/reddit/': {'title': 'Scaricare molti video di Reddit in una volta',
                            'desc': 'Scarica molti video, immagini e gallerie pubblici di Reddit in una volta, '
                                    'senza accesso, fino a 33 link e un solo ZIP.',
                            'h1': 'Scaricare molti video di Reddit in una volta',
                            'lead': 'Questo sito salva video, immagini e gallerie pubblici di Reddit in un solo '
                                    'lavoro, senza accesso: fino a 33 link e un solo ZIP. I post di solo testo non '
                                    'hanno un file. YouTube o Imgur possono stare nello stesso elenco.',
                            'crumb': 'Reddit',
                            'tool': True,
                            'howto': [('Copia ogni post pubblico',
                                       'Apri il post pubblico e copia l’indirizzo di reddit.com (o il link breve '
                                       'che mostra Reddit).'),
                                      ('Crea l’elenco',
                                       'Incolla fino a 33 link nel downloader di Reddit o nella home. Possono '
                                       'esserci anche altre reti.'),
                                      ('Scarica un solo ZIP',
                                       'Lascia Auto. Tocca Scarica e lascia la scheda aperta finché il browser non '
                                       'salva lo ZIP.')],
                            'sections': [['Copiare un post pubblico',
                                          'Apri il post e copia il link. Valgono gli indirizzi di reddit.com e, se '
                                          'puntano a un post pubblico, i link video v.redd.it. Un subreddit o la '
                                          'home non è un file: copia ogni post che vuoi. Non serve un account '
                                          'Reddit.'],
                                         ['Video, gallerie e un elenco',
                                          'Apri il <a href="/reddit-downloader/">downloader di Reddit</a> o la <a '
                                          'href="/">home</a>, incolla fino a 33 link e tocca una volta Scarica. Un '
                                          'video viene salvato come MP4, un’immagine come foto e una galleria come '
                                          'un file per elemento, se lasci Auto. Un post di solo testo non produce '
                                          'file, e quella riga finisce in failures.txt.'],
                                         ['Limiti ed errori',
                                          'Valgono i limiti del sito. Una riga fallisce spesso perché il post '
                                          'viene da un subreddit privato, è stato eliminato, è solo testo o Reddit '
                                          'chiede l’accesso. Controllalo in una finestra privata. Il resto del '
                                          'lavoro viene completato.'],
                                         ['Sul telefono e sul computer',
                                          'Nell’app usa Condividi e Copia link. Sul computer copia la barra degli '
                                          'indirizzi. Lascia la scheda aperta finché lo ZIP non è salvato.'],
                                         ['Un lavoro misto realistico',
                                          'Per esempio: dieci video di Reddit, due gallerie, qualche video di '
                                          'YouTube e tre immagini di Imgur. Auto mantiene ogni tipo, in un solo '
                                          'ZIP.'],
                                         ['Cosa non aspettarti',
                                          'Il sito non accede a Reddit, non esplora un intero subreddit e non '
                                          'salva i commenti. Scarica solo ciò che hai il diritto di salvare.'],
                                         ['Se una riga fallisce, e cosa c’è nello ZIP',
                                          'Riprova solo gli indirizzi in failures.txt. Lo ZIP contiene i video, le '
                                          'immagini e le slide delle gallerie pubbliche, non il thread dei '
                                          'commenti.',
                                          'Vedi anche: <a href="/reddit-downloader/">downloader di Reddit</a>, <a '
                                          'href="/reddit-image-downloader/">immagini di Reddit</a>, <a '
                                          'href="/troubleshooting/">errori di download</a>.']],
                            'faq': [('Mi serve un account Reddit?',
                                     'No. Vengono salvati solo i post che si aprono senza accesso.'),
                                    ('E un post con galleria?',
                                     'Ogni immagine o video della galleria pubblica viene salvato come file a sé.'),
                                    ('Posso mescolare link di YouTube o Imgur?',
                                     'Sì. Lascia Auto, così ogni tipo di file resta corretto, in un solo ZIP.'),
                                    ('E se il post è solo testo?',
                                     'Allora non c’è un file da salvare. Quella riga finisce in failures.txt, il '
                                     'resto viene completato.')]},
        '/how-to/vimeo/': {'title': 'Scaricare molti video di Vimeo in una volta',
                           'desc': 'Scarica molti video pubblici di Vimeo in una volta in MP4 o MP3. Fino a 33 '
                                   'link, reti miste e un solo ZIP.',
                           'h1': 'Scaricare molti video di Vimeo in una volta',
                           'lead': 'Questo sito salva video pubblici di Vimeo in un solo lavoro, in MP4 o MP3: '
                                   'fino a 33 link e un solo ZIP. I video privati o protetti da password vengono '
                                   'saltati, perché il sito non accede. YouTube può stare nello stesso elenco.',
                           'crumb': 'Vimeo',
                           'tool': True,
                           'howto': [('Copia ogni link pubblico di Vimeo',
                                      'Apri il video pubblico e copia l’indirizzo di vimeo.com.'),
                                     ('Aggiungi fino a 33 link',
                                      'Incollali nel downloader di Vimeo o nella home. Possono esserci anche altre '
                                      'reti.'),
                                     ('Scarica un solo ZIP',
                                      'Scegli Auto, MP4 o MP3. Tocca Scarica e lascia la scheda aperta.')],
                           'sections': [['Copiare un link pubblico di Vimeo',
                                         'Apri il video su vimeo.com e copia la barra degli indirizzi. Se Vimeo '
                                         'chiede un accesso o una password, questo sito non può aprire il video. '
                                         'Un canale o uno showreel non viene esplorato: copia ogni video che '
                                         'vuoi.'],
                                        ['Un elenco di video di Vimeo ed elenchi misti',
                                         'Apri il <a href="/vimeo-downloader/">downloader di Vimeo</a> o la <a '
                                         'href="/">home</a>, incolla fino a 33 link e tocca una volta Scarica. '
                                         'Auto o Video (MP4) mantiene l’immagine; Audio (MP3) tiene solo l’audio a '
                                         '192 kbps. Puoi aggiungere YouTube o altre reti nello stesso ZIP. Il sito '
                                         'non esporta fotogrammi fissi da un video di Vimeo.'],
                                        ['Limiti',
                                         'Valgono i limiti del sito: 33 o 100 link, 720p o 1080p, circa 10 o 60 '
                                         'minuti, 500 al mese con accesso. La qualità è quella del file pubblico '
                                         'che Vimeo offre senza accesso. Premium non inventa una risoluzione che '
                                         'questa pagina non mostra.'],
                                        ['Sul telefono e sul computer',
                                         'Copia il link del video pubblico e incollalo qui. Non serve nessuna '
                                         'estensione. Lascia la scheda aperta finché il browser non salva lo ZIP.'],
                                        ['Un lavoro misto realistico',
                                         'Per esempio: sei video pubblici di Vimeo e qualche link di YouTube nella '
                                         'stessa cartella. Auto salva entrambi come MP4 in un solo ZIP.'],
                                        ['Cosa non aspettarti',
                                         'Il sito non apre video privati o protetti da password e non accede a '
                                         'Vimeo. Scarica solo ciò che hai il diritto di salvare.'],
                                        ['Se una riga fallisce, e cosa c’è nello ZIP',
                                         'Una riga di Vimeo fallisce spesso perché il video è privato, ha una '
                                         'password o è stato rimosso. failures.txt elenca questi indirizzi. Lo ZIP '
                                         'contiene i file MP4 (o MP3) pubblici, non i commenti e non la pagina del '
                                         'canale.',
                                         'Vedi anche: <a href="/vimeo-downloader/">downloader di Vimeo</a>, <a '
                                         'href="/vimeo-to-mp3/">Vimeo in MP3</a>, <a '
                                         'href="/troubleshooting/">errori di download</a>.']],
                           'faq': [('Posso scaricare un video di Vimeo privato o con password?',
                                    'No. Il sito non accede e non chiede password.'),
                                   ('Posso mescolare link di YouTube?',
                                    'Sì. I lavori misti sono supportati e producono comunque un solo ZIP.'),
                                   ('Si possono esportare fotogrammi fissi?',
                                    'No. Il sito salva il video come MP4 o solo l’audio come MP3.'),
                                   ('Che qualità ottengo?',
                                    'Quella del file pubblico che Vimeo offre senza accesso, fino a 720p nella '
                                    'versione gratuita o 1080p con Premium.')]},
        '/how-to/dailymotion/': {'title': 'Scaricare molti video di Dailymotion in una volta',
                                 'desc': 'Scarica molti video pubblici di Dailymotion in una volta. Fino a 33 link '
                                         'e un solo ZIP. Senza accesso spesso solo 288p.',
                                 'h1': 'Scaricare molti video di Dailymotion in una volta',
                                 'lead': 'Questo sito salva video pubblici di Dailymotion in un solo lavoro: fino '
                                         'a 33 link e un solo ZIP. Senza accesso il file pubblico è spesso solo '
                                         '288p. Premium non alza questa qualità di partenza. YouTube può stare '
                                         'nello stesso lavoro se accanto a questi clip vuoi file più nitidi.',
                                 'crumb': 'Dailymotion',
                                 'tool': True,
                                 'howto': [('Copia ogni link pubblico',
                                            'Apri il video pubblico e copia l’indirizzo di dailymotion.com o il '
                                            'link breve dai.ly.'),
                                           ('Crea l’elenco',
                                            'Incolla fino a 33 link nel downloader di Dailymotion o nella home. '
                                            'Possono esserci anche altre reti.'),
                                           ('Scarica un solo ZIP',
                                            'Tocca Scarica e lascia la scheda aperta finché il browser non salva '
                                            'lo ZIP.')],
                                 'sections': [['Copiare un link pubblico di Dailymotion',
                                               'Apri il video e copia la barra degli indirizzi. Valgono anche i '
                                               'link brevi dai.ly, se puntano a un video pubblico. Se Dailymotion '
                                               'chiede di accedere, nemmeno questo sito può aprire il video.'],
                                              ['Download in blocco, con un avviso onesto sulla qualità',
                                               'Apri il <a href="/dailymotion-downloader/">downloader di '
                                               'Dailymotion</a> o la <a href="/">home</a>, incolla l’elenco e '
                                               'tocca una volta Scarica. Il file pubblico senza accesso a '
                                               'Dailymotion è spesso solo 288p. È un limite di questa rete, non un '
                                               'interruttore Premium mancante. Se ti serve più nitidezza, metti '
                                               'nello stesso ZIP link di YouTube o di altre reti a 720p o 1080p; '
                                               'quei file non rendono più nitido il clip di Dailymotion.'],
                                              ['Limiti ed errori',
                                               'Valgono i limiti del sito per numero di link e durata. Una riga '
                                               'fallisce spesso perché il video è stato rimosso, è privato o '
                                               'Dailymotion rallenta la richiesta. Riprova solo quell’indirizzo. '
                                               'Il resto viene completato.'],
                                              ['Sul telefono e sul computer',
                                               'Copia il link pubblico e incollalo qui. Non serve nessuna '
                                               'estensione. Lascia la scheda aperta finché lo ZIP non è salvato.'],
                                              ['Un lavoro misto realistico',
                                               'Per esempio: cinque clip di Dailymotion che accetti in 288p e '
                                               'dieci video di YouTube in 720p, in un solo ZIP, così non ripeti '
                                               'ogni download uno per uno.'],
                                              ['Cosa non aspettarti',
                                               'Il sito non accede a Dailymotion e non trasforma un file 288p in '
                                               '720p o 1080p. Premium non inventa una qualità di partenza che '
                                               'questa rete non offre al pubblico.'],
                                              ['Quando conviene lasciare da parte Dailymotion',
                                               'Se ti serve un file nitido e Dailymotion senza accesso offre solo '
                                               '288p, usa un’altra fonte pubblica dello stesso contenuto, se '
                                               'esiste, oppure accetta questa risoluzione. Mescolare le reti nel '
                                               'lavoro non cambia il file di Dailymotion: aggiunge solo gli altri '
                                               'link allo stesso ZIP.'],
                                              ['Se una riga fallisce, e cosa c’è nello ZIP',
                                               'failures.txt elenca gli indirizzi che non hanno funzionato. Lo ZIP '
                                               'contiene i file MP4 pubblici (spesso in 288p) delle righe '
                                               'completate.',
                                               'Vedi anche: <a href="/dailymotion-downloader/">downloader di '
                                               'Dailymotion</a>, <a href="/limits/">limiti</a>, <a '
                                               'href="/troubleshooting/">errori di download</a>.']],
                                 'faq': [('Perché il file è 288p?',
                                          'Senza accesso a Dailymotion il file pubblico è spesso 288p. È un limite '
                                          'di questa rete.'),
                                         ('Premium migliora la qualità di Dailymotion?',
                                          'No. Premium non inventa una risoluzione più nitida se Dailymotion non '
                                          'la offre al pubblico.'),
                                         ('Posso mescolare link di YouTube per più qualità?',
                                          'Sì, nello stesso ZIP. I video di YouTube possono arrivare in 720p o '
                                          '1080p; questo non migliora il file di Dailymotion.'),
                                         ('I link brevi dai.ly sono supportati?',
                                          'Sì, se puntano a un video pubblico.')]},
        '/how-to/imgur/': {'title': 'Scaricare molte immagini di Imgur in una volta',
                           'desc': 'Scarica molte immagini e album pubblici di Imgur in una volta: un file per '
                                   'immagine, fino a 33 link e un solo ZIP.',
                           'h1': 'Scaricare molte immagini di Imgur in una volta',
                           'lead': 'Questo sito salva immagini pubbliche di Imgur in un solo lavoro: fino a 33 '
                                   'link e un solo ZIP. In un album pubblico ogni immagine viene salvata come file '
                                   'a sé. Non serve un account Imgur. Flickr o Reddit possono stare nello stesso '
                                   'elenco.',
                           'crumb': 'Imgur',
                           'tool': True,
                           'howto': [('Copia ogni link pubblico',
                                      'Copia l’indirizzo dell’immagine o dell’album pubblico su imgur.com.'),
                                     ('Crea l’elenco',
                                      'Incolla fino a 33 link nel downloader di Imgur o nella home. Possono '
                                      'esserci anche altre reti.'),
                                     ('Scarica un solo ZIP',
                                      'Lascia Auto. Tocca Scarica e lascia la scheda aperta finché il browser non '
                                      'salva lo ZIP.')],
                           'sections': [['Copiare un link pubblico di Imgur',
                                         'Apri l’immagine o l’album pubblico e copia l’indirizzo. Valgono le '
                                         'immagini singole e gli album. In un album ogni file pubblico viene '
                                         'salvato (uno per immagine), purché il totale dei file nel lavoro non '
                                         'superi i limiti del sito. Non serve un account.'],
                                        ['Tante immagini in un solo lavoro',
                                         'Apri il <a href="/imgur-downloader/">downloader di Imgur</a> o la <a '
                                         'href="/">home</a>, incolla l’elenco e tocca una volta Scarica. Auto '
                                         'lascia le immagini come immagini. I video, se l’album ne contiene, '
                                         'vengono salvati come MP4. Puoi aggiungere Flickr, Reddit o altre pagine '
                                         'di foto nello stesso ZIP.'],
                                        ['Limiti ed errori tipici',
                                         'Valgono i limiti del sito. Se Imgur rallenta la richiesta, aspetta '
                                         'qualche minuto e riprova solo gli indirizzi falliti; il resto può essere '
                                         'già nel primo ZIP. Un album privato o eliminato viene saltato.'],
                                        ['Sul telefono e sul computer',
                                         'Copia il link della pagina pubblica e incollalo qui. Non serve nessuna '
                                         'estensione. Lascia la scheda aperta finché lo ZIP non è salvato.'],
                                        ['Un lavoro misto realistico',
                                         'Per esempio: tre album di Imgur, qualche immagine singola, foto di '
                                         'Flickr e gallerie di Reddit. Auto lascia ogni rete nel suo formato, in '
                                         'un solo ZIP.'],
                                        ['Cosa non aspettarti',
                                         'Il sito non accede a Imgur e non apre album privati. Salvare un’immagine '
                                         'pubblica non ti dà il diritto di ripubblicarla. Scarica solo ciò che hai '
                                         'il diritto di salvare.'],
                                        ['Se una riga fallisce, e cosa c’è nello ZIP',
                                         'failures.txt elenca gli indirizzi che non hanno funzionato. Lo ZIP '
                                         'contiene un file per ogni immagine pubblica (e per ogni video pubblico, '
                                         'se c’è). I commenti e la pagina del profilo non sono inclusi.',
                                         'Vedi anche: <a href="/imgur-downloader/">downloader di Imgur</a>, <a '
                                         'href="/troubleshooting/">errori di download</a>, <a '
                                         'href="/limits/">limiti</a>.']],
                           'faq': [('E un link di album?',
                                    'Ogni immagine pubblica dell’album viene salvata come file a sé nello ZIP.'),
                                   ('Mi serve un account Imgur?',
                                    'No. Vengono salvate solo le immagini e gli album che si aprono senza '
                                    'accesso.'),
                                   ('Cosa fare se Imgur rallenta le richieste?',
                                    'Aspetta qualche minuto e riprova solo gli indirizzi in failures.txt.'),
                                   ('Posso mescolare Flickr o Reddit?',
                                    'Sì. Lascia Auto, così le foto restano immagini, in un solo ZIP.')]},
        '/how-to/flickr/': {'title': 'Scaricare molte foto di Flickr in una volta',
                            'desc': 'Scarica molte foto pubbliche di Flickr in una volta. Fino a 33 link, reti '
                                    'miste e un solo ZIP. Valgono i link brevi flic.kr.',
                            'h1': 'Scaricare molte foto di Flickr in una volta',
                            'lead': 'Questo sito salva foto pubbliche di Flickr in un solo lavoro: fino a 33 link '
                                    'e un solo ZIP. Valgono gli indirizzi brevi flic.kr. Il link di un photostream '
                                    'o di un album non scarica tutte le foto. La dimensione salvata è quella che '
                                    'Flickr mostra a un visitatore non connesso.',
                            'crumb': 'Flickr',
                            'tool': True,
                            'howto': [('Copia il link di ogni foto pubblica',
                                       'Apri la foto pubblica e copia l’indirizzo flickr.com o flic.kr, non il '
                                       'photostream o l’album.'),
                                      ('Aggiungi fino a 33 link',
                                       'Incollali nel downloader di Flickr o nella home. Possono esserci anche '
                                       'altre reti.'),
                                      ('Scarica un solo ZIP',
                                       'Lascia Auto. Tocca Scarica e lascia la scheda aperta finché il browser non '
                                       'salva lo ZIP.')],
                            'sections': [['Copiare un link pubblico di Flickr',
                                          'Apri la pagina della foto e copia il link. Valgono gli indirizzi '
                                          'flickr.com e i link brevi flic.kr, se puntano a una foto pubblica. Un '
                                          'photostream, un album o un profilo non viene esplorato: copia ogni foto '
                                          'che vuoi, fino a 33 nella versione gratuita.'],
                                         ['Tante foto in un solo lavoro',
                                          'Apri il <a href="/flickr-downloader/">downloader di Flickr</a> o la <a '
                                          'href="/">home</a>, incolla l’elenco e tocca una volta Scarica. Auto '
                                          'salva ogni foto pubblica come immagine. La dimensione è quella che '
                                          'Flickr offre a un visitatore non connesso; il sito non chiede un file '
                                          'più grande visibile solo dopo l’accesso. Imgur o Pinterest possono '
                                          'stare nello stesso ZIP.'],
                                         ['Licenza e limiti',
                                          '“Pubblico” non significa che puoi ripubblicare la foto. La licenza è '
                                          'sulla pagina Flickr e ne resti responsabile tu. Valgono i limiti del '
                                          'sito. Scarica solo ciò che hai il diritto di salvare e controlla i '
                                          'termini di Flickr e di questo sito.'],
                                         ['Sul telefono e sul computer',
                                          'Copia il link della foto pubblica e incollalo qui. Non serve nessuna '
                                          'estensione. Lascia la scheda aperta finché lo ZIP non è salvato.'],
                                         ['Un lavoro misto realistico',
                                          'Per esempio: quindici foto pubbliche di Flickr, qualche immagine di '
                                          'Imgur e tre Pin di Pinterest. Auto lascia ognuna come immagine, in un '
                                          'solo ZIP.'],
                                         ['Cosa non aspettarti',
                                          'Il sito non accede a Flickr, non scarica un photostream con un solo '
                                          'link e non ti dà diritti d’uso che non hai già.'],
                                         ['Se una riga fallisce, e cosa c’è nello ZIP',
                                          'Una foto viene spesso saltata perché è privata, ha restrizioni o il '
                                          'link portava a un album invece che a una foto. failures.txt elenca '
                                          'questi indirizzi. Lo ZIP contiene le immagini pubbliche, non l’album e '
                                          'non la pagina del profilo.',
                                          'Vedi anche: <a href="/flickr-downloader/">downloader di Flickr</a>, <a '
                                          'href="/troubleshooting/">errori di download</a>, <a '
                                          'href="/terms/">termini</a>.']],
                            'faq': [('Posso scaricare un intero album con un link?',
                                     'No. Aggiungi il link di ogni foto pubblica. Un photostream o un album non '
                                     'viene esplorato.'),
                                    ('I link brevi flic.kr valgono?', 'Sì, se puntano a una foto pubblica.'),
                                    ('Quale dimensione viene salvata?',
                                     'Quella che Flickr offre a un visitatore non connesso.'),
                                    ('Posso ripubblicare la foto?',
                                     'Non necessariamente. Pubblico non significa che hai i diritti. Controlla la '
                                     'licenza su Flickr.')]},
        '/how-to/wikimedia/': {'title': 'Scaricare più file Wikimedia in una volta',
                               'desc': 'Scarica la versione attuale di più file pubblici Wikimedia in una volta: '
                                       'fino a 33 link e un solo ZIP. Senza revisioni vecchie.',
                               'h1': 'Scaricare più file Wikimedia in una volta',
                               'lead': 'Questo sito salva la versione attuale di file pubblici di Wikimedia '
                                       'Commons in un solo lavoro: fino a 33 link e un solo ZIP. Vengono salvate '
                                       'solo le pagine dei file, non gli articoli, le categorie o gli archivi. Le '
                                       'revisioni vecchie non sono incluse. Resta tua la responsabilità della '
                                       'licenza.',
                               'crumb': 'Wikimedia',
                               'tool': True,
                               'howto': [('Copia il link di ogni pagina file',
                                          'Apri la pagina del file su Wikimedia Commons (File:…), non l’articolo e '
                                          'non /archive/.'),
                                         ('Crea l’elenco',
                                          'Incolla fino a 33 link nel downloader di Wikimedia o nella home. '
                                          'Possono esserci anche altre reti.'),
                                         ('Scarica un solo ZIP',
                                          'Tocca Scarica e lascia la scheda aperta finché il browser non salva lo '
                                          'ZIP.')],
                               'sections': [['Copiare un link di file Wikimedia',
                                             'Apri la pagina del file (l’URL contiene di solito File: o File) e '
                                             'copia quell’indirizzo. Un articolo di Wikipedia, una categoria o un '
                                             'link a /archive/ non è un file da salvare. Viene salvata solo la '
                                             'versione attuale, non le revisioni vecchie del file.'],
                                            ['Tanti file in un solo lavoro',
                                             'Apri il <a href="/wikimedia-downloader/">downloader di Wikimedia</a> '
                                             'o la <a href="/">home</a>, incolla l’elenco e tocca una volta '
                                             'Scarica. Auto mantiene il tipo del file attuale: immagine, audio o '
                                             'video. Puoi aggiungere Flickr o Imgur nello stesso ZIP se raccogli '
                                             'file da più fonti pubbliche.'],
                                            ['Licenza e responsabilità',
                                             'Molti file Wikimedia sono sotto licenze libere, ma le condizioni non '
                                             'sono tutte uguali e alcuni file hanno restrizioni. Il sito non '
                                             'verifica la licenza al posto tuo. Resta tua la responsabilità di '
                                             'leggere le condizioni sulla pagina del file prima di usarlo. Vedi '
                                             'anche i <a href="/terms/">termini</a>.'],
                                            ['Limiti',
                                             'Valgono i limiti del sito: 33 o 100 link, dimensione e durata, 500 '
                                             'al mese con accesso. Una riga fallisce spesso perché il link portava '
                                             'a un articolo o a una categoria invece che alla pagina del file.'],
                                            ['Sul telefono e sul computer',
                                             'Copia il link della pagina del file e incollalo qui. Non serve '
                                             'nessuna estensione. Lascia la scheda aperta finché lo ZIP non è '
                                             'salvato.'],
                                            ['Un lavoro misto realistico',
                                             'Per esempio: dieci file attuali di Wikimedia, qualche foto di Flickr '
                                             'e due immagini di Imgur, in un solo ZIP, per raccoglierli prima di '
                                             'controllare le licenze.'],
                                            ['Cosa non aspettarti',
                                             'Il sito non salva articoli di Wikipedia, non esplora categorie, non '
                                             'consegna revisioni vecchie e non sostituisce il tuo controllo della '
                                             'licenza.'],
                                            ['Se una riga fallisce, e cosa c’è nello ZIP',
                                             'failures.txt elenca gli indirizzi che non hanno funzionato. Lo ZIP '
                                             'contiene solo la versione attuale di ogni file pubblico, non la '
                                             'cronologia delle revisioni.',
                                             'Vedi anche: <a href="/wikimedia-downloader/">downloader di '
                                             'Wikimedia</a>, <a href="/troubleshooting/">errori di download</a>, '
                                             '<a href="/limits/">limiti</a>.']],
                               'faq': [('Vengono salvate le revisioni vecchie?',
                                        'No. Viene salvata solo la versione attuale del file.'),
                                       ('Posso scaricare un articolo di Wikipedia o una categoria?',
                                        'No. Copia il link della pagina del file, non quello dell’articolo, della '
                                        'categoria o dell’archivio.'),
                                       ('Il sito verifica la licenza per me?',
                                        'No. Resta tua la responsabilità di leggere le condizioni su ogni pagina '
                                        'del file.'),
                                       ('Posso mescolare link di Flickr o Imgur?',
                                        'Sì. Lascia Auto, così ogni tipo di file resta corretto, in un solo '
                                        'ZIP.')]}},
 'id': {'/how-to/youtube/': {'title': 'Mengunduh banyak video YouTube sekaligus',
                             'desc': 'Unduh banyak video atau Shorts YouTube publik sekaligus. Hingga 33 tautan, '
                                     'jaringan campuran, dan satu ZIP.',
                             'h1': 'Mengunduh banyak video YouTube sekaligus',
                             'lead': 'Situs ini adalah pengunduh massal untuk YouTube: Anda menempelkan daftar '
                                     'video atau Shorts publik, hingga 33 tautan, dan menyimpan satu ZIP. '
                                     'Instagram, TikTok, atau jaringan lain boleh ada dalam pekerjaan yang sama. '
                                     'Ini bukan konverter satu tautan dan bukan situs khusus TikTok.',
                             'crumb': 'YouTube',
                             'tool': True,
                             'howto': [('Salin setiap tautan YouTube',
                                        'Salin alamat watch, youtu.be, atau Shorts untuk setiap video publik. '
                                        'Tautan playlist hanya menyimpan video itu.'),
                                       ('Susun daftar',
                                        'Tempel hingga 33 tautan di pengunduh YouTube atau di beranda. Jaringan '
                                        'lain yang didukung boleh disertakan.'),
                                       ('Unduh satu ZIP',
                                        'Pilih Otomatis, MP4, atau MP3. Ketuk Unduh dan biarkan tab terbuka sampai '
                                        'peramban menyimpan ZIP.')],
                             'sections': [['Tautan YouTube mana yang boleh Anda tempel',
                                           'Salin tautan ke video publik. Yang berfungsi adalah '
                                           'youtube.com/watch?v=…, bentuk singkat youtu.be/…, dan '
                                           'youtube.com/shorts/…. Video horizontal biasa dan Shorts vertikal boleh '
                                           'ada dalam daftar yang sama. Tautan sisipan youtube-nocookie.com yang '
                                           'mengarah ke video publik juga diterima.',
                                           'Tautan yang membuka playlist, saluran, atau beranda YouTube bukan satu '
                                           'berkas. Jika alamatnya adalah video di dalam playlist (masih punya ID '
                                           'watch?v=), hanya video itu yang disimpan, bukan sisanya. Untuk '
                                           'beberapa video dari satu playlist, salin setiap tautan ke baris '
                                           'sendiri, hingga 33 di versi gratis.',
                                           'Situs ini tidak pernah masuk ke Google. Video pribadi, video anggota, '
                                           'film yang dibeli, dan video batasan usia yang meminta “Masuk untuk '
                                           'mengonfirmasi usia” tidak bisa disimpan. Siaran langsung yang belum '
                                           'selesai atau video yang dihapus pengunggah gagal hanya di baris itu.'],
                                          ['Susun daftar, jangan mengulang unduhan',
                                           'Buka <a href="/youtube-downloader/">pengunduh YouTube</a> atau <a '
                                           'href="/">beranda</a>. Tempel tautan pertama di kolom pertama. Ketuk '
                                           'Tambah tautan untuk setiap alamat berikutnya, atau tempel satu blok ke '
                                           'satu kolom — blok itu membagi diri menjadi baris. Versi gratis '
                                           'memungkinkan 33 baris dalam satu pekerjaan. Lalu ketuk Unduh sekali '
                                           'dan biarkan tab terbuka sampai peramban menyimpan ZIP.',
                                           'Itulah arti pengunduh massal. Halaman “YouTube ke MP4” yang biasa '
                                           'menerima satu alamat, memberi satu berkas, lalu meminta Anda mulai '
                                           'lagi dari awal.'],
                                          ['Kualitas, durasi, dan Shorts',
                                           'Di versi gratis, video berhenti di 720p. Batas berlaku pada sisi yang '
                                           'lebih pendek, jadi video horizontal bisa 1280×720 dan Short vertikal '
                                           '720×1280. Premium memungkinkan hingga 1080p. Situs ini lebih memilih '
                                           'berkas MP4 biasa jika YouTube menyediakannya.',
                                           'Unduhan gratis berhenti sekitar 10 menit (600 detik). Premium '
                                           'memungkinkan sekitar 60 menit. Video yang lebih panjang ditolak di '
                                           'baris itu; sisa daftar tetap selesai. Dari satu alamat Anda dapat '
                                           'memulai sekitar 120 tautan per jam. Premium berharga US$28 per bulan '
                                           'atau US$120 per tahun dan mencakup 100 tautan per pekerjaan serta 500 '
                                           'tautan per bulan kalender untuk akun yang masuk.'],
                                          ['Mencampur YouTube dengan jaringan lain',
                                           'Anda dapat menggabungkan tautan YouTube dalam pekerjaan yang sama '
                                           'dengan Reel Instagram publik, video TikTok, Facebook, kiriman X, klip '
                                           'Reddit, Vimeo, Dailymotion, atau gambar dari Imgur, Flickr, atau '
                                           'Wikimedia. Otomatis merapikan setiap item ke format yang masuk akal: '
                                           'YouTube sebagai MP4, foto sebagai gambar. ZIP tetap tiba di peramban. '
                                           'ZIP campuran ini adalah perbedaan utama dibanding alat khusus YouTube '
                                           'atau khusus TikTok.'],
                                          ['Jika satu baris YouTube gagal',
                                           'Baca pesan di baris itu. Pesan itu juga disalin ke failures.txt di '
                                           'dalam ZIP. Kasus umum: video bersifat pribadi atau dibatasi usia; '
                                           'lebih panjang dari paket Anda; YouTube meminta konfirmasi bahwa Anda '
                                           'bukan bot (tunggu lalu coba tautan itu lagi); atau tidak ada berkas '
                                           'publik yang ditemukan (coba sekali lagi — gangguan singkat bisa '
                                           'terjadi). Baris yang gagal tidak membatalkan tautan lain.',
                                           'Lihat juga: <a href="/youtube-downloader/">pengunduh YouTube</a>, <a '
                                           'href="/youtube-shorts-downloader/">Shorts</a>, <a '
                                           'href="/troubleshooting/">kesalahan unduhan</a>, <a '
                                           'href="/limits/">batas</a>.']],
                             'faq': [('Apakah tautan playlist mengunduh setiap video?',
                                      'Tidak. Jika tautannya adalah video dalam playlist, hanya video itu yang '
                                      'disimpan. Salin setiap video yang Anda inginkan, hingga 33 di versi '
                                      'gratis.'),
                                     ('Apakah Shorts disimpan dalam 720p?',
                                      'Ya, hingga 720×1280 di versi gratis, karena batas ada di sisi yang lebih '
                                      'pendek. Premium memungkinkan hingga 1080p.'),
                                     ('Bolehkah saya mencampur tautan TikTok atau Instagram dengan YouTube?',
                                      'Ya. Pekerjaan campuran tetap menghasilkan satu ZIP.'),
                                     ('Mengapa satu video gagal, yang lain tidak?',
                                      'Setiap tautan ditangani sendiri. Baca baris itu dan failures.txt. Penyebab '
                                      'umum adalah video pribadi, dibatasi usia, atau terlalu panjang.')]},
        '/how-to/instagram/': {'title': 'Mengunduh banyak Reel Instagram sekaligus',
                               'desc': 'Unduh banyak Reel, video, foto, dan karousel Instagram publik sekaligus. '
                                       'Hingga 33 tautan, jaringan campuran, dan satu ZIP.',
                               'h1': 'Mengunduh banyak Reel Instagram sekaligus',
                               'lead': 'Situs ini menyimpan Reel, video, foto, dan karousel Instagram publik dalam '
                                       'satu pekerjaan: hingga 33 tautan dan satu ZIP. YouTube, TikTok, atau '
                                       'jaringan lain boleh ada dalam daftar yang sama. Situs ini tidak masuk, '
                                       'jadi Stories, Sorotan, atau akun pribadi tidak diunduh.',
                               'crumb': 'Instagram',
                               'tool': True,
                               'howto': [('Salin setiap kiriman publik',
                                          'Di aplikasi, ketuk pesawat kertas atau tiga titik, lalu pilih Salin '
                                          'tautan. Di komputer, salin alamat instagram.com.'),
                                         ('Susun daftar',
                                          'Tempel hingga 33 tautan di pengunduh Instagram atau di beranda. '
                                          'Jaringan lain boleh disertakan.'),
                                         ('Unduh satu ZIP',
                                          'Biarkan Otomatis. Ketuk Unduh dan biarkan tab terbuka sampai peramban '
                                          'menyimpan ZIP.')],
                               'sections': [['Tautan Instagram mana yang berfungsi',
                                             'Salin tautan ke kiriman atau Reel publik. Alamat instagram.com '
                                             'lengkap dan tautan singkat dari menu Bagikan berlaku. Profil, tagar, '
                                             'atau tab tanda bukan berkas: situs ini tidak menelusuri akun untuk '
                                             'menyusun daftar bagi Anda.',
                                             'Karousel disimpan sebagai satu berkas per slide, berurutan. Slide '
                                             'video disimpan sebagai MP4 di samping foto. Stories dan Sorotan '
                                             'tidak didukung, karena situs ini tidak masuk ke Instagram.'],
                                            ['Reel, foto, dan karousel dalam satu daftar',
                                             'Anda dapat mencampur Reel, kiriman video, foto, dan karousel dalam '
                                             'pekerjaan yang sama. Otomatis merapikan Reel dan video sebagai MP4 '
                                             'serta foto sebagai gambar. Jika Anda memilih Audio (MP3), suara '
                                             'video diekstrak pada 192 kbps dan foto dilewati; gunakan Otomatis '
                                             'jika daftar juga berisi gambar.',
                                             'Buka <a href="/instagram-downloader/">pengunduh Instagram</a> atau '
                                             '<a href="/">beranda</a>, tempel tautan, dan ketuk Unduh sekali.'],
                                            ['Mengapa daftar penting di Instagram',
                                             'Sebagian besar alat Instagram menerima satu tautan dan mengembalikan '
                                             'satu berkas. Untuk dua puluh Reel dan beberapa foto, Anda akan '
                                             'mengulang langkah yang sama. Di sini tugasnya adalah daftar: hingga '
                                             '33 baris di versi gratis, satu ZIP, dan baris yang gagal tidak '
                                             'membatalkan sisanya.'],
                                            ['Mencampur Instagram dengan jaringan lain',
                                             'Dalam pekerjaan yang sama Anda dapat menambahkan video YouTube, '
                                             'TikTok, Facebook, atau jaringan lain yang didukung. Otomatis '
                                             'mempertahankan setiap jenis berkas. ZIP campuran seperti itu tidak '
                                             'bisa diberikan pengunduh khusus Instagram.'],
                                            ['Di telepon dan di komputer',
                                             'Di aplikasi, buka kiriman publik, ketuk pesawat kertas atau tiga '
                                             'titik, dan pilih Salin tautan. Di komputer, buka kiriman di '
                                             'instagram.com dan salin bilah alamat. Jika Instagram meminta masuk '
                                             'sebelum menampilkannya, situs ini juga tidak dapat membuka kiriman '
                                             'itu: periksa tautan di jendela pribadi tanpa akun.'],
                                            ['Pekerjaan campuran yang realistis',
                                             'Contoh: sepuluh Reel, lima karousel, beberapa Shorts YouTube, dan '
                                             'dua TikTok, hingga 33 secara keseluruhan. Otomatis menyimpan setiap '
                                             'Reel sebagai MP4, setiap slide karousel sebagai berkas, dan video '
                                             'jaringan lain sebagai video. Jika Instagram memperlambat beberapa '
                                             'baris, coba lagi hanya baris itu, bukan seluruh daftar.'],
                                            ['Yang tidak perlu diharapkan',
                                             'Situs ini tidak masuk, tidak mengunduh Stories atau Sorotan, dan '
                                             'tidak mengubah profil menjadi daftar semua kiriman. Jika Instagram '
                                             'memperlambat permintaan (“Situs sedang membatasi unduhan saat ini”), '
                                             'tunggu beberapa menit dan coba lagi hanya baris yang gagal; jangan '
                                             'kirim ulang seluruh pekerjaan, atau Anda juga akan mencapai batas '
                                             'per jam.',
                                             'Lihat juga: <a href="/instagram-downloader/">pengunduh '
                                             'Instagram</a>, <a href="/instagram-reels-downloader/">Reel</a>, <a '
                                             'href="/troubleshooting/">kesalahan unduhan</a>.']],
                               'faq': [('Bisakah saya mengunduh Stories atau Sorotan?',
                                        'Tidak. Situs ini tidak masuk ke Instagram, jadi keduanya dilewati.'),
                                       ('Mengapa Instagram gagal setelah beberapa Reel?',
                                        'Instagram kadang memperlambat alamat pusat data. Tunggu beberapa menit '
                                        'dan coba lagi hanya baris yang gagal.'),
                                       ('Apakah karousel didukung?',
                                        'Ya. Setiap slide disimpan sebagai berkas sendiri, berurutan.'),
                                       ('Bolehkah saya mencampur tautan YouTube dengan Reel?',
                                        'Ya. Pekerjaan campuran didukung dan tetap menghasilkan satu ZIP.')]},
        '/how-to/tiktok/': {'title': 'Mengunduh banyak video TikTok sekaligus',
                            'desc': 'Unduh banyak video TikTok publik sekaligus, hingga 33 tautan dan satu ZIP. '
                                    'Tanpa tanda air jika TikTok menyediakan berkas itu.',
                            'h1': 'Mengunduh banyak video TikTok sekaligus',
                            'lead': 'Situs ini menyimpan banyak video TikTok publik sekaligus, hingga 33 tautan, '
                                    'dalam satu ZIP. Berkas biasanya tiba tanpa tanda air jika TikTok menyediakan '
                                    'versi itu. YouTube atau Instagram boleh ada dalam pekerjaan yang sama. Ini '
                                    'bukan situs khusus TikTok.',
                            'crumb': 'TikTok',
                            'tool': True,
                            'howto': [('Salin setiap video publik',
                                       'Di aplikasi, ketuk Bagikan lalu Salin tautan. Tautan singkat vm.tiktok.com '
                                       'juga berlaku.'),
                                      ('Susun daftar',
                                       'Tempel hingga 33 tautan di pengunduh TikTok atau di beranda. Jaringan lain '
                                       'boleh disertakan.'),
                                      ('Unduh satu ZIP',
                                       'Pilih Otomatis atau MP3. Ketuk Unduh dan biarkan tab terbuka sampai '
                                       'peramban menyimpan ZIP.')],
                            'sections': [['Menyalin tautan TikTok publik',
                                          'Di aplikasi, buka video publik, ketuk Bagikan, lalu Salin tautan. '
                                          'Tautan singkat vm.tiktok.com dari menu itu berlaku. Di komputer, buka '
                                          'video di tiktok.com dan salin bilah alamat. Jika TikTok meminta masuk '
                                          'sebelum pemutaran, pengunduh ini juga tidak dapat membukanya.'],
                                         ['Banyak TikTok, satu ketukan Unduh',
                                          'Buka <a href="/tiktok-downloader/">pengunduh TikTok</a> atau <a '
                                          'href="/">beranda</a>, tempel hingga 33 tautan, dan ketuk Unduh sekali. '
                                          'Situs khusus TikTok akan membuat Anda mengulang langkah yang sama untuk '
                                          'setiap alamat. Di sini tugasnya adalah daftar, dan baris yang gagal '
                                          'tidak membatalkan sisanya.'],
                                         ['Foto, MP3, dan pekerjaan campuran',
                                          'Tayangan slide foto publik disimpan sebagai gambar, satu berkas per '
                                          'slide, jika Anda membiarkan Otomatis. Audio (MP3) mengekstrak suara '
                                          'video pada 192 kbps dan melewati foto; lihat juga <a '
                                          'href="/tiktok-to-mp3/">TikTok ke MP3</a>. Anda dapat menambahkan '
                                          'YouTube, Instagram, atau jaringan lain ke ZIP yang sama. Otomatis '
                                          'mempertahankan setiap jenis berkas.'],
                                         ['Batas dan kesalahan',
                                          'Di versi gratis: 33 tautan, video hingga 720p, dan sekitar 10 menit. '
                                          'Premium (US$28 per bulan atau US$120 per tahun) memungkinkan 100 '
                                          'tautan, 1080p, dan sekitar 60 menit, dengan 500 tautan per bulan '
                                          'kalender untuk akun yang masuk. Stories TikTok tidak didukung. Baris '
                                          'yang gagal masuk ke failures.txt; sisanya selesai. Jika video tidak '
                                          'tersedia tanpa masuk, baris itu gagal. Coba lagi hanya tautan itu '
                                          'setelah memeriksanya di jendela pribadi.'],
                                         ['Di telepon dan di komputer',
                                          'Di telepon, gunakan Bagikan dan Salin tautan. Di komputer, salin alamat '
                                          'tiktok.com. Tidak perlu ekstensi. Biarkan tab terbuka sampai peramban '
                                          'menyimpan ZIP; di iPhone, lihat di File.'],
                                         ['Pekerjaan campuran yang realistis',
                                          'Contoh: lima belas TikTok, lima Reel, dan beberapa Shorts, hingga 33 '
                                          'secara keseluruhan. Otomatis menyimpan setiap video sebagai MP4 dan '
                                          'tayangan slide foto sebagai gambar. ZIP tiba di peramban; jika TikTok '
                                          'melewati satu baris, coba lagi hanya baris itu.'],
                                         ['Yang tidak perlu diharapkan',
                                          'Situs ini bukan situs khusus TikTok dan tidak masuk, jadi tidak membuka '
                                          'video pribadi atau Stories. Tanda air hilang jika TikTok menyediakan '
                                          'berkas tanpa tanda air; kami tidak dapat menjamin itu untuk setiap '
                                          'video. Unduh hanya apa yang boleh Anda simpan.',
                                          'Lihat juga: <a href="/tiktok-downloader/">pengunduh TikTok</a>, <a '
                                          'href="/tiktok-to-mp3/">TikTok ke MP3</a>, <a '
                                          'href="/compare-downloaders/">bandingkan pengunduh</a>, <a '
                                          'href="/troubleshooting/">kesalahan unduhan</a>.']],
                            'faq': [('Apakah ini situs khusus TikTok?',
                                     'Tidak. TikTok adalah salah satu dari dua belas jaringan yang '
                                     'didokumentasikan, dan Anda dapat mencampurnya dalam satu pekerjaan.'),
                                    ('Apakah tanda air dihapus?',
                                     'Biasanya ya, jika TikTok menyediakan berkas itu tanpa tanda air. Hal ini '
                                     'tidak dijamin untuk setiap video.'),
                                    ('Bisakah saya mengunduh Stories TikTok?',
                                     'Tidak. Situs ini tidak masuk, jadi Stories dilewati.'),
                                    ('Bisakah saya menyimpan banyak TikTok sebagai MP3 sekaligus?',
                                     'Ya. Pilih Audio (MP3); suara disimpan pada 192 kbps, hingga 33 tautan di '
                                     'versi gratis.')]},
        '/how-to/facebook/': {'title': 'Mengunduh banyak video Facebook sekaligus',
                              'desc': 'Unduh banyak video atau foto Facebook publik sekaligus. Hingga 33 tautan, '
                                      'jaringan campuran, dan satu ZIP.',
                              'h1': 'Mengunduh banyak video Facebook sekaligus',
                              'lead': 'Situs ini menyimpan video dan foto Facebook publik dalam satu pekerjaan: '
                                      'hingga 33 tautan dan satu ZIP. Untuk setiap video hanya satu berkas yang '
                                      'disimpan, dalam HD jika Facebook menyediakannya. Instagram atau YouTube '
                                      'boleh ada dalam daftar yang sama. Situs ini tidak masuk.',
                              'crumb': 'Facebook',
                              'tool': True,
                              'howto': [('Salin setiap kiriman publik',
                                         'Buka kiriman publik dan salin tautannya (Bagikan dan Salin tautan, atau '
                                         'bilah alamat: facebook.com atau fb.watch).'),
                                        ('Tambahkan hingga 33 tautan',
                                         'Tempel di pengunduh Facebook atau di beranda. Jaringan lain boleh '
                                         'disertakan.'),
                                        ('Unduh satu ZIP',
                                         'Biarkan Otomatis. Ketuk Unduh dan biarkan tab terbuka sampai peramban '
                                         'menyimpan ZIP.')],
                              'sections': [['Menyalin tautan Facebook publik',
                                            'Buka video atau foto publik dan salin tautannya. Alamat facebook.com '
                                            'dan tautan singkat fb.watch berlaku. Periksa tautan di jendela '
                                            'pribadi: jika Facebook meminta masuk, situs ini juga tidak dapat '
                                            'membukanya. Kiriman hanya untuk teman atau di grup tertutup '
                                            'dilewati.'],
                                           ['Satu berkas per video, dalam satu pekerjaan',
                                            'Untuk setiap video publik hanya satu berkas yang disimpan: yang '
                                            'terbaik yang Facebook tawarkan ke publik, dalam HD jika ada. Anda '
                                            'tidak menerima salinan SD dan HD dari video yang sama. Foto publik '
                                            'disimpan sebagai gambar jika Anda membiarkan Otomatis.',
                                            'Buka <a href="/facebook-downloader/">pengunduh Facebook</a> atau <a '
                                            'href="/">beranda</a>, tempel hingga 33 tautan, dan ketuk Unduh '
                                            'sekali.'],
                                           ['Mengapa daftar masuk akal',
                                            'Alat satu tautan akan membuat Anda mengulang langkah yang sama untuk '
                                            'setiap kiriman. Di sini Anda menyusun daftar sekali, mencampur '
                                            'jaringan jika ingin, dan menerima satu ZIP. Baris yang gagal dicatat; '
                                            'sisanya selesai.'],
                                           ['Batas dan kesalahan umum',
                                            'Berlaku batas situs ini: 33 tautan dan 720p di versi gratis, 100 dan '
                                            '1080p dengan Premium, sekitar 10 atau 60 menit, sekitar 120 tautan '
                                            'per jam, dan 500 per bulan untuk akun yang masuk. Baris Facebook '
                                            'sering gagal karena kiriman hanya untuk teman, ada di grup tertutup, '
                                            'atau meminta masuk. Periksa itu di jendela pribadi sebelum mencoba '
                                            'lagi.'],
                                           ['Di telepon dan di komputer',
                                            'Di aplikasi, gunakan Bagikan dan Salin tautan. Di komputer, salin '
                                            'bilah alamat. Jangan memasang ekstensi. Biarkan tab terbuka sampai '
                                            'ZIP tersimpan.'],
                                           ['Pekerjaan campuran yang realistis',
                                            'Contoh: delapan video Facebook publik, beberapa foto, beberapa Reel, '
                                            'dan dua video YouTube. Otomatis merapikan setiap video sebagai satu '
                                            'MP4 (berkas publik terbaik) dan foto sebagai gambar, dalam satu ZIP.'],
                                           ['Yang tidak perlu diharapkan',
                                            'Situs ini tidak masuk ke Facebook, tidak membuka kiriman hanya untuk '
                                            'teman atau grup, dan tidak menyerahkan berkas SD dan HD dari video '
                                            'yang sama. Profil pribadi dilewati. Unduh hanya apa yang boleh Anda '
                                            'simpan.'],
                                           ['Jika satu baris gagal, dan apa isi ZIP',
                                            'Jika kiriman publik tetapi tetap gagal, tunggu beberapa menit dan '
                                            'coba lagi hanya alamat itu; sisanya mungkin sudah ada di ZIP pertama. '
                                            'failures.txt mencantumkan alamat yang tidak berhasil.',
                                            'ZIP berisi satu MP4 per video publik (berkas terbaik, HD jika ada) '
                                            'dan satu gambar per foto publik. Salinan kedua yang lebih buruk, '
                                            'komentar, dan profil orang itu tidak disertakan.',
                                            'Lihat juga: <a href="/facebook-downloader/">pengunduh Facebook</a>, '
                                            '<a href="/facebook-photo-downloader/">foto Facebook</a>, <a '
                                            'href="/troubleshooting/">kesalahan unduhan</a>, <a '
                                            'href="/limits/">batas</a>.']],
                              'faq': [('Apakah saya mendapat SD dan HD bersama?',
                                       'Tidak. Hanya berkas publik terbaik yang disimpan, dalam HD jika Facebook '
                                       'menyediakannya.'),
                                      ('Bisakah saya mengunduh video pribadi?',
                                       'Tidak. Situs ini tidak masuk ke Facebook.'),
                                      ('Bolehkah saya mencampur tautan Instagram atau YouTube?',
                                       'Ya. Pekerjaan campuran didukung dan tetap menghasilkan satu ZIP.'),
                                      ('Bagaimana dengan foto Facebook?',
                                       'Kiriman foto publik disimpan sebagai gambar jika Anda membiarkan '
                                       'Otomatis.')]},
        '/how-to/x/': {'title': 'Mengunduh banyak video X sekaligus',
                       'desc': 'Unduh banyak video dan gambar X (Twitter) publik sekaligus. Hingga 33 tautan, '
                               'jaringan campuran, dan satu ZIP.',
                       'h1': 'Mengunduh banyak video X sekaligus',
                       'lead': 'Situs ini menyimpan video dan gambar X (Twitter) publik dalam satu pekerjaan: '
                               'hingga 33 tautan dan satu ZIP. Alamat x.com dan twitter.com berlaku. TikTok atau '
                               'YouTube boleh ada dalam daftar yang sama. Situs ini tidak masuk.',
                       'crumb': 'X',
                       'tool': True,
                       'howto': [('Salin setiap status publik',
                                  'Di aplikasi, ketuk Bagikan lalu Salin tautan, atau salin alamat x.com atau '
                                  'twitter.com.'),
                                 ('Susun daftar',
                                  'Tempel hingga 33 tautan di pengunduh X atau di beranda. Jaringan lain boleh '
                                  'disertakan.'),
                                 ('Unduh satu ZIP',
                                  'Biarkan Otomatis. Ketuk Unduh dan biarkan tab terbuka sampai peramban menyimpan '
                                  'ZIP.')],
                       'sections': [['Menyalin kiriman publik',
                                     'Di aplikasi X, buka kiriman publik, ketuk Bagikan, lalu Salin tautan. Di '
                                     'komputer, salin alamat status di x.com atau twitter.com. Kedua domain '
                                     'berlaku. Jika peramban tanpa masuk tidak dapat membuka kiriman, pengunduh '
                                     'ini juga tidak dapat membukanya.'],
                                    ['Daftar kiriman, satu ZIP',
                                     'Buka <a href="/twitter-downloader/">pengunduh X</a> atau <a '
                                     'href="/">beranda</a>, tambahkan hingga 33 tautan, dan ketuk Unduh sekali. '
                                     'Jika satu kiriman punya beberapa gambar, masing-masing disimpan sebagai '
                                     'berkas sendiri. Utas atau profil tidak ditelusuri seluruhnya: salin setiap '
                                     'status yang Anda inginkan.'],
                                    ['Mencampur jaringan dan batas',
                                     'Anda dapat menambahkan TikTok, YouTube, atau jaringan lain dalam pekerjaan '
                                     'yang sama. Berlaku batas situs ini (33 atau 100 tautan, 720p atau 1080p, '
                                     'sekitar 10 atau 60 menit, 500 per bulan dengan masuk). Otomatis merapikan '
                                     'video sebagai MP4 dan foto sebagai gambar. Audio (MP3) melewati foto.'],
                                    ['Di telepon dan di komputer',
                                     'Di telepon, gunakan Bagikan dan Salin tautan. Di komputer, salin bilah '
                                     'alamat. Tidak perlu ekstensi. Biarkan tab terbuka sampai ZIP tersimpan; di '
                                     'iPhone, lihat di File.'],
                                    ['Pekerjaan campuran yang realistis',
                                     'Contoh: sepuluh status X dengan video atau foto, beberapa TikTok, dan dua '
                                     'video YouTube. Otomatis menyimpan setiap berkas dalam format yang sesuai, '
                                     'dalam satu ZIP.'],
                                    ['Yang tidak perlu diharapkan',
                                     'Situs ini tidak masuk, tidak membuka akun terlindungi, dan tidak mengunduh '
                                     'profil atau seluruh utas dari satu tautan. Unduh hanya apa yang boleh Anda '
                                     'simpan.'],
                                    ['Jika satu baris gagal, dan apa isi ZIP',
                                     'Baris X sering gagal karena kiriman berasal dari akun terlindungi, telah '
                                     'dihapus, atau meminta masuk. Periksa itu di jendela pribadi. failures.txt '
                                     'mencantumkan alamat yang tidak berhasil. ZIP berisi video dan gambar publik, '
                                     'bukan komentar dan bukan profil.',
                                     'Lihat juga: <a href="/twitter-downloader/">pengunduh X</a>, <a '
                                     'href="/twitter-photo-downloader/">foto X</a>, <a '
                                     'href="/troubleshooting/">kesalahan unduhan</a>.']],
                       'faq': [('Apakah tautan x.com dan twitter.com berlaku?',
                                'Ya. Keduanya mengarah ke kiriman publik yang sama dan diterima.'),
                               ('Bisakah saya mengunduh dari akun terlindungi?',
                                'Tidak. Situs ini tidak masuk, jadi hanya kiriman yang terbuka tanpa akun yang '
                                'disimpan.'),
                               ('Bolehkah saya mencampur TikTok atau YouTube dalam ZIP yang sama?',
                                'Ya. Pekerjaan campuran didukung dan tetap menghasilkan satu ZIP.'),
                               ('Bagaimana jika satu kiriman punya beberapa gambar?',
                                'Setiap gambar publik disimpan sebagai berkas sendiri di dalam ZIP.')]},
        '/how-to/pinterest/': {'title': 'Mengunduh banyak Pin Pinterest sekaligus',
                               'desc': 'Unduh banyak Pin Pinterest publik sekaligus: foto, karousel, atau video, '
                                       'hingga 33 tautan, jaringan campuran, satu ZIP.',
                               'h1': 'Mengunduh banyak Pin Pinterest sekaligus',
                               'lead': 'Situs ini menyimpan Pin Pinterest publik dalam satu pekerjaan: satu '
                                       'gambar, slide karousel, atau video, hingga 33 tautan dan satu ZIP. Tautan '
                                       'papan atau profil tidak mengunduh semua Pin. Flickr atau Imgur boleh ada '
                                       'dalam daftar yang sama.',
                               'crumb': 'Pinterest',
                               'tool': True,
                               'howto': [('Salin tautan setiap Pin',
                                          'Buka Pin publik dan salin alamatnya, bukan tautan papan atau profil.'),
                                         ('Tambahkan hingga 33 tautan',
                                          'Tempel di pengunduh Pinterest atau di beranda. Jaringan lain boleh '
                                          'disertakan.'),
                                         ('Unduh satu ZIP',
                                          'Biarkan Otomatis. Ketuk Unduh dan biarkan tab terbuka sampai peramban '
                                          'menyimpan ZIP.')],
                               'sections': [['Menyalin Pin publik',
                                             'Buka Pin dan salin tautan halaman itu. Papan, profil, atau pencarian '
                                             'tidak ditelusuri: salin setiap Pin yang Anda inginkan, hingga 33 di '
                                             'versi gratis. Jika Pinterest meminta masuk untuk melihat Pin, situs '
                                             'ini juga tidak membukanya.'],
                                            ['Banyak Pin dalam satu pekerjaan',
                                             'Buka <a href="/pinterest-downloader/">pengunduh Pinterest</a> atau '
                                             '<a href="/">beranda</a>, tempel daftar, dan ketuk Unduh sekali. Pin '
                                             'foto disimpan sebagai gambar, karousel sebagai satu berkas per '
                                             'slide, dan Pin video sebagai MP4, jika Anda membiarkan Otomatis.'],
                                            ['Batas dan hak',
                                             'Berlaku batas situs ini. Pin publik tetap milik penciptanya: '
                                             '“publik” bukan izin untuk menerbitkan ulang. Unduh hanya apa yang '
                                             'boleh Anda simpan. Lihat juga <a href="/terms/">ketentuan</a>.'],
                                            ['Di telepon dan di komputer',
                                             'Di aplikasi, buka Pin dan gunakan Bagikan atau salin tautannya. Di '
                                             'komputer, salin bilah alamat pinterest.com. Biarkan tab terbuka '
                                             'sampai ZIP tersimpan.'],
                                            ['Pekerjaan campuran yang realistis',
                                             'Contoh: dua belas Pin foto, beberapa Pin video, tiga foto Flickr, '
                                             'dan dua gambar Imgur. Otomatis merapikan setiap berkas dalam '
                                             'jenisnya, dalam satu ZIP.'],
                                            ['Yang tidak perlu diharapkan',
                                             'Situs ini tidak masuk, tidak mengunduh seluruh papan dengan satu '
                                             'tautan, dan tidak memberi Anda hak penggunaan yang belum Anda '
                                             'miliki.'],
                                            ['Jika satu baris gagal, dan apa isi ZIP',
                                             'Pin sering dilewati karena bersifat pribadi, telah dihapus, atau '
                                             'tautannya mengarah ke papan, bukan ke Pin. Pecah papan itu menjadi '
                                             'satu tautan per Pin. failures.txt mencantumkan apa yang tidak '
                                             'berhasil. ZIP berisi berkas Pin publik, bukan seluruh papan.',
                                             'Lihat juga: <a href="/pinterest-downloader/">pengunduh '
                                             'Pinterest</a>, <a href="/pinterest-video-downloader/">video '
                                             'Pinterest</a>, <a href="/troubleshooting/">kesalahan unduhan</a>.']],
                               'faq': [('Bisakah saya mengunduh seluruh papan dengan satu tautan?',
                                        'Tidak. Tambahkan tautan setiap Pin publik, hingga 33 di versi gratis.'),
                                       ('Apakah Pin video didukung?',
                                        'Ya. Pin itu disimpan sebagai MP4 jika Anda membiarkan Otomatis, atau '
                                        'sebagai MP3 jika Anda memilih Audio.'),
                                       ('Bolehkah saya mencampur tautan Flickr atau Imgur?',
                                        'Ya. Biarkan Otomatis agar foto tetap gambar dan video tetap MP4.'),
                                       ('Mengapa satu Pin dilewati?',
                                        'Pin itu mungkin pribadi atau sudah dihapus, atau tautannya mengarah ke '
                                        'papan. Baca baris itu dan failures.txt.')]},
        '/how-to/reddit/': {'title': 'Mengunduh banyak video Reddit sekaligus',
                            'desc': 'Unduh banyak video, gambar, dan galeri Reddit publik sekaligus, tanpa masuk, '
                                    'hingga 33 tautan dan satu ZIP.',
                            'h1': 'Mengunduh banyak video Reddit sekaligus',
                            'lead': 'Situs ini menyimpan video, gambar, dan galeri Reddit publik dalam satu '
                                    'pekerjaan, tanpa masuk: hingga 33 tautan dan satu ZIP. Kiriman hanya teks '
                                    'tidak punya berkas. YouTube atau Imgur boleh ada dalam daftar yang sama.',
                            'crumb': 'Reddit',
                            'tool': True,
                            'howto': [('Salin setiap kiriman publik',
                                       'Buka kiriman publik dan salin alamat reddit.com (atau tautan singkat yang '
                                       'ditampilkan Reddit).'),
                                      ('Susun daftar',
                                       'Tempel hingga 33 tautan di pengunduh Reddit atau di beranda. Jaringan lain '
                                       'boleh disertakan.'),
                                      ('Unduh satu ZIP',
                                       'Biarkan Otomatis. Ketuk Unduh dan biarkan tab terbuka sampai peramban '
                                       'menyimpan ZIP.')],
                            'sections': [['Menyalin kiriman publik',
                                          'Buka kiriman dan salin tautannya. Alamat reddit.com dan, jika mengarah '
                                          'ke kiriman publik, tautan video v.redd.it berlaku. Subreddit atau '
                                          'beranda bukan berkas: salin setiap kiriman yang Anda inginkan. Akun '
                                          'Reddit tidak diperlukan.'],
                                         ['Video, galeri, dan satu daftar',
                                          'Buka <a href="/reddit-downloader/">pengunduh Reddit</a> atau <a '
                                          'href="/">beranda</a>, tempel hingga 33 tautan, dan ketuk Unduh sekali. '
                                          'Video disimpan sebagai MP4, gambar sebagai foto, dan galeri sebagai '
                                          'satu berkas per item, jika Anda membiarkan Otomatis. Kiriman hanya teks '
                                          'tidak menghasilkan berkas, dan baris itu masuk ke failures.txt.'],
                                         ['Batas dan kesalahan',
                                          'Berlaku batas situs ini. Baris sering gagal karena kiriman berasal dari '
                                          'subreddit pribadi, telah dihapus, hanya teks, atau Reddit meminta '
                                          'masuk. Periksa itu di jendela pribadi. Sisa pekerjaan tetap selesai.'],
                                         ['Di telepon dan di komputer',
                                          'Di aplikasi, gunakan Bagikan dan Salin tautan. Di komputer, salin bilah '
                                          'alamat. Biarkan tab terbuka sampai ZIP tersimpan.'],
                                         ['Pekerjaan campuran yang realistis',
                                          'Contoh: sepuluh video Reddit, dua galeri, beberapa video YouTube, dan '
                                          'tiga gambar Imgur. Otomatis mempertahankan setiap jenis, dalam satu '
                                          'ZIP.'],
                                         ['Yang tidak perlu diharapkan',
                                          'Situs ini tidak masuk ke Reddit, tidak menelusuri seluruh subreddit, '
                                          'dan tidak menyimpan komentar. Unduh hanya apa yang boleh Anda simpan.'],
                                         ['Jika satu baris gagal, dan apa isi ZIP',
                                          'Coba lagi hanya alamat di failures.txt. ZIP berisi video, gambar, dan '
                                          'slide galeri publik, bukan utas komentar.',
                                          'Lihat juga: <a href="/reddit-downloader/">pengunduh Reddit</a>, <a '
                                          'href="/reddit-image-downloader/">gambar Reddit</a>, <a '
                                          'href="/troubleshooting/">kesalahan unduhan</a>.']],
                            'faq': [('Apakah saya perlu akun Reddit?',
                                     'Tidak. Hanya kiriman yang terbuka tanpa masuk yang disimpan.'),
                                    ('Bagaimana dengan kiriman galeri?',
                                     'Setiap gambar atau video dalam galeri publik disimpan sebagai berkas '
                                     'sendiri.'),
                                    ('Bolehkah saya mencampur tautan YouTube atau Imgur?',
                                     'Ya. Biarkan Otomatis agar setiap jenis berkas tetap benar, dalam satu ZIP.'),
                                    ('Bagaimana jika kirimannya hanya teks?',
                                     'Maka tidak ada berkas untuk disimpan. Baris itu masuk ke failures.txt; '
                                     'sisanya selesai.')]},
        '/how-to/vimeo/': {'title': 'Mengunduh banyak video Vimeo sekaligus',
                           'desc': 'Unduh banyak video Vimeo publik sekaligus sebagai MP4 atau MP3. Hingga 33 '
                                   'tautan, jaringan campuran, dan satu ZIP.',
                           'h1': 'Mengunduh banyak video Vimeo sekaligus',
                           'lead': 'Situs ini menyimpan video Vimeo publik dalam satu pekerjaan, sebagai MP4 atau '
                                   'MP3: hingga 33 tautan dan satu ZIP. Video pribadi atau dilindungi kata sandi '
                                   'dilewati, karena situs ini tidak masuk. YouTube boleh ada dalam daftar yang '
                                   'sama.',
                           'crumb': 'Vimeo',
                           'tool': True,
                           'howto': [('Salin setiap tautan Vimeo publik',
                                      'Buka video publik dan salin alamat vimeo.com.'),
                                     ('Tambahkan hingga 33 tautan',
                                      'Tempel di pengunduh Vimeo atau di beranda. Jaringan lain boleh disertakan.'),
                                     ('Unduh satu ZIP',
                                      'Pilih Otomatis, MP4, atau MP3. Ketuk Unduh dan biarkan tab terbuka.')],
                           'sections': [['Menyalin tautan Vimeo publik',
                                         'Buka video di vimeo.com dan salin bilah alamat. Jika Vimeo meminta masuk '
                                         'atau kata sandi, situs ini tidak dapat membuka video itu. Saluran atau '
                                         'showreel tidak ditelusuri: salin setiap video yang Anda inginkan.'],
                                        ['Daftar video Vimeo dan daftar campuran',
                                         'Buka <a href="/vimeo-downloader/">pengunduh Vimeo</a> atau <a '
                                         'href="/">beranda</a>, tempel hingga 33 tautan, dan ketuk Unduh sekali. '
                                         'Otomatis atau Video (MP4) mempertahankan gambar; Audio (MP3) hanya '
                                         'menyimpan suara pada 192 kbps. Anda dapat menambahkan YouTube atau '
                                         'jaringan lain ke ZIP yang sama. Situs ini tidak mengekspor gambar diam '
                                         'dari video Vimeo.'],
                                        ['Batas',
                                         'Berlaku batas situs ini: 33 atau 100 tautan, 720p atau 1080p, sekitar 10 '
                                         'atau 60 menit, 500 per bulan dengan masuk. Kualitasnya adalah berkas '
                                         'publik yang Vimeo tawarkan tanpa masuk. Premium tidak menciptakan '
                                         'resolusi yang halaman ini tidak tampilkan.'],
                                        ['Di telepon dan di komputer',
                                         'Salin tautan video publik dan tempel di sini. Tidak perlu ekstensi. '
                                         'Biarkan tab terbuka sampai peramban menyimpan ZIP.'],
                                        ['Pekerjaan campuran yang realistis',
                                         'Contoh: enam video Vimeo publik dan beberapa tautan YouTube dalam folder '
                                         'yang sama. Otomatis menyimpan keduanya sebagai MP4 dalam satu ZIP.'],
                                        ['Yang tidak perlu diharapkan',
                                         'Situs ini tidak membuka video pribadi atau dilindungi kata sandi dan '
                                         'tidak masuk ke Vimeo. Unduh hanya apa yang boleh Anda simpan.'],
                                        ['Jika satu baris gagal, dan apa isi ZIP',
                                         'Baris Vimeo sering gagal karena video bersifat pribadi, punya kata '
                                         'sandi, atau telah dihapus. failures.txt mencantumkan alamat itu. ZIP '
                                         'berisi berkas MP4 (atau MP3) publik, bukan komentar dan bukan halaman '
                                         'saluran.',
                                         'Lihat juga: <a href="/vimeo-downloader/">pengunduh Vimeo</a>, <a '
                                         'href="/vimeo-to-mp3/">Vimeo ke MP3</a>, <a '
                                         'href="/troubleshooting/">kesalahan unduhan</a>.']],
                           'faq': [('Bisakah saya mengunduh video Vimeo pribadi atau berkatasandi?',
                                    'Tidak. Situs ini tidak masuk dan tidak meminta kata sandi.'),
                                   ('Bolehkah saya mencampur tautan YouTube?',
                                    'Ya. Pekerjaan campuran didukung dan tetap menghasilkan satu ZIP.'),
                                   ('Apakah ada ekspor gambar diam?',
                                    'Tidak. Situs ini menyimpan video sebagai MP4 atau hanya suaranya sebagai '
                                    'MP3.'),
                                   ('Kualitas apa yang saya dapatkan?',
                                    'Kualitas berkas publik yang Vimeo tawarkan tanpa masuk, hingga 720p di versi '
                                    'gratis atau 1080p dengan Premium.')]},
        '/how-to/dailymotion/': {'title': 'Mengunduh banyak video Dailymotion sekaligus',
                                 'desc': 'Unduh banyak video Dailymotion publik sekaligus. Hingga 33 tautan dan '
                                         'satu ZIP. Tanpa masuk sering hanya 288p.',
                                 'h1': 'Mengunduh banyak video Dailymotion sekaligus',
                                 'lead': 'Situs ini menyimpan video Dailymotion publik dalam satu pekerjaan: '
                                         'hingga 33 tautan dan satu ZIP. Tanpa masuk, berkas publik sering hanya '
                                         '288p. Premium tidak menaikkan kualitas sumber itu. YouTube boleh ada '
                                         'dalam pekerjaan yang sama jika di samping klip ini Anda ingin berkas '
                                         'yang lebih tajam.',
                                 'crumb': 'Dailymotion',
                                 'tool': True,
                                 'howto': [('Salin setiap tautan publik',
                                            'Buka video publik dan salin alamat dailymotion.com atau tautan '
                                            'singkat dai.ly.'),
                                           ('Susun daftar',
                                            'Tempel hingga 33 tautan di pengunduh Dailymotion atau di beranda. '
                                            'Jaringan lain boleh disertakan.'),
                                           ('Unduh satu ZIP',
                                            'Ketuk Unduh dan biarkan tab terbuka sampai peramban menyimpan ZIP.')],
                                 'sections': [['Menyalin tautan Dailymotion publik',
                                               'Buka video dan salin bilah alamat. Tautan singkat dai.ly juga '
                                               'berlaku jika mengarah ke video publik. Jika Dailymotion meminta '
                                               'masuk, situs ini juga tidak dapat membuka video itu.'],
                                              ['Unduhan massal, dengan catatan jujur tentang kualitas',
                                               'Buka <a href="/dailymotion-downloader/">pengunduh Dailymotion</a> '
                                               'atau <a href="/">beranda</a>, tempel daftar, dan ketuk Unduh '
                                               'sekali. Berkas publik tanpa masuk ke Dailymotion sering hanya '
                                               '288p. Itu adalah batas jaringan ini, bukan sakelar Premium yang '
                                               'hilang. Jika Anda butuh ketajaman lebih, masukkan tautan YouTube '
                                               'atau jaringan lain pada 720p atau 1080p ke ZIP yang sama; berkas '
                                               'itu tidak membuat klip Dailymotion menjadi lebih tajam.'],
                                              ['Batas dan kesalahan',
                                               'Berlaku batas situs ini untuk jumlah tautan dan durasi. Baris '
                                               'sering gagal karena video telah dihapus, bersifat pribadi, atau '
                                               'Dailymotion memperlambat permintaan. Coba lagi hanya alamat itu. '
                                               'Sisanya selesai.'],
                                              ['Di telepon dan di komputer',
                                               'Salin tautan publik dan tempel di sini. Tidak perlu ekstensi. '
                                               'Biarkan tab terbuka sampai ZIP tersimpan.'],
                                              ['Pekerjaan campuran yang realistis',
                                               'Contoh: lima klip Dailymotion yang Anda terima dalam 288p dan '
                                               'sepuluh video YouTube dalam 720p, dalam satu ZIP, sehingga Anda '
                                               'tidak mengulang setiap unduhan satu per satu.'],
                                              ['Yang tidak perlu diharapkan',
                                               'Situs ini tidak masuk ke Dailymotion dan tidak mengubah berkas '
                                               '288p menjadi 720p atau 1080p. Premium tidak menciptakan kualitas '
                                               'sumber yang jaringan ini tidak tawarkan ke publik.'],
                                              ['Kapan sebaiknya melewati Dailymotion',
                                               'Jika Anda butuh berkas tajam dan Dailymotion tanpa masuk hanya '
                                               'menawarkan 288p, gunakan sumber publik lain dari konten yang sama '
                                               'jika ada, atau terima resolusi itu. Mencampur jaringan dalam '
                                               'pekerjaan tidak mengubah berkas Dailymotion; itu hanya menambahkan '
                                               'tautan lain ke ZIP yang sama.'],
                                              ['Jika satu baris gagal, dan apa isi ZIP',
                                               'failures.txt mencantumkan alamat yang tidak berhasil. ZIP berisi '
                                               'berkas MP4 publik (sering dalam 288p) dari baris yang selesai.',
                                               'Lihat juga: <a href="/dailymotion-downloader/">pengunduh '
                                               'Dailymotion</a>, <a href="/limits/">batas</a>, <a '
                                               'href="/troubleshooting/">kesalahan unduhan</a>.']],
                                 'faq': [('Mengapa berkasnya 288p?',
                                          'Tanpa masuk ke Dailymotion, berkas publik sering 288p. Itu adalah batas '
                                          'jaringan ini.'),
                                         ('Apakah Premium memperbaiki kualitas Dailymotion?',
                                          'Tidak. Premium tidak menciptakan resolusi yang lebih tajam jika '
                                          'Dailymotion tidak menawarkannya ke publik.'),
                                         ('Bolehkah saya mencampur tautan YouTube untuk kualitas lebih?',
                                          'Ya, dalam ZIP yang sama. Video YouTube dapat tiba dalam 720p atau '
                                          '1080p; itu tidak memperbaiki berkas Dailymotion.'),
                                         ('Apakah tautan singkat dai.ly didukung?',
                                          'Ya, jika mengarah ke video publik.')]},
        '/how-to/imgur/': {'title': 'Mengunduh banyak gambar Imgur sekaligus',
                           'desc': 'Unduh banyak gambar dan album Imgur publik sekaligus: satu berkas per gambar, '
                                   'hingga 33 tautan dan satu ZIP.',
                           'h1': 'Mengunduh banyak gambar Imgur sekaligus',
                           'lead': 'Situs ini menyimpan gambar Imgur publik dalam satu pekerjaan: hingga 33 tautan '
                                   'dan satu ZIP. Dalam album publik, setiap gambar disimpan sebagai berkas '
                                   'sendiri. Akun Imgur tidak diperlukan. Flickr atau Reddit boleh ada dalam '
                                   'daftar yang sama.',
                           'crumb': 'Imgur',
                           'tool': True,
                           'howto': [('Salin setiap tautan publik',
                                      'Salin alamat gambar atau album publik di imgur.com.'),
                                     ('Susun daftar',
                                      'Tempel hingga 33 tautan di pengunduh Imgur atau di beranda. Jaringan lain '
                                      'boleh disertakan.'),
                                     ('Unduh satu ZIP',
                                      'Biarkan Otomatis. Ketuk Unduh dan biarkan tab terbuka sampai peramban '
                                      'menyimpan ZIP.')],
                           'sections': [['Menyalin tautan Imgur publik',
                                         'Buka gambar atau album publik dan salin alamatnya. Gambar tunggal dan '
                                         'album berlaku. Dalam album, setiap berkas publik disimpan (satu per '
                                         'gambar), selama jumlah berkas dalam pekerjaan tidak melebihi batas '
                                         'situs. Akun tidak diperlukan.'],
                                        ['Banyak gambar dalam satu pekerjaan',
                                         'Buka <a href="/imgur-downloader/">pengunduh Imgur</a> atau <a '
                                         'href="/">beranda</a>, tempel daftar, dan ketuk Unduh sekali. Otomatis '
                                         'merapikan gambar sebagai gambar. Video, jika album memuatnya, disimpan '
                                         'sebagai MP4. Anda dapat menambahkan Flickr, Reddit, atau halaman foto '
                                         'lain ke ZIP yang sama.'],
                                        ['Batas dan kesalahan umum',
                                         'Berlaku batas situs ini. Jika Imgur memperlambat permintaan, tunggu '
                                         'beberapa menit dan coba lagi hanya alamat yang gagal; sisanya mungkin '
                                         'sudah ada di ZIP pertama. Album pribadi atau yang dihapus dilewati.'],
                                        ['Di telepon dan di komputer',
                                         'Salin tautan halaman publik dan tempel di sini. Tidak perlu ekstensi. '
                                         'Biarkan tab terbuka sampai ZIP tersimpan.'],
                                        ['Pekerjaan campuran yang realistis',
                                         'Contoh: tiga album Imgur, beberapa gambar tunggal, foto Flickr, dan '
                                         'galeri Reddit. Otomatis merapikan setiap jaringan dalam formatnya, dalam '
                                         'satu ZIP.'],
                                        ['Yang tidak perlu diharapkan',
                                         'Situs ini tidak masuk ke Imgur dan tidak membuka album pribadi. '
                                         'Menyimpan gambar publik tidak memberi Anda hak untuk menerbitkannya '
                                         'ulang. Unduh hanya apa yang boleh Anda simpan.'],
                                        ['Jika satu baris gagal, dan apa isi ZIP',
                                         'failures.txt mencantumkan alamat yang tidak berhasil. ZIP berisi satu '
                                         'berkas per gambar publik (dan per video publik, jika ada). Komentar dan '
                                         'halaman profil tidak disertakan.',
                                         'Lihat juga: <a href="/imgur-downloader/">pengunduh Imgur</a>, <a '
                                         'href="/troubleshooting/">kesalahan unduhan</a>, <a '
                                         'href="/limits/">batas</a>.']],
                           'faq': [('Bagaimana dengan tautan album?',
                                    'Setiap gambar publik dalam album disimpan sebagai berkas sendiri di dalam '
                                    'ZIP.'),
                                   ('Apakah saya perlu akun Imgur?',
                                    'Tidak. Hanya gambar dan album yang terbuka tanpa masuk yang disimpan.'),
                                   ('Apa yang harus dilakukan jika Imgur memperlambat permintaan?',
                                    'Tunggu beberapa menit dan coba lagi hanya alamat di failures.txt.'),
                                   ('Bolehkah saya mencampur Flickr atau Reddit?',
                                    'Ya. Biarkan Otomatis agar foto tetap gambar, dalam satu ZIP.')]},
        '/how-to/flickr/': {'title': 'Mengunduh banyak foto Flickr sekaligus',
                            'desc': 'Unduh banyak foto Flickr publik sekaligus. Hingga 33 tautan, jaringan '
                                    'campuran, dan satu ZIP. Tautan singkat flic.kr berlaku.',
                            'h1': 'Mengunduh banyak foto Flickr sekaligus',
                            'lead': 'Situs ini menyimpan foto Flickr publik dalam satu pekerjaan: hingga 33 tautan '
                                    'dan satu ZIP. Alamat singkat flic.kr berlaku. Tautan photostream atau album '
                                    'tidak mengunduh semua foto. Ukuran yang disimpan adalah yang Flickr tampilkan '
                                    'kepada pengunjung yang tidak masuk.',
                            'crumb': 'Flickr',
                            'tool': True,
                            'howto': [('Salin tautan setiap foto publik',
                                       'Buka foto publik dan salin alamat flickr.com atau flic.kr, bukan '
                                       'photostream atau album.'),
                                      ('Tambahkan hingga 33 tautan',
                                       'Tempel di pengunduh Flickr atau di beranda. Jaringan lain boleh '
                                       'disertakan.'),
                                      ('Unduh satu ZIP',
                                       'Biarkan Otomatis. Ketuk Unduh dan biarkan tab terbuka sampai peramban '
                                       'menyimpan ZIP.')],
                            'sections': [['Menyalin tautan Flickr publik',
                                          'Buka halaman foto dan salin tautannya. Alamat flickr.com dan tautan '
                                          'singkat flic.kr berlaku jika mengarah ke foto publik. Photostream, '
                                          'album, atau profil tidak ditelusuri: salin setiap foto yang Anda '
                                          'inginkan, hingga 33 di versi gratis.'],
                                         ['Banyak foto dalam satu pekerjaan',
                                          'Buka <a href="/flickr-downloader/">pengunduh Flickr</a> atau <a '
                                          'href="/">beranda</a>, tempel daftar, dan ketuk Unduh sekali. Otomatis '
                                          'menyimpan setiap foto publik sebagai gambar. Ukuran adalah yang Flickr '
                                          'tawarkan kepada pengunjung yang tidak masuk; situs ini tidak meminta '
                                          'berkas lebih besar yang hanya terlihat setelah masuk. Imgur atau '
                                          'Pinterest boleh ada dalam ZIP yang sama.'],
                                         ['Lisensi dan batas',
                                          '“Publik” tidak berarti Anda boleh menerbitkan ulang foto itu. '
                                          'Lisensinya ada di halaman Flickr, dan Anda tetap bertanggung jawab. '
                                          'Berlaku batas situs ini. Unduh hanya apa yang boleh Anda simpan dan '
                                          'periksa ketentuan Flickr serta situs ini.'],
                                         ['Di telepon dan di komputer',
                                          'Salin tautan foto publik dan tempel di sini. Tidak perlu ekstensi. '
                                          'Biarkan tab terbuka sampai ZIP tersimpan.'],
                                         ['Pekerjaan campuran yang realistis',
                                          'Contoh: lima belas foto Flickr publik, beberapa gambar Imgur, dan tiga '
                                          'Pin Pinterest. Otomatis merapikan masing-masing sebagai gambar, dalam '
                                          'satu ZIP.'],
                                         ['Yang tidak perlu diharapkan',
                                          'Situs ini tidak masuk ke Flickr, tidak mengunduh photostream dengan '
                                          'satu tautan, dan tidak memberi Anda hak penggunaan yang belum Anda '
                                          'miliki.'],
                                         ['Jika satu baris gagal, dan apa isi ZIP',
                                          'Foto sering dilewati karena bersifat pribadi, punya pembatasan, atau '
                                          'tautannya mengarah ke album, bukan ke foto. failures.txt mencantumkan '
                                          'alamat itu. ZIP berisi gambar publik, bukan album dan bukan halaman '
                                          'profil.',
                                          'Lihat juga: <a href="/flickr-downloader/">pengunduh Flickr</a>, <a '
                                          'href="/troubleshooting/">kesalahan unduhan</a>, <a '
                                          'href="/terms/">ketentuan</a>.']],
                            'faq': [('Bisakah saya mengunduh seluruh album dengan satu tautan?',
                                     'Tidak. Tambahkan tautan setiap foto publik. Photostream atau album tidak '
                                     'ditelusuri.'),
                                    ('Apakah tautan singkat flic.kr berlaku?', 'Ya, jika mengarah ke foto publik.'),
                                    ('Ukuran apa yang disimpan?',
                                     'Ukuran yang Flickr tawarkan kepada pengunjung yang tidak masuk.'),
                                    ('Bolehkah saya menerbitkan ulang foto itu?',
                                     'Tidak selalu. Publik tidak berarti Anda punya haknya. Periksa lisensi di '
                                     'Flickr.')]},
        '/how-to/wikimedia/': {'title': 'Mengunduh beberapa berkas Wikimedia sekaligus',
                               'desc': 'Unduh versi terkini beberapa berkas Wikimedia publik sekaligus: hingga 33 '
                                       'tautan dan satu ZIP. Tanpa revisi lama.',
                               'h1': 'Mengunduh beberapa berkas Wikimedia sekaligus',
                               'lead': 'Situs ini menyimpan versi terkini berkas publik Wikimedia Commons dalam '
                                       'satu pekerjaan: hingga 33 tautan dan satu ZIP. Hanya halaman berkas yang '
                                       'disimpan, bukan artikel, kategori, atau arsip. Revisi lama tidak '
                                       'disertakan. Anda tetap bertanggung jawab atas lisensi.',
                               'crumb': 'Wikimedia',
                               'tool': True,
                               'howto': [('Salin tautan setiap halaman berkas',
                                          'Buka halaman berkas di Wikimedia Commons (File:…), bukan artikel dan '
                                          'bukan /archive/.'),
                                         ('Susun daftar',
                                          'Tempel hingga 33 tautan di pengunduh Wikimedia atau di beranda. '
                                          'Jaringan lain boleh disertakan.'),
                                         ('Unduh satu ZIP',
                                          'Ketuk Unduh dan biarkan tab terbuka sampai peramban menyimpan ZIP.')],
                               'sections': [['Menyalin tautan berkas Wikimedia',
                                             'Buka halaman berkas (URL biasanya berisi File: atau Berkas:) dan '
                                             'salin alamat itu. Artikel Wikipedia, kategori, atau tautan ke '
                                             '/archive/ bukan berkas untuk disimpan. Hanya versi terkini yang '
                                             'disimpan, bukan revisi lama berkas itu.'],
                                            ['Banyak berkas dalam satu pekerjaan',
                                             'Buka <a href="/wikimedia-downloader/">pengunduh Wikimedia</a> atau '
                                             '<a href="/">beranda</a>, tempel daftar, dan ketuk Unduh sekali. '
                                             'Otomatis mempertahankan jenis berkas terkini: gambar, audio, atau '
                                             'video. Anda dapat menambahkan Flickr atau Imgur ke ZIP yang sama '
                                             'jika mengumpulkan berkas dari beberapa sumber publik.'],
                                            ['Lisensi dan tanggung jawab',
                                             'Banyak berkas Wikimedia berada di bawah lisensi bebas, tetapi '
                                             'syaratnya tidak semua sama, dan beberapa berkas punya pembatasan. '
                                             'Situs ini tidak memeriksa lisensi untuk Anda. Anda tetap bertanggung '
                                             'jawab membaca syarat di halaman berkas sebelum menggunakannya. Lihat '
                                             'juga <a href="/terms/">ketentuan</a>.'],
                                            ['Batas',
                                             'Berlaku batas situs ini: 33 atau 100 tautan, ukuran dan durasi, 500 '
                                             'per bulan dengan masuk. Baris sering gagal karena tautannya mengarah '
                                             'ke artikel atau kategori, bukan ke halaman berkas.'],
                                            ['Di telepon dan di komputer',
                                             'Salin tautan halaman berkas dan tempel di sini. Tidak perlu '
                                             'ekstensi. Biarkan tab terbuka sampai ZIP tersimpan.'],
                                            ['Pekerjaan campuran yang realistis',
                                             'Contoh: sepuluh berkas Wikimedia terkini, beberapa foto Flickr, dan '
                                             'dua gambar Imgur, dalam satu ZIP, untuk dikumpulkan sebelum Anda '
                                             'memeriksa lisensi.'],
                                            ['Yang tidak perlu diharapkan',
                                             'Situs ini tidak menyimpan artikel Wikipedia, tidak menelusuri '
                                             'kategori, tidak menyerahkan revisi lama, dan tidak menggantikan '
                                             'pemeriksaan lisensi Anda.'],
                                            ['Jika satu baris gagal, dan apa isi ZIP',
                                             'failures.txt mencantumkan alamat yang tidak berhasil. ZIP hanya '
                                             'berisi versi terkini setiap berkas publik, bukan riwayat revisi.',
                                             'Lihat juga: <a href="/wikimedia-downloader/">pengunduh '
                                             'Wikimedia</a>, <a href="/troubleshooting/">kesalahan unduhan</a>, <a '
                                             'href="/limits/">batas</a>.']],
                               'faq': [('Apakah revisi lama disimpan?',
                                        'Tidak. Hanya versi terkini berkas yang disimpan.'),
                                       ('Bisakah saya mengunduh artikel Wikipedia atau kategori?',
                                        'Tidak. Salin tautan halaman berkas, bukan tautan artikel, kategori, atau '
                                        'arsip.'),
                                       ('Apakah situs ini memeriksa lisensi untuk saya?',
                                        'Tidak. Anda tetap bertanggung jawab membaca syarat di setiap halaman '
                                        'berkas.'),
                                       ('Bolehkah saya mencampur tautan Flickr atau Imgur?',
                                        'Ya. Biarkan Otomatis agar setiap jenis berkas tetap benar, dalam satu '
                                        'ZIP.')]}},
 'tr': {'/how-to/youtube/': {'title': 'Birçok YouTube videosunu aynı anda indirme',
                             'desc': 'Herkese açık birçok YouTube videosunu veya Shorts’u aynı anda indirin. 33 '
                                     'bağlantıya kadar, karışık ağlar ve tek ZIP.',
                             'h1': 'Birçok YouTube videosunu aynı anda indirme',
                             'lead': 'Bu site YouTube için toplu bir indiricidir: herkese açık videoların veya '
                                     'Shorts’ların listesini, 33 bağlantıya kadar yapıştırır ve tek bir ZIP '
                                     'kaydedersiniz. Instagram, TikTok veya diğer ağlar aynı işte yer alabilir. '
                                     'Tek bağlantılık bir dönüştürücü ve yalnızca TikTok sitesi değildir.',
                             'crumb': 'YouTube',
                             'tool': True,
                             'howto': [('Her YouTube bağlantısını kopyalayın',
                                        'Her herkese açık video için bir watch, youtu.be veya Shorts adresi '
                                        'kopyalayın. Oynatma listesi bağlantısı yalnızca o videoyu kaydeder.'),
                                       ('Listeyi oluşturun',
                                        'YouTube indiricisine veya ana sayfaya 33 bağlantıya kadar yapıştırın. '
                                        'Desteklenen diğer ağlar da olabilir.'),
                                       ('Tek ZIP indirin',
                                        'Otomatik, MP4 veya MP3 seçin. İndir’e dokunun ve tarayıcı ZIP’i kaydedene '
                                        'kadar sekmeyi açık tutun.')],
                             'sections': [['Hangi YouTube bağlantılarını yapıştırabilirsiniz',
                                           'Herkese açık bir videonun bağlantısını kopyalayın. '
                                           'youtube.com/watch?v=…, kısa youtu.be/… biçimi ve youtube.com/shorts/… '
                                           'çalışır. Normal yatay videolar ve dikey Shorts aynı listede olabilir. '
                                           'Herkese açık bir videoyu gösteren youtube-nocookie.com yerleştirme '
                                           'bağlantısı da kabul edilir.',
                                           'Bir oynatma listesini, kanalı veya YouTube ana sayfasını açan bağlantı '
                                           'tek bir dosya değildir. Adres bir oynatma listesindeki bir videoysa '
                                           '(hâlâ watch?v= kimliği varsa), yalnızca o video kaydedilir, geri '
                                           'kalanı değil. Bir listeden birden çok video için her bağlantıyı ayrı '
                                           'bir satıra kopyalayın; ücretsiz sürümde 33’e kadar.',
                                           'Bu site Google’a asla giriş yapmaz. Özel videolar, üyelere özel '
                                           'videolar, satın alınan filmler ve “Yaşınızı onaylamak için oturum '
                                           'açın” isteyen yaş sınırlı videolar kaydedilemez. Henüz bitmemiş bir '
                                           'canlı yayın veya yükleyenin kaldırdığı bir video yalnızca o satırda '
                                           'başarısız olur.'],
                                          ['İndirmeyi tekrarlamak yerine liste oluşturun',
                                           '<a href="/youtube-downloader/">YouTube indiricisini</a> veya <a '
                                           'href="/">ana sayfayı</a> açın. İlk bağlantıyı ilk alana yapıştırın. '
                                           'Her yeni adres için Bağlantı ekle’ye dokunun ya da bir bloğu tek alana '
                                           'yapıştırın; kendiliğinden satırlara bölünür. Ücretsiz sürüm bir işte '
                                           '33 satıra izin verir. Ardından bir kez İndir’e dokunun ve tarayıcı '
                                           'ZIP’i kaydedene kadar sekmeyi açık tutun.',
                                           'Toplu indiricinin anlamı budur. Sıradan bir “YouTube’dan MP4’e” '
                                           'sayfası tek adres alır, tek dosya verir ve bir sonraki için baştan '
                                           'başlamanızı ister.'],
                                          ['Kalite, süre ve Shorts',
                                           'Ücretsiz sürümde video 720p’de durur. Sınır kısa kenara uygulanır; bu '
                                           'yüzden yatay bir video 1280×720, dikey bir Short ise 720×1280 '
                                           'olabilir. Premium 1080p’ye kadar izin verir. Site, YouTube sunduğunda '
                                           'olağan MP4 dosyalarını tercih eder.',
                                           'Ücretsiz bir indirme yaklaşık 10 dakikada (600 saniye) durur. Premium '
                                           'yaklaşık 60 dakikaya izin verir. Daha uzun bir video o satırda '
                                           'reddedilir; listenin geri kalanı yine tamamlanır. Bir adresten saatte '
                                           'yaklaşık 120 bağlantı başlatabilirsiniz. Premium ayda 28 $ veya yılda '
                                           '120 $’dır; iş başına 100 bağlantı ve giriş yapmış hesap için takvim '
                                           'ayı başına 500 bağlantı içerir.'],
                                          ['YouTube’u diğer ağlarla karıştırma',
                                           'YouTube bağlantılarını aynı işte herkese açık Instagram Reels, TikTok '
                                           'videoları, Facebook, X gönderileri, Reddit klipleri, Vimeo, '
                                           'Dailymotion veya Imgur, Flickr ya da Wikimedia görselleriyle '
                                           'birleştirebilirsiniz. Otomatik her öğeyi mantıklı bir biçimde bırakır: '
                                           'YouTube MP4 olarak, fotoğraflar görsel olarak. Tarayıcıya yine tek bir '
                                           'ZIP gelir. Bu karışık ZIP, yalnızca YouTube veya yalnızca TikTok '
                                           'aracından temel farktır.'],
                                          ['Bir YouTube satırı başarısız olursa',
                                           'O satırdaki mesajı okuyun. Mesaj ZIP içindeki failures.txt dosyasına '
                                           'da kopyalanır. Sık durumlar: video özel veya yaş sınırlı; planınızdan '
                                           'uzun; YouTube bot olmadığınızı doğrulamanızı istiyor (bekleyin ve '
                                           'bağlantıyı yeniden deneyin); ya da herkese açık bir şey bulunamadı '
                                           '(bir kez yeniden deneyin, kısa bir aksaklık olabilir). Başarısız bir '
                                           'satır diğer bağlantıları durdurmaz.',
                                           'Ayrıca bakın: <a href="/youtube-downloader/">YouTube indirici</a>, <a '
                                           'href="/youtube-shorts-downloader/">Shorts</a>, <a '
                                           'href="/troubleshooting/">indirme hataları</a>, <a '
                                           'href="/limits/">sınırlar</a>.']],
                             'faq': [('Oynatma listesi bağlantısı her videoyu indirir mi?',
                                      'Hayır. Bağlantı listedeki bir videoysa yalnızca o video kaydedilir. '
                                      'İstediğiniz her videoyu kopyalayın; ücretsiz sürümde 33’e kadar.'),
                                     ('Shorts 720p olarak mı kaydedilir?',
                                      'Evet, ücretsiz sürümde 720×1280’e kadar, çünkü sınır kısa kenardadır. '
                                      'Premium 1080p’ye kadar izin verir.'),
                                     ('TikTok veya Instagram bağlantılarını YouTube ile karıştırabilir miyim?',
                                      'Evet. Karışık bir iş yine tek bir ZIP üretir.'),
                                     ('Neden bir video başarısız oldu da diğerleri olmadı?',
                                      'Her bağlantı ayrı işlenir. O satırı ve failures.txt dosyasını okuyun. Sık '
                                      'nedenler özel, yaş sınırlı veya çok uzun videodur.')]},
        '/how-to/instagram/': {'title': 'Birçok Instagram Reels’ini aynı anda indirme',
                               'desc': 'Herkese açık birçok Instagram Reels, video, fotoğraf ve karuseli aynı anda '
                                       'indirin. 33 bağlantıya kadar, karışık ağlar, tek ZIP.',
                               'h1': 'Birçok Instagram Reels’ini aynı anda indirme',
                               'lead': 'Bu site herkese açık Instagram Reels, video, fotoğraf ve karusellerini tek '
                                       'işte kaydeder: 33 bağlantıya kadar ve tek ZIP. YouTube, TikTok veya diğer '
                                       'ağlar aynı listede olabilir. Site oturum açmaz; bu yüzden Hikâyeler, Öne '
                                       'Çıkanlar veya gizli hesaplar indirilmez.',
                               'crumb': 'Instagram',
                               'tool': True,
                               'howto': [('Her herkese açık gönderiyi kopyalayın',
                                          'Uygulamada kâğıt uçağa veya üç noktaya dokunup Bağlantıyı kopyala’yı '
                                          'seçin. Bilgisayarda instagram.com adresini kopyalayın.'),
                                         ('Listeyi oluşturun',
                                          'Instagram indiricisine veya ana sayfaya 33 bağlantıya kadar yapıştırın. '
                                          'Diğer ağlar da olabilir.'),
                                         ('Tek ZIP indirin',
                                          'Otomatik’te bırakın. İndir’e dokunun ve tarayıcı ZIP’i kaydedene kadar '
                                          'sekmeyi açık tutun.')],
                               'sections': [['Hangi Instagram bağlantıları çalışır',
                                             'Herkese açık bir gönderinin veya Reels’in bağlantısını kopyalayın. '
                                             'Tam instagram.com adresleri ve Paylaş menüsündeki kısa bağlantılar '
                                             'geçerlidir. Bir profil, hashtag veya etiketler sekmesi dosya '
                                             'değildir: site listeyi sizin için oluşturmak üzere bir hesabı '
                                             'taramaz.',
                                             'Bir karusel, sırayla slayt başına bir dosya olarak kaydedilir. Video '
                                             'slayt, fotoğrafların yanında MP4 olarak kaydedilir. Hikâyeler ve Öne '
                                             'Çıkanlar desteklenmez, çünkü site Instagram’a oturum açmaz.'],
                                            ['Reels, fotoğraf ve karuseller tek listede',
                                             'Reels, video gönderileri, fotoğrafları ve karuselleri aynı işte '
                                             'karıştırabilirsiniz. Otomatik, Reels ve videoları MP4, fotoğrafları '
                                             'görsel olarak bırakır. Ses (MP3) seçerseniz videoların sesi 192 kbps '
                                             'ile çıkarılır ve fotoğraflar atlanır; liste görsel de içeriyorsa '
                                             'Otomatik’i kullanın.',
                                             '<a href="/instagram-downloader/">Instagram indiricisini</a> veya <a '
                                             'href="/">ana sayfayı</a> açın, bağlantıları yapıştırın ve bir kez '
                                             'İndir’e dokunun.'],
                                            ['Instagram’da liste neden önemli',
                                             'Çoğu Instagram aracı tek bir bağlantı alır ve tek dosya verir. Yirmi '
                                             'Reels ve birkaç fotoğraf için aynı adımları sürekli tekrarlarsınız. '
                                             'Burada iş listenin kendisidir: ücretsiz sürümde 33 satıra kadar, tek '
                                             'ZIP ve başarısız satırlar geri kalanı durdurmaz.'],
                                            ['Instagram’ı diğer ağlarla karıştırma',
                                             'Aynı işe YouTube, TikTok, Facebook veya desteklenen diğer ağlardan '
                                             'videolar ekleyebilirsiniz. Otomatik her dosya türünü korur. Böyle '
                                             'karışık bir ZIP’i yalnızca Instagram indiricisi veremez.'],
                                            ['Telefonda ve bilgisayarda',
                                             'Uygulamada herkese açık gönderiyi açın, kâğıt uçağa veya üç noktaya '
                                             'dokunun ve Bağlantıyı kopyala’yı seçin. Bilgisayarda gönderiyi '
                                             'instagram.com’da açın ve adres çubuğunu kopyalayın. Instagram '
                                             'göstermeden önce oturum açmanızı istiyorsa bu site de gönderiyi '
                                             'açamaz: bağlantıyı hesapsız bir gizli pencerede kontrol edin.'],
                                            ['Gerçekçi bir karışık iş',
                                             'Örneğin: on Reels, beş karusel, birkaç YouTube Shorts ve iki TikTok, '
                                             'toplam 33’e kadar. Otomatik her Reels’i MP4, her karusel slaytını '
                                             'bir dosya ve diğer ağlardaki videoları video olarak kaydeder. '
                                             'Instagram bazı satırları yavaşlatırsa tüm listeyi değil, yalnızca o '
                                             'satırları yeniden deneyin.'],
                                            ['Neler beklememelisiniz',
                                             'Bu site oturum açmaz, Hikâyeleri veya Öne Çıkanları indirmez ve bir '
                                             'profili tüm gönderilerin listesine dönüştürmez. Instagram istekleri '
                                             'yavaşlatırsa (“Site şu anda indirmeleri sınırlıyor”), birkaç dakika '
                                             'bekleyin ve yalnızca başarısız satırları yeniden deneyin; tüm işi '
                                             'yeniden göndermeyin, yoksa saatlik sınıra da takılırsınız.',
                                             'Ayrıca bakın: <a href="/instagram-downloader/">Instagram '
                                             'indirici</a>, <a href="/instagram-reels-downloader/">Reels</a>, <a '
                                             'href="/troubleshooting/">indirme hataları</a>.']],
                               'faq': [('Hikâyeleri veya Öne Çıkanları indirebilir miyim?',
                                        'Hayır. Site Instagram’a oturum açmaz, bu yüzden atlanırlar.'),
                                       ('Instagram neden birkaç Reels’ten sonra başarısız oldu?',
                                        'Instagram bazen veri merkezi adreslerini yavaşlatır. Birkaç dakika '
                                        'bekleyin ve yalnızca başarısız satırları yeniden deneyin.'),
                                       ('Karuseller destekleniyor mu?',
                                        'Evet. Her slayt sırayla ayrı bir dosya olarak kaydedilir.'),
                                       ('YouTube bağlantılarını Reels ile karıştırabilir miyim?',
                                        'Evet. Karışık işler desteklenir ve yine tek bir ZIP üretir.')]},
        '/how-to/tiktok/': {'title': 'Birçok TikTok videosunu aynı anda indirme',
                            'desc': 'Herkese açık birçok TikTok videosunu aynı anda indirin; 33 bağlantıya kadar, '
                                    'tek ZIP. TikTok o dosyayı verirse filigransız.',
                            'h1': 'Birçok TikTok videosunu aynı anda indirme',
                            'lead': 'Bu site herkese açık birçok TikTok videosunu aynı anda, 33 bağlantıya kadar, '
                                    'tek bir ZIP içinde kaydeder. TikTok o sürümü verdiğinde dosya genellikle '
                                    'filigransız gelir. YouTube veya Instagram aynı işte olabilir. Yalnızca TikTok '
                                    'sitesi değildir.',
                            'crumb': 'TikTok',
                            'tool': True,
                            'howto': [('Her herkese açık videoyu kopyalayın',
                                       'Uygulamada Paylaş’a, ardından Bağlantıyı kopyala’ya dokunun. Kısa '
                                       'vm.tiktok.com bağlantısı da geçerlidir.'),
                                      ('Listeyi oluşturun',
                                       'TikTok indiricisine veya ana sayfaya 33 bağlantıya kadar yapıştırın. Diğer '
                                       'ağlar da olabilir.'),
                                      ('Tek ZIP indirin',
                                       'Otomatik veya MP3 seçin. İndir’e dokunun ve tarayıcı ZIP’i kaydedene kadar '
                                       'sekmeyi açık tutun.')],
                            'sections': [['Herkese açık TikTok bağlantısını kopyalama',
                                          'Uygulamada herkese açık videoyu açın, Paylaş’a ve ardından Bağlantıyı '
                                          'kopyala’ya dokunun. O menüdeki kısa vm.tiktok.com bağlantısı '
                                          'geçerlidir. Bilgisayarda videoyu tiktok.com’da açın ve adres çubuğunu '
                                          'kopyalayın. TikTok oynatmadan önce oturum açmanızı istiyorsa bu '
                                          'indirici de açamaz.'],
                                         ['Çok sayıda TikTok, tek İndir dokunuşu',
                                          '<a href="/tiktok-downloader/">TikTok indiricisini</a> veya <a '
                                          'href="/">ana sayfayı</a> açın, 33 bağlantıya kadar yapıştırın ve bir '
                                          'kez İndir’e dokunun. Yalnızca TikTok sitesi her adres için aynı adımı '
                                          'tekrarlatır. Burada iş listedir ve başarısız satırlar geri kalanı '
                                          'durdurmaz.'],
                                         ['Fotoğraflar, MP3 ve karışık işler',
                                          'Herkese açık fotoğraf slayt gösterileri, Otomatik’te bırakırsanız slayt '
                                          'başına bir dosya olarak görsel kaydedilir. Ses (MP3) videoların sesini '
                                          '192 kbps ile çıkarır ve fotoğrafları atlar; ayrıca bakın: <a '
                                          'href="/tiktok-to-mp3/">TikTok’tan MP3’e</a>. Aynı ZIP’e YouTube, '
                                          'Instagram veya diğer ağları ekleyebilirsiniz. Otomatik her dosya türünü '
                                          'korur.'],
                                         ['Sınırlar ve hatalar',
                                          'Ücretsiz sürümde: 33 bağlantı, 720p’ye kadar video ve yaklaşık 10 '
                                          'dakika. Premium (ayda 28 $ veya yılda 120 $) 100 bağlantı, 1080p ve '
                                          'yaklaşık 60 dakikaya izin verir; giriş yapmış hesap için takvim ayı '
                                          'başına 500 bağlantı. TikTok Hikâyeleri desteklenmez. Başarısız bir '
                                          'satır failures.txt’ye yazılır; geri kalanı tamamlanır. Bir video oturum '
                                          'açmadan erişilemiyorsa o satır başarısız olur. Bağlantıyı gizli '
                                          'pencerede kontrol ettikten sonra yalnızca onu yeniden deneyin.'],
                                         ['Telefonda ve bilgisayarda',
                                          'Telefonda Paylaş ve Bağlantıyı kopyala’yı kullanın. Bilgisayarda '
                                          'tiktok.com adresini kopyalayın. Uzantı gerekmez. Tarayıcı ZIP’i '
                                          'kaydedene kadar sekmeyi açık tutun; iPhone’da Dosyalar’a bakın.'],
                                         ['Gerçekçi bir karışık iş',
                                          'Örneğin: on beş TikTok, beş Reels ve birkaç Shorts, toplam 33’e kadar. '
                                          'Otomatik her videoyu MP4, fotoğraf slayt gösterisini görsel olarak '
                                          'kaydeder. ZIP tarayıcıya gelir; TikTok bir satırı atlarsa yalnızca onu '
                                          'yeniden deneyin.'],
                                         ['Neler beklememelisiniz',
                                          'Bu site yalnızca TikTok sitesi değildir ve oturum açmaz; bu yüzden '
                                          'gizli videoları veya Hikâyeleri açmaz. Filigran, TikTok filigransız bir '
                                          'dosya verdiğinde olmaz; bunu her video için vaat edemeyiz. Yalnızca '
                                          'kaydetme hakkınız olanı indirin.',
                                          'Ayrıca bakın: <a href="/tiktok-downloader/">TikTok indirici</a>, <a '
                                          'href="/tiktok-to-mp3/">TikTok’tan MP3’e</a>, <a '
                                          'href="/compare-downloaders/">indiricileri karşılaştırın</a>, <a '
                                          'href="/troubleshooting/">indirme hataları</a>.']],
                            'faq': [('Bu yalnızca TikTok sitesi mi?',
                                     'Hayır. TikTok belgelenmiş on iki ağdan biridir ve bunları tek işte '
                                     'karıştırabilirsiniz.'),
                                    ('Filigran kaldırılıyor mu?',
                                     'Genellikle evet, TikTok o dosyayı filigransız verdiğinde. Her video için '
                                     'garanti değildir.'),
                                    ('TikTok Hikâyelerini indirebilir miyim?',
                                     'Hayır. Site oturum açmaz, bu yüzden Hikâyeler atlanır.'),
                                    ('Çok sayıda TikTok’u aynı anda MP3 olarak kaydedebilir miyim?',
                                     'Evet. Ses (MP3) seçin; ses 192 kbps ile kaydedilir, ücretsiz sürümde 33 '
                                     'bağlantıya kadar.')]},
        '/how-to/facebook/': {'title': 'Birçok Facebook videosunu aynı anda indirme',
                              'desc': 'Herkese açık birçok Facebook videosunu veya fotoğrafını aynı anda indirin. '
                                      '33 bağlantıya kadar, karışık ağlar ve tek ZIP.',
                              'h1': 'Birçok Facebook videosunu aynı anda indirme',
                              'lead': 'Bu site herkese açık Facebook videolarını ve fotoğraflarını tek işte '
                                      'kaydeder: 33 bağlantıya kadar ve tek ZIP. Her video için yalnızca bir dosya '
                                      'kaydedilir; Facebook sunuyorsa HD. Instagram veya YouTube aynı listede '
                                      'olabilir. Site oturum açmaz.',
                              'crumb': 'Facebook',
                              'tool': True,
                              'howto': [('Her herkese açık gönderiyi kopyalayın',
                                         'Herkese açık gönderiyi açın ve bağlantıyı kopyalayın (Paylaş ve '
                                         'Bağlantıyı kopyala ya da adres çubuğu: facebook.com veya fb.watch).'),
                                        ('33 bağlantıya kadar ekleyin',
                                         'Facebook indiricisine veya ana sayfaya yapıştırın. Diğer ağlar da '
                                         'olabilir.'),
                                        ('Tek ZIP indirin',
                                         'Otomatik’te bırakın. İndir’e dokunun ve tarayıcı ZIP’i kaydedene kadar '
                                         'sekmeyi açık tutun.')],
                              'sections': [['Herkese açık Facebook bağlantısını kopyalama',
                                            'Herkese açık videoyu veya fotoğrafı açın ve bağlantıyı kopyalayın. '
                                            'facebook.com adresleri ve kısa fb.watch bağlantıları geçerlidir. '
                                            'Bağlantıyı gizli pencerede kontrol edin: Facebook oturum açmanızı '
                                            'istiyorsa bu site de açamaz. Yalnızca arkadaşlara açık veya kapalı '
                                            'gruptaki gönderiler atlanır.'],
                                           ['Video başına bir dosya, tek işte',
                                            'Her herkese açık video için yalnızca bir dosya kaydedilir: '
                                            'Facebook’un herkese sunduğu en iyisi, varsa HD. Aynı videonun SD ve '
                                            'HD kopyasını almazsınız. Herkese açık fotoğraflar, Otomatik’te '
                                            'bırakırsanız görsel olarak kaydedilir.',
                                            '<a href="/facebook-downloader/">Facebook indiricisini</a> veya <a '
                                            'href="/">ana sayfayı</a> açın, 33 bağlantıya kadar yapıştırın ve bir '
                                            'kez İndir’e dokunun.'],
                                           ['Liste neden mantıklı',
                                            'Tek bağlantılık bir araç her gönderi için aynı adımı tekrarlatır. '
                                            'Burada listeyi bir kez oluşturur, isterseniz ağları karıştırır ve tek '
                                            'ZIP alırsınız. Başarısız satırlar not edilir; geri kalanı '
                                            'tamamlanır.'],
                                           ['Sınırlar ve sık hatalar',
                                            'Sitenin sınırları geçerlidir: ücretsiz sürümde 33 bağlantı ve 720p, '
                                            'Premium ile 100 ve 1080p, yaklaşık 10 veya 60 dakika, saatte yaklaşık '
                                            '120 bağlantı ve giriş yapmış hesap için ayda 500. Facebook satırı '
                                            'çoğu zaman gönderi yalnızca arkadaşlara açık olduğu, kapalı bir '
                                            'grupta bulunduğu veya oturum açma istediği için başarısız olur. '
                                            'Yeniden denemeden önce gizli pencerede kontrol edin.'],
                                           ['Telefonda ve bilgisayarda',
                                            'Uygulamada Paylaş ve Bağlantıyı kopyala’yı kullanın. Bilgisayarda '
                                            'adres çubuğunu kopyalayın. Uzantı kurmayın. ZIP kaydedilene kadar '
                                            'sekmeyi açık tutun.'],
                                           ['Gerçekçi bir karışık iş',
                                            'Örneğin: sekiz herkese açık Facebook videosu, birkaç fotoğraf, birkaç '
                                            'Reels ve iki YouTube videosu. Otomatik her videoyu tek MP4 (en iyi '
                                            'herkese açık dosya) ve fotoğrafları görsel olarak, tek ZIP’te '
                                            'bırakır.'],
                                           ['Neler beklememelisiniz',
                                            'Bu site Facebook’a oturum açmaz, yalnızca arkadaşlara veya gruplara '
                                            'açık gönderileri açmaz ve aynı videonun SD ve HD dosyasını vermez. '
                                            'Gizli profiller atlanır. Yalnızca kaydetme hakkınız olanı indirin.'],
                                           ['Bir satır başarısız olursa ve ZIP’te ne var',
                                            'Gönderi herkese açıksa ve yine başarısız olduysa birkaç dakika '
                                            'bekleyin ve yalnızca o adresi yeniden deneyin; geri kalanı ilk ZIP’te '
                                            'olabilir. failures.txt çalışmayan adresleri listeler.',
                                            'ZIP her herkese açık video için bir MP4 (en iyi dosya, varsa HD) ve '
                                            'her herkese açık fotoğraf için bir görsel içerir. Daha kötü ikinci '
                                            'bir kopya, yorumlar ve kişinin profili dahil değildir.',
                                            'Ayrıca bakın: <a href="/facebook-downloader/">Facebook indirici</a>, '
                                            '<a href="/facebook-photo-downloader/">Facebook fotoğrafları</a>, <a '
                                            'href="/troubleshooting/">indirme hataları</a>, <a '
                                            'href="/limits/">sınırlar</a>.']],
                              'faq': [('SD ve HD’yi birlikte mi alırım?',
                                       'Hayır. Yalnızca en iyi herkese açık dosya kaydedilir; Facebook sunuyorsa '
                                       'HD.'),
                                      ('Gizli bir videoyu indirebilir miyim?',
                                       'Hayır. Site Facebook’a oturum açmaz.'),
                                      ('Instagram veya YouTube bağlantılarını karıştırabilir miyim?',
                                       'Evet. Karışık işler desteklenir ve yine tek bir ZIP üretir.'),
                                      ('Facebook fotoğrafları ne olacak?',
                                       'Herkese açık fotoğraf gönderileri, Otomatik’te bırakırsanız görsel olarak '
                                       'kaydedilir.')]},
        '/how-to/x/': {'title': 'Birçok X videosunu aynı anda indirme',
                       'desc': 'Herkese açık birçok X (Twitter) videosunu ve görselini aynı anda indirin. 33 '
                               'bağlantıya kadar, karışık ağlar ve tek ZIP.',
                       'h1': 'Birçok X videosunu aynı anda indirme',
                       'lead': 'Bu site herkese açık X (Twitter) videolarını ve görsellerini tek işte kaydeder: 33 '
                               'bağlantıya kadar ve tek ZIP. x.com ve twitter.com adresleri geçerlidir. TikTok '
                               'veya YouTube aynı listede olabilir. Site oturum açmaz.',
                       'crumb': 'X',
                       'tool': True,
                       'howto': [('Her herkese açık durumu kopyalayın',
                                  'Uygulamada Paylaş’a ve ardından Bağlantıyı kopyala’ya dokunun ya da x.com veya '
                                  'twitter.com adresini kopyalayın.'),
                                 ('Listeyi oluşturun',
                                  'X indiricisine veya ana sayfaya 33 bağlantıya kadar yapıştırın. Diğer ağlar da '
                                  'olabilir.'),
                                 ('Tek ZIP indirin',
                                  'Otomatik’te bırakın. İndir’e dokunun ve tarayıcı ZIP’i kaydedene kadar sekmeyi '
                                  'açık tutun.')],
                       'sections': [['Herkese açık gönderiyi kopyalama',
                                     'X uygulamasında herkese açık gönderiyi açın, Paylaş’a ve ardından Bağlantıyı '
                                     'kopyala’ya dokunun. Bilgisayarda x.com veya twitter.com’daki durum adresini '
                                     'kopyalayın. İki alan adı da geçerlidir. Oturum açmamış bir tarayıcı '
                                     'gönderiyi açamıyorsa bu indirici de açamaz.'],
                                    ['Gönderi listesi, tek ZIP',
                                     '<a href="/twitter-downloader/">X indiricisini</a> veya <a href="/">ana '
                                     'sayfayı</a> açın, 33 bağlantıya kadar ekleyin ve bir kez İndir’e dokunun. '
                                     'Bir gönderide birden çok görsel varsa her biri ayrı dosya olarak kaydedilir. '
                                     'Bir zincir veya profil baştan sona taranmaz: istediğiniz her durumu '
                                     'kopyalayın.'],
                                    ['Ağları karıştırma ve sınırlar',
                                     'Aynı işe TikTok, YouTube veya diğer ağları ekleyebilirsiniz. Sitenin '
                                     'sınırları geçerlidir (33 veya 100 bağlantı, 720p veya 1080p, yaklaşık 10 '
                                     'veya 60 dakika, giriş yapınca ayda 500). Otomatik videoları MP4, '
                                     'fotoğrafları görsel olarak bırakır. Ses (MP3) fotoğrafları atlar.'],
                                    ['Telefonda ve bilgisayarda',
                                     'Telefonda Paylaş ve Bağlantıyı kopyala’yı kullanın. Bilgisayarda adres '
                                     'çubuğunu kopyalayın. Uzantı gerekmez. ZIP kaydedilene kadar sekmeyi açık '
                                     'tutun; iPhone’da Dosyalar’a bakın.'],
                                    ['Gerçekçi bir karışık iş',
                                     'Örneğin: video veya fotoğraf içeren on X durumu, birkaç TikTok ve iki '
                                     'YouTube videosu. Otomatik her dosyayı uygun biçimde, tek ZIP’te kaydeder.'],
                                    ['Neler beklememelisiniz',
                                     'Bu site oturum açmaz, korumalı hesapları açmaz ve tek bağlantıdan bir '
                                     'profili veya bütün bir zinciri indirmez. Yalnızca kaydetme hakkınız olanı '
                                     'indirin.'],
                                    ['Bir satır başarısız olursa ve ZIP’te ne var',
                                     'X satırı çoğu zaman gönderi korumalı bir hesaptan geldiği, silindiği veya '
                                     'oturum açma istediği için başarısız olur. Bunu gizli pencerede kontrol edin. '
                                     'failures.txt çalışmayan adresleri listeler. ZIP herkese açık videoları ve '
                                     'görselleri içerir; yorumları ve profili içermez.',
                                     'Ayrıca bakın: <a href="/twitter-downloader/">X indirici</a>, <a '
                                     'href="/twitter-photo-downloader/">X fotoğrafları</a>, <a '
                                     'href="/troubleshooting/">indirme hataları</a>.']],
                       'faq': [('x.com ve twitter.com bağlantıları geçerli mi?',
                                'Evet. İkisi de aynı herkese açık gönderiyi gösterir ve kabul edilir.'),
                               ('Korumalı bir hesaptan indirebilir miyim?',
                                'Hayır. Site oturum açmaz, bu yüzden yalnızca hesapsız açılan gönderiler '
                                'kaydedilir.'),
                               ('Aynı ZIP’te TikTok veya YouTube karıştırabilir miyim?',
                                'Evet. Karışık işler desteklenir ve yine tek bir ZIP üretir.'),
                               ('Bir gönderide birden çok görsel varsa?',
                                'Her herkese açık görsel ZIP içinde ayrı bir dosya olarak kaydedilir.')]},
        '/how-to/pinterest/': {'title': 'Birçok Pinterest Pin’ini aynı anda indirme',
                               'desc': 'Herkese açık birçok Pinterest Pin’ini aynı anda indirin: fotoğraf, karusel '
                                       'veya video, 33 bağlantıya kadar, tek ZIP.',
                               'h1': 'Birçok Pinterest Pin’ini aynı anda indirme',
                               'lead': 'Bu site herkese açık Pinterest Pin’lerini tek işte kaydeder: bir görsel, '
                                       'bir karuselin slaytları veya bir video; 33 bağlantıya kadar ve tek ZIP. '
                                       'Pano veya profil bağlantısı tüm Pin’leri indirmez. Flickr veya Imgur aynı '
                                       'listede olabilir.',
                               'crumb': 'Pinterest',
                               'tool': True,
                               'howto': [('Her Pin bağlantısını kopyalayın',
                                          'Herkese açık Pin’i açın ve adresini kopyalayın; pano veya profil '
                                          'bağlantısını değil.'),
                                         ('33 bağlantıya kadar ekleyin',
                                          'Pinterest indiricisine veya ana sayfaya yapıştırın. Diğer ağlar da '
                                          'olabilir.'),
                                         ('Tek ZIP indirin',
                                          'Otomatik’te bırakın. İndir’e dokunun ve tarayıcı ZIP’i kaydedene kadar '
                                          'sekmeyi açık tutun.')],
                               'sections': [['Herkese açık Pin’i kopyalama',
                                             'Pin’i açın ve o sayfanın bağlantısını kopyalayın. Pano, profil veya '
                                             'arama taranmaz: istediğiniz her Pin’i kopyalayın; ücretsiz sürümde '
                                             '33’e kadar. Pinterest Pin’i görmek için oturum açmanızı istiyorsa bu '
                                             'site de açmaz.'],
                                            ['Tek işte birçok Pin',
                                             '<a href="/pinterest-downloader/">Pinterest indiricisini</a> veya <a '
                                             'href="/">ana sayfayı</a> açın, listeyi yapıştırın ve bir kez İndir’e '
                                             'dokunun. Otomatik’te bırakırsanız fotoğraf Pin’i görsel, karusel '
                                             'slayt başına bir dosya ve video Pin’i MP4 olarak kaydedilir.'],
                                            ['Sınırlar ve haklar',
                                             'Sitenin sınırları geçerlidir. Herkese açık bir Pin yine yaratıcısına '
                                             'aittir: “herkese açık” yeniden yayımlama izni değildir. Yalnızca '
                                             'kaydetme hakkınız olanı indirin. Ayrıca bakın: <a '
                                             'href="/terms/">koşullar</a>.'],
                                            ['Telefonda ve bilgisayarda',
                                             'Uygulamada Pin’i açın ve Paylaş’ı kullanın ya da bağlantıyı '
                                             'kopyalayın. Bilgisayarda pinterest.com adres çubuğunu kopyalayın. '
                                             'ZIP kaydedilene kadar sekmeyi açık tutun.'],
                                            ['Gerçekçi bir karışık iş',
                                             'Örneğin: on iki fotoğraf Pin’i, birkaç video Pin’i, üç Flickr '
                                             'fotoğrafı ve iki Imgur görseli. Otomatik her dosyayı kendi türünde, '
                                             'tek ZIP’te bırakır.'],
                                            ['Neler beklememelisiniz',
                                             'Bu site oturum açmaz, tek bağlantıyla bütün bir panoyu indirmez ve '
                                             'size zaten sahip olmadığınız kullanım hakları vermez.'],
                                            ['Bir satır başarısız olursa ve ZIP’te ne var',
                                             'Bir Pin çoğu zaman gizli olduğu, silindiği veya bağlantı bir Pin '
                                             'yerine panoya gittiği için atlanır. Panoyu Pin başına bir bağlantıya '
                                             'bölün. failures.txt çalışmayanları listeler. ZIP herkese açık '
                                             'Pin’lerin dosyalarını içerir, tüm panoyu değil.',
                                             'Ayrıca bakın: <a href="/pinterest-downloader/">Pinterest '
                                             'indirici</a>, <a href="/pinterest-video-downloader/">Pinterest '
                                             'videoları</a>, <a href="/troubleshooting/">indirme hataları</a>.']],
                               'faq': [('Tek bağlantıyla bütün bir panoyu indirebilir miyim?',
                                        'Hayır. Her herkese açık Pin’in bağlantısını ekleyin; ücretsiz sürümde '
                                        '33’e kadar.'),
                                       ('Video Pin’leri destekleniyor mu?',
                                        'Evet. Otomatik’te bırakırsanız MP4, Ses seçerseniz MP3 olarak '
                                        'kaydedilir.'),
                                       ('Flickr veya Imgur bağlantılarını karıştırabilir miyim?',
                                        'Evet. Fotoğrafların görsel, videoların MP4 kalması için Otomatik’te '
                                        'bırakın.'),
                                       ('Bir Pin neden atlandı?',
                                        'Gizli veya silinmiş olabilir ya da bağlantı bir panoya gitmiş olabilir. O '
                                        'satırı ve failures.txt’yi okuyun.')]},
        '/how-to/reddit/': {'title': 'Birçok Reddit videosunu aynı anda indirme',
                            'desc': 'Herkese açık birçok Reddit videosunu, görselini ve galerisini oturum açmadan '
                                    'aynı anda indirin; 33 bağlantıya kadar, tek ZIP.',
                            'h1': 'Birçok Reddit videosunu aynı anda indirme',
                            'lead': 'Bu site herkese açık Reddit videolarını, görsellerini ve galerilerini oturum '
                                    'açmadan tek işte kaydeder: 33 bağlantıya kadar ve tek ZIP. Yalnızca metin '
                                    'gönderilerinin dosyası yoktur. YouTube veya Imgur aynı listede olabilir.',
                            'crumb': 'Reddit',
                            'tool': True,
                            'howto': [('Her herkese açık gönderiyi kopyalayın',
                                       'Herkese açık gönderiyi açın ve reddit.com adresini (veya Reddit’in '
                                       'gösterdiği kısa bağlantıyı) kopyalayın.'),
                                      ('Listeyi oluşturun',
                                       'Reddit indiricisine veya ana sayfaya 33 bağlantıya kadar yapıştırın. Diğer '
                                       'ağlar da olabilir.'),
                                      ('Tek ZIP indirin',
                                       'Otomatik’te bırakın. İndir’e dokunun ve tarayıcı ZIP’i kaydedene kadar '
                                       'sekmeyi açık tutun.')],
                            'sections': [['Herkese açık gönderiyi kopyalama',
                                          'Gönderiyi açın ve bağlantıyı kopyalayın. reddit.com adresleri ve, '
                                          'herkese açık bir gönderiyi gösteriyorsa, v.redd.it video bağlantıları '
                                          'geçerlidir. Bir subreddit veya ana sayfa dosya değildir: istediğiniz '
                                          'her gönderiyi kopyalayın. Reddit hesabı gerekmez.'],
                                         ['Videolar, galeriler ve tek liste',
                                          '<a href="/reddit-downloader/">Reddit indiricisini</a> veya <a '
                                          'href="/">ana sayfayı</a> açın, 33 bağlantıya kadar yapıştırın ve bir '
                                          'kez İndir’e dokunun. Otomatik’te bırakırsanız video MP4, görsel '
                                          'fotoğraf ve galeri öğe başına bir dosya olarak kaydedilir. Yalnızca '
                                          'metin gönderisi dosya üretmez ve o satır failures.txt’ye düşer.'],
                                         ['Sınırlar ve hatalar',
                                          'Sitenin sınırları geçerlidir. Bir satır çoğu zaman gönderi gizli bir '
                                          'subreddit’ten geldiği, silindiği, yalnızca metin olduğu veya Reddit '
                                          'oturum açma istediği için başarısız olur. Bunu gizli pencerede kontrol '
                                          'edin. İşin geri kalanı tamamlanır.'],
                                         ['Telefonda ve bilgisayarda',
                                          'Uygulamada Paylaş ve Bağlantıyı kopyala’yı kullanın. Bilgisayarda adres '
                                          'çubuğunu kopyalayın. ZIP kaydedilene kadar sekmeyi açık tutun.'],
                                         ['Gerçekçi bir karışık iş',
                                          'Örneğin: on Reddit videosu, iki galeri, birkaç YouTube videosu ve üç '
                                          'Imgur görseli. Otomatik her türü korur, tek ZIP’te.'],
                                         ['Neler beklememelisiniz',
                                          'Bu site Reddit’e oturum açmaz, bütün bir subreddit’i taramaz ve '
                                          'yorumları kaydetmez. Yalnızca kaydetme hakkınız olanı indirin.'],
                                         ['Bir satır başarısız olursa ve ZIP’te ne var',
                                          'Yalnızca failures.txt’deki adresleri yeniden deneyin. ZIP herkese açık '
                                          'videoları, görselleri ve galeri slaytlarını içerir; yorum zincirini '
                                          'içermez.',
                                          'Ayrıca bakın: <a href="/reddit-downloader/">Reddit indirici</a>, <a '
                                          'href="/reddit-image-downloader/">Reddit görselleri</a>, <a '
                                          'href="/troubleshooting/">indirme hataları</a>.']],
                            'faq': [('Reddit hesabına ihtiyacım var mı?',
                                     'Hayır. Yalnızca oturum açmadan açılan gönderiler kaydedilir.'),
                                    ('Galeri gönderisi ne olur?',
                                     'Herkese açık galerideki her görsel veya video ayrı bir dosya olarak '
                                     'kaydedilir.'),
                                    ('YouTube veya Imgur bağlantılarını karıştırabilir miyim?',
                                     'Evet. Her dosya türünün doğru kalması için Otomatik’te bırakın, tek ZIP’te.'),
                                    ('Gönderi yalnızca metinse?',
                                     'O zaman kaydedilecek dosya yoktur. O satır failures.txt’ye düşer, geri '
                                     'kalanı tamamlanır.')]},
        '/how-to/vimeo/': {'title': 'Birçok Vimeo videosunu aynı anda indirme',
                           'desc': 'Herkese açık birçok Vimeo videosunu aynı anda MP4 veya MP3 olarak indirin. 33 '
                                   'bağlantıya kadar, karışık ağlar ve tek ZIP.',
                           'h1': 'Birçok Vimeo videosunu aynı anda indirme',
                           'lead': 'Bu site herkese açık Vimeo videolarını tek işte MP4 veya MP3 olarak kaydeder: '
                                   '33 bağlantıya kadar ve tek ZIP. Gizli veya parola korumalı videolar atlanır, '
                                   'çünkü site oturum açmaz. YouTube aynı listede olabilir.',
                           'crumb': 'Vimeo',
                           'tool': True,
                           'howto': [('Her herkese açık Vimeo bağlantısını kopyalayın',
                                      'Herkese açık videoyu açın ve vimeo.com adresini kopyalayın.'),
                                     ('33 bağlantıya kadar ekleyin',
                                      'Vimeo indiricisine veya ana sayfaya yapıştırın. Diğer ağlar da olabilir.'),
                                     ('Tek ZIP indirin',
                                      'Otomatik, MP4 veya MP3 seçin. İndir’e dokunun ve sekmeyi açık tutun.')],
                           'sections': [['Herkese açık Vimeo bağlantısını kopyalama',
                                         'Videoyu vimeo.com’da açın ve adres çubuğunu kopyalayın. Vimeo oturum '
                                         'açma veya parola istiyorsa bu site videoyu açamaz. Bir kanal veya '
                                         'showreel taranmaz: istediğiniz her videoyu kopyalayın.'],
                                        ['Vimeo video listesi ve karışık listeler',
                                         '<a href="/vimeo-downloader/">Vimeo indiricisini</a> veya <a href="/">ana '
                                         'sayfayı</a> açın, 33 bağlantıya kadar yapıştırın ve bir kez İndir’e '
                                         'dokunun. Otomatik veya Video (MP4) görüntüyü korur; Ses (MP3) yalnızca '
                                         'sesi 192 kbps ile tutar. Aynı ZIP’e YouTube veya diğer ağları '
                                         'ekleyebilirsiniz. Bu site bir Vimeo videosundan durağan kare dışa '
                                         'aktarmaz.'],
                                        ['Sınırlar',
                                         'Sitenin sınırları geçerlidir: 33 veya 100 bağlantı, 720p veya 1080p, '
                                         'yaklaşık 10 veya 60 dakika, giriş yapınca ayda 500. Kalite, Vimeo’nun '
                                         'oturum açmadan sunduğu herkese açık dosyanınkidir. Premium bu sayfanın '
                                         'göstermediği bir çözünürlüğü icat etmez.'],
                                        ['Telefonda ve bilgisayarda',
                                         'Herkese açık videonun bağlantısını kopyalayın ve buraya yapıştırın. '
                                         'Uzantı gerekmez. Tarayıcı ZIP’i kaydedene kadar sekmeyi açık tutun.'],
                                        ['Gerçekçi bir karışık iş',
                                         'Örneğin: aynı klasörde altı herkese açık Vimeo videosu ve birkaç YouTube '
                                         'bağlantısı. Otomatik ikisini de MP4 olarak tek ZIP’te kaydeder.'],
                                        ['Neler beklememelisiniz',
                                         'Bu site gizli veya parola korumalı videoları açmaz ve Vimeo’ya oturum '
                                         'açmaz. Yalnızca kaydetme hakkınız olanı indirin.'],
                                        ['Bir satır başarısız olursa ve ZIP’te ne var',
                                         'Vimeo satırı çoğu zaman video gizli olduğu, parolası olduğu veya '
                                         'kaldırıldığı için başarısız olur. failures.txt bu adresleri listeler. '
                                         'ZIP herkese açık MP4 (veya MP3) dosyalarını içerir; yorumları ve kanal '
                                         'sayfasını içermez.',
                                         'Ayrıca bakın: <a href="/vimeo-downloader/">Vimeo indirici</a>, <a '
                                         'href="/vimeo-to-mp3/">Vimeo’dan MP3’e</a>, <a '
                                         'href="/troubleshooting/">indirme hataları</a>.']],
                           'faq': [('Gizli veya parolalı bir Vimeo videosunu indirebilir miyim?',
                                    'Hayır. Site oturum açmaz ve parola istemez.'),
                                   ('YouTube bağlantılarını karıştırabilir miyim?',
                                    'Evet. Karışık işler desteklenir ve yine tek bir ZIP üretir.'),
                                   ('Durağan kare dışa aktarımı var mı?',
                                    'Hayır. Site videoyu MP4 veya yalnızca sesi MP3 olarak kaydeder.'),
                                   ('Hangi kaliteyi alırım?',
                                    'Vimeo’nun oturum açmadan sunduğu herkese açık dosyanın kalitesini; ücretsiz '
                                    'sürümde 720p’ye, Premium ile 1080p’ye kadar.')]},
        '/how-to/dailymotion/': {'title': 'Birçok Dailymotion videosunu aynı anda indirme',
                                 'desc': 'Herkese açık birçok Dailymotion videosunu aynı anda indirin. 33 '
                                         'bağlantıya kadar ve tek ZIP. Oturum açmadan çoğu zaman 288p.',
                                 'h1': 'Birçok Dailymotion videosunu aynı anda indirme',
                                 'lead': 'Bu site herkese açık Dailymotion videolarını tek işte kaydeder: 33 '
                                         'bağlantıya kadar ve tek ZIP. Oturum açmadan herkese açık dosya çoğu '
                                         'zaman yalnızca 288p’dir. Premium bu kaynak kaliteyi yükseltmez. Bu '
                                         'kliplerin yanında daha net dosyalar istiyorsanız YouTube aynı işte '
                                         'olabilir.',
                                 'crumb': 'Dailymotion',
                                 'tool': True,
                                 'howto': [('Her herkese açık bağlantıyı kopyalayın',
                                            'Herkese açık videoyu açın ve dailymotion.com adresini veya kısa '
                                            'dai.ly bağlantısını kopyalayın.'),
                                           ('Listeyi oluşturun',
                                            'Dailymotion indiricisine veya ana sayfaya 33 bağlantıya kadar '
                                            'yapıştırın. Diğer ağlar da olabilir.'),
                                           ('Tek ZIP indirin',
                                            'İndir’e dokunun ve tarayıcı ZIP’i kaydedene kadar sekmeyi açık '
                                            'tutun.')],
                                 'sections': [['Herkese açık Dailymotion bağlantısını kopyalama',
                                               'Videoyu açın ve adres çubuğunu kopyalayın. Kısa dai.ly '
                                               'bağlantıları da herkese açık bir videoyu gösteriyorsa geçerlidir. '
                                               'Dailymotion oturum açmanızı istiyorsa bu site de videoyu açamaz.'],
                                              ['Kalite hakkında dürüst bir notla toplu indirme',
                                               '<a href="/dailymotion-downloader/">Dailymotion indiricisini</a> '
                                               'veya <a href="/">ana sayfayı</a> açın, listeyi yapıştırın ve bir '
                                               'kez İndir’e dokunun. Dailymotion’a oturum açmadan herkese açık '
                                               'dosya çoğu zaman yalnızca 288p’dir. Bu, bu ağın sınırıdır; eksik '
                                               'bir Premium anahtarı değildir. Daha fazla netlik gerekiyorsa aynı '
                                               'ZIP’e 720p veya 1080p YouTube ya da başka ağ bağlantıları ekleyin; '
                                               'bu dosyalar Dailymotion klibini netleştirmez.'],
                                              ['Sınırlar ve hatalar',
                                               'Bağlantı sayısı ve süre için sitenin sınırları geçerlidir. Bir '
                                               'satır çoğu zaman video kaldırıldığı, gizli olduğu veya Dailymotion '
                                               'isteği yavaşlattığı için başarısız olur. Yalnızca o adresi yeniden '
                                               'deneyin. Geri kalanı tamamlanır.'],
                                              ['Telefonda ve bilgisayarda',
                                               'Herkese açık bağlantıyı kopyalayın ve buraya yapıştırın. Uzantı '
                                               'gerekmez. ZIP kaydedilene kadar sekmeyi açık tutun.'],
                                              ['Gerçekçi bir karışık iş',
                                               'Örneğin: 288p olarak kabul ettiğiniz beş Dailymotion klibi ve 720p '
                                               'on YouTube videosu, tek ZIP’te; böylece her indirmeyi tek tek '
                                               'tekrarlamazsınız.'],
                                              ['Neler beklememelisiniz',
                                               'Bu site Dailymotion’a oturum açmaz ve 288p bir dosyayı 720p veya '
                                               '1080p’ye çevirmez. Premium, bu ağın herkese sunmadığı bir kaynak '
                                               'kaliteyi icat etmez.'],
                                              ['Dailymotion’ı ne zaman dışarıda bırakmalı',
                                               'Net bir dosyaya ihtiyacınız varsa ve Dailymotion oturum açmadan '
                                               'yalnızca 288p sunuyorsa, varsa aynı içeriğin başka bir herkese '
                                               'açık kaynağını kullanın ya da bu çözünürlüğü kabul edin. İşte '
                                               'ağları karıştırmak Dailymotion dosyasını değiştirmez; yalnızca '
                                               'diğer bağlantıları aynı ZIP’e ekler.'],
                                              ['Bir satır başarısız olursa ve ZIP’te ne var',
                                               'failures.txt çalışmayan adresleri listeler. ZIP tamamlanan '
                                               'satırların herkese açık MP4 dosyalarını (çoğu zaman 288p) içerir.',
                                               'Ayrıca bakın: <a href="/dailymotion-downloader/">Dailymotion '
                                               'indirici</a>, <a href="/limits/">sınırlar</a>, <a '
                                               'href="/troubleshooting/">indirme hataları</a>.']],
                                 'faq': [('Dosya neden 288p?',
                                          'Dailymotion’a oturum açmadan herkese açık dosya çoğu zaman 288p’dir. '
                                          'Bu, bu ağın sınırıdır.'),
                                         ('Premium Dailymotion kalitesini düzeltir mi?',
                                          'Hayır. Dailymotion herkese sunmuyorsa Premium daha net bir çözünürlük '
                                          'icat etmez.'),
                                         ('Daha fazla kalite için YouTube bağlantıları karıştırabilir miyim?',
                                          'Evet, aynı ZIP’te. YouTube videoları 720p veya 1080p gelebilir; bu '
                                          'Dailymotion dosyasını iyileştirmez.'),
                                         ('Kısa dai.ly bağlantıları destekleniyor mu?',
                                          'Evet, herkese açık bir videoyu gösteriyorlarsa.')]},
        '/how-to/imgur/': {'title': 'Birçok Imgur görselini aynı anda indirme',
                           'desc': 'Herkese açık birçok Imgur görselini ve albümünü aynı anda indirin: görsel '
                                   'başına bir dosya, 33 bağlantıya kadar, tek ZIP.',
                           'h1': 'Birçok Imgur görselini aynı anda indirme',
                           'lead': 'Bu site herkese açık Imgur görsellerini tek işte kaydeder: 33 bağlantıya kadar '
                                   've tek ZIP. Herkese açık bir albümde her görsel ayrı bir dosya olarak '
                                   'kaydedilir. Imgur hesabı gerekmez. Flickr veya Reddit aynı listede olabilir.',
                           'crumb': 'Imgur',
                           'tool': True,
                           'howto': [('Her herkese açık bağlantıyı kopyalayın',
                                      'imgur.com’daki görselin veya herkese açık albümün adresini kopyalayın.'),
                                     ('Listeyi oluşturun',
                                      'Imgur indiricisine veya ana sayfaya 33 bağlantıya kadar yapıştırın. Diğer '
                                      'ağlar da olabilir.'),
                                     ('Tek ZIP indirin',
                                      'Otomatik’te bırakın. İndir’e dokunun ve tarayıcı ZIP’i kaydedene kadar '
                                      'sekmeyi açık tutun.')],
                           'sections': [['Herkese açık Imgur bağlantısını kopyalama',
                                         'Görseli veya herkese açık albümü açın ve adresi kopyalayın. Tek '
                                         'görseller ve albümler geçerlidir. Bir albümde her herkese açık dosya '
                                         '(görsel başına bir tane) kaydedilir; yeter ki işteki toplam dosya sayısı '
                                         'sitenin sınırlarını aşmasın. Hesap gerekmez.'],
                                        ['Tek işte birçok görsel',
                                         '<a href="/imgur-downloader/">Imgur indiricisini</a> veya <a href="/">ana '
                                         'sayfayı</a> açın, listeyi yapıştırın ve bir kez İndir’e dokunun. '
                                         'Otomatik görselleri görsel olarak bırakır. Albüm video içeriyorsa '
                                         'videolar MP4 olarak kaydedilir. Aynı ZIP’e Flickr, Reddit veya başka '
                                         'fotoğraf sayfaları ekleyebilirsiniz.'],
                                        ['Sınırlar ve sık hatalar',
                                         'Sitenin sınırları geçerlidir. Imgur isteği yavaşlatırsa birkaç dakika '
                                         'bekleyin ve yalnızca başarısız adresleri yeniden deneyin; geri kalanı '
                                         'ilk ZIP’te olabilir. Gizli veya silinmiş bir albüm atlanır.'],
                                        ['Telefonda ve bilgisayarda',
                                         'Herkese açık sayfanın bağlantısını kopyalayın ve buraya yapıştırın. '
                                         'Uzantı gerekmez. ZIP kaydedilene kadar sekmeyi açık tutun.'],
                                        ['Gerçekçi bir karışık iş',
                                         'Örneğin: üç Imgur albümü, birkaç tek görsel, Flickr fotoğrafları ve '
                                         'Reddit galerileri. Otomatik her ağı kendi biçiminde, tek ZIP’te '
                                         'bırakır.'],
                                        ['Neler beklememelisiniz',
                                         'Bu site Imgur’a oturum açmaz ve gizli albümleri açmaz. Herkese açık bir '
                                         'görseli kaydetmek size onu yeniden yayımlama hakkı vermez. Yalnızca '
                                         'kaydetme hakkınız olanı indirin.'],
                                        ['Bir satır başarısız olursa ve ZIP’te ne var',
                                         'failures.txt çalışmayan adresleri listeler. ZIP her herkese açık görsel '
                                         'için (ve varsa her herkese açık video için) bir dosya içerir. Yorumlar '
                                         've profil sayfası dahil değildir.',
                                         'Ayrıca bakın: <a href="/imgur-downloader/">Imgur indirici</a>, <a '
                                         'href="/troubleshooting/">indirme hataları</a>, <a '
                                         'href="/limits/">sınırlar</a>.']],
                           'faq': [('Albüm bağlantısı ne olur?',
                                    'Albümdeki her herkese açık görsel ZIP içinde ayrı bir dosya olarak '
                                    'kaydedilir.'),
                                   ('Imgur hesabına ihtiyacım var mı?',
                                    'Hayır. Yalnızca oturum açmadan açılan görseller ve albümler kaydedilir.'),
                                   ('Imgur istekleri yavaşlatırsa ne yapmalıyım?',
                                    'Birkaç dakika bekleyin ve yalnızca failures.txt’deki adresleri yeniden '
                                    'deneyin.'),
                                   ('Flickr veya Reddit karıştırabilir miyim?',
                                    'Evet. Fotoğrafların görsel kalması için Otomatik’te bırakın, tek ZIP’te.')]},
        '/how-to/flickr/': {'title': 'Birçok Flickr fotoğrafını aynı anda indirme',
                            'desc': 'Herkese açık birçok Flickr fotoğrafını aynı anda indirin. 33 bağlantıya '
                                    'kadar, karışık ağlar ve tek ZIP. Kısa flic.kr geçerli.',
                            'h1': 'Birçok Flickr fotoğrafını aynı anda indirme',
                            'lead': 'Bu site herkese açık Flickr fotoğraflarını tek işte kaydeder: 33 bağlantıya '
                                    'kadar ve tek ZIP. Kısa flic.kr adresleri geçerlidir. Photostream veya albüm '
                                    'bağlantısı tüm fotoğrafları indirmez. Kaydedilen boyut, Flickr’ın oturum '
                                    'açmamış bir ziyaretçiye gösterdiği boyuttur.',
                            'crumb': 'Flickr',
                            'tool': True,
                            'howto': [('Her herkese açık fotoğrafın bağlantısını kopyalayın',
                                       'Herkese açık fotoğrafı açın ve flickr.com veya flic.kr adresini '
                                       'kopyalayın; photostream’i veya albümü değil.'),
                                      ('33 bağlantıya kadar ekleyin',
                                       'Flickr indiricisine veya ana sayfaya yapıştırın. Diğer ağlar da olabilir.'),
                                      ('Tek ZIP indirin',
                                       'Otomatik’te bırakın. İndir’e dokunun ve tarayıcı ZIP’i kaydedene kadar '
                                       'sekmeyi açık tutun.')],
                            'sections': [['Herkese açık Flickr bağlantısını kopyalama',
                                          'Fotoğraf sayfasını açın ve bağlantıyı kopyalayın. flickr.com adresleri '
                                          've kısa flic.kr bağlantıları herkese açık bir fotoğrafı gösteriyorsa '
                                          'geçerlidir. Photostream, albüm veya profil taranmaz: istediğiniz her '
                                          'fotoğrafı kopyalayın; ücretsiz sürümde 33’e kadar.'],
                                         ['Tek işte birçok fotoğraf',
                                          '<a href="/flickr-downloader/">Flickr indiricisini</a> veya <a '
                                          'href="/">ana sayfayı</a> açın, listeyi yapıştırın ve bir kez İndir’e '
                                          'dokunun. Otomatik her herkese açık fotoğrafı görsel olarak kaydeder. '
                                          'Boyut, Flickr’ın oturum açmamış ziyaretçiye sunduğu boyuttur; site '
                                          'yalnızca oturum açınca görünen daha büyük bir dosya istemez. Imgur veya '
                                          'Pinterest aynı ZIP’te olabilir.'],
                                         ['Lisans ve sınırlar',
                                          '“Herkese açık”, fotoğrafı yeniden yayımlayabileceğiniz anlamına gelmez. '
                                          'Lisans Flickr sayfasındadır ve sorumluluk sizdedir. Sitenin sınırları '
                                          'geçerlidir. Yalnızca kaydetme hakkınız olanı indirin ve Flickr’ın ve bu '
                                          'sitenin koşullarını kontrol edin.'],
                                         ['Telefonda ve bilgisayarda',
                                          'Herkese açık fotoğrafın bağlantısını kopyalayın ve buraya yapıştırın. '
                                          'Uzantı gerekmez. ZIP kaydedilene kadar sekmeyi açık tutun.'],
                                         ['Gerçekçi bir karışık iş',
                                          'Örneğin: on beş herkese açık Flickr fotoğrafı, birkaç Imgur görseli ve '
                                          'üç Pinterest Pin’i. Otomatik her birini görsel olarak, tek ZIP’te '
                                          'bırakır.'],
                                         ['Neler beklememelisiniz',
                                          'Bu site Flickr’a oturum açmaz, tek bağlantıyla bir photostream indirmez '
                                          've size zaten sahip olmadığınız kullanım hakları vermez.'],
                                         ['Bir satır başarısız olursa ve ZIP’te ne var',
                                          'Bir fotoğraf çoğu zaman gizli veya kısıtlı olduğu ya da bağlantı bir '
                                          'fotoğraf yerine albüme gittiği için atlanır. failures.txt bu adresleri '
                                          'listeler. ZIP herkese açık görselleri içerir; albümü ve profil '
                                          'sayfasını içermez.',
                                          'Ayrıca bakın: <a href="/flickr-downloader/">Flickr indirici</a>, <a '
                                          'href="/troubleshooting/">indirme hataları</a>, <a '
                                          'href="/terms/">koşullar</a>.']],
                            'faq': [('Tek bağlantıyla bütün bir albümü indirebilir miyim?',
                                     'Hayır. Her herkese açık fotoğrafın bağlantısını ekleyin. Photostream veya '
                                     'albüm taranmaz.'),
                                    ('Kısa flic.kr bağlantıları geçerli mi?',
                                     'Evet, herkese açık bir fotoğrafı gösteriyorlarsa.'),
                                    ('Hangi boyut kaydedilir?',
                                     'Flickr’ın oturum açmamış bir ziyaretçiye sunduğu boyut.'),
                                    ('Fotoğrafı yeniden yayımlayabilir miyim?',
                                     'Her zaman değil. Herkese açık olması haklara sahip olduğunuz anlamına '
                                     'gelmez. Flickr’daki lisansı kontrol edin.')]},
        '/how-to/wikimedia/': {'title': 'Birden çok Wikimedia dosyasını aynı anda indirme',
                               'desc': 'Herkese açık birden çok Wikimedia dosyasının güncel sürümünü aynı anda '
                                       'indirin: 33 bağlantıya kadar, tek ZIP. Eski sürüm yok.',
                               'h1': 'Birden çok Wikimedia dosyasını aynı anda indirme',
                               'lead': 'Bu site Wikimedia Commons’taki herkese açık dosyaların güncel sürümünü tek '
                                       'işte kaydeder: 33 bağlantıya kadar ve tek ZIP. Yalnızca dosya sayfaları '
                                       'kaydedilir; maddeler, kategoriler veya arşivler değil. Eski sürümler dahil '
                                       'değildir. Lisanstan siz sorumlu kalırsınız.',
                               'crumb': 'Wikimedia',
                               'tool': True,
                               'howto': [('Her dosya sayfasının bağlantısını kopyalayın',
                                          'Wikimedia Commons’ta dosya sayfasını (File:…) açın; maddeyi veya '
                                          '/archive/ adresini değil.'),
                                         ('Listeyi oluşturun',
                                          'Wikimedia indiricisine veya ana sayfaya 33 bağlantıya kadar yapıştırın. '
                                          'Diğer ağlar da olabilir.'),
                                         ('Tek ZIP indirin',
                                          'İndir’e dokunun ve tarayıcı ZIP’i kaydedene kadar sekmeyi açık tutun.')],
                               'sections': [['Wikimedia dosya bağlantısını kopyalama',
                                             'Dosya sayfasını açın (URL genellikle File: veya Dosya: içerir) ve o '
                                             'adresi kopyalayın. Bir Vikipedi maddesi, kategori veya /archive/ '
                                             'bağlantısı kaydedilecek bir dosya değildir. Yalnızca güncel sürüm '
                                             'kaydedilir; dosyanın eski sürümleri değil.'],
                                            ['Tek işte birçok dosya',
                                             '<a href="/wikimedia-downloader/">Wikimedia indiricisini</a> veya <a '
                                             'href="/">ana sayfayı</a> açın, listeyi yapıştırın ve bir kez İndir’e '
                                             'dokunun. Otomatik güncel dosyanın türünü korur: görsel, ses veya '
                                             'video. Birkaç herkese açık kaynaktan dosya topluyorsanız aynı ZIP’e '
                                             'Flickr veya Imgur ekleyebilirsiniz.'],
                                            ['Lisans ve sorumluluk',
                                             'Birçok Wikimedia dosyası özgür lisanslar altındadır, ancak '
                                             'koşulların hepsi aynı değildir ve bazı dosyaların kısıtlamaları '
                                             'vardır. Bu site lisansı sizin yerinize kontrol etmez. Dosyayı '
                                             'kullanmadan önce dosya sayfasındaki koşulları okumak sizin '
                                             'sorumluluğunuzdadır. Ayrıca bakın: <a href="/terms/">koşullar</a>.'],
                                            ['Sınırlar',
                                             'Sitenin sınırları geçerlidir: 33 veya 100 bağlantı, boyut ve süre, '
                                             'giriş yapınca ayda 500. Bir satır çoğu zaman bağlantı dosya sayfası '
                                             'yerine bir maddeye veya kategoriye gittiği için başarısız olur.'],
                                            ['Telefonda ve bilgisayarda',
                                             'Dosya sayfasının bağlantısını kopyalayın ve buraya yapıştırın. '
                                             'Uzantı gerekmez. ZIP kaydedilene kadar sekmeyi açık tutun.'],
                                            ['Gerçekçi bir karışık iş',
                                             'Örneğin: on güncel Wikimedia dosyası, birkaç Flickr fotoğrafı ve iki '
                                             'Imgur görseli; lisansları kontrol etmeden önce toplamak için tek '
                                             'ZIP’te.'],
                                            ['Neler beklememelisiniz',
                                             'Bu site Vikipedi maddelerini kaydetmez, kategorileri taramaz, eski '
                                             'sürümleri vermez ve sizin lisans kontrolünüzün yerini tutmaz.'],
                                            ['Bir satır başarısız olursa ve ZIP’te ne var',
                                             'failures.txt çalışmayan adresleri listeler. ZIP yalnızca her herkese '
                                             'açık dosyanın güncel sürümünü içerir; sürüm geçmişini içermez.',
                                             'Ayrıca bakın: <a href="/wikimedia-downloader/">Wikimedia '
                                             'indirici</a>, <a href="/troubleshooting/">indirme hataları</a>, <a '
                                             'href="/limits/">sınırlar</a>.']],
                               'faq': [('Eski sürümler kaydedilir mi?',
                                        'Hayır. Yalnızca dosyanın güncel sürümü kaydedilir.'),
                                       ('Bir Vikipedi maddesini veya kategoriyi indirebilir miyim?',
                                        'Hayır. Madde, kategori veya arşiv bağlantısını değil, dosya sayfasının '
                                        'bağlantısını kopyalayın.'),
                                       ('Site lisansı benim için kontrol ediyor mu?',
                                        'Hayır. Her dosya sayfasındaki koşulları okumak sizin '
                                        'sorumluluğunuzdadır.'),
                                       ('Flickr veya Imgur bağlantılarını karıştırabilir miyim?',
                                        'Evet. Her dosya türünün doğru kalması için Otomatik’te bırakın, tek '
                                        'ZIP’te.')]}},
 'ru': {'/how-to/youtube/': {'title': 'Скачать много видео с YouTube сразу',
                             'desc': 'Скачайте много открытых видео или Shorts с YouTube сразу. До 33 ссылок, '
                                     'разные сети и один ZIP.',
                             'h1': 'Скачать много видео с YouTube сразу',
                             'lead': 'Этот сайт — пакетный загрузчик для YouTube: вы вставляете список открытых '
                                     'видео или Shorts, до 33 ссылок, и сохраняете один ZIP. Instagram, TikTok или '
                                     'другие сети могут быть в том же задании. Это не конвертер одной ссылки и не '
                                     'сайт только для TikTok.',
                             'crumb': 'YouTube',
                             'tool': True,
                             'howto': [('Скопируйте каждую ссылку YouTube',
                                        'Скопируйте адрес watch, youtu.be или Shorts для каждого открытого видео. '
                                        'Ссылка на плейлист сохраняет только это видео.'),
                                       ('Соберите список',
                                        'Вставьте до 33 ссылок в загрузчик YouTube или на главную. Можно добавить '
                                        'и другие поддерживаемые сети.'),
                                       ('Скачайте один ZIP',
                                        'Выберите Авто, MP4 или MP3. Нажмите Скачать и оставьте вкладку открытой, '
                                        'пока браузер не сохранит ZIP.')],
                             'sections': [['Какие ссылки YouTube можно вставлять',
                                           'Скопируйте ссылку на открытое видео. Работают youtube.com/watch?v=…, '
                                           'короткая форма youtu.be/… и youtube.com/shorts/…. Обычные '
                                           'горизонтальные видео и вертикальные Shorts могут быть в одном списке. '
                                           'Принимается и ссылка встраивания youtube-nocookie.com, которая ведёт '
                                           'на открытое видео.',
                                           'Ссылка, которая открывает плейлист, канал или главную YouTube, — не '
                                           'один файл. Если адрес — видео внутри плейлиста (у него по-прежнему '
                                           'есть идентификатор watch?v=), сохраняется только это видео, а не '
                                           'остальные. Для нескольких видео из плейлиста скопируйте каждую ссылку '
                                           'в отдельную строку, до 33 в бесплатной версии.',
                                           'Сайт никогда не входит в Google. Закрытые видео, видео для участников, '
                                           'купленные фильмы и видео с возрастным ограничением, где просят '
                                           '«Войдите, чтобы подтвердить возраст», сохранить нельзя. Незавершённая '
                                           'прямая трансляция или удалённое автором видео срывается только в этой '
                                           'строке.'],
                                          ['Соберите список, а не повторяйте загрузку',
                                           'Откройте <a href="/youtube-downloader/">загрузчик YouTube</a> или <a '
                                           'href="/">главную</a>. Вставьте первую ссылку в первое поле. Нажимайте '
                                           'Добавить ссылку для каждого следующего адреса или вставьте блок в одно '
                                           'поле — он сам разделится на строки. Бесплатная версия допускает 33 '
                                           'строки в одном задании. Затем один раз нажмите Скачать и оставьте '
                                           'вкладку открытой, пока браузер не сохранит ZIP.',
                                           'В этом смысл пакетного загрузчика. Обычная страница «YouTube в MP4» '
                                           'принимает один адрес, отдаёт один файл и заставляет вас начинать '
                                           'заново.'],
                                          ['Качество, длительность и Shorts',
                                           'В бесплатной версии видео останавливается на 720p. Ограничение '
                                           'действует по короткой стороне, поэтому горизонтальное видео может быть '
                                           '1280×720, а вертикальный Short — 720×1280. Premium допускает до 1080p. '
                                           'Сайт предпочитает обычные файлы MP4, когда YouTube их предлагает.',
                                           'Бесплатная загрузка останавливается примерно на 10 минутах (600 '
                                           'секунд). Premium допускает около 60 минут. Более длинное видео '
                                           'отклоняется в этой строке; остальной список всё равно завершается. С '
                                           'одного адреса можно запускать около 120 ссылок в час. Premium стоит 28 '
                                           '$ в месяц или 120 $ в год и включает 100 ссылок в задании и 500 ссылок '
                                           'в календарный месяц для вошедшего аккаунта.'],
                                          ['Смешивать YouTube с другими сетями',
                                           'Вы можете сочетать ссылки YouTube в одном задании с открытыми Reels '
                                           'Instagram, видео TikTok, Facebook, записями X, роликами Reddit, Vimeo, '
                                           'Dailymotion или изображениями с Imgur, Flickr или Wikimedia. Авто '
                                           'оставляет каждый элемент в разумном формате: YouTube как MP4, фото как '
                                           'изображения. В браузер всё равно приходит один ZIP. Этот смешанный ZIP '
                                           '— главное отличие от инструмента только для YouTube или только для '
                                           'TikTok.'],
                                          ['Если строка YouTube не удалась',
                                           'Прочитайте сообщение в этой строке. Оно также копируется в '
                                           'failures.txt внутри ZIP. Частые случаи: видео закрытое или с '
                                           'возрастным ограничением; оно длиннее вашего тарифа; YouTube просит '
                                           'подтвердить, что вы не бот (подождите и повторите ссылку); или '
                                           'открытого файла не найдено (попробуйте ещё раз — короткий сбой '
                                           'бывает). Неудачная строка не прерывает остальные ссылки.',
                                           'См. также: <a href="/youtube-downloader/">загрузчик YouTube</a>, <a '
                                           'href="/youtube-shorts-downloader/">Shorts</a>, <a '
                                           'href="/troubleshooting/">ошибки загрузки</a>, <a '
                                           'href="/limits/">лимиты</a>.']],
                             'faq': [('Ссылка на плейлист скачивает все видео?',
                                      'Нет. Если ссылка — видео в плейлисте, сохраняется только оно. Скопируйте '
                                      'каждое нужное видео, до 33 в бесплатной версии.'),
                                     ('Shorts сохраняются в 720p?',
                                      'Да, до 720×1280 в бесплатной версии, потому что ограничение на короткой '
                                      'стороне. Premium допускает до 1080p.'),
                                     ('Можно ли смешивать ссылки TikTok или Instagram с YouTube?',
                                      'Да. Смешанное задание всё равно даёт один ZIP.'),
                                     ('Почему одно видео не удалось, а другие — да?',
                                      'Каждая ссылка обрабатывается отдельно. Прочитайте эту строку и '
                                      'failures.txt. Частые причины — закрытое, возрастное или слишком длинное '
                                      'видео.')]},
        '/how-to/instagram/': {'title': 'Скачать много Reels Instagram сразу',
                               'desc': 'Скачайте много открытых Reels, видео, фото и каруселей Instagram сразу. До '
                                       '33 ссылок, разные сети и один ZIP.',
                               'h1': 'Скачать много Reels Instagram сразу',
                               'lead': 'Этот сайт сохраняет открытые Reels, видео, фото и карусели Instagram в '
                                       'одном задании: до 33 ссылок и один ZIP. YouTube, TikTok или другие сети '
                                       'могут быть в том же списке. Сайт не входит в аккаунт, поэтому не скачивает '
                                       'Stories, актуальные или закрытые профили.',
                               'crumb': 'Instagram',
                               'tool': True,
                               'howto': [('Скопируйте каждую открытую публикацию',
                                          'В приложении нажмите бумажный самолётик или три точки и выберите '
                                          'Скопировать ссылку. На компьютере скопируйте адрес instagram.com.'),
                                         ('Соберите список',
                                          'Вставьте до 33 ссылок в загрузчик Instagram или на главную. Можно '
                                          'добавить и другие сети.'),
                                         ('Скачайте один ZIP',
                                          'Оставьте Авто. Нажмите Скачать и оставьте вкладку открытой, пока '
                                          'браузер не сохранит ZIP.')],
                               'sections': [['Какие ссылки Instagram работают',
                                             'Скопируйте ссылку на открытую публикацию или Reels. Подходят полные '
                                             'адреса instagram.com и короткие ссылки из меню Поделиться. Профиль, '
                                             'хештег или вкладка отметок — не файл: сайт не обходит аккаунт, чтобы '
                                             'собрать список за вас.',
                                             'Карусель сохраняется как один файл на слайд, по порядку. Видеослайд '
                                             'сохраняется как MP4 рядом с фото. Stories и актуальные не '
                                             'поддерживаются, потому что сайт не входит в Instagram.'],
                                            ['Reels, фото и карусели в одном списке',
                                             'Вы можете смешивать Reels, видеопубликации, фото и карусели в одном '
                                             'задании. Авто оставляет Reels и видео как MP4, а фото как '
                                             'изображения. Если выбрать Аудио (MP3), звук видео извлекается с 192 '
                                             'кбит/с, а фото пропускаются; используйте Авто, если в списке есть и '
                                             'изображения.',
                                             'Откройте <a href="/instagram-downloader/">загрузчик Instagram</a> '
                                             'или <a href="/">главную</a>, вставьте ссылки и один раз нажмите '
                                             'Скачать.'],
                                            ['Почему список важен в Instagram',
                                             'Большинство инструментов Instagram принимают одну ссылку и отдают '
                                             'один файл. Для двадцати Reels и нескольких фото вы бы повторяли одни '
                                             'и те же шаги. Здесь работа — это список: до 33 строк в бесплатной '
                                             'версии, один ZIP, и неудачные строки не прерывают остальные.'],
                                            ['Смешивать Instagram с другими сетями',
                                             'В том же задании можно добавить видео YouTube, TikTok, Facebook или '
                                             'других поддерживаемых сетей. Авто сохраняет каждый тип файла. Такой '
                                             'смешанный ZIP не даст загрузчик только для Instagram.'],
                                            ['На телефоне и на компьютере',
                                             'В приложении откройте открытую публикацию, нажмите бумажный '
                                             'самолётик или три точки и выберите Скопировать ссылку. На компьютере '
                                             'откройте публикацию на instagram.com и скопируйте адресную строку. '
                                             'Если Instagram просит войти, прежде чем показать её, этот сайт тоже '
                                             'не сможет открыть публикацию: проверьте ссылку в окне инкогнито без '
                                             'аккаунта.'],
                                            ['Реалистичное смешанное задание',
                                             'Например: десять Reels, пять каруселей, несколько Shorts YouTube и '
                                             'два TikTok, всего до 33. Авто сохраняет каждый Reels как MP4, каждый '
                                             'слайд карусели как файл и видео других сетей как видео. Если '
                                             'Instagram замедляет некоторые строки, повторите только их, а не весь '
                                             'список.'],
                                            ['Чего не стоит ждать',
                                             'Сайт не входит в аккаунт, не скачивает Stories или актуальные и не '
                                             'превращает профиль в список всех публикаций. Если Instagram '
                                             'замедляет запросы («Сайт сейчас ограничивает загрузки»), подождите '
                                             'несколько минут и повторите только неудачные строки; не отправляйте '
                                             'всё задание заново, иначе вы также упрётесь в часовой лимит.',
                                             'См. также: <a href="/instagram-downloader/">загрузчик Instagram</a>, '
                                             '<a href="/instagram-reels-downloader/">Reels</a>, <a '
                                             'href="/troubleshooting/">ошибки загрузки</a>.']],
                               'faq': [('Можно ли скачать Stories или актуальные?',
                                        'Нет. Сайт не входит в Instagram, поэтому они пропускаются.'),
                                       ('Почему Instagram не сработал после нескольких Reels?',
                                        'Instagram иногда замедляет адреса центров обработки данных. Подождите '
                                        'несколько минут и повторите только неудачные строки.'),
                                       ('Карусели поддерживаются?',
                                        'Да. Каждый слайд сохраняется отдельным файлом, по порядку.'),
                                       ('Можно ли смешивать ссылки YouTube с Reels?',
                                        'Да. Смешанные задания поддерживаются и всё равно дают один ZIP.')]},
        '/how-to/tiktok/': {'title': 'Скачать много видео с TikTok сразу',
                            'desc': 'Скачайте много открытых видео TikTok сразу, до 33 ссылок и один ZIP. Без '
                                    'водяного знака, если TikTok отдаёт такой файл.',
                            'h1': 'Скачать много видео с TikTok сразу',
                            'lead': 'Этот сайт сохраняет много открытых видео TikTok сразу, до 33 ссылок, в одном '
                                    'ZIP. Файл обычно приходит без водяного знака, если TikTok отдаёт эту версию. '
                                    'YouTube или Instagram могут быть в том же задании. Это не сайт только для '
                                    'TikTok.',
                            'crumb': 'TikTok',
                            'tool': True,
                            'howto': [('Скопируйте каждое открытое видео',
                                       'В приложении нажмите Поделиться, затем Скопировать ссылку. Короткая ссылка '
                                       'vm.tiktok.com тоже подходит.'),
                                      ('Соберите список',
                                       'Вставьте до 33 ссылок в загрузчик TikTok или на главную. Можно добавить и '
                                       'другие сети.'),
                                      ('Скачайте один ZIP',
                                       'Выберите Авто или MP3. Нажмите Скачать и оставьте вкладку открытой, пока '
                                       'браузер не сохранит ZIP.')],
                            'sections': [['Как скопировать открытую ссылку TikTok',
                                          'В приложении откройте открытое видео, нажмите Поделиться, затем '
                                          'Скопировать ссылку. Короткая ссылка vm.tiktok.com из этого меню '
                                          'подходит. На компьютере откройте видео на tiktok.com и скопируйте '
                                          'адресную строку. Если TikTok просит войти перед воспроизведением, этот '
                                          'загрузчик тоже не сможет его открыть.'],
                                         ['Много TikTok — одно нажатие Скачать',
                                          'Откройте <a href="/tiktok-downloader/">загрузчик TikTok</a> или <a '
                                          'href="/">главную</a>, вставьте до 33 ссылок и один раз нажмите Скачать. '
                                          'Сайт только для TikTok заставил бы вас повторять один и тот же шаг для '
                                          'каждого адреса. Здесь работа — это список, и неудачные строки не '
                                          'прерывают остальные.'],
                                         ['Фото, MP3 и смешанные задания',
                                          'Открытые фотослайды сохраняются как изображения, один файл на слайд, '
                                          'если вы оставляете Авто. Аудио (MP3) извлекает звук видео с 192 кбит/с '
                                          'и пропускает фото; см. также <a href="/tiktok-to-mp3/">TikTok в '
                                          'MP3</a>. Вы можете добавить YouTube, Instagram или другие сети в тот же '
                                          'ZIP. Авто сохраняет каждый тип файла.'],
                                         ['Лимиты и ошибки',
                                          'В бесплатной версии: 33 ссылки, видео до 720p и около 10 минут. Premium '
                                          '(28 $ в месяц или 120 $ в год) допускает 100 ссылок, 1080p и около 60 '
                                          'минут, с 500 ссылками в календарный месяц для вошедшего аккаунта. '
                                          'Stories TikTok не поддерживаются. Неудачная строка попадает в '
                                          'failures.txt; остальное завершается. Если видео недоступно без входа, '
                                          'эта строка не удаётся. Повторите только эту ссылку, проверив её в окне '
                                          'инкогнито.'],
                                         ['На телефоне и на компьютере',
                                          'На телефоне используйте Поделиться и Скопировать ссылку. На компьютере '
                                          'скопируйте адрес tiktok.com. Расширение не нужно. Оставьте вкладку '
                                          'открытой, пока браузер не сохранит ZIP; на iPhone смотрите в Файлы.'],
                                         ['Реалистичное смешанное задание',
                                          'Например: пятнадцать TikTok, пять Reels и несколько Shorts, всего до '
                                          '33. Авто сохраняет каждое видео как MP4, а фотослайд как изображения. '
                                          'ZIP приходит в браузер; если TikTok пропускает строку, повторите только '
                                          'её.'],
                                         ['Чего не стоит ждать',
                                          'Этот сайт не только для TikTok и не входит в аккаунт, поэтому не '
                                          'открывает закрытые видео и Stories. Водяной знак отсутствует, когда '
                                          'TikTok отдаёт файл без него; мы не можем обещать это для каждого видео. '
                                          'Скачивайте только то, что вам разрешено сохранять.',
                                          'См. также: <a href="/tiktok-downloader/">загрузчик TikTok</a>, <a '
                                          'href="/tiktok-to-mp3/">TikTok в MP3</a>, <a '
                                          'href="/compare-downloaders/">сравнение загрузчиков</a>, <a '
                                          'href="/troubleshooting/">ошибки загрузки</a>.']],
                            'faq': [('Это сайт только для TikTok?',
                                     'Нет. TikTok — одна из двенадцати описанных сетей, и их можно смешивать в '
                                     'одном задании.'),
                                    ('Водяной знак удаляется?',
                                     'Обычно да, если TikTok отдаёт этот файл без водяного знака. Это не '
                                     'гарантируется для каждого видео.'),
                                    ('Можно ли скачать Stories TikTok?',
                                     'Нет. Сайт не входит в аккаунт, поэтому Stories пропускаются.'),
                                    ('Можно ли сразу сохранить много TikTok как MP3?',
                                     'Да. Выберите Аудио (MP3); звук сохраняется с 192 кбит/с, до 33 ссылок в '
                                     'бесплатной версии.')]},
        '/how-to/facebook/': {'title': 'Скачать много видео с Facebook сразу',
                              'desc': 'Скачайте много открытых видео или фото Facebook сразу. До 33 ссылок, разные '
                                      'сети и один ZIP.',
                              'h1': 'Скачать много видео с Facebook сразу',
                              'lead': 'Этот сайт сохраняет открытые видео и фото Facebook в одном задании: до 33 '
                                      'ссылок и один ZIP. Для каждого видео сохраняется только один файл, в HD, '
                                      'если Facebook его предлагает. Instagram или YouTube могут быть в том же '
                                      'списке. Сайт не входит в аккаунт.',
                              'crumb': 'Facebook',
                              'tool': True,
                              'howto': [('Скопируйте каждую открытую публикацию',
                                         'Откройте открытую публикацию и скопируйте ссылку (Поделиться и '
                                         'Скопировать ссылку или строка: facebook.com либо fb.watch).'),
                                        ('Добавьте до 33 ссылок',
                                         'Вставьте их в загрузчик Facebook или на главную. Можно добавить и другие '
                                         'сети.'),
                                        ('Скачайте один ZIP',
                                         'Оставьте Авто. Нажмите Скачать и оставьте вкладку открытой, пока браузер '
                                         'не сохранит ZIP.')],
                              'sections': [['Как скопировать открытую ссылку Facebook',
                                            'Откройте открытое видео или фото и скопируйте ссылку. Подходят адреса '
                                            'facebook.com и короткие ссылки fb.watch. Проверьте ссылку в окне '
                                            'инкогнито: если Facebook просит войти, этот сайт тоже не сможет её '
                                            'открыть. Публикации только для друзей или в закрытой группе '
                                            'пропускаются.'],
                                           ['Один файл на видео, в одном задании',
                                            'Для каждого открытого видео сохраняется только один файл: лучший, '
                                            'который Facebook предлагает публично, в HD, если он есть. Вы не '
                                            'получаете копии SD и HD одного и того же видео. Открытые фото '
                                            'сохраняются как изображения, если вы оставляете Авто.',
                                            'Откройте <a href="/facebook-downloader/">загрузчик Facebook</a> или '
                                            '<a href="/">главную</a>, вставьте до 33 ссылок и один раз нажмите '
                                            'Скачать.'],
                                           ['Почему список удобен',
                                            'Инструмент одной ссылки заставил бы вас повторять один и тот же шаг '
                                            'для каждой публикации. Здесь вы собираете список один раз, при '
                                            'желании смешиваете сети и получаете один ZIP. Неудачные строки '
                                            'отмечаются; остальное завершается.'],
                                           ['Лимиты и типичные ошибки',
                                            'Действуют лимиты сайта: 33 ссылки и 720p в бесплатной версии, 100 и '
                                            '1080p с Premium, около 10 или 60 минут, около 120 ссылок в час и 500 '
                                            'в месяц для вошедшего аккаунта. Строка Facebook часто не удаётся, '
                                            'потому что публикация только для друзей, в закрытой группе или '
                                            'требует входа. Проверьте это в окне инкогнито, прежде чем повторять.'],
                                           ['На телефоне и на компьютере',
                                            'В приложении используйте Поделиться и Скопировать ссылку. На '
                                            'компьютере скопируйте адресную строку. Не устанавливайте расширение. '
                                            'Оставьте вкладку открытой, пока ZIP не сохранится.'],
                                           ['Реалистичное смешанное задание',
                                            'Например: восемь открытых видео Facebook, несколько фото, несколько '
                                            'Reels и два видео YouTube. Авто оставляет каждое видео как один MP4 '
                                            '(лучший открытый файл) и фото как изображения, в одном ZIP.'],
                                           ['Чего не стоит ждать',
                                            'Сайт не входит в Facebook, не открывает публикации только для друзей '
                                            'или групп и не выдаёт файлы SD и HD одного видео. Закрытые профили '
                                            'пропускаются. Скачивайте только то, что вам разрешено сохранять.'],
                                           ['Если строка не удалась, и что в ZIP',
                                            'Если публикация открытая, но всё равно не удалась, подождите '
                                            'несколько минут и повторите только этот адрес; остальное может уже '
                                            'быть в первом ZIP. failures.txt перечисляет адреса, которые не '
                                            'сработали.',
                                            'В ZIP — один MP4 на каждое открытое видео (лучший файл, HD если есть) '
                                            'и одно изображение на каждое открытое фото. Второй, худшей копии, '
                                            'комментариев и профиля человека нет.',
                                            'См. также: <a href="/facebook-downloader/">загрузчик Facebook</a>, <a '
                                            'href="/facebook-photo-downloader/">фото Facebook</a>, <a '
                                            'href="/troubleshooting/">ошибки загрузки</a>, <a '
                                            'href="/limits/">лимиты</a>.']],
                              'faq': [('Я получу SD и HD вместе?',
                                       'Нет. Сохраняется только лучший открытый файл, в HD, если Facebook его '
                                       'предлагает.'),
                                      ('Можно ли скачать закрытое видео?', 'Нет. Сайт не входит в Facebook.'),
                                      ('Можно ли смешивать ссылки Instagram или YouTube?',
                                       'Да. Смешанные задания поддерживаются и всё равно дают один ZIP.'),
                                      ('А фото Facebook?',
                                       'Открытые фотопубликации сохраняются как изображения, если вы оставляете '
                                       'Авто.')]},
        '/how-to/x/': {'title': 'Скачать много видео с X сразу',
                       'desc': 'Скачайте много открытых видео и изображений X (Twitter) сразу. До 33 ссылок, '
                               'разные сети и один ZIP.',
                       'h1': 'Скачать много видео с X сразу',
                       'lead': 'Этот сайт сохраняет открытые видео и изображения X (Twitter) в одном задании: до '
                               '33 ссылок и один ZIP. Подходят адреса x.com и twitter.com. TikTok или YouTube '
                               'могут быть в том же списке. Сайт не входит в аккаунт.',
                       'crumb': 'X',
                       'tool': True,
                       'howto': [('Скопируйте каждую открытую запись',
                                  'В приложении нажмите Поделиться, затем Скопировать ссылку, либо скопируйте '
                                  'адрес x.com или twitter.com.'),
                                 ('Соберите список',
                                  'Вставьте до 33 ссылок в загрузчик X или на главную. Можно добавить и другие '
                                  'сети.'),
                                 ('Скачайте один ZIP',
                                  'Оставьте Авто. Нажмите Скачать и оставьте вкладку открытой, пока браузер не '
                                  'сохранит ZIP.')],
                       'sections': [['Как скопировать открытую запись',
                                     'В приложении X откройте открытую запись, нажмите Поделиться, затем '
                                     'Скопировать ссылку. На компьютере скопируйте адрес записи на x.com или '
                                     'twitter.com. Оба домена подходят. Если браузер без входа не открывает '
                                     'запись, этот загрузчик тоже не сможет.'],
                                    ['Список записей, один ZIP',
                                     'Откройте <a href="/twitter-downloader/">загрузчик X</a> или <a '
                                     'href="/">главную</a>, добавьте до 33 ссылок и один раз нажмите Скачать. Если '
                                     'в записи несколько изображений, каждое сохраняется отдельным файлом. Цепочка '
                                     'или профиль целиком не обходятся: скопируйте каждую нужную запись.'],
                                    ['Смешение сетей и лимиты',
                                     'Вы можете добавить TikTok, YouTube или другие сети в то же задание. '
                                     'Действуют лимиты сайта (33 или 100 ссылок, 720p или 1080p, около 10 или 60 '
                                     'минут, 500 в месяц при входе). Авто оставляет видео как MP4, а фото как '
                                     'изображения. Аудио (MP3) пропускает фото.'],
                                    ['На телефоне и на компьютере',
                                     'На телефоне используйте Поделиться и Скопировать ссылку. На компьютере '
                                     'скопируйте адресную строку. Расширение не нужно. Оставьте вкладку открытой, '
                                     'пока ZIP не сохранится; на iPhone смотрите в Файлы.'],
                                    ['Реалистичное смешанное задание',
                                     'Например: десять записей X с видео или фото, несколько TikTok и два видео '
                                     'YouTube. Авто сохраняет каждый файл в подходящем формате, в одном ZIP.'],
                                    ['Чего не стоит ждать',
                                     'Сайт не входит в аккаунт, не открывает защищённые профили и не скачивает '
                                     'профиль или всю цепочку по одной ссылке. Скачивайте только то, что вам '
                                     'разрешено сохранять.'],
                                    ['Если строка не удалась, и что в ZIP',
                                     'Строка X часто не удаётся, потому что запись из защищённого аккаунта, '
                                     'удалена или требует входа. Проверьте это в окне инкогнито. failures.txt '
                                     'перечисляет адреса, которые не сработали. В ZIP — открытые видео и '
                                     'изображения, без комментариев и без профиля.',
                                     'См. также: <a href="/twitter-downloader/">загрузчик X</a>, <a '
                                     'href="/twitter-photo-downloader/">фото X</a>, <a '
                                     'href="/troubleshooting/">ошибки загрузки</a>.']],
                       'faq': [('Подходят ли ссылки x.com и twitter.com?',
                                'Да. Обе ведут на одну и ту же открытую запись и принимаются.'),
                               ('Можно ли скачать из защищённого аккаунта?',
                                'Нет. Сайт не входит в аккаунт, поэтому сохраняются только записи, которые '
                                'открываются без него.'),
                               ('Можно ли смешивать TikTok или YouTube в одном ZIP?',
                                'Да. Смешанные задания поддерживаются и всё равно дают один ZIP.'),
                               ('Если в записи несколько изображений?',
                                'Каждое открытое изображение сохраняется отдельным файлом в ZIP.')]},
        '/how-to/pinterest/': {'title': 'Скачать много пинов Pinterest сразу',
                               'desc': 'Скачайте много открытых пинов Pinterest сразу: фото, карусели или видео, '
                                       'до 33 ссылок, разные сети, один ZIP.',
                               'h1': 'Скачать много пинов Pinterest сразу',
                               'lead': 'Этот сайт сохраняет открытые пины Pinterest в одном задании: изображение, '
                                       'слайды карусели или видео, до 33 ссылок и один ZIP. Ссылка на доску или '
                                       'профиль не скачивает все пины. Flickr или Imgur могут быть в том же '
                                       'списке.',
                               'crumb': 'Pinterest',
                               'tool': True,
                               'howto': [('Скопируйте ссылку каждого пина',
                                          'Откройте открытый пин и скопируйте его адрес, а не ссылку доски или '
                                          'профиля.'),
                                         ('Добавьте до 33 ссылок',
                                          'Вставьте их в загрузчик Pinterest или на главную. Можно добавить и '
                                          'другие сети.'),
                                         ('Скачайте один ZIP',
                                          'Оставьте Авто. Нажмите Скачать и оставьте вкладку открытой, пока '
                                          'браузер не сохранит ZIP.')],
                               'sections': [['Как скопировать открытый пин',
                                             'Откройте пин и скопируйте ссылку этой страницы. Доска, профиль или '
                                             'поиск не обходятся: скопируйте каждый нужный пин, до 33 в бесплатной '
                                             'версии. Если Pinterest просит войти, чтобы показать пин, этот сайт '
                                             'тоже его не откроет.'],
                                            ['Много пинов в одном задании',
                                             'Откройте <a href="/pinterest-downloader/">загрузчик Pinterest</a> '
                                             'или <a href="/">главную</a>, вставьте список и один раз нажмите '
                                             'Скачать. Фотопин сохраняется как изображение, карусель — как один '
                                             'файл на слайд, а видеопин — как MP4, если вы оставляете Авто.'],
                                            ['Лимиты и права',
                                             'Действуют лимиты сайта. Открытый пин по-прежнему принадлежит автору: '
                                             '«открытый» — не разрешение заново публиковать. Скачивайте только то, '
                                             'что вам разрешено сохранять. См. также <a '
                                             'href="/terms/">условия</a>.'],
                                            ['На телефоне и на компьютере',
                                             'В приложении откройте пин и используйте Поделиться или скопируйте '
                                             'ссылку. На компьютере скопируйте адресную строку pinterest.com. '
                                             'Оставьте вкладку открытой, пока ZIP не сохранится.'],
                                            ['Реалистичное смешанное задание',
                                             'Например: двенадцать фотопинов, несколько видеопинов, три фото '
                                             'Flickr и два изображения Imgur. Авто оставляет каждый файл в своём '
                                             'типе, в одном ZIP.'],
                                            ['Чего не стоит ждать',
                                             'Сайт не входит в аккаунт, не скачивает целую доску по одной ссылке и '
                                             'не даёт вам прав использования, которых у вас ещё нет.'],
                                            ['Если строка не удалась, и что в ZIP',
                                             'Пин часто пропускается, потому что он закрытый, удалён или ссылка '
                                             'вела на доску, а не на пин. Разбейте доску на ссылку на каждый пин. '
                                             'failures.txt перечисляет то, что не сработало. В ZIP — файлы '
                                             'открытых пинов, а не вся доска.',
                                             'См. также: <a href="/pinterest-downloader/">загрузчик Pinterest</a>, '
                                             '<a href="/pinterest-video-downloader/">видео Pinterest</a>, <a '
                                             'href="/troubleshooting/">ошибки загрузки</a>.']],
                               'faq': [('Можно ли скачать целую доску одной ссылкой?',
                                        'Нет. Добавьте ссылку каждого открытого пина, до 33 в бесплатной версии.'),
                                       ('Видеопины поддерживаются?',
                                        'Да. Они сохраняются как MP4, если вы оставляете Авто, или как MP3, если '
                                        'выбираете Аудио.'),
                                       ('Можно ли смешивать ссылки Flickr или Imgur?',
                                        'Да. Оставьте Авто, чтобы фото оставались изображениями, а видео — MP4.'),
                                       ('Почему пин пропущен?',
                                        'Он может быть закрытым или удалённым, либо ссылка вела на доску. '
                                        'Прочитайте эту строку и failures.txt.')]},
        '/how-to/reddit/': {'title': 'Скачать много видео с Reddit сразу',
                            'desc': 'Скачайте много открытых видео, изображений и галерей Reddit сразу, без входа, '
                                    'до 33 ссылок и один ZIP.',
                            'h1': 'Скачать много видео с Reddit сразу',
                            'lead': 'Этот сайт сохраняет открытые видео, изображения и галереи Reddit в одном '
                                    'задании, без входа: до 33 ссылок и один ZIP. У текстовых публикаций нет '
                                    'файла. YouTube или Imgur могут быть в том же списке.',
                            'crumb': 'Reddit',
                            'tool': True,
                            'howto': [('Скопируйте каждую открытую публикацию',
                                       'Откройте открытую публикацию и скопируйте адрес reddit.com (или короткую '
                                       'ссылку, которую показывает Reddit).'),
                                      ('Соберите список',
                                       'Вставьте до 33 ссылок в загрузчик Reddit или на главную. Можно добавить и '
                                       'другие сети.'),
                                      ('Скачайте один ZIP',
                                       'Оставьте Авто. Нажмите Скачать и оставьте вкладку открытой, пока браузер '
                                       'не сохранит ZIP.')],
                            'sections': [['Как скопировать открытую публикацию',
                                          'Откройте публикацию и скопируйте ссылку. Подходят адреса reddit.com и, '
                                          'если они ведут на открытую публикацию, видеоссылки v.redd.it. '
                                          'Сообщество или главная — не файл: скопируйте каждую нужную публикацию. '
                                          'Аккаунт Reddit не нужен.'],
                                         ['Видео, галереи и один список',
                                          'Откройте <a href="/reddit-downloader/">загрузчик Reddit</a> или <a '
                                          'href="/">главную</a>, вставьте до 33 ссылок и один раз нажмите Скачать. '
                                          'Видео сохраняется как MP4, изображение как фото, а галерея как один '
                                          'файл на элемент, если вы оставляете Авто. Текстовая публикация не даёт '
                                          'файла, и эта строка попадает в failures.txt.'],
                                         ['Лимиты и ошибки',
                                          'Действуют лимиты сайта. Строка часто не удаётся, потому что публикация '
                                          'из закрытого сообщества, удалена, только текст или Reddit просит войти. '
                                          'Проверьте это в окне инкогнито. Остальное задание завершается.'],
                                         ['На телефоне и на компьютере',
                                          'В приложении используйте Поделиться и Скопировать ссылку. На компьютере '
                                          'скопируйте адресную строку. Оставьте вкладку открытой, пока ZIP не '
                                          'сохранится.'],
                                         ['Реалистичное смешанное задание',
                                          'Например: десять видео Reddit, две галереи, несколько видео YouTube и '
                                          'три изображения Imgur. Авто сохраняет каждый тип, в одном ZIP.'],
                                         ['Чего не стоит ждать',
                                          'Сайт не входит в Reddit, не обходит целое сообщество и не сохраняет '
                                          'комментарии. Скачивайте только то, что вам разрешено сохранять.'],
                                         ['Если строка не удалась, и что в ZIP',
                                          'Повторите только адреса из failures.txt. В ZIP — открытые видео, '
                                          'изображения и слайды галерей, без ветки комментариев.',
                                          'См. также: <a href="/reddit-downloader/">загрузчик Reddit</a>, <a '
                                          'href="/reddit-image-downloader/">изображения Reddit</a>, <a '
                                          'href="/troubleshooting/">ошибки загрузки</a>.']],
                            'faq': [('Нужен ли аккаунт Reddit?',
                                     'Нет. Сохраняются только публикации, которые открываются без входа.'),
                                    ('Что с публикацией-галереей?',
                                     'Каждое изображение или видео открытой галереи сохраняется отдельным файлом.'),
                                    ('Можно ли смешивать ссылки YouTube или Imgur?',
                                     'Да. Оставьте Авто, чтобы каждый тип файла оставался верным, в одном ZIP.'),
                                    ('А если публикация только текст?',
                                     'Тогда сохранять нечего. Эта строка попадает в failures.txt, остальное '
                                     'завершается.')]},
        '/how-to/vimeo/': {'title': 'Скачать много видео с Vimeo сразу',
                           'desc': 'Скачайте много открытых видео Vimeo сразу в MP4 или MP3. До 33 ссылок, разные '
                                   'сети и один ZIP.',
                           'h1': 'Скачать много видео с Vimeo сразу',
                           'lead': 'Этот сайт сохраняет открытые видео Vimeo в одном задании, в MP4 или MP3: до 33 '
                                   'ссылок и один ZIP. Закрытые или защищённые паролем видео пропускаются, потому '
                                   'что сайт не входит в аккаунт. YouTube может быть в том же списке.',
                           'crumb': 'Vimeo',
                           'tool': True,
                           'howto': [('Скопируйте каждую открытую ссылку Vimeo',
                                      'Откройте открытое видео и скопируйте адрес vimeo.com.'),
                                     ('Добавьте до 33 ссылок',
                                      'Вставьте их в загрузчик Vimeo или на главную. Можно добавить и другие '
                                      'сети.'),
                                     ('Скачайте один ZIP',
                                      'Выберите Авто, MP4 или MP3. Нажмите Скачать и оставьте вкладку открытой.')],
                           'sections': [['Как скопировать открытую ссылку Vimeo',
                                         'Откройте видео на vimeo.com и скопируйте адресную строку. Если Vimeo '
                                         'просит вход или пароль, этот сайт не сможет открыть видео. Канал или '
                                         'шоурил не обходится: скопируйте каждое нужное видео.'],
                                        ['Список видео Vimeo и смешанные списки',
                                         'Откройте <a href="/vimeo-downloader/">загрузчик Vimeo</a> или <a '
                                         'href="/">главную</a>, вставьте до 33 ссылок и один раз нажмите Скачать. '
                                         'Авто или Видео (MP4) сохраняет изображение; Аудио (MP3) оставляет только '
                                         'звук с 192 кбит/с. Вы можете добавить YouTube или другие сети в тот же '
                                         'ZIP. Сайт не экспортирует кадр из видео Vimeo.'],
                                        ['Лимиты',
                                         'Действуют лимиты сайта: 33 или 100 ссылок, 720p или 1080p, около 10 или '
                                         '60 минут, 500 в месяц при входе. Качество — это качество открытого '
                                         'файла, который Vimeo предлагает без входа. Premium не придумывает '
                                         'разрешение, которое эта страница не показывает.'],
                                        ['На телефоне и на компьютере',
                                         'Скопируйте ссылку открытого видео и вставьте её сюда. Расширение не '
                                         'нужно. Оставьте вкладку открытой, пока браузер не сохранит ZIP.'],
                                        ['Реалистичное смешанное задание',
                                         'Например: шесть открытых видео Vimeo и несколько ссылок YouTube в одной '
                                         'папке. Авто сохраняет оба как MP4 в одном ZIP.'],
                                        ['Чего не стоит ждать',
                                         'Сайт не открывает закрытые или защищённые паролем видео и не входит в '
                                         'Vimeo. Скачивайте только то, что вам разрешено сохранять.'],
                                        ['Если строка не удалась, и что в ZIP',
                                         'Строка Vimeo часто не удаётся, потому что видео закрытое, с паролем или '
                                         'удалено. failures.txt перечисляет эти адреса. В ZIP — открытые файлы MP4 '
                                         '(или MP3), без комментариев и без страницы канала.',
                                         'См. также: <a href="/vimeo-downloader/">загрузчик Vimeo</a>, <a '
                                         'href="/vimeo-to-mp3/">Vimeo в MP3</a>, <a '
                                         'href="/troubleshooting/">ошибки загрузки</a>.']],
                           'faq': [('Можно ли скачать закрытое или защищённое паролем видео Vimeo?',
                                    'Нет. Сайт не входит в аккаунт и не спрашивает пароли.'),
                                   ('Можно ли смешивать ссылки YouTube?',
                                    'Да. Смешанные задания поддерживаются и всё равно дают один ZIP.'),
                                   ('Есть ли экспорт кадра?',
                                    'Нет. Сайт сохраняет видео как MP4 или только звук как MP3.'),
                                   ('Какое качество я получу?',
                                    'Качество открытого файла, который Vimeo предлагает без входа, до 720p в '
                                    'бесплатной версии или 1080p с Premium.')]},
        '/how-to/dailymotion/': {'title': 'Скачать много видео с Dailymotion сразу',
                                 'desc': 'Скачайте много открытых видео Dailymotion сразу. До 33 ссылок и один '
                                         'ZIP. Без входа часто только 288p.',
                                 'h1': 'Скачать много видео с Dailymotion сразу',
                                 'lead': 'Этот сайт сохраняет открытые видео Dailymotion в одном задании: до 33 '
                                         'ссылок и один ZIP. Без входа открытый файл часто только 288p. Premium не '
                                         'повышает это исходное качество. YouTube может быть в том же задании, '
                                         'если рядом с этими роликами нужны более чёткие файлы.',
                                 'crumb': 'Dailymotion',
                                 'tool': True,
                                 'howto': [('Скопируйте каждую открытую ссылку',
                                            'Откройте открытое видео и скопируйте адрес dailymotion.com или '
                                            'короткую ссылку dai.ly.'),
                                           ('Соберите список',
                                            'Вставьте до 33 ссылок в загрузчик Dailymotion или на главную. Можно '
                                            'добавить и другие сети.'),
                                           ('Скачайте один ZIP',
                                            'Нажмите Скачать и оставьте вкладку открытой, пока браузер не сохранит '
                                            'ZIP.')],
                                 'sections': [['Как скопировать открытую ссылку Dailymotion',
                                               'Откройте видео и скопируйте адресную строку. Короткие ссылки '
                                               'dai.ly тоже подходят, если ведут на открытое видео. Если '
                                               'Dailymotion просит войти, этот сайт тоже не сможет открыть видео.'],
                                              ['Пакетная загрузка с честным замечанием о качестве',
                                               'Откройте <a href="/dailymotion-downloader/">загрузчик '
                                               'Dailymotion</a> или <a href="/">главную</a>, вставьте список и '
                                               'один раз нажмите Скачать. Открытый файл без входа в Dailymotion '
                                               'часто только 288p. Это ограничение этой сети, а не отсутствующий '
                                               'переключатель Premium. Если нужна большая чёткость, добавьте в тот '
                                               'же ZIP ссылки YouTube или других сетей в 720p или 1080p; эти файлы '
                                               'не сделают ролик Dailymotion чётче.'],
                                              ['Лимиты и ошибки',
                                               'Действуют лимиты сайта по числу ссылок и длительности. Строка '
                                               'часто не удаётся, потому что видео удалено, закрыто или '
                                               'Dailymotion замедляет запрос. Повторите только этот адрес. '
                                               'Остальное завершается.'],
                                              ['На телефоне и на компьютере',
                                               'Скопируйте открытую ссылку и вставьте её сюда. Расширение не '
                                               'нужно. Оставьте вкладку открытой, пока ZIP не сохранится.'],
                                              ['Реалистичное смешанное задание',
                                               'Например: пять роликов Dailymotion, которые вы принимаете в 288p, '
                                               'и десять видео YouTube в 720p, в одном ZIP, чтобы не повторять '
                                               'каждую загрузку по отдельности.'],
                                              ['Чего не стоит ждать',
                                               'Сайт не входит в Dailymotion и не превращает файл 288p в 720p или '
                                               '1080p. Premium не придумывает исходное качество, которое эта сеть '
                                               'не предлагает публично.'],
                                              ['Когда лучше обойтись без Dailymotion',
                                               'Если нужен чёткий файл, а Dailymotion без входа даёт только 288p, '
                                               'используйте другой открытый источник того же содержимого, если он '
                                               'есть, либо примите это разрешение. Смешение сетей в задании не '
                                               'меняет файл Dailymotion: оно лишь добавляет другие ссылки в тот же '
                                               'ZIP.'],
                                              ['Если строка не удалась, и что в ZIP',
                                               'failures.txt перечисляет адреса, которые не сработали. В ZIP — '
                                               'открытые файлы MP4 (часто в 288p) завершённых строк.',
                                               'См. также: <a href="/dailymotion-downloader/">загрузчик '
                                               'Dailymotion</a>, <a href="/limits/">лимиты</a>, <a '
                                               'href="/troubleshooting/">ошибки загрузки</a>.']],
                                 'faq': [('Почему файл 288p?',
                                          'Без входа в Dailymotion открытый файл часто 288p. Это ограничение этой '
                                          'сети.'),
                                         ('Исправляет ли Premium качество Dailymotion?',
                                          'Нет. Premium не придумывает более чёткое разрешение, если Dailymotion '
                                          'не предлагает его публично.'),
                                         ('Можно ли смешивать ссылки YouTube ради качества?',
                                          'Да, в том же ZIP. Видео YouTube могут прийти в 720p или 1080p; это не '
                                          'улучшает файл Dailymotion.'),
                                         ('Поддерживаются ли короткие ссылки dai.ly?',
                                          'Да, если они ведут на открытое видео.')]},
        '/how-to/imgur/': {'title': 'Скачать много изображений Imgur сразу',
                           'desc': 'Скачайте много открытых изображений и альбомов Imgur сразу: один файл на '
                                   'изображение, до 33 ссылок и один ZIP.',
                           'h1': 'Скачать много изображений Imgur сразу',
                           'lead': 'Этот сайт сохраняет открытые изображения Imgur в одном задании: до 33 ссылок и '
                                   'один ZIP. В открытом альбоме каждое изображение сохраняется отдельным файлом. '
                                   'Аккаунт Imgur не нужен. Flickr или Reddit могут быть в том же списке.',
                           'crumb': 'Imgur',
                           'tool': True,
                           'howto': [('Скопируйте каждую открытую ссылку',
                                      'Скопируйте адрес изображения или открытого альбома на imgur.com.'),
                                     ('Соберите список',
                                      'Вставьте до 33 ссылок в загрузчик Imgur или на главную. Можно добавить и '
                                      'другие сети.'),
                                     ('Скачайте один ZIP',
                                      'Оставьте Авто. Нажмите Скачать и оставьте вкладку открытой, пока браузер не '
                                      'сохранит ZIP.')],
                           'sections': [['Как скопировать открытую ссылку Imgur',
                                         'Откройте изображение или открытый альбом и скопируйте адрес. Подходят '
                                         'одиночные изображения и альбомы. В альбоме сохраняется каждый открытый '
                                         'файл (один на изображение), если сумма файлов в задании не превышает '
                                         'лимиты сайта. Аккаунт не нужен.'],
                                        ['Много изображений в одном задании',
                                         'Откройте <a href="/imgur-downloader/">загрузчик Imgur</a> или <a '
                                         'href="/">главную</a>, вставьте список и один раз нажмите Скачать. Авто '
                                         'оставляет изображения как изображения. Видео, если они есть в альбоме, '
                                         'сохраняются как MP4. Вы можете добавить Flickr, Reddit или другие '
                                         'фотостраницы в тот же ZIP.'],
                                        ['Лимиты и типичные ошибки',
                                         'Действуют лимиты сайта. Если Imgur замедляет запрос, подождите несколько '
                                         'минут и повторите только неудачные адреса; остальное может уже быть в '
                                         'первом ZIP. Закрытый или удалённый альбом пропускается.'],
                                        ['На телефоне и на компьютере',
                                         'Скопируйте ссылку открытой страницы и вставьте её сюда. Расширение не '
                                         'нужно. Оставьте вкладку открытой, пока ZIP не сохранится.'],
                                        ['Реалистичное смешанное задание',
                                         'Например: три альбома Imgur, несколько одиночных изображений, фото '
                                         'Flickr и галереи Reddit. Авто оставляет каждую сеть в своём формате, в '
                                         'одном ZIP.'],
                                        ['Чего не стоит ждать',
                                         'Сайт не входит в Imgur и не открывает закрытые альбомы. Сохранение '
                                         'открытого изображения не даёт вам права заново его публиковать. '
                                         'Скачивайте только то, что вам разрешено сохранять.'],
                                        ['Если строка не удалась, и что в ZIP',
                                         'failures.txt перечисляет адреса, которые не сработали. В ZIP — один файл '
                                         'на каждое открытое изображение (и на каждое открытое видео, если есть). '
                                         'Комментарии и страница профиля не включены.',
                                         'См. также: <a href="/imgur-downloader/">загрузчик Imgur</a>, <a '
                                         'href="/troubleshooting/">ошибки загрузки</a>, <a '
                                         'href="/limits/">лимиты</a>.']],
                           'faq': [('Что со ссылкой на альбом?',
                                    'Каждое открытое изображение альбома сохраняется отдельным файлом в ZIP.'),
                                   ('Нужен ли аккаунт Imgur?',
                                    'Нет. Сохраняются только изображения и альбомы, которые открываются без '
                                    'входа.'),
                                   ('Что делать, если Imgur замедляет запросы?',
                                    'Подождите несколько минут и повторите только адреса из failures.txt.'),
                                   ('Можно ли смешивать Flickr или Reddit?',
                                    'Да. Оставьте Авто, чтобы фото оставались изображениями, в одном ZIP.')]},
        '/how-to/flickr/': {'title': 'Скачать много фото с Flickr сразу',
                            'desc': 'Скачайте много открытых фото Flickr сразу. До 33 ссылок, разные сети и один '
                                    'ZIP. Короткие ссылки flic.kr подходят.',
                            'h1': 'Скачать много фото с Flickr сразу',
                            'lead': 'Этот сайт сохраняет открытые фото Flickr в одном задании: до 33 ссылок и один '
                                    'ZIP. Подходят короткие адреса flic.kr. Ссылка на фотопоток или альбом не '
                                    'скачивает все фото. Сохраняется размер, который Flickr показывает посетителю '
                                    'без входа.',
                            'crumb': 'Flickr',
                            'tool': True,
                            'howto': [('Скопируйте ссылку каждого открытого фото',
                                       'Откройте открытое фото и скопируйте адрес flickr.com или flic.kr, а не '
                                       'фотопоток или альбом.'),
                                      ('Добавьте до 33 ссылок',
                                       'Вставьте их в загрузчик Flickr или на главную. Можно добавить и другие '
                                       'сети.'),
                                      ('Скачайте один ZIP',
                                       'Оставьте Авто. Нажмите Скачать и оставьте вкладку открытой, пока браузер '
                                       'не сохранит ZIP.')],
                            'sections': [['Как скопировать открытую ссылку Flickr',
                                          'Откройте страницу фото и скопируйте ссылку. Адреса flickr.com и '
                                          'короткие ссылки flic.kr подходят, если ведут на открытое фото. '
                                          'Фотопоток, альбом или профиль не обходятся: скопируйте каждое нужное '
                                          'фото, до 33 в бесплатной версии.'],
                                         ['Много фото в одном задании',
                                          'Откройте <a href="/flickr-downloader/">загрузчик Flickr</a> или <a '
                                          'href="/">главную</a>, вставьте список и один раз нажмите Скачать. Авто '
                                          'сохраняет каждое открытое фото как изображение. Размер — тот, который '
                                          'Flickr предлагает посетителю без входа; сайт не запрашивает более '
                                          'крупный файл, видимый только после входа. Imgur или Pinterest могут '
                                          'быть в том же ZIP.'],
                                         ['Лицензия и лимиты',
                                          '«Открытое» не означает, что вы можете заново публиковать фото. Лицензия '
                                          'указана на странице Flickr, и ответственность остаётся на вас. '
                                          'Действуют лимиты сайта. Скачивайте только то, что вам разрешено '
                                          'сохранять, и проверьте условия Flickr и этого сайта.'],
                                         ['На телефоне и на компьютере',
                                          'Скопируйте ссылку открытого фото и вставьте её сюда. Расширение не '
                                          'нужно. Оставьте вкладку открытой, пока ZIP не сохранится.'],
                                         ['Реалистичное смешанное задание',
                                          'Например: пятнадцать открытых фото Flickr, несколько изображений Imgur '
                                          'и три пина Pinterest. Авто оставляет каждое как изображение, в одном '
                                          'ZIP.'],
                                         ['Чего не стоит ждать',
                                          'Сайт не входит в Flickr, не скачивает фотопоток по одной ссылке и не '
                                          'даёт вам прав использования, которых у вас ещё нет.'],
                                         ['Если строка не удалась, и что в ZIP',
                                          'Фото часто пропускается, потому что оно закрытое, с ограничениями или '
                                          'ссылка вела на альбом, а не на фото. failures.txt перечисляет эти '
                                          'адреса. В ZIP — открытые изображения, без альбома и без страницы '
                                          'профиля.',
                                          'См. также: <a href="/flickr-downloader/">загрузчик Flickr</a>, <a '
                                          'href="/troubleshooting/">ошибки загрузки</a>, <a '
                                          'href="/terms/">условия</a>.']],
                            'faq': [('Можно ли скачать целый альбом одной ссылкой?',
                                     'Нет. Добавьте ссылку каждого открытого фото. Фотопоток или альбом не '
                                     'обходятся.'),
                                    ('Подходят ли короткие ссылки flic.kr?',
                                     'Да, если они ведут на открытое фото.'),
                                    ('Какой размер сохраняется?',
                                     'Тот, который Flickr предлагает посетителю без входа.'),
                                    ('Можно ли заново публиковать фото?',
                                     'Не обязательно. Открытое не значит, что у вас есть права. Проверьте лицензию '
                                     'на Flickr.')]},
        '/how-to/wikimedia/': {'title': 'Скачать несколько файлов Wikimedia сразу',
                               'desc': 'Скачайте текущую версию нескольких открытых файлов Wikimedia сразу: до 33 '
                                       'ссылок и один ZIP. Без старых правок.',
                               'h1': 'Скачать несколько файлов Wikimedia сразу',
                               'lead': 'Этот сайт сохраняет текущую версию открытых файлов Wikimedia Commons в '
                                       'одном задании: до 33 ссылок и один ZIP. Сохраняются только страницы '
                                       'файлов, не статьи, категории или архивы. Старые правки не включаются. '
                                       'Ответственность за лицензию остаётся на вас.',
                               'crumb': 'Wikimedia',
                               'tool': True,
                               'howto': [('Скопируйте ссылку каждой страницы файла',
                                          'Откройте страницу файла на Wikimedia Commons (File:…), а не статью и не '
                                          '/archive/.'),
                                         ('Соберите список',
                                          'Вставьте до 33 ссылок в загрузчик Wikimedia или на главную. Можно '
                                          'добавить и другие сети.'),
                                         ('Скачайте один ZIP',
                                          'Нажмите Скачать и оставьте вкладку открытой, пока браузер не сохранит '
                                          'ZIP.')],
                               'sections': [['Как скопировать ссылку файла Wikimedia',
                                             'Откройте страницу файла (в URL обычно есть File: или Файл:) и '
                                             'скопируйте этот адрес. Статья Википедии, категория или ссылка на '
                                             '/archive/ — не файл для сохранения. Сохраняется только текущая '
                                             'версия, а не старые правки файла.'],
                                            ['Много файлов в одном задании',
                                             'Откройте <a href="/wikimedia-downloader/">загрузчик Wikimedia</a> '
                                             'или <a href="/">главную</a>, вставьте список и один раз нажмите '
                                             'Скачать. Авто сохраняет тип текущего файла: изображение, звук или '
                                             'видео. Вы можете добавить Flickr или Imgur в тот же ZIP, если '
                                             'собираете файлы из нескольких открытых источников.'],
                                            ['Лицензия и ответственность',
                                             'Многие файлы Wikimedia распространяются по свободным лицензиям, но '
                                             'условия не у всех одинаковы, и у некоторых файлов есть ограничения. '
                                             'Сайт не проверяет лицензию за вас. Читать условия на странице файла '
                                             'перед использованием — ваша ответственность. См. также <a '
                                             'href="/terms/">условия</a>.'],
                                            ['Лимиты',
                                             'Действуют лимиты сайта: 33 или 100 ссылок, размер и длительность, '
                                             '500 в месяц при входе. Строка часто не удаётся, потому что ссылка '
                                             'вела на статью или категорию, а не на страницу файла.'],
                                            ['На телефоне и на компьютере',
                                             'Скопируйте ссылку страницы файла и вставьте её сюда. Расширение не '
                                             'нужно. Оставьте вкладку открытой, пока ZIP не сохранится.'],
                                            ['Реалистичное смешанное задание',
                                             'Например: десять текущих файлов Wikimedia, несколько фото Flickr и '
                                             'два изображения Imgur, в одном ZIP, чтобы собрать их перед проверкой '
                                             'лицензий.'],
                                            ['Чего не стоит ждать',
                                             'Сайт не сохраняет статьи Википедии, не обходит категории, не выдаёт '
                                             'старые правки и не заменяет вашу проверку лицензии.'],
                                            ['Если строка не удалась, и что в ZIP',
                                             'failures.txt перечисляет адреса, которые не сработали. В ZIP — '
                                             'только текущая версия каждого открытого файла, без истории правок.',
                                             'См. также: <a href="/wikimedia-downloader/">загрузчик Wikimedia</a>, '
                                             '<a href="/troubleshooting/">ошибки загрузки</a>, <a '
                                             'href="/limits/">лимиты</a>.']],
                               'faq': [('Сохраняются ли старые правки?',
                                        'Нет. Сохраняется только текущая версия файла.'),
                                       ('Можно ли скачать статью Википедии или категорию?',
                                        'Нет. Скопируйте ссылку страницы файла, а не статьи, категории или '
                                        'архива.'),
                                       ('Сайт проверяет лицензию за меня?',
                                        'Нет. Читать условия на каждой странице файла — ваша ответственность.'),
                                       ('Можно ли смешивать ссылки Flickr или Imgur?',
                                        'Да. Оставьте Авто, чтобы каждый тип файла оставался верным, в одном '
                                        'ZIP.')]}},
 'hi': {'/how-to/youtube/': {'title': 'YouTube के कई वीडियो एक साथ कैसे डाउनलोड करें',
                             'desc': 'कई सार्वजनिक YouTube वीडियो या Shorts एक साथ डाउनलोड करें। 33 लिंक तक '
                                     'चिपकाएँ, अन्य नेटवर्क मिलाएँ, एक ZIP सहेजें।',
                             'h1': 'YouTube के कई वीडियो एक साथ कैसे डाउनलोड करें',
                             'lead': 'यह पेज YouTube का बल्क डाउनलोडर है: सार्वजनिक वीडियो या Shorts की सूची '
                                     'चिपकाएँ, मुफ़्त पेज पर 33 तक, और एक ZIP सहेजें। उसी सूची में अन्य नेटवर्क भी '
                                     'आ सकते हैं। ऊपर वही टूल है।',
                             'crumb': 'YouTube',
                             'tool': True,
                             'howto': [('हर वीडियो की लिंक कॉपी करें',
                                        'शेयर फिर लिंक कॉपी करें। youtu.be, watch और Shorts पते यहाँ एक जैसे हैं।'),
                                       ('सूची बनाएँ',
                                        '“लिंक जोड़ें” दबाएँ या एक फ़ील्ड में कई पते चिपकाएँ, 33 तक। प्लेलिस्ट की '
                                        'लिंक पूरी प्लेलिस्ट नहीं घूमती।'),
                                       ('प्रारूप चुनें और डाउनलोड करें',
                                        'ऑटो या MP4 वीडियो रखता है; MP3 केवल ध्वनि, 192 kbps। डाउनलोड दबाएँ और ZIP '
                                        'सहेजें।')],
                             'sections': [['कौन सी YouTube लिंक चिपका सकते हैं',
                                           'खुले watch, youtu.be और youtube.com/shorts पते चलते हैं। अगर लिंक '
                                           'प्लेलिस्ट के अंदर एक वीडियो की है, तो केवल वही वीडियो बनता है — बाकी '
                                           'प्लेलिस्ट नहीं। चैनल या पूरी प्लेलिस्ट की लिंक संग्रह नहीं घूमती; हर '
                                           'चाहिए वीडियो कॉपी करें।',
                                           'आयु-सीमित वीडियो जिनके लिए Google लॉग इन चाहिए, छूट जाते हैं। '
                                           'सदस्य-केवल और निजी वीडियो भी, क्योंकि साइट YouTube में प्रवेश नहीं '
                                           'करती।'],
                                          ['एक सूची बनाएँ, एक-एक डाउनलोड न दोहराएँ',
                                           'आम YouTube डाउनलोडर एक पता लेता है, फ़ाइल देता है, फिर अगले के लिए '
                                           'लौटना पड़ता है। यहाँ सूची एक काम है। सफल MP4 या MP3 एक ZIP में जाते '
                                           'हैं। असफल पंक्ति failures.txt में लिखी जाती है, बाकी पूरा होता है।'],
                                          ['गुणवत्ता, अवधि और Shorts',
                                           'मुफ़्त पेज पर चित्र 720p तक है। Shorts ऊर्ध्वाधर रहते हैं; सीमा छोटी '
                                           'भुजा पर है (720×1280)। प्रीमियम 1080p तक जाता है जब स्रोत में हो। लगभग '
                                           '10 मिनट से लंबे वीडियो मुफ़्त पर अस्वीकृत होते हैं; प्रीमियम लगभग 60 '
                                           'मिनट देता है। छोटी फ़ाइल के लिए 480p या 360p चुन सकते हैं। YouTube '
                                           'अक्सर चित्र और ध्वनि अलग रखता है; यह टूल उन्हें एक MP4 में जोड़ता है।'],
                                          ['YouTube को अन्य नेटवर्क के साथ',
                                           'TikTok, Instagram या Vimeo उसी बैच में बैठ सकते हैं। यही अंतर एक-साइट '
                                           'कनवर्टर से है। मिश्रित फ़ोटो हों तो ऑटो रखें; MP3 चित्र छोड़ देगा।'],
                                          ['जब कोई YouTube पंक्ति असफल हो',
                                           'वीडियो निजी, हटाया हुआ, आयु-सीमित, या आपके प्लान से लंबा हो सकता है। '
                                           'कारण पंक्ति पर दिखता है। केवल वे लिंक नई सूची में दोहराएँ। देखें <a '
                                           'href="/youtube-downloader/">YouTube डाउनलोडर</a>, <a '
                                           'href="/youtube-shorts-downloader/">Shorts</a>, <a '
                                           'href="/youtube-to-mp3/">YouTube से MP3</a>, <a '
                                           'href="/troubleshooting/">त्रुटियाँ</a>।']],
                             'faq': [('प्लेलिस्ट एक लिंक से?',
                                      'नहीं। हर चाहिए वीडियो की लिंक चिपकाएँ, मुफ़्त पेज पर 33 तक।'),
                                     ('Shorts और लंबे वीडियो एक ZIP में?', 'हाँ। Shorts ऊर्ध्वाधर रहते हैं।'),
                                     ('आयु-सीमित वीडियो?', 'जो Google लॉग इन माँगते हैं, वे छूट जाते हैं।'),
                                     ('MP3 गुणवत्ता?', '192 kbps, खुली ट्रैक से।')]},
        '/how-to/instagram/': {'title': 'Instagram से कई पोस्ट एक साथ कैसे डाउनलोड करें',
                               'desc': 'कई सार्वजनिक Instagram Reels, फ़ोटो और कैरसेल एक साथ डाउनलोड करें। 33 लिंक '
                                       'तक चिपकाएँ, अन्य नेटवर्क मिलाएँ, एक ZIP सहेजें।',
                               'h1': 'Instagram से कई पोस्ट एक साथ कैसे डाउनलोड करें',
                               'lead': 'सार्वजनिक Reels, वीडियो, फ़ोटो और कैरसेल की सूची चिपकाएँ, मुफ़्त पेज पर 33 '
                                       'तक, और एक ZIP सहेजें। Stories और हाइलाइट्स नहीं मिलते, क्योंकि साइट लॉग इन '
                                       'नहीं करती। ऊपर वही टूल है।',
                               'crumb': 'Instagram',
                               'tool': True,
                               'howto': [('हर खुली पोस्ट कॉपी करें',
                                          'पेपर प्लेन या तीन बिंदु, फिर लिंक कॉपी करें। पूरी और छोटी instagram.com '
                                          'लिंक चलती हैं।'),
                                         ('सूची बनाएँ', '33 लिंक तक जोड़ें। Reels और फ़ोटो मिलाएँ तो ऑटो रखें।'),
                                         ('ZIP सहेजें',
                                          'डाउनलोड दबाएँ। Reels MP4 बनते हैं, फ़ोटो चित्र, कैरसेल की हर स्लाइड अलग '
                                          'फ़ाइल।')],
                               'sections': [['कौन सी Instagram लिंक चलती हैं',
                                             'खुले Reels, वीडियो पोस्ट, फ़ोटो और कैरसेल चलते हैं। निजी खाते, '
                                             'Stories और हाइलाइट्स छूटते हैं — साइट Instagram में प्रवेश नहीं '
                                             'करती। अगर बिना खाते पोस्ट न खुले, तो यह टूल भी नहीं खोलेगा।'],
                                            ['Reels, फ़ोटो और कैरसेल एक काम में',
                                             'ऑटो हर प्रकार को सही फ़ाइल में रखता है। कैरसेल की हर स्लाइड अलग '
                                             'फ़ाइल, क्रम में। MP3 केवल वीडियो की ध्वनि निकालता है और चित्र छोड़ '
                                             'देता है, इसलिए मिश्रित सूची पर ऑटो रखें।'],
                                            ['गुणवत्ता और अवधि',
                                             'मुफ़्त पेज पर वीडियो 720p और लगभग 10 मिनट तक। खड़े Reel की सीमा छोटी '
                                             'भुजा पर है। प्रीमियम 1080p और लगभग 60 मिनट तक बढ़ाता है, निजी पोस्ट '
                                             'नहीं खोलता।'],
                                            ['Instagram को अन्य नेटवर्क के साथ',
                                             'YouTube Shorts या TikTok उसी ZIP में आ सकते हैं। एक-लिंक वाला '
                                             'Instagram टूल हर पते पर दोहराव करता है; यहाँ सूची एक काम है।'],
                                            ['जब Instagram कोई पंक्ति रोक दे',
                                             'कभी होस्ट अनुरोध सीमित करता है। पंक्ति कारण दिखाती है; कुछ मिनट '
                                             'प्रतीक्षा करें और केवल असफल लिंक दोहराएँ। देखें <a '
                                             'href="/instagram-downloader/">Instagram डाउनलोडर</a>, <a '
                                             'href="/instagram-reels-downloader/">Reels</a>, <a '
                                             'href="/instagram-photo-downloader/">फ़ोटो</a>, <a '
                                             'href="/troubleshooting/">त्रुटियाँ</a>।'],
                                            ['अधिकार',
                                             'केवल वही सहेजें जो आपने बनाया है या जिसके उपयोग की अनुमति हो। '
                                             'सार्वजनिक दिखना अपने आप लाइसेंस नहीं है। देखें <a '
                                             'href="/terms/">नियम</a>।']],
                               'faq': [('Stories या हाइलाइट्स?', 'नहीं। साइट लॉग इन नहीं करती।'),
                                       ('कैरसेल की स्लाइड अलग-अलग?', 'हाँ, ऑटो पर, क्रम में।'),
                                       ('अन्य नेटवर्क?', 'हाँ। एक सूची, एक ZIP।'),
                                       ('MP3 और फ़ोटो?', 'MP3 चित्र छोड़ देता है। फ़ोटो हो तो ऑटो रखें।')]},
        '/how-to/tiktok/': {'title': 'TikTok के कई वीडियो एक साथ कैसे डाउनलोड करें',
                            'desc': 'कई सार्वजनिक TikTok वीडियो या फ़ोटो स्लाइडशो एक साथ डाउनलोड करें। 33 लिंक तक '
                                    'चिपकाएँ, अक्सर बिना वॉटरमार्क, एक ZIP में।',
                            'h1': 'TikTok के कई वीडियो एक साथ कैसे डाउनलोड करें',
                            'lead': 'खुले TikTok वीडियो या स्लाइडशो की सूची चिपकाएँ और एक ZIP सहेजें। जब TikTok '
                                    'प्लेयर फ़ाइल देता है, वीडियो अक्सर बिना वॉटरमार्क मिलता है। यह केवल एक-लिंक '
                                    'वाला TikTok टूल नहीं है। ऊपर वही बॉक्स है।',
                            'crumb': 'TikTok',
                            'tool': True,
                            'howto': [('लिंक कॉपी करें',
                                       'शेयर, फिर लिंक कॉपी करें। vm.tiktok.com और पूरी tiktok.com लिंक चलती हैं।'),
                                      ('सूची चिपकाएँ', '33 तक जोड़ें, चाहे YouTube या अन्य नेटवर्क के साथ।'),
                                      ('ZIP सहेजें',
                                       'ऑटो वीडियो को MP4 और स्लाइडशो को चित्र रखता है। डाउनलोड दबाएँ।')],
                            'sections': [['कौन सी TikTok लिंक चलती हैं',
                                          'खुले वीडियो और फ़ोटो स्लाइडशो चलते हैं। छोटी और पूरी लिंक स्वीकार हैं। '
                                          'बंद, हटाई, या लॉग इन के पीछे की पोस्ट छूटती हैं। Stories समर्थित नहीं '
                                          'हैं। पूरा प्रोफ़ाइल एक लिंक से नहीं घूमता।'],
                                         ['वॉटरमार्क के बारे में साफ़ बात',
                                          'ऐप में लोगो दिख सकता है। प्लेयर जो फ़ाइल स्ट्रीम करता है, वह अक्सर साफ़ '
                                          'MP4 होती है। यह डाउनलोडर वही फ़ाइल माँगता है; यह लोगो पर पेंट नहीं '
                                          'करता। अगर TikTok केवल लोगो वाली फ़ाइल दे, तो वही मिलेगी। लोगो बनाम साफ़ '
                                          'का स्विच नहीं है।'],
                                         ['स्लाइडशो और MP3',
                                          'फ़ोटो पोस्ट ऑटो पर हर स्लाइड की एक फ़ाइल देते हैं। MP3 स्थिर चित्र छोड़ '
                                          'देता है; स्लाइडशो के लिए ऑटो रखें। केवल ध्वनि के लिए ऑडियो (MP3), 192 '
                                          'kbps।'],
                                         ['कई लिंक, कई नेटवर्क',
                                          'केवल-TikTok साइट हर पते पर दोहराव करती है। यहाँ 33 लिंक एक ZIP हैं, और '
                                          'Instagram या YouTube मिला सकते हैं। मुफ़्त सीमाएँ: 720p, लगभग 10 मिनट, '
                                          'घंटे में लगभग 120 लिंक।'],
                                         ['जब कोई पंक्ति असफल हो',
                                          'पोस्ट निजी या हटाई हो सकती है, या TikTok अस्थायी रूप से रोक सकता है। '
                                          'कारण पंक्ति और failures.txt में होता है। देखें <a '
                                          'href="/tiktok-downloader/">TikTok डाउनलोडर</a>, <a '
                                          'href="/tiktok-photo-downloader/">फ़ोटो</a>, <a '
                                          'href="/tiktok-to-mp3/">MP3</a>, <a '
                                          'href="/troubleshooting/">त्रुटियाँ</a>।'],
                                         ['अधिकार',
                                          'वॉटरमार्क न होना उपयोग की अनुमति नहीं है। केवल वही सहेजें जिसका अधिकार '
                                          'हो।']],
                            'faq': [('हमेशा बिना लोगो?',
                                     'नहीं। साइट प्लेयर फ़ाइल माँगती है, जो अक्सर साफ़ होती है, लेकिन गारंटी '
                                     'नहीं।'),
                                    ('स्लाइडशो?', 'ऑटो पर हर खुली स्लाइड अलग फ़ाइल।'),
                                    ('केवल TikTok?', 'नहीं। बारह नेटवर्क एक बैच में आ सकते हैं।'),
                                    ('Stories?', 'समर्थित नहीं, क्योंकि साइट लॉग इन नहीं करती।')]},
        '/how-to/facebook/': {'title': 'Facebook के कई वीडियो एक साथ कैसे डाउनलोड करें',
                              'desc': 'कई सार्वजनिक Facebook वीडियो या फ़ोटो एक साथ डाउनलोड करें। 33 लिंक तक '
                                      'चिपकाएँ, अन्य नेटवर्क मिलाएँ, एक ZIP सहेजें।',
                              'h1': 'Facebook के कई वीडियो एक साथ कैसे डाउनलोड करें',
                              'lead': 'खुले Facebook वीडियो और फ़ोटो पोस्ट की सूची चिपकाएँ और एक ZIP सहेजें। साइट '
                                      'लॉग इन नहीं करती, इसलिए केवल-मित्र और बंद समूह छूटते हैं। ऊपर वही टूल है।',
                              'crumb': 'Facebook',
                              'tool': True,
                              'howto': [('खुली लिंक कॉपी करें',
                                         'शेयर, फिर लिंक कॉपी करें (facebook.com या fb.watch)। गुप्त विंडो में '
                                         'जाँचें कि पोस्ट बिना लॉग इन खुलती है।'),
                                        ('सूची बनाएँ',
                                         '33 तक जोड़ें; YouTube या Instagram भी उसी बैच में आ सकते हैं।'),
                                        ('ZIP सहेजें',
                                         'ऑटो वीडियो को MP4 और फ़ोटो को चित्र रखता है। डाउनलोड दबाएँ।')],
                              'sections': [['कौन सी Facebook लिंक चलती हैं',
                                            'जो वीडियो या फ़ोटो पोस्ट कोई भी बिना खाते खोल सके, वे चलती हैं। '
                                            'सार्वजनिक Reels वीडियो की तरह चलते हैं। केवल-मित्र, बंद समूह, और लॉग '
                                            'इन के बाद दिखने वाली पोस्ट छूटती हैं। Stories समर्थित नहीं हैं।'],
                                           ['एक फ़ाइल, सबसे अच्छी गुणवत्ता',
                                            'खुले वीडियो से एक फ़ाइल बचती है — सबसे अच्छी, HD अगर मौजूद हो — SD और '
                                            'HD दोनों नहीं। जब Facebook चित्र और ध्वनि अलग रखता है, सर्वर उन्हें '
                                            'एक MP4 में जोड़ता है। मुफ़्त पेज 720p और लगभग 10 मिनट तक सीमित है।'],
                                           ['फ़ोटो पोस्ट',
                                            'ऑटो पर फ़ोटो चित्र बनती हैं। पूरा एल्बम एक लिंक से नहीं घूमता; हर '
                                            'चाहिए पोस्ट कॉपी करें। MP3 चित्र छोड़ देता है।'],
                                           ['डेटा-सेंटर पते',
                                            'Facebook अक्सर डेटा-सेंटर पते मना कर देता है। यह वास्तविक सीमा है। '
                                            'पंक्ति कारण दिखाती है; थोड़ी देर बाद केवल असफल लिंक दोहराना कभी मदद '
                                            'करता है। पासवर्ड काम नहीं करेगा।'],
                                           ['अन्य नेटवर्क के साथ',
                                            'Facebook लिंक YouTube या Instagram के साथ एक ZIP में बैठ सकती हैं। '
                                            'एक-लिंक वाले टूल यह मिश्रण नहीं देते।'],
                                           ['जब कोई पंक्ति असफल हो',
                                            'कारण पढ़ें, सफल फ़ाइलें निकालें, केवल बची लिंक दोहराएँ। देखें <a '
                                            'href="/facebook-downloader/">Facebook डाउनलोडर</a>, <a '
                                            'href="/facebook-photo-downloader/">फ़ोटो</a>, <a '
                                            'href="/troubleshooting/">त्रुटियाँ</a>।']],
                              'faq': [('खाता चाहिए?', 'नहीं। केवल खुली पोस्ट बचती हैं।'),
                                      ('SD और HD दोनों?', 'नहीं। एक सबसे अच्छी फ़ाइल, HD अगर हो।'),
                                      ('पूरा एल्बम?', 'नहीं। हर पोस्ट की लिंक चिपकाएँ।'),
                                      ('Facebook बार-बार क्यों रुकता है?',
                                       'वह अक्सर डेटा-सेंटर पते रोकता है। कारण पंक्ति पर होता है।')]},
        '/how-to/x/': {'title': 'X (Twitter) की कई पोस्ट एक साथ कैसे डाउनलोड करें',
                       'desc': 'X की कई सार्वजनिक पोस्ट से वीडियो और छवियाँ एक साथ डाउनलोड करें। 33 लिंक तक '
                               'चिपकाएँ; x.com और twitter.com चलते हैं।',
                       'h1': 'X की कई पोस्ट एक साथ कैसे डाउनलोड करें',
                       'lead': 'खुली X (पूर्व Twitter) पोस्ट की सूची चिपकाएँ और वीडियो MP4 में, छवियाँ चित्र के '
                               'रूप में, एक ZIP में सहेजें। सुरक्षित खाते नहीं खुलते। ऊपर वही टूल है।',
                       'crumb': 'X',
                       'tool': True,
                       'howto': [('पोस्ट लिंक कॉपी करें',
                                  'शेयर, फिर लिंक कॉपी करें। x.com और twitter.com दोनों चलते हैं।'),
                                 ('सूची चिपकाएँ', '33 तक जोड़ें। ऑटो रखें ताकि वीडियो और छवियाँ दोनों बचें।'),
                                 ('ZIP सहेजें',
                                  'डाउनलोड दबाएँ। कई छवियों वाली पोस्ट हर चित्र की एक फ़ाइल देती है।')],
                       'sections': [['कौन सी X लिंक चलती हैं',
                                     'खुली पोस्ट के x.com और twitter.com पते स्वीकार हैं। केवल टेक्स्ट वाली पोस्ट '
                                     'में सहेजने को कुछ नहीं होता; वह पंक्ति failures.txt में जाती है। सुरक्षित '
                                     'प्रोफ़ाइल और लॉग इन वाली पोस्ट छूटती हैं।'],
                                    ['वीडियो और कई छवियाँ',
                                     'वीडियो मुफ़्त पेज पर 720p तक MP4 बनते हैं। पोस्ट से जुड़े चित्र अलग फ़ाइलें '
                                     'बनते हैं, क्रम में। MP3 स्थिर चित्र छोड़ देता है।'],
                                    ['थ्रेड या प्रोफ़ाइल क्रॉल नहीं',
                                     'जो पोस्ट चाहिए उनकी लिंक चिपकाएँ। यह पेज खाता या पूरी थ्रेड एक लिंक से नहीं '
                                     'घूमता। मुफ़्त पेज पर 33 लिंक तक।'],
                                    ['अन्य नेटवर्क के साथ',
                                     'X पोस्ट Instagram या Reddit के साथ एक ZIP में आ सकती हैं। एक-लिंक वाला '
                                     'Twitter टूल यह मिश्रण नहीं देता।'],
                                    ['जब कोई पंक्ति असफल हो',
                                     'पोस्ट सुरक्षित, हटाई, या केवल टेक्स्ट हो सकती है। कारण पंक्ति पर दिखता है। '
                                     'देखें <a href="/twitter-downloader/">X डाउनलोडर</a>, <a '
                                     'href="/twitter-photo-downloader/">फ़ोटो</a>, <a '
                                     'href="/troubleshooting/">त्रुटियाँ</a>।'],
                                    ['अधिकार',
                                     'सार्वजनिक पोस्ट अपने आप पुनःप्रकाशन की अनुमति नहीं है। केवल वही सहेजें जिसका '
                                     'अधिकार हो।']],
                       'faq': [('x.com और twitter.com?', 'हाँ, दोनों।'),
                               ('कई छवियाँ?', 'हर खुली छवि अलग फ़ाइल, क्रम में।'),
                               ('सुरक्षित खाता?', 'नहीं। साइट लॉग इन नहीं करती।'),
                               ('पूरा प्रोफ़ाइल?', 'नहीं। हर चाहिए पोस्ट की लिंक चिपकाएँ।')]},
        '/how-to/pinterest/': {'title': 'Pinterest के कई पिन एक साथ कैसे डाउनलोड करें',
                               'desc': 'कई सार्वजनिक Pinterest पिन एक साथ डाउनलोड करें — फ़ोटो, कैरसेल या वीडियो। '
                                       '33 लिंक तक; बोर्ड क्रॉल नहीं होता।',
                               'h1': 'Pinterest के कई पिन एक साथ कैसे डाउनलोड करें',
                               'lead': 'खुले पिन की लिंक चिपकाएँ और फ़ोटो, कैरसेल स्लाइड या वीडियो एक ZIP में '
                                       'सहेजें। बोर्ड या प्रोफ़ाइल की एक लिंक सभी पिन नहीं लाती। ऊपर वही टूल है।',
                               'crumb': 'Pinterest',
                               'tool': True,
                               'howto': [('हर पिन की लिंक कॉपी करें', 'खुला पिन खोलें, बोर्ड या प्रोफ़ाइल नहीं।'),
                                         ('सूची बनाएँ', '33 पिन तक जोड़ें, चाहे अन्य नेटवर्क के साथ। ऑटो रखें।'),
                                         ('ZIP सहेजें', 'डाउनलोड दबाएँ। फ़ोटो चित्र, वीडियो MP4 बनते हैं।')],
                               'sections': [['पिन, पूरा बोर्ड नहीं',
                                             'हर चाहिए पिन का पता कॉपी करें। बोर्ड, प्रोफ़ाइल या खोज क्रॉल नहीं '
                                             'होते। अगर Pinterest पिन दिखाने के लिए लॉग इन माँगे, यह साइट भी उसे '
                                             'नहीं खोलेगी।'],
                                            ['फ़ोटो, कैरसेल और वीडियो',
                                             'ऑटो प्रकार के अनुसार फ़ाइल रखता है। वीडियो पिन MP4 बनते हैं, मुफ़्त '
                                             'पर 720p तक। केवल ध्वनि हो तो MP3, 192 kbps। कैरसेल स्लाइड अलग '
                                             'फ़ाइलें बन सकती हैं।'],
                                            ['कई पिन, एक ZIP',
                                             'एक-लिंक वाला Pinterest टूल हर पिन पर दोहराव करता है। यहाँ सूची एक '
                                             'काम है, मुफ़्त पेज पर 33 तक।'],
                                            ['अन्य नेटवर्क',
                                             'पिन को Flickr, Instagram या YouTube के साथ मिला सकते हैं। यही बल्क '
                                             'और बहु-साइट फ़ायदा है।'],
                                            ['अधिकार',
                                             '“खुला पिन” पुनःपिन या व्यावसायिक उपयोग की अनुमति नहीं है। केवल वही '
                                             'डाउनलोड करें जिसका अधिकार हो। देखें <a href="/terms/">नियम</a>।'],
                                            ['जब कोई पिन असफल हो',
                                             'वह बंद, हटाया, या बोर्ड की लिंक हो सकता है। कारण पंक्ति पर है। देखें '
                                             '<a href="/pinterest-downloader/">Pinterest डाउनलोडर</a>, <a '
                                             'href="/pinterest-video-downloader/">वीडियो</a>, <a '
                                             'href="/troubleshooting/">त्रुटियाँ</a>।']],
                               'faq': [('पूरा बोर्ड एक लिंक से?', 'नहीं। हर पिन की लिंक चिपकाएँ।'),
                                       ('फ़ोटो और वीडियो एक ZIP में?', 'हाँ, ऑटो पर।'),
                                       ('केवल ध्वनि?', 'ऑडियो (MP3) चुनें, 192 kbps।'),
                                       ('लॉग इन वाले पिन?', 'नहीं खुलते। साइट Pinterest में प्रवेश नहीं करती।')]},
        '/how-to/reddit/': {'title': 'Reddit की कई पोस्ट एक साथ कैसे डाउनलोड करें',
                            'desc': 'कई सार्वजनिक Reddit वीडियो, छवियाँ और गैलरी एक साथ डाउनलोड करें। 33 लिंक तक '
                                    'चिपकाएँ; टेक्स्ट पोस्ट में फ़ाइल नहीं होती।',
                            'h1': 'Reddit की कई पोस्ट एक साथ कैसे डाउनलोड करें',
                            'lead': 'खुली Reddit पोस्ट की सूची चिपकाएँ और वीडियो, छवियाँ या गैलरी स्लाइड एक ZIP '
                                    'में सहेजें। केवल टेक्स्ट वाली पोस्ट में सहेजने को कुछ नहीं होता। ऊपर वही टूल '
                                    'है।',
                            'crumb': 'Reddit',
                            'tool': True,
                            'howto': [('पोस्ट लिंक कॉपी करें',
                                       'खुली पोस्ट का reddit.com पता, या वह छोटी लिंक जो Reddit दिखाए, कॉपी करें।'),
                                      ('सूची बनाएँ', '33 तक जोड़ें, गैलरी और अन्य नेटवर्क सहित। ऑटो रखें।'),
                                      ('ZIP सहेजें', 'डाउनलोड दबाएँ। गैलरी की हर स्लाइड अलग फ़ाइल बनती है।')],
                            'sections': [['मीडिया पोस्ट, टेक्स्ट नहीं',
                                          'वीडियो, छवियाँ और गैलरी चलते हैं। केवल टेक्स्ट या लिंक-केवल पोस्ट में '
                                          'फ़ाइल नहीं होती; वह पंक्ति failures.txt में जाती है, बाकी पूरा होता है। '
                                          'बंद या हटाई पोस्ट, और जो Reddit लॉग इन माँगे, छूटती हैं।'],
                                         ['गैलरी स्लाइड दर स्लाइड',
                                          'खुली गैलरी ऑटो पर हर छवि या वीडियो को अलग फ़ाइल बनाती है, क्रम में। MP3 '
                                          'स्थिर छवियाँ छोड़ देता है, इसलिए गैलरी पर ऑटो रखें।'],
                                         ['समुदाय क्रॉल नहीं',
                                          'यह पेज पूरे सबरेडिट या प्रोफ़ाइल को एक लिंक से नहीं घूमता, और '
                                          'टिप्पणियाँ नहीं सहेजता। हर चाहिए पोस्ट कॉपी करें, मुफ़्त पेज पर 33 तक।'],
                                         ['अन्य नेटवर्क',
                                          'Reddit लिंक Imgur, Flickr या YouTube के साथ एक ZIP में आ सकती हैं। '
                                          'एक-लिंक वाला Reddit टूल यह मिश्रण नहीं देता।'],
                                         ['जब कोई पंक्ति असफल हो',
                                          'पोस्ट टेक्स्ट-केवल, हटाई, या निजी हो सकती है। कारण पंक्ति पर है। देखें '
                                          '<a href="/reddit-downloader/">Reddit डाउनलोडर</a>, <a '
                                          'href="/reddit-image-downloader/">छवियाँ</a>, <a '
                                          'href="/troubleshooting/">त्रुटियाँ</a>।'],
                                         ['अधिकार',
                                          'उपयोगकर्ता की सामग्री उनके नियमों और कॉपीराइट के अधीन है। केवल वही '
                                          'सहेजें जिसका अधिकार हो।']],
                            'faq': [('खाता चाहिए?', 'नहीं। केवल खुली पोस्ट।'),
                                    ('गैलरी?', 'हर खुला तत्व अलग फ़ाइल, क्रम में।'),
                                    ('केवल टेक्स्ट?', 'फ़ाइल नहीं बनती; वह पंक्ति failures.txt में जाती है।'),
                                    ('पूरा समुदाय?', 'नहीं। हर पोस्ट की लिंक चिपकाएँ।')]},
        '/how-to/vimeo/': {'title': 'Vimeo के कई वीडियो एक साथ कैसे डाउनलोड करें',
                           'desc': 'कई सार्वजनिक Vimeo वीडियो एक साथ डाउनलोड करें। 33 लिंक तक चिपकाएँ, MP4 या MP3, '
                                   'एक ZIP में। पासवर्ड वाले वीडियो नहीं।',
                           'h1': 'Vimeo के कई वीडियो एक साथ कैसे डाउनलोड करें',
                           'lead': 'खुले Vimeo वीडियो की सूची चिपकाएँ और MP4 या MP3 एक ZIP में सहेजें। बंद या '
                                   'पासवर्ड-सुरक्षित वीडियो छूटते हैं, क्योंकि साइट लॉग इन नहीं करती। ऊपर वही टूल '
                                   'है।',
                           'crumb': 'Vimeo',
                           'tool': True,
                           'howto': [('खुली vimeo.com लिंक कॉपी करें',
                                      'जो वीडियो बिना लॉग इन चलता है, उसका पता लें।'),
                                     ('सूची बनाएँ', '33 तक जोड़ें; YouTube भी उसी बैच में आ सकता है।'),
                                     ('ZIP सहेजें', 'ऑटो या MP4 चित्र रखता है; MP3 केवल ध्वनि, 192 kbps।')],
                           'sections': [['केवल खुले Vimeo वीडियो',
                                         'सार्वजनिक वीडियो चलते हैं। पासवर्ड, निजी, या लॉग इन वाले वीडियो नहीं। '
                                         'साइट Vimeo में प्रवेश नहीं करती।'],
                                        ['गुणवत्ता और अवधि',
                                         'मुफ़्त पेज 720p और लगभग 10 मिनट तक। प्रीमियम 1080p और लगभग 60 मिनट तक, '
                                         'जब स्रोत में हो। आपके प्लान से लंबा वीडियो केवल उसी पंक्ति में अस्वीकृत '
                                         'होता है।'],
                                        ['MP3',
                                         'ऑडियो (MP3) खुली ट्रैक 192 kbps पर निकालता है और चित्र छोड़ देता है। '
                                         'फ्रेम निर्यात नहीं है।'],
                                        ['अन्य नेटवर्क',
                                         'Vimeo और YouTube एक ZIP में बैठ सकते हैं। एक-लिंक वाला Vimeo टूल यह सूची '
                                         'नहीं देता।'],
                                        ['जब कोई पंक्ति असफल हो',
                                         'वीडियो पासवर्ड माँग सकता है, हटाया जा सकता है, या सीमा से लंबा हो सकता '
                                         'है। कारण पंक्ति पर है। देखें <a href="/vimeo-downloader/">Vimeo '
                                         'डाउनलोडर</a>, <a href="/vimeo-to-mp3/">MP3</a>, <a '
                                         'href="/troubleshooting/">त्रुटियाँ</a>।'],
                                        ['अधिकार',
                                         'कई Vimeo वीडियो के निर्माता डाउनलोड बंद रखते हैं या लाइसेंस सीमित करते '
                                         'हैं। केवल वही सहेजें जिसका अधिकार हो।']],
                           'faq': [('पासवर्ड वाला वीडियो?', 'नहीं। लॉग इन या पासवर्ड मोड नहीं है।'),
                                   ('MP3 गुणवत्ता?', '192 kbps।'),
                                   ('YouTube साथ में?', 'हाँ। एक सूची, एक ZIP।'),
                                   ('मुफ़्त पर कितनी देर?', 'लगभग 10 मिनट प्रति वीडियो। प्रीमियम लगभग 60।')]},
        '/how-to/dailymotion/': {'title': 'Dailymotion के कई वीडियो एक साथ कैसे डाउनलोड करें',
                                 'desc': 'कई सार्वजनिक Dailymotion वीडियो एक साथ डाउनलोड करें। 33 लिंक तक चिपकाएँ। '
                                         'बिना लॉग इन अक्सर गुणवत्ता 288p रहती है।',
                                 'h1': 'Dailymotion के कई वीडियो एक साथ कैसे डाउनलोड करें',
                                 'lead': 'खुले Dailymotion वीडियो की सूची चिपकाएँ और एक ZIP सहेजें। बिना लॉग इन '
                                         'स्रोत अक्सर 288p देता है। प्रीमियम उस सार्वजनिक फ़ाइल से तेज़ चित्र नहीं '
                                         'गढ़ता। ऊपर वही टूल है।',
                                 'crumb': 'Dailymotion',
                                 'tool': True,
                                 'howto': [('खुली लिंक कॉपी करें', 'जो वीडियो बिना खाते चलता है, उसका पता लें।'),
                                           ('सूची बनाएँ', '33 तक जोड़ें, अन्य नेटवर्क सहित।'),
                                           ('ZIP सहेजें',
                                            'डाउनलोड दबाएँ। जो सार्वजनिक फ़ाइल मिलती है वही ZIP में जाती है।')],
                                 'sections': [['जो गुणवत्ता स्रोत देता है',
                                               'लॉग इन के बिना Dailymotion अक्सर 288p देता है। यह डाउनलोडर वही '
                                               'खुली फ़ाइल सहेजता है। मुफ़्त पेज 720p तक और प्रीमियम 1080p तक जा '
                                               'सकता है, लेकिन केवल जब स्रोत में वह गुणवत्ता हो। प्रीमियम तेज़ '
                                               'पिक्चर नहीं बनाता।'],
                                              ['खुले वीडियो ही',
                                               'साइट Dailymotion में प्रवेश नहीं करती। निजी या लॉग इन वाले वीडियो '
                                               'छूटते हैं।'],
                                              ['अवधि और MP3',
                                               'मुफ़्त पर लगभग 10 मिनट, प्रीमियम पर लगभग 60। ऑडियो (MP3) ध्वनि 192 '
                                               'kbps पर निकालता है।'],
                                              ['अन्य नेटवर्क',
                                               'Dailymotion को YouTube या Vimeo के साथ एक ZIP में मिला सकते हैं, '
                                               'मुफ़्त पेज पर 33 तक।'],
                                              ['जब कोई पंक्ति असफल हो',
                                               'वीडियो निजी, हटाया, या सीमा से लंबा हो सकता है। कारण पंक्ति पर है। '
                                               'देखें <a href="/dailymotion-downloader/">Dailymotion डाउनलोडर</a>, '
                                               '<a href="/mp3-downloader/">MP3</a>, <a '
                                               'href="/troubleshooting/">त्रुटियाँ</a>।'],
                                              ['अधिकार',
                                               'केवल वही सहेजें जिसका अधिकार हो। सार्वजनिक स्ट्रीम अपने आप डाउनलोड '
                                               'लाइसेंस नहीं है।']],
                                 'faq': [('1080p क्यों नहीं मिला?',
                                          'बिना लॉग इन अक्सर 288p ही उपलब्ध होता है। प्रीमियम बेहतर स्रोत नहीं '
                                          'गढ़ता।'),
                                         ('लॉग इन से बेहतर गुणवत्ता?', 'यह साइट लॉग इन नहीं करती।'),
                                         ('अन्य नेटवर्क?', 'हाँ। एक ZIP।'),
                                         ('MP3?', 'ऑडियो (MP3) चुनें, 192 kbps।')]},
        '/how-to/imgur/': {'title': 'Imgur की कई छवियाँ एक साथ कैसे डाउनलोड करें',
                           'desc': 'कई सार्वजनिक Imgur छवियाँ, एल्बम और वीडियो एक साथ डाउनलोड करें। खुले एल्बम की '
                                   'हर छवि एक फ़ाइल बनती है, 33 लिंक तक।',
                           'h1': 'Imgur की कई छवियाँ एक साथ कैसे डाउनलोड करें',
                           'lead': 'खुली Imgur छवियाँ, वीडियो या एल्बम चिपकाएँ और एक ZIP सहेजें। खुला एल्बम अपवाद '
                                   'है: उसकी हर सार्वजनिक छवि अलग फ़ाइल बनती है। ऊपर वही टूल है।',
                           'crumb': 'Imgur',
                           'tool': True,
                           'howto': [('छवि, वीडियो या एल्बम की लिंक कॉपी करें', 'सार्वजनिक imgur.com पता लें।'),
                                     ('सूची बनाएँ', '33 तक जोड़ें; Reddit या Flickr भी आ सकते हैं। ऑटो रखें।'),
                                     ('ZIP सहेजें', 'डाउनलोड दबाएँ। खुले एल्बम का हर तत्व अलग फ़ाइल, क्रम में।')],
                           'sections': [['एल्बम अपवाद',
                                         'ज़्यादातर नेटवर्क पर प्रोफ़ाइल या बोर्ड एक लिंक से नहीं घूमते। Imgur '
                                         'एल्बम अलग है: एक सार्वजनिक एल्बम लिंक उसकी हर खुली छवि या वीडियो को अलग '
                                         'फ़ाइल बनाती है। अकेली छवि एक फ़ाइल रहती है। छिपे या हटाए आइटम छूटते '
                                         'हैं।'],
                                        ['फ़ोटो और वीडियो',
                                         'ऑटो प्रकार के अनुसार फ़ाइल रखता है। MP3 स्थिर छवियाँ छोड़ देता है, इसलिए '
                                         'एल्बम पर ऑटो रखें।'],
                                        ['कई लिंक, एक ZIP',
                                         'कई एल्बम और अकेली फ़ाइलें एक काम में आ सकती हैं, मुफ़्त पेज पर 33 लिंक '
                                         'तक।'],
                                        ['अन्य नेटवर्क',
                                         'Imgur को Reddit या Flickr के साथ मिला सकते हैं। यही बल्क फ़ायदा है।'],
                                        ['जब कोई पंक्ति असफल हो',
                                         'एल्बम छिपा, हटाया, या निजी हो सकता है। कारण पंक्ति पर है। देखें <a '
                                         'href="/imgur-downloader/">Imgur डाउनलोडर</a>, <a '
                                         'href="/reddit-image-downloader/">Reddit छवियाँ</a>, <a '
                                         'href="/troubleshooting/">त्रुटियाँ</a>।'],
                                        ['अधिकार',
                                         'Imgur की सार्वजनिक गैलरी में कॉपीराइट सामग्री हो सकती है। केवल वही '
                                         'सहेजें जिसका अधिकार हो।']],
                           'faq': [('एक एल्बम लिंक सारी छवियाँ?', 'हाँ, अगर एल्बम बिना लॉग इन खुलता है।'),
                                   ('छिपा एल्बम?', 'नहीं। साइट लॉग इन नहीं करती।'),
                                   ('MP3?', 'छवियाँ छूट जाती हैं। ऑटो इस्तेमाल करें।'),
                                   ('Reddit साथ में?', 'हाँ। ऑटो, एक ZIP।')]},
        '/how-to/flickr/': {'title': 'Flickr की कई फ़ोटो एक साथ कैसे डाउनलोड करें',
                            'desc': 'कई सार्वजनिक Flickr फ़ोटो एक साथ डाउनलोड करें। 33 लिंक तक चिपकाएँ। '
                                    'फ़ोटोस्ट्रीम या एल्बम एक लिंक से नहीं घूमते।',
                            'h1': 'Flickr की कई फ़ोटो एक साथ कैसे डाउनलोड करें',
                            'lead': 'खुली Flickr फ़ोटो की लिंक चिपकाएँ और चित्र एक ZIP में सहेजें। फ़ोटोस्ट्रीम, '
                                    'सेट या प्रोफ़ाइल की एक लिंक सारी फ़ोटो नहीं लाती। ऊपर वही टूल है।',
                            'crumb': 'Flickr',
                            'tool': True,
                            'howto': [('हर फ़ोटो की लिंक कॉपी करें',
                                       'फ़ोटो का flickr.com पता लें, सेट या प्रोफ़ाइल का नहीं।'),
                                      ('सूची बनाएँ', '33 तक जोड़ें, अन्य नेटवर्क सहित। ऑटो रखें।'),
                                      ('ZIP सहेजें', 'डाउनलोड दबाएँ। हर खुली फ़ोटो एक चित्र फ़ाइल बनती है।')],
                            'sections': [['अलग फ़ोटो, स्ट्रीम नहीं',
                                          'हर चाहिए फ़ोटो कॉपी करें। फ़ोटोस्ट्रीम, एल्बम और प्रोफ़ाइल क्रॉल नहीं '
                                          'होते। निजी, मित्र-केवल या परिवार-केवल फ़ोटो छूटती हैं, क्योंकि साइट '
                                          'Flickr में प्रवेश नहीं करती।'],
                                         ['प्रारूप',
                                          'ऑटो चित्र रखता है। MP3 स्थिर छवियाँ छोड़ देता है — फ़ोटो सूची पर उसे न '
                                          'चुनें।'],
                                         ['कई फ़ोटो, एक ZIP',
                                          'एक-लिंक वाला Flickr टूल हर फ़ोटो पर दोहराव करता है। यहाँ 33 लिंक एक काम '
                                          'हैं।'],
                                         ['अन्य नेटवर्क',
                                          'Flickr को Imgur या Instagram के साथ मिला सकते हैं, एक ZIP में।'],
                                         ['लाइसेंस',
                                          'कुछ Flickr फ़ोटो Creative Commons पर हैं, कुछ सभी अधिकार सुरक्षित रखती '
                                          'हैं। लाइसेंस पढ़ें। “सार्वजनिक” अपने आप हर उपयोग की अनुमति नहीं है।'],
                                         ['जब कोई फ़ोटो असफल हो',
                                          'वह निजी या हटाई हो सकती है, या लिंक सेट की थी। कारण पंक्ति पर है। देखें '
                                          '<a href="/flickr-downloader/">Flickr डाउनलोडर</a>, <a '
                                          'href="/imgur-downloader/">Imgur</a>, <a '
                                          'href="/troubleshooting/">त्रुटियाँ</a>।']],
                            'faq': [('पूरा फ़ोटोस्ट्रीम?', 'नहीं। हर फ़ोटो की लिंक चिपकाएँ।'),
                                    ('खाता चाहिए?', 'नहीं। केवल खुली फ़ोटो।'),
                                    ('MP3?', 'चित्र छूट जाते हैं। ऑटो रखें।'),
                                    ('Instagram साथ में?', 'हाँ। एक ZIP।')]},
        '/how-to/wikimedia/': {'title': 'Wikimedia फ़ाइलें एक साथ कैसे डाउनलोड करें',
                               'desc': 'Wikimedia Commons या Wikipedia की कई वर्तमान सार्वजनिक फ़ाइलें एक साथ '
                                       'डाउनलोड करें। 33 लिंक तक; श्रेणियाँ या पुराने संस्करण नहीं।',
                               'h1': 'Wikimedia फ़ाइलें एक साथ कैसे डाउनलोड करें',
                               'lead': 'Commons या Wikipedia की वर्तमान फ़ाइल पृष्ठों की लिंक चिपकाएँ और एक ZIP '
                                       'सहेजें। यह पुराने संस्करण, लेख या पूरी श्रेणी नहीं लाता। ऊपर वही टूल है।',
                               'crumb': 'Wikimedia',
                               'tool': True,
                               'howto': [('फ़ाइल पृष्ठ की लिंक कॉपी करें',
                                          'वर्तमान फ़ाइल का Commons या Wikipedia पृष्ठ खोलें, श्रेणी या लेख नहीं।'),
                                         ('सूची बनाएँ', '33 फ़ाइल लिंक तक जोड़ें। ऑटो रखें।'),
                                         ('ZIP सहेजें',
                                          'डाउनलोड दबाएँ। हर लिंक की वर्तमान फ़ाइल संग्रह में जाती है।')],
                               'sections': [['वर्तमान फ़ाइल, इतिहास नहीं',
                                             'जो फ़ाइल पृष्ठ बिना लॉग इन दिखाता है, वही बचती है। पुराने संशोधन '
                                             'नहीं आते। लेख या श्रेणी की लिंक संग्रह नहीं घूमती — हर चाहिए फ़ाइल '
                                             'का पृष्ठ चिपकाएँ।'],
                                            ['छवियाँ और वीडियो',
                                             'अधिकतर Commons फ़ाइलें छवियाँ हैं और चित्र बनती हैं। जहाँ वीडियो हो, '
                                             'ऑटो उसे वीडियो फ़ाइल रख सकता है।'],
                                            ['कई फ़ाइलें, एक ZIP',
                                             '33 लिंक एक काम हैं। अन्य नेटवर्क भी उसी सूची में आ सकते हैं।'],
                                            ['लाइसेंस और श्रेय',
                                             'कई फ़ाइलें मुक्त लाइसेंस पर हैं, लेकिन श्रेय, समान-साझाकरण या अन्य '
                                             'शर्तें लागू हो सकती हैं। यह साइट लाइसेंस का काम आपके स्थान पर नहीं '
                                             'करती। फ़ाइल पृष्ठ पर लाइसेंस पढ़ें।'],
                                            ['जब कोई पंक्ति असफल हो',
                                             'लिंक लेख या श्रेणी की हो सकती है, या फ़ाइल हटाई गई हो। कारण पंक्ति '
                                             'पर है। देखें <a href="/wikimedia-downloader/">Wikimedia '
                                             'डाउनलोडर</a>, <a href="/supported-sites/">समर्थित साइटें</a>, <a '
                                             'href="/troubleshooting/">त्रुटियाँ</a>।'],
                                            ['अधिकार',
                                             'मुक्त लाइसेंस भी शर्तें रखता है। उपयोग से पहले उन्हें पढ़ें।']],
                               'faq': [('श्रेणी की लिंक सारी फ़ाइलें?', 'नहीं। हर फ़ाइल पृष्ठ की लिंक चाहिए।'),
                                       ('पुराना संस्करण?', 'नहीं। केवल वर्तमान फ़ाइल।'),
                                       ('लेख की लिंक?', 'लेख क्रॉल नहीं होता।'),
                                       ('अन्य नेटवर्क?', 'हाँ। ऑटो, एक ZIP।')]}},
 'vi': {'/how-to/youtube/': {'title': 'Cách tải nhiều video YouTube cùng lúc',
                             'desc': 'Tải nhiều video hoặc Shorts YouTube công khai cùng lúc. Dán tối đa 33 liên '
                                     'kết, trộn mạng khác, lưu một ZIP.',
                             'h1': 'Cách tải nhiều video YouTube cùng lúc',
                             'lead': 'Trang này là trình tải YouTube hàng loạt: dán danh sách video hoặc Shorts '
                                     'công khai, tối đa 33 trên trang miễn phí, và lưu một ZIP. Cùng danh sách có '
                                     'thể gồm mạng khác. Công cụ giống hệt ở trên.',
                             'crumb': 'YouTube',
                             'tool': True,
                             'howto': [('Sao chép liên kết từng video',
                                        'Chọn Chia sẻ rồi Sao chép liên kết. youtu.be, watch và Shorts đều cùng '
                                        'loại ở đây.'),
                                       ('Lập danh sách',
                                        'Nhấn “Thêm liên kết” hoặc dán nhiều địa chỉ vào một ô, tối đa 33. Liên '
                                        'kết danh sách phát không duyệt cả danh sách.'),
                                       ('Chọn định dạng rồi tải',
                                        'Tự động hoặc MP4 giữ video; MP3 chỉ tiếng, 192 kbps. Nhấn Tải xuống và '
                                        'lưu ZIP.')],
                             'sections': [['Những liên kết YouTube nào dán được',
                                           'Địa chỉ watch, youtu.be và youtube.com/shorts mở đều dùng được. Nếu '
                                           'liên kết là một video trong danh sách phát, chỉ video đó được lưu — '
                                           'phần còn lại của danh sách thì không. Liên kết kênh hoặc cả danh sách '
                                           'phát không duyệt bộ sưu tập; hãy sao chép từng video bạn cần.',
                                           'Video giới hạn độ tuổi cần đăng nhập Google bị bỏ qua. Video chỉ dành '
                                           'cho thành viên và riêng tư cũng vậy, vì trang không vào YouTube.'],
                                          ['Lập một danh sách, đừng lặp từng lần tải',
                                           'Trình tải YouTube thông thường nhận một địa chỉ, đưa tệp, rồi bạn phải '
                                           'quay lại cho video tiếp. Ở đây danh sách là một việc. MP4 hoặc MP3 '
                                           'thành công vào một ZIP. Dòng thất bại được ghi vào failures.txt, phần '
                                           'còn lại hoàn tất.'],
                                          ['Chất lượng, thời lượng và Shorts',
                                           'Trên trang miễn phí, hình tối đa 720p. Shorts vẫn giữ dạng dọc; giới '
                                           'hạn là cạnh ngắn hơn (720×1280). Premium lên 1080p khi nguồn có. Video '
                                           'dài hơn khoảng 10 phút bị từ chối khi miễn phí; Premium cho khoảng 60 '
                                           'phút. Bạn có thể chọn 480p hoặc 360p cho tệp nhỏ hơn. YouTube thường '
                                           'tách hình và tiếng; công cụ này ghép chúng thành một MP4.'],
                                          ['YouTube cùng mạng khác',
                                           'TikTok, Instagram hoặc Vimeo có thể chung lô. Đó là điểm khác với bộ '
                                           'chuyển một trang. Nếu có ảnh xen kẽ, hãy để Tự động; MP3 sẽ bỏ qua '
                                           'hình.'],
                                          ['Khi một dòng YouTube thất bại',
                                           'Video có thể riêng tư, đã xóa, giới hạn độ tuổi, hoặc dài hơn gói của '
                                           'bạn. Lý do hiện trên dòng. Chỉ dán lại các liên kết đó vào danh sách '
                                           'mới. Xem <a href="/youtube-downloader/">trình tải YouTube</a>, <a '
                                           'href="/youtube-shorts-downloader/">Shorts</a>, <a '
                                           'href="/youtube-to-mp3/">YouTube sang MP3</a>, <a '
                                           'href="/troubleshooting/">lỗi</a>.']],
                             'faq': [('Cả danh sách phát bằng một liên kết?',
                                      'Không. Dán liên kết từng video bạn cần, tối đa 33 trên trang miễn phí.'),
                                     ('Shorts và video dài trong một ZIP?', 'Có. Shorts vẫn giữ dạng dọc.'),
                                     ('Video giới hạn độ tuổi?', 'Những video yêu cầu đăng nhập Google bị bỏ qua.'),
                                     ('Chất lượng MP3?', '192 kbps, từ kênh mở.')]},
        '/how-to/instagram/': {'title': 'Cách tải nhiều bài Instagram cùng lúc',
                               'desc': 'Tải nhiều Reels, ảnh và carousel Instagram công khai cùng lúc. Dán tối đa '
                                       '33 liên kết, trộn mạng khác, lưu một ZIP.',
                               'h1': 'Cách tải nhiều bài Instagram cùng lúc',
                               'lead': 'Dán danh sách Reels, video, ảnh và carousel công khai, tối đa 33 trên '
                                       'trang miễn phí, và lưu một ZIP. Stories và Highlights không có vì trang '
                                       'không đăng nhập. Công cụ giống hệt ở trên.',
                               'crumb': 'Instagram',
                               'tool': True,
                               'howto': [('Sao chép từng bài mở',
                                          'Máy bay giấy hoặc ba chấm, rồi Sao chép liên kết. Liên kết '
                                          'instagram.com đầy đủ và ngắn đều dùng được.'),
                                         ('Lập danh sách',
                                          'Thêm tối đa 33 liên kết. Nếu trộn Reels và ảnh, hãy để Tự động.'),
                                         ('Lưu ZIP',
                                          'Nhấn Tải xuống. Reels thành MP4, ảnh thành hình, mỗi slide carousel một '
                                          'tệp.')],
                               'sections': [['Những liên kết Instagram nào dùng được',
                                             'Reels, bài video, ảnh và carousel mở đều dùng được. Tài khoản riêng '
                                             'tư, Stories và Highlights bị bỏ qua — trang không vào Instagram. Nếu '
                                             'bài không mở khi chưa có tài khoản, công cụ này cũng không mở được.'],
                                            ['Reels, ảnh và carousel trong một việc',
                                             'Tự động giữ mỗi loại đúng tệp. Mỗi slide carousel thành một tệp '
                                             'riêng, theo thứ tự. MP3 chỉ trích tiếng video và bỏ hình, nên hãy để '
                                             'Tự động với danh sách hỗn hợp.'],
                                            ['Chất lượng và thời lượng',
                                             'Trên trang miễn phí, video tối đa 720p và khoảng 10 phút. Giới hạn '
                                             'Reel dọc là cạnh ngắn hơn. Premium nâng lên 1080p và khoảng 60 phút, '
                                             'nhưng không mở bài riêng tư.'],
                                            ['Instagram cùng mạng khác',
                                             'YouTube Shorts hoặc TikTok có thể chung ZIP. Công cụ Instagram một '
                                             'liên kết bắt bạn lặp lại từng địa chỉ; ở đây danh sách là một việc.'],
                                            ['Khi Instagram dừng một dòng',
                                             'Đôi khi máy chủ giới hạn yêu cầu. Dòng hiện lý do; đợi vài phút rồi '
                                             'chỉ thử lại các liên kết thất bại. Xem <a '
                                             'href="/instagram-downloader/">trình tải Instagram</a>, <a '
                                             'href="/instagram-reels-downloader/">Reels</a>, <a '
                                             'href="/instagram-photo-downloader/">ảnh</a>, <a '
                                             'href="/troubleshooting/">lỗi</a>.'],
                                            ['Quyền',
                                             'Chỉ lưu những gì bạn đã tạo hoặc được phép dùng. Việc bài công khai '
                                             'không tự thành giấy phép. Xem <a href="/terms/">điều khoản</a>.']],
                               'faq': [('Stories hoặc Highlights?', 'Không. Trang không đăng nhập.'),
                                       ('Slide carousel có tách riêng không?', 'Có, với Tự động, theo thứ tự.'),
                                       ('Mạng khác?', 'Có. Một danh sách, một ZIP.'),
                                       ('MP3 và ảnh?', 'MP3 bỏ qua hình. Nếu có ảnh, hãy để Tự động.')]},
        '/how-to/tiktok/': {'title': 'Cách tải nhiều video TikTok cùng lúc',
                            'desc': 'Tải nhiều video hoặc trình chiếu ảnh TikTok công khai cùng lúc. Dán tối đa 33 '
                                    'liên kết, thường không thủy ấn, trong một ZIP.',
                            'h1': 'Cách tải nhiều video TikTok cùng lúc',
                            'lead': 'Dán danh sách video hoặc trình chiếu TikTok mở và lưu một ZIP. Khi TikTok '
                                    'cung cấp tệp trình phát, video thường không có thủy ấn. Đây không phải công '
                                    'cụ TikTok một liên kết. Ô giống hệt ở trên.',
                            'crumb': 'TikTok',
                            'tool': True,
                            'howto': [('Sao chép liên kết',
                                       'Chọn Chia sẻ, rồi Sao chép liên kết. vm.tiktok.com và liên kết tiktok.com '
                                       'đầy đủ đều dùng được.'),
                                      ('Dán danh sách', 'Thêm tối đa 33, có thể kèm YouTube hoặc mạng khác.'),
                                      ('Lưu ZIP',
                                       'Tự động giữ video thành MP4 và trình chiếu thành hình. Nhấn Tải xuống.')],
                            'sections': [['Những liên kết TikTok nào dùng được',
                                          'Video mở và trình chiếu ảnh đều dùng được. Liên kết ngắn và đầy đủ đều '
                                          'được chấp nhận. Bài riêng tư, đã xóa, hoặc sau đăng nhập bị bỏ qua. '
                                          'Stories không được hỗ trợ. Cả hồ sơ không bị quét từ một liên kết.'],
                                         ['Nói rõ về thủy ấn',
                                          'Ứng dụng có thể hiện logo. Tệp trình phát thường là MP4 sạch. Trình tải '
                                          'này yêu cầu đúng tệp đó; nó không vẽ đè lên logo. Nếu TikTok chỉ đưa '
                                          'tệp có logo, đó là tệp bạn nhận. Không có công tắc logo so với bản '
                                          'sạch.'],
                                         ['Trình chiếu và MP3',
                                          'Bài ảnh, với Tự động, cho một tệp mỗi slide. MP3 bỏ qua hình tĩnh; hãy '
                                          'để Tự động cho trình chiếu. Chỉ cần tiếng thì chọn Âm thanh (MP3), 192 '
                                          'kbps.'],
                                         ['Nhiều liên kết, nhiều mạng',
                                          'Trang chỉ dành cho TikTok bắt bạn lặp lại từng địa chỉ. Ở đây 33 liên '
                                          'kết thành một ZIP, và bạn có thể trộn Instagram hoặc YouTube. Giới hạn '
                                          'miễn phí: 720p, khoảng 10 phút, khoảng 120 liên kết mỗi giờ.'],
                                         ['Khi một dòng thất bại',
                                          'Bài có thể riêng tư hoặc đã xóa, hoặc TikTok tạm thời chặn. Lý do nằm '
                                          'trên dòng và trong failures.txt. Xem <a '
                                          'href="/tiktok-downloader/">trình tải TikTok</a>, <a '
                                          'href="/tiktok-photo-downloader/">ảnh</a>, <a '
                                          'href="/tiktok-to-mp3/">MP3</a>, <a href="/troubleshooting/">lỗi</a>.'],
                                         ['Quyền',
                                          'Không có thủy ấn không phải giấy phép sử dụng. Chỉ lưu những gì bạn có '
                                          'quyền.']],
                            'faq': [('Luôn không có logo?',
                                     'Không. Trang yêu cầu tệp trình phát, thường là bản sạch, nhưng không đảm '
                                     'bảo.'),
                                    ('Trình chiếu?', 'Với Tự động, mỗi slide mở thành một tệp riêng.'),
                                    ('Chỉ TikTok?', 'Không. Mười hai mạng có thể chung một lô.'),
                                    ('Stories?', 'Không được hỗ trợ vì trang không đăng nhập.')]},
        '/how-to/facebook/': {'title': 'Cách tải nhiều video Facebook cùng lúc',
                              'desc': 'Tải nhiều video hoặc ảnh Facebook công khai cùng lúc. Dán tối đa 33 liên '
                                      'kết, trộn mạng khác, lưu một ZIP.',
                              'h1': 'Cách tải nhiều video Facebook cùng lúc',
                              'lead': 'Dán danh sách video và bài ảnh Facebook mở rồi lưu một ZIP. Trang không '
                                      'đăng nhập, nên bài chỉ bạn bè và nhóm kín bị bỏ qua. Công cụ giống hệt ở '
                                      'trên.',
                              'crumb': 'Facebook',
                              'tool': True,
                              'howto': [('Sao chép liên kết mở',
                                         'Chọn Chia sẻ, rồi Sao chép liên kết (facebook.com hoặc fb.watch). Kiểm '
                                         'tra trong cửa sổ ẩn danh rằng bài mở được mà không đăng nhập.'),
                                        ('Lập danh sách',
                                         'Thêm tối đa 33; YouTube hoặc Instagram cũng có thể chung lô.'),
                                        ('Lưu ZIP',
                                         'Tự động giữ video thành MP4 và ảnh thành hình. Nhấn Tải xuống.')],
                              'sections': [['Những liên kết Facebook nào dùng được',
                                            'Video hoặc bài ảnh mà ai cũng mở được không cần tài khoản thì dùng '
                                            'được. Reels công khai được xử lý như video. Bài chỉ bạn bè, nhóm kín, '
                                            'và nội dung chỉ hiện sau đăng nhập bị bỏ qua. Stories không được hỗ '
                                            'trợ.'],
                                           ['Một tệp, chất lượng tốt nhất',
                                            'Từ video mở chỉ lưu một tệp — tốt nhất, HD nếu có — không phải cả SD '
                                            'lẫn HD. Khi Facebook tách hình và tiếng, máy chủ ghép chúng thành một '
                                            'MP4. Trang miễn phí giới hạn 720p và khoảng 10 phút.'],
                                           ['Bài ảnh',
                                            'Với Tự động, ảnh thành hình. Cả album không bị quét từ một liên kết; '
                                            'hãy sao chép từng bài bạn cần. MP3 bỏ qua hình.'],
                                           ['Địa chỉ trung tâm dữ liệu',
                                            'Facebook thường từ chối địa chỉ trung tâm dữ liệu. Đó là giới hạn '
                                            'thật. Dòng hiện lý do; đợi rồi chỉ thử lại các liên kết thất bại đôi '
                                            'khi hữu ích. Mật khẩu sẽ không giúp.'],
                                           ['Cùng mạng khác',
                                            'Liên kết Facebook có thể chung ZIP với YouTube hoặc Instagram. Công '
                                            'cụ một liên kết không cho phép trộn như vậy.'],
                                           ['Khi một dòng thất bại',
                                            'Hãy đọc lý do, lấy các tệp thành công ra, rồi chỉ thử lại các liên '
                                            'kết còn lại. Xem <a href="/facebook-downloader/">trình tải '
                                            'Facebook</a>, <a href="/facebook-photo-downloader/">ảnh</a>, <a '
                                            'href="/troubleshooting/">lỗi</a>.']],
                              'faq': [('Cần tài khoản không?', 'Không. Chỉ bài mở được lưu.'),
                                      ('Cả SD và HD?', 'Không. Một tệp tốt nhất, HD nếu có.'),
                                      ('Cả album?', 'Không. Dán liên kết từng bài.'),
                                      ('Vì sao Facebook thường dừng?',
                                       'Trang thường chặn địa chỉ trung tâm dữ liệu. Lý do nằm trên dòng.')]},
        '/how-to/x/': {'title': 'Cách tải nhiều bài X (Twitter) cùng lúc',
                       'desc': 'Tải video và hình từ nhiều bài công khai trên X cùng lúc. Dán tối đa 33 liên kết; '
                               'x.com và twitter.com đều dùng được.',
                       'h1': 'Cách tải nhiều bài X cùng lúc',
                       'lead': 'Dán danh sách bài X (trước là Twitter) mở và lưu video thành MP4, hình thành ảnh, '
                               'trong một ZIP. Tài khoản được bảo vệ không mở được. Công cụ giống hệt ở trên.',
                       'crumb': 'X',
                       'tool': True,
                       'howto': [('Sao chép liên kết bài',
                                  'Chọn Chia sẻ, rồi Sao chép liên kết. Cả x.com và twitter.com đều dùng được.'),
                                 ('Dán danh sách', 'Thêm tối đa 33. Để Tự động để giữ cả video và hình.'),
                                 ('Lưu ZIP', 'Nhấn Tải xuống. Bài nhiều hình cho một tệp mỗi ảnh.')],
                       'sections': [['Những liên kết X nào dùng được',
                                     'Địa chỉ x.com và twitter.com của bài mở đều được chấp nhận. Bài chỉ chữ '
                                     'không có gì để lưu; dòng đó vào failures.txt. Hồ sơ được bảo vệ và bài chỉ '
                                     'hiện khi đăng nhập bị bỏ qua.'],
                                    ['Video và nhiều hình',
                                     'Video thành MP4 tối đa 720p trên trang miễn phí. Ảnh đính kèm bài thành tệp '
                                     'riêng, theo thứ tự. MP3 bỏ qua hình tĩnh.'],
                                    ['Không quét chuỗi hay hồ sơ',
                                     'Hãy dán liên kết các bài bạn cần. Trang này không quét tài khoản hoặc cả '
                                     'chuỗi từ một liên kết. Tối đa 33 liên kết trên trang miễn phí.'],
                                    ['Cùng mạng khác',
                                     'Bài X có thể chung ZIP với Instagram hoặc Reddit. Công cụ Twitter một liên '
                                     'kết không cho phép trộn như vậy.'],
                                    ['Khi một dòng thất bại',
                                     'Bài có thể được bảo vệ, đã xóa, hoặc chỉ chữ. Lý do hiện trên dòng. Xem <a '
                                     'href="/twitter-downloader/">trình tải X</a>, <a '
                                     'href="/twitter-photo-downloader/">ảnh</a>, <a '
                                     'href="/troubleshooting/">lỗi</a>.'],
                                    ['Quyền',
                                     'Bài công khai không tự thành giấy phép đăng lại. Chỉ lưu những gì bạn có '
                                     'quyền.']],
                       'faq': [('x.com và twitter.com?', 'Có, cả hai.'),
                               ('Nhiều hình?', 'Mỗi hình mở thành một tệp riêng, theo thứ tự.'),
                               ('Tài khoản được bảo vệ?', 'Không. Trang không đăng nhập.'),
                               ('Cả hồ sơ?', 'Không. Dán liên kết từng bài bạn cần.')]},
        '/how-to/pinterest/': {'title': 'Cách tải nhiều ghim Pinterest cùng lúc',
                               'desc': 'Tải nhiều ghim Pinterest công khai cùng lúc — ảnh, carousel hoặc video. '
                                       'Tối đa 33 liên kết; bảng không bị quét.',
                               'h1': 'Cách tải nhiều ghim Pinterest cùng lúc',
                               'lead': 'Dán liên kết các ghim mở và lưu ảnh, slide carousel hoặc video trong một '
                                       'ZIP. Một liên kết bảng hoặc hồ sơ không lấy hết các ghim. Công cụ giống '
                                       'hệt ở trên.',
                               'crumb': 'Pinterest',
                               'tool': True,
                               'howto': [('Sao chép liên kết từng ghim',
                                          'Mở ghim công khai, không phải bảng hay hồ sơ.'),
                                         ('Lập danh sách',
                                          'Thêm tối đa 33 ghim, có thể kèm mạng khác. Để Tự động.'),
                                         ('Lưu ZIP', 'Nhấn Tải xuống. Ảnh thành hình, video thành MP4.')],
                               'sections': [['Ghim, không phải cả bảng',
                                             'Sao chép địa chỉ từng ghim bạn cần. Bảng, hồ sơ hoặc tìm kiếm không '
                                             'bị quét. Nếu Pinterest yêu cầu đăng nhập để hiện ghim, trang này '
                                             'cũng không mở được.'],
                                            ['Ảnh, carousel và video',
                                             'Tự động giữ tệp đúng loại. Ghim video thành MP4, tối đa 720p khi '
                                             'miễn phí. Chỉ cần tiếng thì chọn MP3, 192 kbps. Slide carousel có '
                                             'thể thành tệp riêng.'],
                                            ['Nhiều ghim, một ZIP',
                                             'Công cụ Pinterest một liên kết bắt bạn lặp lại từng ghim. Ở đây danh '
                                             'sách là một việc, tối đa 33 trên trang miễn phí.'],
                                            ['Mạng khác',
                                             'Bạn có thể trộn ghim với Flickr, Instagram hoặc YouTube. Đó là lợi '
                                             'thế hàng loạt và nhiều trang.'],
                                            ['Quyền',
                                             '“Ghim mở” không phải giấy phép ghim lại hay dùng thương mại. Chỉ tải '
                                             'những gì bạn có quyền. Xem <a href="/terms/">điều khoản</a>.'],
                                            ['Khi một ghim thất bại',
                                             'Ghim có thể riêng tư, đã xóa, hoặc liên kết là của bảng. Lý do nằm '
                                             'trên dòng. Xem <a href="/pinterest-downloader/">trình tải '
                                             'Pinterest</a>, <a href="/pinterest-video-downloader/">video</a>, <a '
                                             'href="/troubleshooting/">lỗi</a>.']],
                               'faq': [('Cả bảng bằng một liên kết?', 'Không. Dán liên kết từng ghim.'),
                                       ('Ảnh và video trong một ZIP?', 'Có, với Tự động.'),
                                       ('Chỉ lấy tiếng?', 'Chọn Âm thanh (MP3), 192 kbps.'),
                                       ('Ghim cần đăng nhập?', 'Không mở được. Trang không vào Pinterest.')]},
        '/how-to/reddit/': {'title': 'Cách tải nhiều bài Reddit cùng lúc',
                            'desc': 'Tải nhiều video, hình và bộ sưu tập Reddit công khai cùng lúc. Dán tối đa 33 '
                                    'liên kết; bài chỉ chữ không có tệp.',
                            'h1': 'Cách tải nhiều bài Reddit cùng lúc',
                            'lead': 'Dán danh sách bài Reddit mở và lưu video, hình hoặc slide bộ sưu tập trong '
                                    'một ZIP. Bài chỉ chữ không có gì để lưu. Công cụ giống hệt ở trên.',
                            'crumb': 'Reddit',
                            'tool': True,
                            'howto': [('Sao chép liên kết bài',
                                       'Sao chép địa chỉ reddit.com của bài mở, hoặc liên kết ngắn Reddit hiện.'),
                                      ('Lập danh sách', 'Thêm tối đa 33, gồm bộ sưu tập và mạng khác. Để Tự động.'),
                                      ('Lưu ZIP', 'Nhấn Tải xuống. Mỗi slide bộ sưu tập thành một tệp riêng.')],
                            'sections': [['Bài có phương tiện, không phải chữ',
                                          'Video, hình và bộ sưu tập đều dùng được. Bài chỉ chữ hoặc chỉ liên kết '
                                          'không có tệp; dòng đó vào failures.txt, phần còn lại hoàn tất. Bài '
                                          'riêng tư, đã xóa, và bài Reddit yêu cầu đăng nhập bị bỏ qua.'],
                                         ['Bộ sưu tập từng slide một',
                                          'Bộ sưu tập mở, với Tự động, tạo một tệp cho mỗi hình hoặc video, theo '
                                          'thứ tự. MP3 bỏ qua hình tĩnh, nên hãy để Tự động cho bộ sưu tập.'],
                                         ['Không quét cộng đồng',
                                          'Trang này không đi hết subreddit hoặc hồ sơ từ một liên kết, và không '
                                          'lưu bình luận. Hãy sao chép từng bài bạn cần, tối đa 33 trên trang miễn '
                                          'phí.'],
                                         ['Mạng khác',
                                          'Liên kết Reddit có thể chung ZIP với Imgur, Flickr hoặc YouTube. Công '
                                          'cụ Reddit một liên kết không cho phép trộn như vậy.'],
                                         ['Khi một dòng thất bại',
                                          'Bài có thể chỉ chữ, đã xóa, hoặc riêng tư. Lý do nằm trên dòng. Xem <a '
                                          'href="/reddit-downloader/">trình tải Reddit</a>, <a '
                                          'href="/reddit-image-downloader/">hình</a>, <a '
                                          'href="/troubleshooting/">lỗi</a>.'],
                                         ['Quyền',
                                          'Nội dung người dùng thuộc quy tắc và bản quyền của họ. Chỉ lưu những gì '
                                          'bạn có quyền.']],
                            'faq': [('Cần tài khoản không?', 'Không. Chỉ bài mở được lưu.'),
                                    ('Bộ sưu tập?', 'Mỗi phần tử mở thành một tệp riêng, theo thứ tự.'),
                                    ('Chỉ chữ?', 'Không có tệp; dòng đó vào failures.txt.'),
                                    ('Cả cộng đồng?', 'Không. Dán liên kết từng bài.')]},
        '/how-to/vimeo/': {'title': 'Cách tải nhiều video Vimeo cùng lúc',
                           'desc': 'Tải nhiều video Vimeo công khai cùng lúc. Dán tối đa 33 liên kết, MP4 hoặc '
                                   'MP3, trong một ZIP. Không gồm video có mật khẩu.',
                           'h1': 'Cách tải nhiều video Vimeo cùng lúc',
                           'lead': 'Dán danh sách video Vimeo mở và lưu MP4 hoặc MP3 trong một ZIP. Video riêng tư '
                                   'hoặc có mật khẩu bị bỏ qua vì trang không đăng nhập. Công cụ giống hệt ở trên.',
                           'crumb': 'Vimeo',
                           'tool': True,
                           'howto': [('Sao chép liên kết vimeo.com mở',
                                      'Lấy địa chỉ video chạy được mà không đăng nhập.'),
                                     ('Lập danh sách', 'Thêm tối đa 33; YouTube cũng có thể chung lô.'),
                                     ('Lưu ZIP', 'Tự động hoặc MP4 giữ hình; MP3 chỉ tiếng, 192 kbps.')],
                           'sections': [['Chỉ video Vimeo mở',
                                         'Video công khai dùng được. Video có mật khẩu, riêng tư, hoặc cần đăng '
                                         'nhập thì không. Trang không vào Vimeo.'],
                                        ['Chất lượng và thời lượng',
                                         'Trang miễn phí tối đa 720p và khoảng 10 phút. Premium tối đa 1080p và '
                                         'khoảng 60 phút, khi nguồn có. Video dài hơn gói của bạn chỉ bị từ chối '
                                         'trên dòng đó.'],
                                        ['MP3',
                                         'Âm thanh (MP3) trích kênh mở ở 192 kbps và bỏ hình. Không xuất khung '
                                         'hình.'],
                                        ['Mạng khác',
                                         'Vimeo và YouTube có thể chung một ZIP. Công cụ Vimeo một liên kết không '
                                         'cho danh sách này.'],
                                        ['Khi một dòng thất bại',
                                         'Video có thể yêu cầu mật khẩu, đã xóa, hoặc dài hơn giới hạn. Lý do nằm '
                                         'trên dòng. Xem <a href="/vimeo-downloader/">trình tải Vimeo</a>, <a '
                                         'href="/vimeo-to-mp3/">MP3</a>, <a href="/troubleshooting/">lỗi</a>.'],
                                        ['Quyền',
                                         'Nhiều tác giả Vimeo tắt tải xuống hoặc giới hạn giấy phép. Chỉ lưu những '
                                         'gì bạn có quyền.']],
                           'faq': [('Video có mật khẩu?', 'Không. Không có chế độ mật khẩu hay đăng nhập.'),
                                   ('Chất lượng MP3?', '192 kbps.'),
                                   ('YouTube cùng lúc?', 'Có. Một danh sách, một ZIP.'),
                                   ('Bao lâu khi miễn phí?', 'Khoảng 10 phút mỗi video. Premium khoảng 60.')]},
        '/how-to/dailymotion/': {'title': 'Cách tải nhiều video Dailymotion cùng lúc',
                                 'desc': 'Tải nhiều video Dailymotion công khai cùng lúc. Dán tối đa 33 liên kết. '
                                         'Không đăng nhập, chất lượng thường chỉ 288p.',
                                 'h1': 'Cách tải nhiều video Dailymotion cùng lúc',
                                 'lead': 'Dán danh sách video Dailymotion mở và lưu một ZIP. Không đăng nhập, '
                                         'nguồn thường chỉ đưa 288p. Premium không tạo ra hình sắc hơn từ tệp công '
                                         'khai đó. Công cụ giống hệt ở trên.',
                                 'crumb': 'Dailymotion',
                                 'tool': True,
                                 'howto': [('Sao chép liên kết mở',
                                            'Lấy địa chỉ video chạy được mà không cần tài khoản.'),
                                           ('Lập danh sách', 'Thêm tối đa 33, gồm mạng khác.'),
                                           ('Lưu ZIP', 'Nhấn Tải xuống. Tệp công khai nhận được sẽ vào ZIP.')],
                                 'sections': [['Chất lượng mà nguồn đưa ra',
                                               'Không đăng nhập, Dailymotion thường chỉ đưa 288p. Trình tải này '
                                               'lưu đúng tệp mở đó. Trang miễn phí có thể lên 720p và Premium lên '
                                               '1080p, nhưng chỉ khi nguồn có chất lượng đó. Premium không tạo ra '
                                               'hình sắc hơn.'],
                                              ['Chỉ video mở',
                                               'Trang không vào Dailymotion. Video riêng tư hoặc cần đăng nhập bị '
                                               'bỏ qua.'],
                                              ['Thời lượng và MP3',
                                               'Khoảng 10 phút khi miễn phí, khoảng 60 với Premium. Âm thanh (MP3) '
                                               'trích tiếng ở 192 kbps.'],
                                              ['Mạng khác',
                                               'Bạn có thể trộn Dailymotion với YouTube hoặc Vimeo trong một ZIP, '
                                               'tối đa 33 trên trang miễn phí.'],
                                              ['Khi một dòng thất bại',
                                               'Video có thể riêng tư, đã xóa, hoặc dài hơn giới hạn. Lý do nằm '
                                               'trên dòng. Xem <a href="/dailymotion-downloader/">trình tải '
                                               'Dailymotion</a>, <a href="/mp3-downloader/">MP3</a>, <a '
                                               'href="/troubleshooting/">lỗi</a>.'],
                                              ['Quyền',
                                               'Chỉ lưu những gì bạn có quyền. Luồng công khai không tự thành giấy '
                                               'phép tải xuống.']],
                                 'faq': [('Vì sao không có 1080p?',
                                          'Không đăng nhập thường chỉ có 288p. Premium không tạo ra nguồn tốt '
                                          'hơn.'),
                                         ('Đăng nhập có được chất lượng cao hơn?', 'Trang này không đăng nhập.'),
                                         ('Mạng khác?', 'Có. Một ZIP.'),
                                         ('MP3?', 'Chọn Âm thanh (MP3), 192 kbps.')]},
        '/how-to/imgur/': {'title': 'Cách tải nhiều hình Imgur cùng lúc',
                           'desc': 'Tải nhiều hình, album và video Imgur công khai cùng lúc. Mỗi hình trong album '
                                   'mở thành một tệp, tối đa 33 liên kết.',
                           'h1': 'Cách tải nhiều hình Imgur cùng lúc',
                           'lead': 'Dán hình, video hoặc album Imgur mở và lưu một ZIP. Album mở là ngoại lệ: mỗi '
                                   'hình công khai thành một tệp riêng. Công cụ giống hệt ở trên.',
                           'crumb': 'Imgur',
                           'tool': True,
                           'howto': [('Sao chép liên kết hình, video hoặc album',
                                      'Lấy địa chỉ imgur.com công khai.'),
                                     ('Lập danh sách',
                                      'Thêm tối đa 33; Reddit hoặc Flickr cũng có thể vào. Để Tự động.'),
                                     ('Lưu ZIP',
                                      'Nhấn Tải xuống. Mỗi phần tử của album mở thành một tệp riêng, theo thứ '
                                      'tự.')],
                           'sections': [['Ngoại lệ album',
                                         'Với hầu hết mạng, hồ sơ hoặc bảng không bị quét từ một liên kết. Album '
                                         'Imgur khác: một liên kết album công khai tạo một tệp cho mỗi hình hoặc '
                                         'video mở. Hình hoặc video đơn thành một tệp. Mục ẩn hoặc đã xóa bị bỏ '
                                         'qua.'],
                                        ['Ảnh và video',
                                         'Tự động giữ tệp đúng loại. MP3 bỏ qua hình tĩnh, nên hãy để Tự động cho '
                                         'album.'],
                                        ['Nhiều liên kết, một ZIP',
                                         'Nhiều album và tệp đơn có thể chung một việc, tối đa 33 liên kết trên '
                                         'trang miễn phí.'],
                                        ['Mạng khác',
                                         'Bạn có thể trộn Imgur với Reddit hoặc Flickr. Đó là lợi thế hàng loạt.'],
                                        ['Khi một dòng thất bại',
                                         'Album có thể ẩn, đã xóa, hoặc riêng tư. Lý do nằm trên dòng. Xem <a '
                                         'href="/imgur-downloader/">trình tải Imgur</a>, <a '
                                         'href="/reddit-image-downloader/">hình Reddit</a>, <a '
                                         'href="/troubleshooting/">lỗi</a>.'],
                                        ['Quyền',
                                         'Thư viện công khai của Imgur có thể chứa nội dung có bản quyền. Chỉ lưu '
                                         'những gì bạn có quyền.']],
                           'faq': [('Một liên kết album lấy hết hình?',
                                    'Có, nếu album mở được mà không đăng nhập.'),
                                   ('Album ẩn?', 'Không. Trang không đăng nhập.'),
                                   ('MP3?', 'Hình bị bỏ qua. Hãy dùng Tự động.'),
                                   ('Reddit cùng lúc?', 'Có. Tự động, một ZIP.')]},
        '/how-to/flickr/': {'title': 'Cách tải nhiều ảnh Flickr cùng lúc',
                            'desc': 'Tải nhiều ảnh Flickr công khai cùng lúc. Dán tối đa 33 liên kết. Photostream '
                                    'hoặc album không bị quét từ một liên kết.',
                            'h1': 'Cách tải nhiều ảnh Flickr cùng lúc',
                            'lead': 'Dán liên kết ảnh Flickr mở và lưu hình trong một ZIP. Một liên kết '
                                    'photostream, bộ hoặc hồ sơ không lấy hết ảnh. Công cụ giống hệt ở trên.',
                            'crumb': 'Flickr',
                            'tool': True,
                            'howto': [('Sao chép liên kết từng ảnh',
                                       'Lấy địa chỉ flickr.com của ảnh, không phải bộ hay hồ sơ.'),
                                      ('Lập danh sách', 'Thêm tối đa 33, gồm mạng khác. Để Tự động.'),
                                      ('Lưu ZIP', 'Nhấn Tải xuống. Mỗi ảnh mở thành một tệp hình.')],
                            'sections': [['Ảnh lẻ, không phải cả luồng',
                                          'Hãy sao chép từng ảnh bạn cần. Photostream, album và hồ sơ không bị '
                                          'quét. Ảnh riêng tư, chỉ bạn bè hoặc chỉ gia đình bị bỏ qua vì trang '
                                          'không vào Flickr.'],
                                         ['Định dạng',
                                          'Tự động giữ hình. MP3 bỏ qua hình tĩnh — đừng chọn cho danh sách ảnh.'],
                                         ['Nhiều ảnh, một ZIP',
                                          'Công cụ Flickr một liên kết bắt bạn lặp lại từng ảnh. Ở đây 33 liên kết '
                                          'là một việc.'],
                                         ['Mạng khác',
                                          'Bạn có thể trộn Flickr với Imgur hoặc Instagram, trong một ZIP.'],
                                         ['Giấy phép',
                                          'Một số ảnh Flickr dùng Creative Commons, một số giữ mọi quyền. Hãy đọc '
                                          'giấy phép. “Công khai” không tự cho phép mọi cách dùng.'],
                                         ['Khi một ảnh thất bại',
                                          'Ảnh có thể riêng tư hoặc đã xóa, hoặc liên kết là của bộ. Lý do nằm '
                                          'trên dòng. Xem <a href="/flickr-downloader/">trình tải Flickr</a>, <a '
                                          'href="/imgur-downloader/">Imgur</a>, <a '
                                          'href="/troubleshooting/">lỗi</a>.']],
                            'faq': [('Cả photostream?', 'Không. Dán liên kết từng ảnh.'),
                                    ('Cần tài khoản không?', 'Không. Chỉ ảnh mở được lưu.'),
                                    ('MP3?', 'Hình bị bỏ qua. Hãy để Tự động.'),
                                    ('Instagram cùng lúc?', 'Có. Một ZIP.')]},
        '/how-to/wikimedia/': {'title': 'Cách tải nhiều tệp Wikimedia cùng lúc',
                               'desc': 'Tải nhiều tệp công khai hiện tại từ Wikimedia Commons hoặc Wikipedia cùng '
                                       'lúc. Tối đa 33 liên kết; không gồm danh mục hay bản cũ.',
                               'h1': 'Cách tải nhiều tệp Wikimedia cùng lúc',
                               'lead': 'Dán liên kết các trang tệp hiện tại trên Commons hoặc Wikipedia và lưu một '
                                       'ZIP. Trang không lấy bản cũ, bài viết hay cả danh mục. Công cụ giống hệt ở '
                                       'trên.',
                               'crumb': 'Wikimedia',
                               'tool': True,
                               'howto': [('Sao chép liên kết trang tệp',
                                          'Mở trang tệp hiện tại trên Commons hoặc Wikipedia, không phải danh mục '
                                          'hay bài viết.'),
                                         ('Lập danh sách', 'Thêm tối đa 33 liên kết tệp. Để Tự động.'),
                                         ('Lưu ZIP',
                                          'Nhấn Tải xuống. Tệp hiện tại của mỗi liên kết vào kho lưu trữ.')],
                               'sections': [['Tệp hiện tại, không phải lịch sử',
                                             'Đúng tệp mà trang tệp hiện khi chưa đăng nhập được lưu. Các bản sửa '
                                             'cũ không có. Liên kết bài viết hoặc danh mục không duyệt bộ sưu tập '
                                             '— hãy dán trang của từng tệp bạn cần.'],
                                            ['Hình và video',
                                             'Hầu hết tệp Commons là hình và được lưu thành ảnh. Khi có video, Tự '
                                             'động có thể giữ nó thành tệp video.'],
                                            ['Nhiều tệp, một ZIP',
                                             '33 liên kết là một việc. Mạng khác cũng có thể chung danh sách.'],
                                            ['Giấy phép và ghi công',
                                             'Nhiều tệp dùng giấy phép tự do, nhưng ghi công, chia sẻ tương tự '
                                             'hoặc điều kiện khác có thể áp dụng. Trang này không làm thay bạn '
                                             'phần giấy phép. Hãy đọc giấy phép trên trang tệp.'],
                                            ['Khi một dòng thất bại',
                                             'Liên kết có thể là bài viết hoặc danh mục, hoặc tệp đã bị xóa. Lý do '
                                             'nằm trên dòng. Xem <a href="/wikimedia-downloader/">trình tải '
                                             'Wikimedia</a>, <a href="/supported-sites/">các trang được hỗ '
                                             'trợ</a>, <a href="/troubleshooting/">lỗi</a>.'],
                                            ['Quyền',
                                             'Giấy phép tự do vẫn có điều kiện. Hãy đọc chúng trước khi dùng.']],
                               'faq': [('Liên kết danh mục lấy hết tệp?', 'Không. Cần liên kết trang từng tệp.'),
                                       ('Bản cũ?', 'Không. Chỉ tệp hiện tại.'),
                                       ('Liên kết bài viết?', 'Bài viết không bị quét.'),
                                       ('Mạng khác?', 'Có. Tự động, một ZIP.')]}},
 'ar': {'/how-to/youtube/': {'title': 'كيف تنزّل عدة فيديوهات YouTube دفعة واحدة',
                             'desc': 'نزّل عدة فيديوهات أو Shorts YouTube عامة دفعة واحدة. الصق حتى 33 رابطًا '
                                     'واخلط شبكات أخرى واحفظ ZIP.',
                             'h1': 'كيف تنزّل عدة فيديوهات YouTube دفعة واحدة',
                             'lead': 'هذه الصفحة منزّل YouTube جماعي: الصق قائمة فيديوهات أو Shorts عامة، حتى 33 '
                                     'في الصفحة المجانية، واحفظ ZIP. يمكن أن تضم القائمة شبكات أخرى. الأداة نفسها '
                                     'في الأعلى.',
                             'crumb': 'YouTube',
                             'tool': True,
                             'howto': [('انسخ رابط كل فيديو',
                                        'اختر مشاركة ثم انسخ الرابط. youtu.be وwatch وShorts نوع واحد هنا.'),
                                       ('أنشئ قائمة',
                                        'اضغط «إضافة رابط» أو الصق عدة عناوين في حقل واحد، حتى 33. رابط قائمة '
                                        'التشغيل لا يمرّ على القائمة كلها.'),
                                       ('اختر التنسيق ونزّل',
                                        'يبقي «تلقائي» أو MP4 الفيديو؛ MP3 الصوت فقط، 192 kbps. اضغط تنزيل واحفظ '
                                        'ZIP.')],
                             'sections': [['أي روابط YouTube يمكن لصقها',
                                           'تعمل عناوين watch وyoutu.be وyoutube.com/shorts المفتوحة. إذا كان '
                                           'الرابط فيديوًا داخل قائمة تشغيل يُحفظ ذلك الفيديو فقط — لا بقية '
                                           'القائمة. رابط القناة أو قائمة التشغيل كلها لا يزحف إلى المجموعة؛ انسخ '
                                           'كل فيديو تحتاجه.',
                                           'تُتخطى الفيديوهات مقيدة العمر التي تحتاج تسجيل دخول Google. كذلك '
                                           'فيديوهات الأعضاء فقط والخاصة، لأن الموقع لا يدخل YouTube.'],
                                          ['أنشئ قائمة ولا تكرر تنزيلًا واحدًا',
                                           'منزّل YouTube المعتاد يأخذ عنوانًا ويعطي ملفًا ثم تعود للتالي. هنا '
                                           'القائمة مهمة واحدة. تدخل ملفات MP4 أو MP3 الناجحة ZIPًا واحدًا. يُكتب '
                                           'الصف الفاشل في failures.txt وتكتمل البقية.'],
                                          ['الجودة والمدة وShorts',
                                           'في الصفحة المجانية تتوقف الصورة عند 720p. تبقى Shorts عمودية؛ الحد هو '
                                           'الضلع الأقصر (720×1280). تصل Premium إلى 1080p عندما يتوفر في المصدر. '
                                           'تُرفض الفيديوهات الأطول من نحو 10 دقائق مجانًا؛ تعطي Premium نحو 60 '
                                           'دقيقة. يمكنك اختيار 480p أو 360p لملف أصغر. كثيرًا ما يفصل YouTube '
                                           'الصورة عن الصوت؛ تدمجهما هذه الأداة في MP4 واحد.'],
                                          ['YouTube مع شبكات أخرى',
                                           'يمكن أن يشترك TikTok أو Instagram أو Vimeo في الدفعة. هذا الفرق عن '
                                           'محوّل موقع واحد. إذا وُجدت صور فاترك «تلقائي»؛ سيتجاوز MP3 الصور.'],
                                          ['عندما يفشل صف YouTube',
                                           'قد يكون الفيديو خاصًا أو محذوفًا أو مقيد العمر أو أطول من خطتك. يظهر '
                                           'السبب في الصف. الصق فقط تلك الروابط في قائمة جديدة. انظر <a '
                                           'href="/youtube-downloader/">منزّل YouTube</a> و<a '
                                           'href="/youtube-shorts-downloader/">Shorts</a> و<a '
                                           'href="/youtube-to-mp3/">YouTube إلى MP3</a> و<a '
                                           'href="/troubleshooting/">الأخطاء</a>.']],
                             'faq': [('قائمة التشغيل برابط واحد؟',
                                      'لا. الصق رابط كل فيديو تحتاجه، حتى 33 في الصفحة المجانية.'),
                                     ('Shorts وفيديوهات طويلة في ZIP واحد؟', 'نعم. تبقى Shorts عمودية.'),
                                     ('فيديوهات مقيدة العمر؟', 'تُتخطى تلك التي تتطلب تسجيل دخول Google.'),
                                     ('جودة MP3؟', '192 kbps من المسار المفتوح.')]},
        '/how-to/instagram/': {'title': 'كيف تنزّل عدة منشورات Instagram دفعة واحدة',
                               'desc': 'نزّل عدة Reels وصور وcarousel عامة من Instagram دفعة واحدة. الصق حتى 33 '
                                       'رابطًا واخلط شبكات أخرى واحفظ ZIP.',
                               'h1': 'كيف تنزّل عدة منشورات Instagram دفعة واحدة',
                               'lead': 'الصق قائمة Reels وفيديو وصور وcarousel عامة، حتى 33 في الصفحة المجانية، '
                                       'واحفظ ZIP. لا Stories ولا Highlights لأن الموقع لا يسجّل الدخول. الأداة '
                                       'نفسها في الأعلى.',
                               'crumb': 'Instagram',
                               'tool': True,
                               'howto': [('انسخ كل منشور مفتوح',
                                          'أيقونة الطائرة أو النقاط الثلاث ثم انسخ الرابط. يعمل رابط instagram.com '
                                          'الكامل والمختصر.'),
                                         ('أنشئ قائمة', 'أضف حتى 33 رابطًا. إذا خلطت Reels وصورًا فاترك «تلقائي».'),
                                         ('احفظ ZIP',
                                          'اضغط تنزيل. تصبح Reels ملفات MP4 والصور صورًا وكل شريحة carousel '
                                          'ملفًا.')],
                               'sections': [['أي روابط Instagram تعمل',
                                             'تعمل Reels ومنشورات الفيديو والصور والـ carousel المفتوحة. تُتخطى '
                                             'الحسابات الخاصة وStories وHighlights — الموقع لا يدخل Instagram. إذا '
                                             'لم يُفتح المنشور بلا حساب فلن تفتحه هذه الأداة أيضًا.'],
                                            ['Reels وصور وcarousel في مهمة واحدة',
                                             'يبقي «تلقائي» كل نوع في الملف الصحيح. تصبح كل شريحة carousel ملفًا '
                                             'منفصلًا بالترتيب. يستخرج MP3 صوت الفيديو فقط ويتجاوز الصور، لذا اترك '
                                             '«تلقائي» للقائمة المختلطة.'],
                                            ['الجودة والمدة',
                                             'في الصفحة المجانية الفيديو حتى 720p ونحو 10 دقائق. حد الـ Reel '
                                             'العمودي هو الضلع الأقصر. ترفع Premium إلى 1080p ونحو 60 دقيقة، لكنها '
                                             'لا تفتح منشورات خاصة.'],
                                            ['Instagram مع شبكات أخرى',
                                             'يمكن أن تشترك YouTube Shorts أو TikTok في ZIP. تجبرك أداة Instagram '
                                             'برابط واحد على التكرار لكل عنوان؛ هنا القائمة مهمة واحدة.'],
                                            ['عندما يوقف Instagram صفًا',
                                             'أحيانًا يحد المضيف الطلبات. يظهر السبب في الصف؛ انتظر دقائق ثم أعد '
                                             'فقط الروابط الفاشلة. انظر <a href="/instagram-downloader/">منزّل '
                                             'Instagram</a> و<a href="/instagram-reels-downloader/">Reels</a> و<a '
                                             'href="/instagram-photo-downloader/">الصور</a> و<a '
                                             'href="/troubleshooting/">الأخطاء</a>.'],
                                            ['الحقوق',
                                             'احفظ فقط ما أنشأته أو يُسمح لك باستخدامه. ظهور المنشور للعامة ليس '
                                             'ترخيصًا بذاته. انظر <a href="/terms/">الشروط</a>.']],
                               'faq': [('Stories أو Highlights؟', 'لا. الموقع لا يسجّل الدخول.'),
                                       ('هل تنفصل شرائح الـ carousel؟', 'نعم مع «تلقائي»، بالترتيب.'),
                                       ('شبكات أخرى؟', 'نعم. قائمة واحدة وملف ZIP واحد.'),
                                       ('MP3 والصور؟', 'يتجاوز MP3 الصور. إن وُجدت صور فاترك «تلقائي».')]},
        '/how-to/tiktok/': {'title': 'كيف تنزّل عدة فيديوهات TikTok دفعة واحدة',
                            'desc': 'نزّل عدة فيديوهات أو عروض صور TikTok عامة دفعة واحدة. الصق حتى 33 رابطًا، '
                                    'غالبًا بلا علامة مائية، في ZIP.',
                            'h1': 'كيف تنزّل عدة فيديوهات TikTok دفعة واحدة',
                            'lead': 'الصق قائمة فيديوهات أو عروض TikTok مفتوحة واحفظ ZIP. عندما يوفّر TikTok ملف '
                                    'المشغّل غالبًا ما يأتي الفيديو بلا علامة مائية. هذه ليست أداة TikTok برابط '
                                    'واحد. المربع نفسه في الأعلى.',
                            'crumb': 'TikTok',
                            'tool': True,
                            'howto': [('انسخ الرابط',
                                       'اختر مشاركة ثم انسخ الرابط. يعمل vm.tiktok.com ورابط tiktok.com الكامل.'),
                                      ('الصق القائمة', 'أضف حتى 33، ويمكن خلط YouTube أو شبكات أخرى.'),
                                      ('احفظ ZIP', 'يبقي «تلقائي» الفيديو كملف MP4 والعرض كصور. اضغط تنزيل.')],
                            'sections': [['أي روابط TikTok تعمل',
                                          'تعمل الفيديوهات المفتوحة وعروض الصور. يُقبل الرابط المختصر والكامل. '
                                          'تُتخطى المنشورات الخاصة أو المحذوفة أو التي تتطلب تسجيل الدخول. Stories '
                                          'غير مدعومة. لا زحف إلى الملف الشخصي كله من رابط واحد.'],
                                         ['وضوح بشأن العلامة المائية',
                                          'قد يظهر شعار في التطبيق. ملف المشغّل غالبًا MP4 نظيف. تطلب هذه الأداة '
                                          'ذلك الملف تحديدًا؛ لا ترسم فوق الشعار. إذا أعاد TikTok ملفًا بشعار فقط '
                                          'فذلك ما تحصل عليه. لا يوجد مفتاح للشعار مقابل النسخة النظيفة.'],
                                         ['العروض وMP3',
                                          'تعطي منشورات الصور، مع «تلقائي»، ملفًا لكل شريحة. يتجاوز MP3 الصور '
                                          'الثابتة؛ اترك «تلقائي» للعروض. للصوت فقط اختر صوت (MP3)، 192 kbps.'],
                                         ['عدة روابط وشبكات عدة',
                                          'موقع TikTok فقط يجبرك على التكرار لكل عنوان. هنا 33 رابطًا تصبح ZIPًا '
                                          'واحدًا، ويمكنك خلط Instagram أو YouTube. الحدود المجانية: 720p ونحو 10 '
                                          'دقائق ونحو 120 رابطًا في الساعة.'],
                                         ['عندما يفشل صف',
                                          'قد يكون المنشور خاصًا أو محذوفًا، أو قد يحجب TikTok مؤقتًا. السبب في '
                                          'الصف وفي failures.txt. انظر <a href="/tiktok-downloader/">منزّل '
                                          'TikTok</a> و<a href="/tiktok-photo-downloader/">الصور</a> و<a '
                                          'href="/tiktok-to-mp3/">MP3</a> و<a '
                                          'href="/troubleshooting/">الأخطاء</a>.'],
                                         ['الحقوق', 'غياب العلامة المائية ليس إذن استخدام. احفظ فقط ما يحق لك.']],
                            'faq': [('دائمًا بلا شعار؟',
                                     'لا. تطلب الصفحة ملف المشغّل، وهو غالبًا نظيف، لكن بلا ضمان.'),
                                    ('عرض الشرائح؟', 'مع «تلقائي» تصبح كل شريحة مفتوحة ملفًا منفصلًا.'),
                                    ('TikTok فقط؟', 'لا. يمكن أن تشترك اثنتا عشرة شبكة في دفعة واحدة.'),
                                    ('Stories؟', 'غير مدعومة لأن الموقع لا يسجّل الدخول.')]},
        '/how-to/facebook/': {'title': 'كيف تنزّل عدة فيديوهات Facebook دفعة واحدة',
                              'desc': 'نزّل عدة فيديوهات أو صور Facebook عامة دفعة واحدة. الصق حتى 33 رابطًا واخلط '
                                      'شبكات أخرى واحفظ ZIP.',
                              'h1': 'كيف تنزّل عدة فيديوهات Facebook دفعة واحدة',
                              'lead': 'الصق قائمة فيديوهات ومنشورات صور Facebook مفتوحة واحفظ ZIP. الموقع لا يسجّل '
                                      'الدخول، لذلك تُتخطى منشورات الأصدقاء فقط والمجموعات المغلقة. الأداة نفسها '
                                      'في الأعلى.',
                              'crumb': 'Facebook',
                              'tool': True,
                              'howto': [('انسخ رابطًا مفتوحًا',
                                         'اختر مشاركة ثم انسخ الرابط (facebook.com أو fb.watch). تحقق في نافذة '
                                         'خاصة أن المنشور يُفتح بلا تسجيل دخول.'),
                                        ('أنشئ قائمة', 'أضف حتى 33؛ يمكن أن يشترك YouTube أو Instagram في الدفعة.'),
                                        ('احفظ ZIP', 'يبقي «تلقائي» الفيديو كملف MP4 والصور كصور. اضغط تنزيل.')],
                              'sections': [['أي روابط Facebook تعمل',
                                            'يعمل الفيديو أو منشور الصور الذي يفتحه أي شخص بلا حساب. تُعامل Reels '
                                            'العامة كفيديو. تُتخطى منشورات الأصدقاء فقط والمجموعات المغلقة وما '
                                            'يظهر بعد تسجيل الدخول. Stories غير مدعومة.'],
                                           ['ملف واحد بأفضل جودة',
                                            'من فيديو مفتوح يُحفظ ملف واحد — الأفضل، بدقة HD إن وُجدت — لا '
                                            'النسختان معًا. عندما يفصل Facebook الصورة عن الصوت يدمجهما الخادم في '
                                            'MP4 واحد. تحد الصفحة المجانية بـ 720p ونحو 10 دقائق.'],
                                           ['منشورات الصور',
                                            'مع «تلقائي» تصبح الصور صورًا. لا زحف إلى ألبوم كامل من رابط واحد؛ '
                                            'انسخ كل منشور تحتاجه. يتجاوز MP3 الصور.'],
                                           ['عناوين مراكز البيانات',
                                            'كثيرًا ما يرفض Facebook عناوين مراكز البيانات. هذا حد حقيقي. يظهر '
                                            'السبب في الصف؛ الانتظار ثم إعادة الروابط الفاشلة فقط قد يساعد '
                                            'أحيانًا. كلمة المرور لن تفيد.'],
                                           ['مع شبكات أخرى',
                                            'يمكن أن تشترك روابط Facebook مع YouTube أو Instagram في ZIP واحد. '
                                            'أدوات الرابط الواحد لا تسمح بهذا الخلط.'],
                                           ['عندما يفشل صف',
                                            'اقرأ السبب، أخرج الملفات الناجحة، ثم أعد فقط الروابط المتبقية. انظر '
                                            '<a href="/facebook-downloader/">منزّل Facebook</a> و<a '
                                            'href="/facebook-photo-downloader/">الصور</a> و<a '
                                            'href="/troubleshooting/">الأخطاء</a>.']],
                              'faq': [('هل يلزم حساب؟', 'لا. تُحفظ المنشورات المفتوحة فقط.'),
                                      ('نسختا SD وHD؟', 'لا. ملف واحد أفضل، بدقة HD إن وُجدت.'),
                                      ('الألبوم كله؟', 'لا. الصق رابط كل منشور.'),
                                      ('لماذا يتوقف Facebook كثيرًا؟',
                                       'غالبًا ما يحجب عناوين مراكز البيانات. السبب في الصف.')]},
        '/how-to/x/': {'title': 'كيف تنزّل عدة منشورات X (Twitter) دفعة واحدة',
                       'desc': 'نزّل فيديو وصورًا من عدة منشورات X عامة دفعة واحدة. الصق حتى 33 رابطًا؛ يعمل x.com '
                               'وtwitter.com.',
                       'h1': 'كيف تنزّل عدة منشورات X دفعة واحدة',
                       'lead': 'الصق قائمة منشورات X (تويتر سابقًا) مفتوحة واحفظ الفيديو كملف MP4 والصور كصور في '
                               'ZIP. لا تُفتح الحسابات المحمية. الأداة نفسها في الأعلى.',
                       'crumb': 'X',
                       'tool': True,
                       'howto': [('انسخ رابط المنشور', 'اختر مشاركة ثم انسخ الرابط. يعمل x.com وtwitter.com.'),
                                 ('الصق القائمة', 'أضف حتى 33. اترك «تلقائي» للإبقاء على الفيديو والصور.'),
                                 ('احفظ ZIP', 'اضغط تنزيل. يعطي المنشور متعدد الصور ملفًا لكل صورة.')],
                       'sections': [['أي روابط X تعمل',
                                     'تُقبل عناوين x.com وtwitter.com للمنشورات المفتوحة. المنشور النصي وحده لا '
                                     'شيء فيه يُحفظ؛ يدخل ذلك الصف failures.txt. تُتخطى الملفات الشخصية المحمية '
                                     'والمنشورات التي تظهر بعد تسجيل الدخول.'],
                                    ['فيديو وصور عدة',
                                     'تصبح الفيديوهات MP4 حتى 720p في الصفحة المجانية. تصبح الصور المرفقة ملفات '
                                     'منفصلة بالترتيب. يتجاوز MP3 الصور الثابتة.'],
                                    ['لا زحف إلى سلسلة أو ملف شخصي',
                                     'الصق روابط المنشورات التي تحتاجها. هذه الصفحة لا تزحف إلى الحساب أو السلسلة '
                                     'كلها من رابط واحد. حتى 33 رابطًا في الصفحة المجانية.'],
                                    ['مع شبكات أخرى',
                                     'يمكن أن تشترك منشورات X مع Instagram أو Reddit في ZIP. أداة Twitter برابط '
                                     'واحد لا تسمح بهذا الخلط.'],
                                    ['عندما يفشل صف',
                                     'قد يكون المنشور محميًا أو محذوفًا أو نصًا فقط. يظهر السبب في الصف. انظر <a '
                                     'href="/twitter-downloader/">منزّل X</a> و<a '
                                     'href="/twitter-photo-downloader/">الصور</a> و<a '
                                     'href="/troubleshooting/">الأخطاء</a>.'],
                                    ['الحقوق', 'المنشور العام ليس إذن إعادة نشر بذاته. احفظ فقط ما يحق لك.']],
                       'faq': [('x.com وtwitter.com؟', 'نعم، كلاهما.'),
                               ('صور عدة؟', 'كل صورة مفتوحة ملف منفصل، بالترتيب.'),
                               ('حساب محمي؟', 'لا. الموقع لا يسجّل الدخول.'),
                               ('الملف الشخصي كله؟', 'لا. الصق رابط كل منشور تحتاجه.')]},
        '/how-to/pinterest/': {'title': 'كيف تنزّل عدة دبابيس Pinterest دفعة واحدة',
                               'desc': 'نزّل عدة دبابيس Pinterest عامة دفعة واحدة — صور أو carousel أو فيديو. حتى '
                                       '33 رابطًا؛ لا زحف إلى اللوحات.',
                               'h1': 'كيف تنزّل عدة دبابيس Pinterest دفعة واحدة',
                               'lead': 'الصق روابط دبابيس مفتوحة واحفظ صورًا أو شرائح carousel أو فيديو في ZIP. '
                                       'رابط اللوحة أو الملف الشخصي لا يجلب كل الدبابيس. الأداة نفسها في الأعلى.',
                               'crumb': 'Pinterest',
                               'tool': True,
                               'howto': [('انسخ رابط كل دبوس', 'افتح الدبوس العام، لا اللوحة أو الملف الشخصي.'),
                                         ('أنشئ قائمة', 'أضف حتى 33 دبوسًا، ويمكن خلط شبكات أخرى. اترك «تلقائي».'),
                                         ('احفظ ZIP', 'اضغط تنزيل. تصبح الصور صورًا والفيديو MP4.')],
                               'sections': [['دبابيس لا اللوحة كلها',
                                             'انسخ عنوان كل دبوس تحتاجه. لا زحف إلى اللوحات أو الملفات الشخصية أو '
                                             'البحث. إذا طلب Pinterest تسجيل الدخول لإظهار الدبوس فلن تفتحه هذه '
                                             'الصفحة أيضًا.'],
                                            ['صور وcarousel وفيديو',
                                             'يبقي «تلقائي» الملف حسب النوع. تصبح دبابيس الفيديو MP4 حتى 720p '
                                             'مجانًا. للصوت فقط اختر MP3، 192 kbps. قد تصبح شرائح الـ carousel '
                                             'ملفات منفصلة.'],
                                            ['عدة دبابيس، ZIP واحد',
                                             'أداة Pinterest برابط واحد تجبرك على التكرار لكل دبوس. هنا القائمة '
                                             'مهمة واحدة، حتى 33 في الصفحة المجانية.'],
                                            ['شبكات أخرى',
                                             'يمكنك خلط الدبابيس مع Flickr أو Instagram أو YouTube. هذه ميزة الجمع '
                                             'وتعدد المواقع.'],
                                            ['الحقوق',
                                             '«دبوس مفتوح» ليس إذن إعادة تثبيت أو استخدام تجاري. نزّل فقط ما يحق '
                                             'لك. انظر <a href="/terms/">الشروط</a>.'],
                                            ['عندما يفشل دبوس',
                                             'قد يكون خاصًا أو محذوفًا أو كان الرابط للوحة. السبب في الصف. انظر <a '
                                             'href="/pinterest-downloader/">منزّل Pinterest</a> و<a '
                                             'href="/pinterest-video-downloader/">الفيديو</a> و<a '
                                             'href="/troubleshooting/">الأخطاء</a>.']],
                               'faq': [('اللوحة كلها برابط واحد؟', 'لا. الصق رابط كل دبوس.'),
                                       ('صور وفيديو في ZIP واحد؟', 'نعم مع «تلقائي».'),
                                       ('الصوت فقط؟', 'اختر صوت (MP3)، 192 kbps.'),
                                       ('دبابيس تتطلب تسجيل دخول؟', 'لا تُفتح. الموقع لا يدخل Pinterest.')]},
        '/how-to/reddit/': {'title': 'كيف تنزّل عدة منشورات Reddit دفعة واحدة',
                            'desc': 'نزّل عدة فيديوهات وصور ومعارض Reddit عامة دفعة واحدة. الصق حتى 33 رابطًا؛ '
                                    'المنشور النصي لا ملف فيه.',
                            'h1': 'كيف تنزّل عدة منشورات Reddit دفعة واحدة',
                            'lead': 'الصق قائمة منشورات Reddit مفتوحة واحفظ فيديو أو صورًا أو شرائح معرض في ZIP. '
                                    'المنشور النصي وحده لا شيء فيه يُحفظ. الأداة نفسها في الأعلى.',
                            'crumb': 'Reddit',
                            'tool': True,
                            'howto': [('انسخ رابط المنشور',
                                       'انسخ عنوان reddit.com للمنشور المفتوح، أو الرابط المختصر الذي يظهره '
                                       'Reddit.'),
                                      ('أنشئ قائمة', 'أضف حتى 33، بما فيها المعارض وشبكات أخرى. اترك «تلقائي».'),
                                      ('احفظ ZIP', 'اضغط تنزيل. تصبح كل شريحة معرض ملفًا منفصلًا.')],
                            'sections': [['منشورات وسائط لا نصوص',
                                          'تعمل الفيديوهات والصور والمعارض. المنشور النصي أو الرابط فقط لا ملف '
                                          'فيه؛ يدخل ذلك الصف failures.txt وتكتمل البقية. تُتخطى المنشورات الخاصة '
                                          'أو المحذوفة وما يطلب Reddit تسجيل الدخول لأجله.'],
                                         ['المعرض شريحة فشريحة',
                                          'ينشئ المعرض المفتوح، مع «تلقائي»، ملفًا لكل صورة أو فيديو بالترتيب. '
                                          'يتجاوز MP3 الصور الثابتة، لذا اترك «تلقائي» للمعارض.'],
                                         ['لا زحف إلى المجتمع',
                                          'هذه الصفحة لا تمرّ على المجتمع الفرعي أو الملف الشخصي من رابط واحد، ولا '
                                          'تحفظ التعليقات. انسخ كل منشور تحتاجه، حتى 33 في الصفحة المجانية.'],
                                         ['شبكات أخرى',
                                          'يمكن أن تشترك روابط Reddit مع Imgur أو Flickr أو YouTube في ZIP. أداة '
                                          'Reddit برابط واحد لا تسمح بهذا الخلط.'],
                                         ['عندما يفشل صف',
                                          'قد يكون المنشور نصًا فقط أو محذوفًا أو خاصًا. السبب في الصف. انظر <a '
                                          'href="/reddit-downloader/">منزّل Reddit</a> و<a '
                                          'href="/reddit-image-downloader/">الصور</a> و<a '
                                          'href="/troubleshooting/">الأخطاء</a>.'],
                                         ['الحقوق', 'محتوى المستخدمين يخضع لقواعدهم وحقوقهم. احفظ فقط ما يحق لك.']],
                            'faq': [('هل يلزم حساب؟', 'لا. تُحفظ المنشورات المفتوحة فقط.'),
                                    ('المعرض؟', 'كل عنصر مفتوح ملف منفصل، بالترتيب.'),
                                    ('نص فقط؟', 'لا يُنشأ ملف؛ يدخل ذلك الصف failures.txt.'),
                                    ('المجتمع كله؟', 'لا. الصق رابط كل منشور.')]},
        '/how-to/vimeo/': {'title': 'كيف تنزّل عدة فيديوهات Vimeo دفعة واحدة',
                           'desc': 'نزّل عدة فيديوهات Vimeo عامة دفعة واحدة. الصق حتى 33 رابطًا، MP4 أو MP3، في '
                                   'ZIP. لا يشمل فيديوهات بكلمة مرور.',
                           'h1': 'كيف تنزّل عدة فيديوهات Vimeo دفعة واحدة',
                           'lead': 'الصق قائمة فيديوهات Vimeo مفتوحة واحفظ MP4 أو MP3 في ZIP. تُتخطى الفيديوهات '
                                   'الخاصة أو المحمية بكلمة مرور لأن الموقع لا يسجّل الدخول. الأداة نفسها في '
                                   'الأعلى.',
                           'crumb': 'Vimeo',
                           'tool': True,
                           'howto': [('انسخ رابط vimeo.com مفتوحًا', 'خذ عنوان فيديو يعمل بلا تسجيل دخول.'),
                                     ('أنشئ قائمة', 'أضف حتى 33؛ يمكن أن يشترك YouTube في الدفعة.'),
                                     ('احفظ ZIP', 'يبقي «تلقائي» أو MP4 الصورة؛ MP3 الصوت فقط، 192 kbps.')],
                           'sections': [['فيديوهات Vimeo المفتوحة فقط',
                                         'تعمل الفيديوهات العامة. لا تعمل فيديوهات كلمة المرور أو الخاصة أو التي '
                                         'تتطلب تسجيل الدخول. الموقع لا يدخل Vimeo.'],
                                        ['الجودة والمدة',
                                         'الصفحة المجانية حتى 720p ونحو 10 دقائق. Premium حتى 1080p ونحو 60 دقيقة '
                                         'عندما يتوفر في المصدر. يُرفض الفيديو الأطول من خطتك في ذلك الصف فقط.'],
                                        ['MP3',
                                         'يستخرج صوت (MP3) المسار المفتوح بمعدل 192 kbps ويتجاوز الصورة. لا تصدير '
                                         'للإطار.'],
                                        ['شبكات أخرى',
                                         'يمكن أن يشترك Vimeo وYouTube في ZIP واحد. أداة Vimeo برابط واحد لا تعطي '
                                         'هذه القائمة.'],
                                        ['عندما يفشل صف',
                                         'قد يطلب الفيديو كلمة مرور أو يكون محذوفًا أو أطول من الحد. السبب في '
                                         'الصف. انظر <a href="/vimeo-downloader/">منزّل Vimeo</a> و<a '
                                         'href="/vimeo-to-mp3/">MP3</a> و<a href="/troubleshooting/">الأخطاء</a>.'],
                                        ['الحقوق',
                                         'يعطل كثير من منشئي Vimeo التنزيل أو يقيّدون الترخيص. احفظ فقط ما يحق '
                                         'لك.']],
                           'faq': [('فيديو بكلمة مرور؟', 'لا. لا يوجد وضع لكلمة المرور أو تسجيل الدخول.'),
                                   ('جودة MP3؟', '192 kbps.'),
                                   ('YouTube معه؟', 'نعم. قائمة واحدة وملف ZIP واحد.'),
                                   ('كم المدة مجانًا؟', 'نحو 10 دقائق لكل فيديو. Premium نحو 60.')]},
        '/how-to/dailymotion/': {'title': 'كيف تنزّل عدة فيديوهات Dailymotion دفعة واحدة',
                                 'desc': 'نزّل عدة فيديوهات Dailymotion عامة دفعة واحدة. الصق حتى 33 رابطًا. بلا '
                                         'تسجيل دخول غالبًا ما تكون الجودة 288p.',
                                 'h1': 'كيف تنزّل عدة فيديوهات Dailymotion دفعة واحدة',
                                 'lead': 'الصق قائمة فيديوهات Dailymotion مفتوحة واحفظ ZIP. بلا تسجيل دخول غالبًا '
                                         'ما يقدّم المصدر 288p فقط. لا تخترع Premium صورة أحدّ من ذلك الملف العام. '
                                         'الأداة نفسها في الأعلى.',
                                 'crumb': 'Dailymotion',
                                 'tool': True,
                                 'howto': [('انسخ رابطًا مفتوحًا', 'خذ عنوان فيديو يعمل بلا حساب.'),
                                           ('أنشئ قائمة', 'أضف حتى 33، بما فيها شبكات أخرى.'),
                                           ('احفظ ZIP', 'اضغط تنزيل. يدخل الملف العام الذي يُحصل عليه إلى ZIP.')],
                                 'sections': [['الجودة التي يقدّمها المصدر',
                                               'بلا تسجيل دخول غالبًا ما يقدّم Dailymotion 288p فقط. تحفظ هذه '
                                               'الأداة ذلك الملف المفتوح. يمكن أن تصل الصفحة المجانية إلى 720p '
                                               'وPremium إلى 1080p، لكن فقط عندما تتوفر تلك الجودة في المصدر. لا '
                                               'تصنع Premium صورة أحدّ.'],
                                              ['فيديوهات مفتوحة فقط',
                                               'الموقع لا يدخل Dailymotion. تُتخطى الفيديوهات الخاصة أو التي تتطلب '
                                               'تسجيل الدخول.'],
                                              ['المدة وMP3',
                                               'نحو 10 دقائق مجانًا ونحو 60 مع Premium. يستخرج صوت (MP3) الصوت '
                                               'بمعدل 192 kbps.'],
                                              ['شبكات أخرى',
                                               'يمكنك خلط Dailymotion مع YouTube أو Vimeo في ZIP واحد، حتى 33 في '
                                               'الصفحة المجانية.'],
                                              ['عندما يفشل صف',
                                               'قد يكون الفيديو خاصًا أو محذوفًا أو أطول من الحد. السبب في الصف. '
                                               'انظر <a href="/dailymotion-downloader/">منزّل Dailymotion</a> و<a '
                                               'href="/mp3-downloader/">MP3</a> و<a '
                                               'href="/troubleshooting/">الأخطاء</a>.'],
                                              ['الحقوق', 'احفظ فقط ما يحق لك. البث العام ليس ترخيص تنزيل بذاته.']],
                                 'faq': [('لماذا لا توجد 1080p؟',
                                          'بلا تسجيل دخول غالبًا ما يتوفر 288p فقط. لا تخترع Premium مصدرًا أفضل.'),
                                         ('هل يعطي تسجيل الدخول جودة أعلى؟', 'هذا الموقع لا يسجّل الدخول.'),
                                         ('شبكات أخرى؟', 'نعم. ZIP واحد.'),
                                         ('MP3؟', 'اختر صوت (MP3)، 192 kbps.')]},
        '/how-to/imgur/': {'title': 'كيف تنزّل عدة صور Imgur دفعة واحدة',
                           'desc': 'نزّل عدة صور وألبومات وفيديوهات Imgur عامة دفعة واحدة. تصبح كل صورة في الألبوم '
                                   'المفتوح ملفًا، حتى 33 رابطًا.',
                           'h1': 'كيف تنزّل عدة صور Imgur دفعة واحدة',
                           'lead': 'الصق صورًا أو فيديو أو ألبومات Imgur مفتوحة واحفظ ZIP. الألبوم المفتوح '
                                   'استثناء: تصبح كل صورة عامة ملفًا منفصلًا. الأداة نفسها في الأعلى.',
                           'crumb': 'Imgur',
                           'tool': True,
                           'howto': [('انسخ رابط صورة أو فيديو أو ألبوم', 'خذ عنوان imgur.com العام.'),
                                     ('أنشئ قائمة', 'أضف حتى 33؛ يمكن أن يدخل Reddit أو Flickr. اترك «تلقائي».'),
                                     ('احفظ ZIP',
                                      'اضغط تنزيل. يصبح كل عنصر في الألبوم المفتوح ملفًا منفصلًا، بالترتيب.')],
                           'sections': [['استثناء الألبوم',
                                         'في معظم الشبكات لا يزحف الملف الشخصي أو اللوحة من رابط واحد. ألبوم Imgur '
                                         'مختلف: ينشئ رابط الألبوم العام ملفًا لكل صورة أو فيديو مفتوح. الصورة أو '
                                         'الفيديو المفرد يصبح ملفًا واحدًا. تُتخطى العناصر المخفية أو المحذوفة.'],
                                        ['صور وفيديو',
                                         'يبقي «تلقائي» الملف حسب النوع. يتجاوز MP3 الصور الثابتة، لذا اترك '
                                         '«تلقائي» للألبومات.'],
                                        ['عدة روابط، ZIP واحد',
                                         'يمكن أن تشترك عدة ألبومات وملفات مفردة في مهمة واحدة، حتى 33 رابطًا في '
                                         'الصفحة المجانية.'],
                                        ['شبكات أخرى', 'يمكنك خلط Imgur مع Reddit أو Flickr. هذه ميزة الجمع.'],
                                        ['عندما يفشل صف',
                                         'قد يكون الألبوم مخفيًا أو محذوفًا أو خاصًا. السبب في الصف. انظر <a '
                                         'href="/imgur-downloader/">منزّل Imgur</a> و<a '
                                         'href="/reddit-image-downloader/">صور Reddit</a> و<a '
                                         'href="/troubleshooting/">الأخطاء</a>.'],
                                        ['الحقوق',
                                         'قد تحتوي مكتبة Imgur العامة على محتوى محمي بحقوق. احفظ فقط ما يحق لك.']],
                           'faq': [('هل يجلب رابط الألبوم كل الصور؟', 'نعم إذا فُتح الألبوم بلا تسجيل دخول.'),
                                   ('ألبوم مخفي؟', 'لا. الموقع لا يسجّل الدخول.'),
                                   ('MP3؟', 'تُتخطى الصور. استخدم «تلقائي».'),
                                   ('Reddit معه؟', 'نعم. «تلقائي»، ZIP واحد.')]},
        '/how-to/flickr/': {'title': 'كيف تنزّل عدة صور Flickr دفعة واحدة',
                            'desc': 'نزّل عدة صور Flickr عامة دفعة واحدة. الصق حتى 33 رابطًا. لا زحف إلى تدفق '
                                    'الصور أو الألبومات من رابط واحد.',
                            'h1': 'كيف تنزّل عدة صور Flickr دفعة واحدة',
                            'lead': 'الصق روابط صور Flickr مفتوحة واحفظ الصور في ZIP. رابط تدفق الصور أو المجموعة '
                                    'أو الملف الشخصي لا يجلب كل الصور. الأداة نفسها في الأعلى.',
                            'crumb': 'Flickr',
                            'tool': True,
                            'howto': [('انسخ رابط كل صورة',
                                       'خذ عنوان flickr.com للصورة، لا المجموعة أو الملف الشخصي.'),
                                      ('أنشئ قائمة', 'أضف حتى 33، بما فيها شبكات أخرى. اترك «تلقائي».'),
                                      ('احفظ ZIP', 'اضغط تنزيل. تصبح كل صورة مفتوحة ملف صورة.')],
                            'sections': [['صور مفردة لا التدفق كله',
                                          'انسخ كل صورة تحتاجها. لا زحف إلى تدفق الصور أو الألبومات أو الملف '
                                          'الشخصي. تُتخطى الصور الخاصة أو للأصدقاء فقط أو للعائلة فقط لأن الموقع '
                                          'لا يدخل Flickr.'],
                                         ['التنسيق',
                                          'يبقي «تلقائي» الصورة. يتجاوز MP3 الصور الثابتة — لا تختره لقائمة صور.'],
                                         ['عدة صور، ZIP واحد',
                                          'أداة Flickr برابط واحد تجبرك على التكرار لكل صورة. هنا 33 رابطًا مهمة '
                                          'واحدة.'],
                                         ['شبكات أخرى', 'يمكنك خلط Flickr مع Imgur أو Instagram في ZIP واحد.'],
                                         ['الترخيص',
                                          'بعض صور Flickr بترخيص Creative Commons وبعضها يحتفظ بكل الحقوق. اقرأ '
                                          'الترخيص. «عام» لا يسمح بكل استخدام بذاته.'],
                                         ['عندما تفشل صورة',
                                          'قد تكون خاصة أو محذوفة أو كان الرابط لمجموعة. السبب في الصف. انظر <a '
                                          'href="/flickr-downloader/">منزّل Flickr</a> و<a '
                                          'href="/imgur-downloader/">Imgur</a> و<a '
                                          'href="/troubleshooting/">الأخطاء</a>.']],
                            'faq': [('تدفق الصور كله؟', 'لا. الصق رابط كل صورة.'),
                                    ('هل يلزم حساب؟', 'لا. تُحفظ الصور المفتوحة فقط.'),
                                    ('MP3؟', 'تُتخطى الصور. اترك «تلقائي».'),
                                    ('Instagram معه؟', 'نعم. ZIP واحد.')]},
        '/how-to/wikimedia/': {'title': 'كيف تنزّل عدة ملفات Wikimedia دفعة واحدة',
                               'desc': 'نزّل عدة ملفات عامة حالية من Wikimedia Commons أو Wikipedia دفعة واحدة. '
                                       'حتى 33 رابطًا؛ بلا تصنيفات أو نسخ قديمة.',
                               'h1': 'كيف تنزّل عدة ملفات Wikimedia دفعة واحدة',
                               'lead': 'الصق روابط صفحات الملفات الحالية على Commons أو Wikipedia واحفظ ZIP. '
                                       'الصفحة لا تجلب النسخ القديمة أو المقالات أو التصنيف كله. الأداة نفسها في '
                                       'الأعلى.',
                               'crumb': 'Wikimedia',
                               'tool': True,
                               'howto': [('انسخ رابط صفحة الملف',
                                          'افتح صفحة الملف الحالي على Commons أو Wikipedia، لا التصنيف أو المقال.'),
                                         ('أنشئ قائمة', 'أضف حتى 33 رابط ملف. اترك «تلقائي».'),
                                         ('احفظ ZIP', 'اضغط تنزيل. يدخل الملف الحالي لكل رابط إلى الأرشيف.')],
                               'sections': [['الملف الحالي لا التاريخ',
                                             'يُحفظ الملف الذي تظهره صفحة الملف بلا تسجيل دخول. لا تأتي المراجعات '
                                             'القديمة. رابط المقال أو التصنيف لا يزحف إلى المجموعة — الصق صفحة كل '
                                             'ملف تحتاجه.'],
                                            ['صور وفيديو',
                                             'معظم ملفات Commons صور وتُحفظ كصور. حيث يوجد فيديو يمكن أن يبقيه '
                                             '«تلقائي» كملف فيديو.'],
                                            ['عدة ملفات، ZIP واحد',
                                             '33 رابطًا مهمة واحدة. يمكن أن تشترك شبكات أخرى في القائمة.'],
                                            ['الترخيص والإسناد',
                                             'كثير من الملفات برخص حرة، لكن قد ينطبق الإسناد أو الترخيص بالمثل أو '
                                             'شروط أخرى. هذا الموقع لا يؤدي عمل الترخيص نيابة عنك. اقرأ الترخيص في '
                                             'صفحة الملف.'],
                                            ['عندما يفشل صف',
                                             'قد يكون الرابط لمقال أو تصنيف، أو يكون الملف محذوفًا. السبب في الصف. '
                                             'انظر <a href="/wikimedia-downloader/">منزّل Wikimedia</a> و<a '
                                             'href="/supported-sites/">المواقع المدعومة</a> و<a '
                                             'href="/troubleshooting/">الأخطاء</a>.'],
                                            ['الحقوق', 'الرخصة الحرة ما زالت لها شروط. اقرأها قبل الاستخدام.']],
                               'faq': [('هل يجلب رابط التصنيف كل الملفات؟', 'لا. يلزم رابط صفحة كل ملف.'),
                                       ('نسخة قديمة؟', 'لا. الملف الحالي فقط.'),
                                       ('رابط المقال؟', 'لا زحف إلى المقال.'),
                                       ('شبكات أخرى؟', 'نعم. «تلقائي»، ZIP واحد.')]}},
 'ja': {'/how-to/youtube/': {'title': '複数のYouTube動画をまとめて保存する方法',
                             'desc': '公開のYouTube動画やShortsを、最大33件まとめてZIPに。再生リスト全体はたどりません。他のサイトのリンクも同じリストに入れられます。',
                             'h1': '複数のYouTube動画をまとめて保存する方法',
                             'lead': 'このページは一括のYouTubeダウンローダーです。公開の動画やShortsを、無料では最大33件貼り、ZIPで保存します。リストには他のサイトも入れられます。上の同じツールです。',
                             'crumb': 'YouTube',
                             'tool': True,
                             'howto': [('各動画のリンクをコピーする', '共有からコピーします。youtu.be、watch、Shortsは、ここでは同じ種類です。'),
                                       ('リストを作る', '「+ リンクを追加」か、1つの欄に複数のアドレス。再生リストのリンクでは、その1本だけです。'),
                                       ('形式を選んで保存する', '自動またはMP4は映像、音声（MP3）は192 kbpsの音だけ。「ダウンロード」を押してZIPを保存します。')],
                             'sections': [['どのYouTubeリンクが使えるか',
                                           '公開のwatch、youtu.be、youtube.com/shortsが対象です。再生リスト内の1本なら、その動画だけが保存されます。チャンネルや再生リスト全体はたどりません。Googleログインが必要な年齢制限、メンバー限定、非公開はスキップされます。'],
                                          ['1件ずつ繰り返さない',
                                           '通常の変換サイトは、1本を保存して次へ戻ります。ここではリストが1つの作業です。成功したMP4やMP3は1つのZIPに入り、失敗はfailures.txtに書かれ、残りは続きます。'],
                                          ['画質、長さ、Shorts',
                                           '無料は720pまで。Shortsは縦のまま、上限は短い辺（720×1280）です。Premiumは元にあれば1080pまでです。無料は約10分、Premiumは約60分を超えると、その行だけが拒否されます。480pや360pで小さくもできます。映像と音声が分かれていれば、1つのMP4にまとめます。'],
                                          ['他のサイトと同じリスト',
                                           'TikTok、Instagram、Vimeoを同じZIPに入れられます。写真が混ざるときは自動のままにしてください。MP3は写真をスキップします。'],
                                          ['YouTubeの行が失敗したとき',
                                           '非公開、削除済み、年齢制限、長さ超過などが原因です。理由は行に出ます。失敗したリンクだけを新しいリストに貼ってください。<a '
                                           'href="/youtube-downloader/">YouTubeダウンローダー</a>、<a '
                                           'href="/youtube-shorts-downloader/">Shorts</a>、<a '
                                           'href="/youtube-to-mp3/">YouTubeをMP3に</a>、<a '
                                           'href="/troubleshooting/">トラブルシューティング</a>もご覧ください。']],
                             'faq': [('再生リストは1本のリンクで？', 'いいえ。必要な各動画のリンクを貼ってください。無料は最大33件です。'),
                                     ('Shortsと長い動画を同じZIPに？', 'はい。Shortsは縦のままです。'),
                                     ('年齢制限のある動画は？', 'Googleログインが必要なものはスキップされます。'),
                                     ('MP3の音質は？', '公開トラックから192 kbpsです。')]},
        '/how-to/instagram/': {'title': '複数のInstagram投稿をまとめて保存する方法',
                               'desc': '公開のReels、写真、カルーセルを、最大33件まとめてZIPに。Storiesとハイライトは非対応。他のサイトのリンクも同じリストに入れられます。',
                               'h1': '複数のInstagram投稿をまとめて保存する方法',
                               'lead': '公開のReels、動画、写真、カルーセルを、無料では最大33件貼り、ZIPで保存します。Storiesとハイライトは、ログインしないため対象外です。上の同じツールです。',
                               'crumb': 'Instagram',
                               'tool': True,
                               'howto': [('公開投稿をコピーする', '紙飛行機のアイコンや「リンクをコピー」から、誰でも開けるアドレスを取ります。'),
                                         ('リストを作る', '最大33件。Reelsと写真が混ざるときは「自動」のままにします。'),
                                         ('ZIPを保存する', '「ダウンロード」を押します。ReelsはMP4、写真は画像、カルーセルの各スライスは別ファイルです。')],
                               'sections': [['どのInstagramリンクが使えるか',
                                             '公開のReels、動画、写真、カルーセルが対象です。非公開、Stories、ハイライトはスキップされます。ブラウザでアカウントなしに開けないものは、ここでも開きません。'],
                                            ['Reels、写真、カルーセルを1つの作業に',
                                             '自動は種類に合わせてファイルを分けます。カルーセルは公開スライスごとに、元の順です。音声（MP3）は動画の音だけを取り、写真はスキップするので、混在リストでは自動のままにしてください。'],
                                            ['画質と長さ',
                                             '無料は動画720p・約10分、縦型Reelは短い辺が上限です。Premiumは元にあれば1080p・約60分までですが、非公開はどちらでも開きません。'],
                                            ['他のサイトと同じZIP',
                                             'YouTube ShortsやTikTokを同じ書庫に入れられます。1件ずつのInstagramツールでは、この混ぜ方はできません。'],
                                            ['Instagramの行が止まったとき',
                                             'ホストが一時的に制限することがあります。理由は行に出ます。数分待って、失敗したリンクだけをやり直してください。<a '
                                             'href="/instagram-downloader/">Instagramダウンローダー</a>、<a '
                                             'href="/instagram-reels-downloader/">Reels</a>、<a '
                                             'href="/instagram-photo-downloader/">写真</a>、<a '
                                             'href="/troubleshooting/">トラブルシューティング</a>もご覧ください。'],
                                            ['権利',
                                             '作ったもの、または保存する権利があるものだけ保存してください。公開されていることは、許諾そのものではありません。<a '
                                             'href="/terms/">利用規約</a>をご覧ください。']],
                               'faq': [('Storiesやハイライトは？', 'いいえ。このサイトはログインしません。'),
                                       ('カルーセルは分かれますか？', 'はい。「自動」なら、元の順です。'),
                                       ('他のサイトも？', 'はい。リストは1つ、ZIPも1つです。'),
                                       ('MP3と写真は？', 'MP3は写真をスキップします。写真があるときは自動のままにしてください。')]},
        '/how-to/tiktok/': {'title': '複数のTikTok動画をまとめて保存する方法',
                            'desc': '公開のTikTok動画やスライドを、最大33件まとめてZIPに。プレイヤーファイルが取れれば、透かしが付かないことが多いです。',
                            'h1': '複数のTikTok動画をまとめて保存する方法',
                            'lead': '公開のTikTok動画やスライドのリストを貼り、ZIPで保存します。TikTokがプレイヤー用ファイルを出せば、透かしが付かないことが多いです。1件だけのツールではありません。上に同じ入力欄があります。',
                            'crumb': 'TikTok',
                            'tool': True,
                            'howto': [('リンクをコピーする', '共有からコピーします。vm.tiktok.comとtiktok.comの両方に対応します。'),
                                      ('リストを貼る', '最大33件。YouTubeなど他のサイトも混ぜられます。'),
                                      ('ZIPを保存する', '自動なら動画はMP4、スライドは画像です。「ダウンロード」を押します。')],
                            'sections': [['どのTikTokリンクが使えるか',
                                          '公開の動画と写真スライドが対象です。短縮リンクと通常のリンクの両方を受け付けます。非公開、削除済み、ログインが必要な投稿はスキップされます。Storiesは非対応です。プロフィール1本では全体をたどりません。'],
                                         ['透かしについての説明',
                                          'アプリ上ではロゴが見えることがあります。プレイヤー用のファイルは、きれいなMP4であることが多いです。このツールはそのファイルを取りにいきます。ロゴの上から消す処理はしません。TikTokがロゴ付きだけを返す場合は、それが届きます。きれいな版を必ず出すスイッチはありません。'],
                                         ['スライドとMP3',
                                          '自動なら、公開スライドは1枚ずつファイルになります。MP3は静止画をスキップするので、スライドでは自動のままにしてください。音だけなら音声（MP3）、192 '
                                          'kbpsです。'],
                                         ['複数リンクと複数サイト',
                                          'TikTok専用のサイトでは、1本ずつ繰り返すことになります。ここでは33件が1つのZIPになり、InstagramやYouTubeも混ぜられます。無料は720p、約10分、1時間あたり約120件です。'],
                                         ['行が失敗したとき',
                                          '非公開、削除済み、または一時的な制限が原因です。理由は行とfailures.txtに出ます。<a '
                                          'href="/tiktok-downloader/">TikTokダウンローダー</a>、<a '
                                          'href="/tiktok-photo-downloader/">写真</a>、<a '
                                          'href="/tiktok-to-mp3/">MP3</a>、<a '
                                          'href="/troubleshooting/">トラブルシューティング</a>もご覧ください。'],
                                         ['権利', '透かしがないことは、利用の許可ではありません。権利があるものだけ保存してください。']],
                            'faq': [('必ず透かしなしですか？', 'いいえ。プレイヤーファイルを取りにいき、きれいなことが多いですが、保証はありません。'),
                                    ('スライドショーは？', '「自動」なら、公開スライスごとに別ファイルになります。'),
                                    ('TikTokだけですか？', 'いいえ。12サイトを同じ作業に入れられます。'),
                                    ('Storiesは？', '非対応です。このサイトはログインしません。')]},
        '/how-to/facebook/': {'title': '複数のFacebook動画をまとめて保存する方法',
                              'desc': '公開のFacebook動画や写真を、最大33件まとめてZIPに。動画は最良の1本（HDがあればHD）。他のサイトも同じリストに入れられます。',
                              'h1': '複数のFacebook動画をまとめて保存する方法',
                              'lead': '公開のFacebook動画や写真投稿のリストを貼り、ZIPで保存します。ログインしないため、友だち限定や閉じたグループは対象外です。上の同じツールです。',
                              'crumb': 'Facebook',
                              'tool': True,
                              'howto': [('公開リンクをコピーする',
                                         '共有からfacebook.comまたはfb.watchのリンクをコピーします。シークレットウィンドウで、ログインなしに開くか確認してください。'),
                                        ('リストを作る', '最大33件。YouTubeやInstagramも同じ作業に入れられます。'),
                                        ('ZIPを保存する', '自動なら動画はMP4、写真は画像です。「ダウンロード」を押します。')],
                              'sections': [['どのFacebookリンクが使えるか',
                                            '誰でも開ける動画や写真が対象です。公開のReelsは動画として扱います。友だち限定、閉じたグループ、ログイン後だけ見えるものはスキップされます。Storiesは非対応です。'],
                                           ['最良の1本だけ',
                                            '公開動画からは1ファイルだけ、最良の画質（HDがあればHD）で保存します。SDとHDの両方ではありません。映像と音声が分かれていれば、サーバーが1つのMP4にまとめます。無料は720p・約10分です。'],
                                           ['写真投稿', '自動なら写真は画像になります。アルバム1本では全体をたどりません。MP3は写真をスキップします。'],
                                           ['データセンターのアドレス',
                                            'Facebookはデータセンターのアドレスを拒むことが多く、これは実際の制限です。理由は行に出ます。待ってから失敗分だけをやり直すと、通ることがあります。パスワードでは解けません。'],
                                           ['他のサイトと同じZIP',
                                            'FacebookのリンクをYouTubeやInstagramと同じ書庫に入れられます。1件ずつのツールでは、この混ぜ方はできません。'],
                                           ['行が失敗したとき',
                                            '理由を読み、成功分を取り出し、残りのリンクだけをやり直してください。<a '
                                            'href="/facebook-downloader/">Facebookダウンローダー</a>、<a '
                                            'href="/facebook-photo-downloader/">写真</a>、<a '
                                            'href="/troubleshooting/">トラブルシューティング</a>もご覧ください。']],
                              'faq': [('アカウントは必要ですか？', 'いいえ。公開投稿だけが保存されます。'),
                                      ('SDとHDの両方？', 'いいえ。最良の1本です。HDがあればHDです。'),
                                      ('アルバム全体は？', 'いいえ。各投稿のリンクを貼ってください。'),
                                      ('なぜFacebookが止まりやすいのですか？', 'データセンターのアドレスを拒むことが多いです。理由は行に出ます。')]},
        '/how-to/x/': {'title': '複数のX（Twitter）投稿をまとめて保存する方法',
                       'desc': '公開のX投稿から、動画と写真を最大33件まとめてZIPに。x.comとtwitter.comの両方に対応します。',
                       'h1': '複数のX投稿をまとめて保存する方法',
                       'lead': '公開のX（旧Twitter）投稿のリストを貼り、動画はMP4、写真は画像としてZIPに入れます。保護されたアカウントは開きません。上の同じツールです。',
                       'crumb': 'X',
                       'tool': True,
                       'howto': [('投稿のリンクをコピーする', '共有からコピーします。x.comとtwitter.comの両方に対応します。'),
                                 ('リストを貼る', '最大33件。動画と写真を残すなら「自動」のままにします。'),
                                 ('ZIPを保存する', '「ダウンロード」を押します。複数枚の写真は、1枚ずつファイルになります。')],
                       'sections': [['どのXリンクが使えるか',
                                     '公開投稿のx.comとtwitter.comを受け付けます。テキストだけの投稿には保存するファイルがなく、その行はfailures.txtに入ります。保護されたアカウントや、ログイン後だけ見える投稿はスキップされます。'],
                                    ['動画と複数の写真', '動画は無料では720pまでのMP4になります。添付写真は並びのまま別ファイルです。MP3は静止画をスキップします。'],
                                    ['スレッドやプロフィールはたどらない',
                                     '必要な投稿のリンクを貼ってください。アカウントやスレッド全体は、リンク1本では取りません。無料は最大33件です。'],
                                    ['他のサイトと同じZIP',
                                     'Xの投稿をInstagramやRedditと同じ書庫に入れられます。1件ずつのTwitterツールでは、この混ぜ方はできません。'],
                                    ['行が失敗したとき',
                                     '保護、削除、またはテキストだけが原因です。理由は行に出ます。<a href="/twitter-downloader/">Xダウンローダー</a>、<a '
                                     'href="/twitter-photo-downloader/">写真</a>、<a '
                                     'href="/troubleshooting/">トラブルシューティング</a>もご覧ください。'],
                                    ['権利', '公開投稿であることは、再投稿の許可そのものではありません。権利があるものだけ保存してください。']],
                       'faq': [('x.comとtwitter.comは？', 'はい、両方です。'),
                               ('写真が複数ある投稿は？', '公開の各写真が、元の順で別ファイルになります。'),
                               ('保護されたアカウントは？', 'いいえ。このサイトはログインしません。'),
                               ('プロフィール全体は？', 'いいえ。必要な各投稿のリンクを貼ってください。')]},
        '/how-to/pinterest/': {'title': '複数のPinterestピンをまとめて保存する方法',
                               'desc': '公開のPinterestピン（画像、カルーセル、動画）を最大33件まとめてZIPに。ボード全体はたどりません。',
                               'h1': '複数のPinterestピンをまとめて保存する方法',
                               'lead': '公開ピンのリンクを貼り、画像、カルーセルのスライス、または動画をZIPに保存します。ボードやプロフィールのリンクでは、ピン全体は取りません。上の同じツールです。',
                               'crumb': 'Pinterest',
                               'tool': True,
                               'howto': [('各ピンのリンクをコピーする', '公開ピンのページを開きます。ボードやプロフィールではありません。'),
                                         ('リストを作る', '最大33件のピン。他のサイトも混ぜられます。「自動」のままにします。'),
                                         ('ZIPを保存する', '「ダウンロード」を押します。画像は画像、動画はMP4になります。')],
                               'sections': [['ピン単位で、ボード単位ではない',
                                             '必要な各ピンのアドレスをコピーしてください。ボード、プロフィール、検索結果はたどりません。Pinterestがログインを求めるピンは、ここでも開きません。'],
                                            ['画像、カルーセル、動画',
                                             '自動は種類に合わせて保存します。動画ピンは無料では720pまでのMP4です。音だけなら音声（MP3）、192 '
                                             'kbpsです。カルーセルはスライスごとにファイルになることがあります。'],
                                            ['複数のピン、1つのZIP',
                                             '1件ずつのPinterestツールでは、ピンごとに繰り返します。ここではリストが1つの作業で、無料は最大33件です。'],
                                            ['他のサイト',
                                             'ピンをFlickr、Instagram、YouTubeと同じZIPに入れられます。これが、一括と複数サイトの違いです。'],
                                            ['権利',
                                             '「公開ピン」は、再ピンや商用利用の許可そのものではありません。権利があるものだけ保存してください。<a '
                                             'href="/terms/">利用規約</a>をご覧ください。'],
                                            ['ピンが失敗したとき',
                                             '非公開、削除済み、またはボードのリンクだった可能性があります。理由は行に出ます。<a '
                                             'href="/pinterest-downloader/">Pinterestダウンローダー</a>、<a '
                                             'href="/pinterest-video-downloader/">動画</a>、<a '
                                             'href="/troubleshooting/">トラブルシューティング</a>もご覧ください。']],
                               'faq': [('ボード全体を1本のリンクで？', 'いいえ。各ピンのリンクを貼ってください。'),
                                       ('画像と動画を同じZIPに？', 'はい。「自動」ならできます。'),
                                       ('音だけは？', '音声（MP3）を選んでください。192 kbpsです。'),
                                       ('ログインが必要なピンは？', '開きません。このサイトはPinterestに入りません。')]},
        '/how-to/reddit/': {'title': '複数のReddit投稿をまとめて保存する方法',
                            'desc': '公開のReddit動画、画像、ギャラリーを最大33件まとめてZIPに。テキストだけの投稿にはファイルがありません。',
                            'h1': '複数のReddit投稿をまとめて保存する方法',
                            'lead': '公開のReddit投稿のリストを貼り、動画、画像、ギャラリーのスライスをZIPに保存します。テキストだけの投稿には保存するファイルがありません。上の同じツールです。',
                            'crumb': 'Reddit',
                            'tool': True,
                            'howto': [('投稿のリンクをコピーする', '公開投稿のreddit.comアドレス、またはRedditが出す短縮リンクをコピーします。'),
                                      ('リストを作る', '最大33件。ギャラリーや他のサイトも入れられます。「自動」のままにします。'),
                                      ('ZIPを保存する', '「ダウンロード」を押します。ギャラリーの各スライスは別ファイルになります。')],
                            'sections': [['メディア投稿だけで、テキストではない',
                                          '動画、画像、ギャラリーが対象です。テキストだけ、またはリンクだけの投稿にはファイルがなく、その行はfailures.txtに入り、残りは続きます。非公開、削除済み、ログインが必要なものはスキップされます。'],
                                         ['ギャラリーはスライスごと',
                                          '自動なら、公開ギャラリーは画像や動画ごとに、元の順でファイルになります。MP3は静止画をスキップするので、ギャラリーでは自動のままにしてください。'],
                                         ['コミュニティはたどらない',
                                          'このページは、サブレディットやプロフィールをリンク1本ではたどらず、コメントも保存しません。必要な各投稿を、無料では最大33件貼ってください。'],
                                         ['他のサイト',
                                          'RedditのリンクをImgur、Flickr、YouTubeと同じZIPに入れられます。1件ずつのRedditツールでは、この混ぜ方はできません。'],
                                         ['行が失敗したとき',
                                          'テキストだけ、削除済み、非公開が原因です。理由は行に出ます。<a '
                                          'href="/reddit-downloader/">Redditダウンローダー</a>、<a '
                                          'href="/reddit-image-downloader/">画像</a>、<a '
                                          'href="/troubleshooting/">トラブルシューティング</a>もご覧ください。'],
                                         ['権利', '利用者の内容には、その人のルールと権利が適用されます。権利があるものだけ保存してください。']],
                            'faq': [('アカウントは必要ですか？', 'いいえ。公開投稿だけが保存されます。'),
                                    ('ギャラリーは？', '公開の各要素が、元の順で別ファイルになります。'),
                                    ('テキストだけは？', 'ファイルは作られず、その行はfailures.txtに入ります。'),
                                    ('コミュニティ全体は？', 'いいえ。各投稿のリンクを貼ってください。')]},
        '/how-to/vimeo/': {'title': '複数のVimeo動画をまとめて保存する方法',
                           'desc': '公開のVimeo動画を最大33件、MP4またはMP3でZIPに。パスワード付きは対象外です。他のサイトも同じリストに入れられます。',
                           'h1': '複数のVimeo動画をまとめて保存する方法',
                           'lead': '公開のVimeo動画のリストを貼り、MP4またはMP3をZIPで保存します。パスワード付き、非公開、ログインが必要な動画はスキップされます。上の同じツールです。',
                           'crumb': 'Vimeo',
                           'tool': True,
                           'howto': [('公開のvimeo.comリンクをコピーする', 'ログインなしで再生できる動画のアドレスを取ります。'),
                                     ('リストを作る', '最大33件。YouTubeも同じ作業に入れられます。'),
                                     ('ZIPを保存する', '自動またはMP4は映像、音声（MP3）は192 kbpsの音だけです。')],
                           'sections': [['公開のVimeoだけ', '公開動画が対象です。パスワード付き、非公開、ログインが必要なものは開きません。このサイトはVimeoに入りません。'],
                                        ['画質と長さ', '無料は720p・約10分、Premiumは元にあれば1080p・約60分です。制限を超える長さは、その行だけが拒否されます。'],
                                        ['MP3', '音声（MP3）は公開トラックを192 kbpsで取り、映像は残しません。フレームの書き出しはありません。'],
                                        ['他のサイト', 'VimeoとYouTubeを同じZIPに入れられます。1件ずつのVimeoツールでは、このリストは作れません。'],
                                        ['行が失敗したとき',
                                         'パスワード、削除、長さ超過が原因です。理由は行に出ます。<a '
                                         'href="/vimeo-downloader/">Vimeoダウンローダー</a>、<a '
                                         'href="/vimeo-to-mp3/">MP3</a>、<a '
                                         'href="/troubleshooting/">トラブルシューティング</a>もご覧ください。'],
                                        ['権利', '多くの作者はダウンロードを無効にしたり、ライセンスを制限したりします。権利があるものだけ保存してください。']],
                           'faq': [('パスワード付きの動画は？', 'いいえ。パスワードやログインの入力欄はありません。'),
                                   ('MP3の音質は？', '192 kbpsです。'),
                                   ('YouTubeも一緒に？', 'はい。リストは1つ、ZIPも1つです。'),
                                   ('無料の長さは？', '1本あたり約10分です。Premiumは約60分です。')]},
        '/how-to/dailymotion/': {'title': '複数のDailymotion動画をまとめて保存する方法',
                                 'desc': '公開のDailymotion動画を最大33件まとめてZIPに。ログインなしでは288pだけのことが多く、Premiumでもそれ以上の画質は作りません。',
                                 'h1': '複数のDailymotion動画をまとめて保存する方法',
                                 'lead': '公開のDailymotion動画のリストを貼り、ZIPで保存します。ログインなしでは、元が288pだけのことが多いです。Premiumは、その公開ファイルよりシャープな映像は作りません。上の同じツールです。',
                                 'crumb': 'Dailymotion',
                                 'tool': True,
                                 'howto': [('公開リンクをコピーする', 'アカウントなしで開く動画のアドレスを取ります。'),
                                           ('リストを作る', '最大33件。他のサイトも入れられます。'),
                                           ('ZIPを保存する', '「ダウンロード」を押します。取れた公開ファイルがZIPに入ります。')],
                                 'sections': [['元が出す画質だけ',
                                               'ログインなしのDailymotionは、288pだけのことが多いです。このツールはその公開ファイルを保存します。無料は720p、Premiumは1080pまで上がれますが、元にその画質があるときに限ります。Premiumがより良いソースを作ることはありません。'],
                                              ['公開動画だけ', 'このサイトはDailymotionにログインしません。非公開やログインが必要な動画はスキップされます。'],
                                              ['長さとMP3', '無料は約10分、Premiumは約60分です。音声（MP3）は192 kbpsです。'],
                                              ['他のサイト', 'DailymotionをYouTubeやVimeoと同じZIPに入れられます。無料は最大33件です。'],
                                              ['行が失敗したとき',
                                               '非公開、削除、長さ超過が原因です。理由は行に出ます。<a '
                                               'href="/dailymotion-downloader/">Dailymotionダウンローダー</a>、<a '
                                               'href="/mp3-downloader/">MP3</a>、<a '
                                               'href="/troubleshooting/">トラブルシューティング</a>もご覧ください。'],
                                              ['権利', '権利があるものだけ保存してください。公開されていることは、保存の許諾そのものではありません。']],
                                 'faq': [('なぜ1080pがないのですか？', 'ログインなしでは288pだけのことが多いです。Premiumは、より良いソースを作りません。'),
                                         ('ログインすれば画質は上がりますか？', 'このサイトはログインしません。'),
                                         ('他のサイトも？', 'はい。ZIPは1つです。'),
                                         ('MP3は？', '音声（MP3）を選んでください。192 kbpsです。')]},
        '/how-to/imgur/': {'title': '複数のImgur画像をまとめて保存する方法',
                           'desc': '公開のImgur画像、動画、アルバムを最大33件まとめてZIPに。公開アルバムは例外で、公開画像ごとに1ファイルになります。',
                           'h1': '複数のImgur画像をまとめて保存する方法',
                           'lead': '公開のImgur画像、動画、アルバムを貼り、ZIPで保存します。公開アルバムは例外です。公開されている各画像や動画が、別ファイルになります。上の同じツールです。',
                           'crumb': 'Imgur',
                           'tool': True,
                           'howto': [('画像、動画、またはアルバムのリンクをコピーする', '公開のimgur.comアドレスを取ります。'),
                                     ('リストを作る', '最大33件。RedditやFlickrも入れられます。「自動」のままにします。'),
                                     ('ZIPを保存する', '「ダウンロード」を押します。公開アルバムの各要素は、元の順で別ファイルになります。')],
                           'sections': [['アルバムの例外',
                                         '多くのサイトでは、プロフィールやボードを1本のリンクではたどりません。公開のImgurアルバムは違います。公開アルバムのリンクは、公開されている画像や動画ごとにファイルを作ります。単体の画像や動画は1ファイルです。非表示や削除済みはスキップされます。'],
                                        ['画像と動画', '自動は種類に合わせます。MP3は静止画をスキップするので、アルバムでは自動のままにしてください。'],
                                        ['複数のリンク、1つのZIP', '複数のアルバムと単体ファイルを、無料では最大33件の同じ作業に入れられます。'],
                                        ['他のサイト', 'ImgurをRedditやFlickrと同じZIPに入れられます。これが、一括の違いです。'],
                                        ['行が失敗したとき',
                                         '非表示、削除、非公開が原因です。理由は行に出ます。<a '
                                         'href="/imgur-downloader/">Imgurダウンローダー</a>、<a '
                                         'href="/reddit-image-downloader/">Redditの画像</a>、<a '
                                         'href="/troubleshooting/">トラブルシューティング</a>もご覧ください。'],
                                        ['権利', '公開のImgurライブラリには、権利で保護された内容が含まれることがあります。権利があるものだけ保存してください。']],
                           'faq': [('アルバムのリンクで全画像が取れますか？', 'はい。ログインなしで開くアルバムならです。'),
                                   ('非表示のアルバムは？', 'いいえ。このサイトはログインしません。'),
                                   ('MP3は？', '画像はスキップされます。「自動」を使ってください。'),
                                   ('Redditも一緒に？', 'はい。「自動」のまま、ZIPは1つです。')]},
        '/how-to/flickr/': {'title': '複数のFlickr写真をまとめて保存する方法',
                            'desc': '公開のFlickr写真を最大33件まとめてZIPに。フォトストリームやアルバムは、リンク1本ではたどりません。',
                            'h1': '複数のFlickr写真をまとめて保存する方法',
                            'lead': '公開のFlickr写真のリンクを貼り、画像をZIPに保存します。フォトストリーム、セット、プロフィールのリンクでは、写真全体は取りません。上の同じツールです。',
                            'crumb': 'Flickr',
                            'tool': True,
                            'howto': [('各写真のリンクをコピーする', '写真のflickr.comアドレスを取ります。セットやプロフィールではありません。'),
                                      ('リストを作る', '最大33件。他のサイトも入れられます。「自動」のままにします。'),
                                      ('ZIPを保存する', '「ダウンロード」を押します。公開の各写真が画像ファイルになります。')],
                            'sections': [['個別の写真だけで、ストリーム全体ではない',
                                          '必要な各写真をコピーしてください。フォトストリーム、アルバム、プロフィールはたどりません。非公開、友だち限定、家族限定は、ログインしないためスキップされます。'],
                                         ['形式', '自動は画像のままにします。MP3は静止画をスキップするので、写真のリストでは選ばないでください。'],
                                         ['複数の写真、1つのZIP', '1件ずつのFlickrツールでは、写真ごとに繰り返します。ここでは33件が1つの作業です。'],
                                         ['他のサイト', 'FlickrをImgurやInstagramと同じZIPに入れられます。'],
                                         ['ライセンス',
                                          'Creative '
                                          'Commonsのものも、すべての権利を留保するものもあります。ライセンスを読んでください。「公開」だけでは、あらゆる利用が許されるわけではありません。'],
                                         ['写真が失敗したとき',
                                          '非公開、削除、またはセットのリンクだった可能性があります。理由は行に出ます。<a '
                                          'href="/flickr-downloader/">Flickrダウンローダー</a>、<a '
                                          'href="/imgur-downloader/">Imgur</a>、<a '
                                          'href="/troubleshooting/">トラブルシューティング</a>もご覧ください。']],
                            'faq': [('フォトストリーム全体は？', 'いいえ。各写真のリンクを貼ってください。'),
                                    ('アカウントは必要ですか？', 'いいえ。公開写真だけが保存されます。'),
                                    ('MP3は？', '画像はスキップされます。「自動」のままにしてください。'),
                                    ('Instagramも一緒に？', 'はい。ZIPは1つです。')]},
        '/how-to/wikimedia/': {'title': '複数のWikimediaファイルをまとめて保存する方法',
                               'desc': 'Wikimedia CommonsやWikipediaの、現在の公開ファイルを最大33件まとめてZIPに。古い版、記事、カテゴリ全体は対象外です。',
                               'h1': '複数のWikimediaファイルをまとめて保存する方法',
                               'lead': 'CommonsやWikipediaの、現在のファイルページのリンクを貼り、ZIPで保存します。古い版、記事、カテゴリ全体は取りません。上の同じツールです。',
                               'crumb': 'Wikimedia',
                               'tool': True,
                               'howto': [('ファイルページのリンクをコピーする',
                                          'CommonsまたはWikipediaの、現在のファイルページを開きます。カテゴリや記事ではありません。'),
                                         ('リストを作る', '最大33件のファイルリンク。「自動」のままにします。'),
                                         ('ZIPを保存する', '「ダウンロード」を押します。各リンクの現在のファイルが書庫に入ります。')],
                               'sections': [['現在のファイルだけで、履歴ではない',
                                             'ファイルページがログインなしで見せるファイルを保存します。古い版は来ません。記事やカテゴリのリンクでは、まとめて中身は取りません。必要な各ファイルページを貼ってください。'],
                                            ['画像と動画', 'Commonsの多くは画像で、画像として保存されます。動画がある場合、自動は動画ファイルのままにできます。'],
                                            ['複数のファイル、1つのZIP', '33件が1つの作業です。他のサイトも同じリストに入れられます。'],
                                            ['ライセンスと表示',
                                             '多くのファイルは自由なライセンスですが、表示、継承、その他の条件が付くことがあります。このサイトは、ライセンス作業の代行はしません。ファイルページのライセンスを読んでください。'],
                                            ['行が失敗したとき',
                                             '記事やカテゴリのリンクだった、またはファイルが削除されていることがあります。理由は行に出ます。<a '
                                             'href="/wikimedia-downloader/">Wikimediaダウンローダー</a>、<a '
                                             'href="/supported-sites/">対応サイト</a>、<a '
                                             'href="/troubleshooting/">トラブルシューティング</a>もご覧ください。'],
                                            ['権利', '自由なライセンスにも条件があります。使う前に読んでください。']],
                               'faq': [('カテゴリのリンクで全ファイルが取れますか？', 'いいえ。各ファイルページのリンクが必要です。'),
                                       ('古い版は？', 'いいえ。現在のファイルだけです。'),
                                       ('記事のリンクは？', '記事の中身はたどりません。'),
                                       ('他のサイトも？', 'はい。「自動」のまま、ZIPは1つです。')]}},
 'ko': {'/how-to/youtube/': {'title': '여러 YouTube 동영상을 한 번에 저장하는 방법',
                             'desc': '공개 YouTube 동영상이나 Shorts를 최대 33개까지 ZIP으로 저장하세요. 재생목록 전체는 따라가지 않습니다. 다른 사이트 '
                                     '링크도 같은 목록에 넣을 수 있습니다.',
                             'h1': '여러 YouTube 동영상을 한 번에 저장하는 방법',
                             'lead': '이 페이지는 일괄 YouTube 다운로더입니다. 공개 동영상이나 Shorts를 무료에서는 최대 33개 붙여넣고 ZIP으로 저장합니다. '
                                     '목록에는 다른 사이트도 넣을 수 있습니다. 위의 같은 도구입니다.',
                             'crumb': 'YouTube',
                             'tool': True,
                             'howto': [('각 동영상 링크를 복사하세요', '공유에서 복사합니다. youtu.be, watch, Shorts는 여기서 같은 종류입니다.'),
                                       ('목록을 만드세요', '"+ 링크 추가" 또는 한 칸에 여러 주소. 재생목록 링크는 그 한 편만입니다.'),
                                       ('형식을 고르고 저장하세요',
                                        '자동 또는 MP4는 영상, 오디오(MP3)는 192 kbps의 소리만. "다운로드"를 눌러 ZIP을 저장합니다.')],
                             'sections': [['어떤 YouTube 링크가 되나요',
                                           '공개 watch, youtu.be, youtube.com/shorts가 대상입니다. 재생목록 안의 한 편이면 그 동영상만 '
                                           '저장됩니다. 채널이나 재생목록 전체는 따라가지 않습니다. Google 로그인이 필요한 연령 제한, 멤버 전용, 비공개는 '
                                           '건너뜁니다.'],
                                          ['한 건씩 반복하지 않기',
                                           '일반 변환 사이트는 한 편을 저장한 뒤 다음으로 돌아갑니다. 여기서는 목록이 하나의 작업입니다. 성공한 MP4나 MP3는 '
                                           '하나의 ZIP에 들어가고, 실패는 failures.txt에 적히며 나머지는 이어집니다.'],
                                          ['화질, 길이, Shorts',
                                           '무료는 720p까지입니다. Shorts는 세로를 유지하며 한도는 짧은 변(720×1280)입니다. Premium은 원본이 '
                                           '있으면 1080p까지입니다. 무료는 약 10분, Premium은 약 60분을 넘으면 그 행만 거절됩니다. 480p나 360p로 '
                                           '작게 만들 수도 있습니다. 영상과 소리가 나뉘어 있으면 하나의 MP4로 합칩니다.'],
                                          ['다른 사이트와 같은 목록',
                                           'TikTok, Instagram, Vimeo를 같은 ZIP에 넣을 수 있습니다. 사진이 섞이면 자동을 유지하세요. MP3는 '
                                           '사진을 건너뜁니다.'],
                                          ['YouTube 행이 실패했을 때',
                                           '비공개, 삭제됨, 연령 제한, 길이 초과 등이 원인입니다. 이유는 행에 나옵니다. 실패한 링크만 새 목록에 붙여넣으세요. <a '
                                           'href="/youtube-downloader/">YouTube 다운로더</a>, <a '
                                           'href="/youtube-shorts-downloader/">Shorts</a>, <a '
                                           'href="/youtube-to-mp3/">YouTube를 MP3로</a>, <a '
                                           'href="/troubleshooting/">문제 해결</a>도 보세요.']],
                             'faq': [('재생목록을 링크 하나로요?', '아니요. 필요한 각 동영상 링크를 붙여넣으세요. 무료는 최대 33개입니다.'),
                                     ('Shorts와 긴 영상을 같은 ZIP에?', '네. Shorts는 세로를 유지합니다.'),
                                     ('연령 제한 영상은요?', 'Google 로그인이 필요한 것은 건너뜁니다.'),
                                     ('MP3 음질은요?', '공개 트랙에서 192 kbps입니다.')]},
        '/how-to/instagram/': {'title': '여러 Instagram 게시물을 한 번에 저장하는 방법',
                               'desc': '공개 Reels, 사진, 캐러셀을 최대 33개까지 ZIP으로 저장하세요. 스토리와 하이라이트는 지원하지 않습니다. 다른 사이트 링크도 '
                                       '같은 목록에 넣을 수 있습니다.',
                               'h1': '여러 Instagram 게시물을 한 번에 저장하는 방법',
                               'lead': '공개 Reels, 동영상, 사진, 캐러셀을 무료에서는 최대 33개 붙여넣고 ZIP으로 저장합니다. 스토리와 하이라이트는 로그인하지 '
                                       '않으므로 대상이 아닙니다. 위의 같은 도구입니다.',
                               'crumb': 'Instagram',
                               'tool': True,
                               'howto': [('공개 게시물을 복사하세요', '공유 또는 "링크 복사"에서 누구나 열 수 있는 주소를 가져옵니다.'),
                                         ('목록을 만드세요', '최대 33개. Reels와 사진이 섞이면 "자동"을 유지하세요.'),
                                         ('ZIP을 저장하세요',
                                          '"다운로드"를 누릅니다. Reels는 MP4, 사진은 이미지, 캐러셀의 각 슬라이스는 별도 파일입니다.')],
                               'sections': [['어떤 Instagram 링크가 되나요',
                                             '공개 Reels, 동영상, 사진, 캐러셀이 대상입니다. 비공개, 스토리, 하이라이트는 건너뜁니다. 브라우저에서 계정 없이 '
                                             '열리지 않는 것은 여기에서도 열리지 않습니다.'],
                                            ['Reels, 사진, 캐러셀을 하나의 작업으로',
                                             '자동은 종류에 맞게 파일을 나눕니다. 캐러셀은 공개 슬라이스마다 원래 순서입니다. 오디오(MP3)는 동영상의 소리만 '
                                             '가져오고 사진은 건너뛰므로, 섞인 목록에서는 자동을 유지하세요.'],
                                            ['화질과 길이',
                                             '무료는 동영상 720p·약 10분, 세로 Reel은 짧은 변이 한도입니다. Premium은 원본이 있으면 1080p·약 '
                                             '60분까지지만, 비공개는 어느 쪽에서도 열리지 않습니다.'],
                                            ['다른 사이트와 같은 ZIP',
                                             'YouTube Shorts나 TikTok을 같은 보관 파일에 넣을 수 있습니다. 한 건씩 다루는 Instagram '
                                             '도구에서는 이렇게 섞을 수 없습니다.'],
                                            ['Instagram 행이 멈췄을 때',
                                             '호스트가 잠시 제한할 수 있습니다. 이유는 행에 나옵니다. 몇 분 기다렸다가 실패한 링크만 다시 시도하세요. <a '
                                             'href="/instagram-downloader/">Instagram 다운로더</a>, <a '
                                             'href="/instagram-reels-downloader/">Reels</a>, <a '
                                             'href="/instagram-photo-downloader/">사진</a>, <a '
                                             'href="/troubleshooting/">문제 해결</a>도 보세요.'],
                                            ['권리',
                                             '만든 것이거나 저장할 권리가 있는 것만 저장하세요. 공개되어 있다는 것은 허락 그 자체가 아닙니다. <a '
                                             'href="/terms/">이용약관</a>을 보세요.']],
                               'faq': [('스토리나 하이라이트는요?', '아니요. 이 사이트는 로그인하지 않습니다.'),
                                       ('캐러셀은 나뉘나요?', '네. "자동"이면 원래 순서입니다.'),
                                       ('다른 사이트도요?', '네. 목록은 하나, ZIP도 하나입니다.'),
                                       ('MP3와 사진은요?', 'MP3는 사진을 건너뜁니다. 사진이 있으면 자동을 유지하세요.')]},
        '/how-to/tiktok/': {'title': '여러 TikTok 동영상을 한 번에 저장하는 방법',
                            'desc': '공개 TikTok 동영상이나 슬라이드를 최대 33개까지 ZIP으로 저장하세요. 플레이어 파일을 받으면 워터마크가 없는 경우가 많습니다.',
                            'h1': '여러 TikTok 동영상을 한 번에 저장하는 방법',
                            'lead': '공개 TikTok 동영상이나 슬라이드 목록을 붙여넣고 ZIP으로 저장합니다. TikTok이 플레이어용 파일을 내주면 워터마크가 없는 경우가 '
                                    '많습니다. 한 건만 다루는 도구가 아닙니다. 위에 같은 입력란이 있습니다.',
                            'crumb': 'TikTok',
                            'tool': True,
                            'howto': [('링크를 복사하세요', '공유에서 복사합니다. vm.tiktok.com과 tiktok.com 모두 됩니다.'),
                                      ('목록을 붙여넣으세요', '최대 33개. YouTube 등 다른 사이트도 섞을 수 있습니다.'),
                                      ('ZIP을 저장하세요', '자동이면 동영상은 MP4, 슬라이드는 이미지입니다. "다운로드"를 누릅니다.')],
                            'sections': [['어떤 TikTok 링크가 되나요',
                                          '공개 동영상과 사진 슬라이드가 대상입니다. 짧은 링크와 일반 링크를 모두 받습니다. 비공개, 삭제된 게시물, 로그인이 필요한 '
                                          '게시물은 건너뜁니다. 스토리는 지원하지 않습니다. 프로필 하나만으로는 전체를 따라가지 않습니다.'],
                                         ['워터마크에 대한 설명',
                                          '앱에서는 로고가 보일 수 있습니다. 플레이어용 파일은 깨끗한 MP4인 경우가 많습니다. 이 도구는 그 파일을 가져옵니다. 로고 '
                                          '위를 지우는 처리는 하지 않습니다. TikTok이 로고가 있는 파일만 주면 그것이 도착합니다. 깨끗한 버전을 반드시 내보내는 '
                                          '스위치는 없습니다.'],
                                         ['슬라이드와 MP3',
                                          '자동이면 공개 슬라이드는 장마다 파일이 됩니다. MP3는 정지 이미지를 건너뛰므로 슬라이드에서는 자동을 유지하세요. 소리만이면 '
                                          '오디오(MP3), 192 kbps입니다.'],
                                         ['여러 링크와 여러 사이트',
                                          'TikTok 전용 사이트에서는 한 편씩 반복하게 됩니다. 여기서는 33개가 하나의 ZIP이 되고, Instagram이나 '
                                          'YouTube도 섞을 수 있습니다. 무료는 720p, 약 10분, 시간당 약 120개입니다.'],
                                         ['행이 실패했을 때',
                                          '비공개, 삭제됨, 또는 잠시 제한이 원인입니다. 이유는 행과 failures.txt에 나옵니다. <a '
                                          'href="/tiktok-downloader/">TikTok 다운로더</a>, <a '
                                          'href="/tiktok-photo-downloader/">사진</a>, <a '
                                          'href="/tiktok-to-mp3/">MP3</a>, <a href="/troubleshooting/">문제 해결</a>도 '
                                          '보세요.'],
                                         ['권리', '워터마크가 없다는 것은 이용 허락이 아닙니다. 권리가 있는 것만 저장하세요.']],
                            'faq': [('항상 워터마크가 없나요?', '아니요. 플레이어 파일을 가져오며 깨끗한 경우가 많지만, 보장은 없습니다.'),
                                    ('슬라이드쇼는요?', '"자동"이면 공개 슬라이스마다 별도 파일이 됩니다.'),
                                    ('TikTok만 되나요?', '아니요. 12개 사이트를 같은 작업에 넣을 수 있습니다.'),
                                    ('스토리는요?', '지원하지 않습니다. 이 사이트는 로그인하지 않습니다.')]},
        '/how-to/facebook/': {'title': '여러 Facebook 동영상을 한 번에 저장하는 방법',
                              'desc': '공개 Facebook 동영상이나 사진을 최대 33개까지 ZIP으로 저장하세요. 동영상은 가장 좋은 하나(HD가 있으면 HD). 다른 '
                                      '사이트도 같은 목록에 넣을 수 있습니다.',
                              'h1': '여러 Facebook 동영상을 한 번에 저장하는 방법',
                              'lead': '공개 Facebook 동영상이나 사진 게시물 목록을 붙여넣고 ZIP으로 저장합니다. 로그인하지 않으므로 친구만 볼 수 있는 글이나 닫힌 '
                                      '그룹은 대상이 아닙니다. 위의 같은 도구입니다.',
                              'crumb': 'Facebook',
                              'tool': True,
                              'howto': [('공개 링크를 복사하세요',
                                         '공유에서 facebook.com 또는 fb.watch 링크를 복사합니다. 시크릿 창에서 로그인 없이 열리는지 확인하세요.'),
                                        ('목록을 만드세요', '최대 33개. YouTube나 Instagram도 같은 작업에 넣을 수 있습니다.'),
                                        ('ZIP을 저장하세요', '자동이면 동영상은 MP4, 사진은 이미지입니다. "다운로드"를 누릅니다.')],
                              'sections': [['어떤 Facebook 링크가 되나요',
                                            '누구나 열 수 있는 동영상이나 사진이 대상입니다. 공개 Reels는 동영상으로 다룹니다. 친구만, 닫힌 그룹, 로그인 후에만 '
                                            '보이는 것은 건너뜁니다. 스토리는 지원하지 않습니다.'],
                                           ['가장 좋은 하나만',
                                            '공개 동영상에서는 파일 하나만, 가장 좋은 화질(HD가 있으면 HD)로 저장합니다. SD와 HD 둘 다가 아닙니다. 영상과 '
                                            '소리가 나뉘어 있으면 서버가 하나의 MP4로 합칩니다. 무료는 720p·약 10분입니다.'],
                                           ['사진 게시물',
                                            '자동이면 사진은 이미지가 됩니다. 앨범 하나만으로는 전체를 따라가지 않습니다. MP3는 사진을 건너뜁니다.'],
                                           ['데이터 센터 주소',
                                            'Facebook은 데이터 센터 주소를 거절하는 경우가 많고, 이는 실제 한도입니다. 이유는 행에 나옵니다. 기다렸다가 실패한 '
                                            '것만 다시 시도하면 통과되는 경우가 있습니다. 비밀번호로는 풀리지 않습니다.'],
                                           ['다른 사이트와 같은 ZIP',
                                            'Facebook 링크를 YouTube나 Instagram과 같은 보관 파일에 넣을 수 있습니다. 한 건씩 다루는 도구에서는 '
                                            '이렇게 섞을 수 없습니다.'],
                                           ['행이 실패했을 때',
                                            '이유를 읽고, 성공한 것을 꺼낸 뒤, 남은 링크만 다시 시도하세요. <a '
                                            'href="/facebook-downloader/">Facebook 다운로더</a>, <a '
                                            'href="/facebook-photo-downloader/">사진</a>, <a '
                                            'href="/troubleshooting/">문제 해결</a>도 보세요.']],
                              'faq': [('계정이 필요하나요?', '아니요. 공개 게시물만 저장됩니다.'),
                                      ('SD와 HD 둘 다요?', '아니요. 가장 좋은 하나입니다. HD가 있으면 HD입니다.'),
                                      ('앨범 전체는요?', '아니요. 각 게시물 링크를 붙여넣으세요.'),
                                      ('왜 Facebook이 자주 멈추나요?', '데이터 센터 주소를 거절하는 경우가 많습니다. 이유는 행에 나옵니다.')]},
        '/how-to/x/': {'title': '여러 X(Twitter) 게시물을 한 번에 저장하는 방법',
                       'desc': '공개 X 게시물에서 동영상과 사진을 최대 33개까지 ZIP으로 저장하세요. x.com과 twitter.com 모두 됩니다.',
                       'h1': '여러 X 게시물을 한 번에 저장하는 방법',
                       'lead': '공개 X(구 Twitter) 게시물 목록을 붙여넣고, 동영상은 MP4, 사진은 이미지로 ZIP에 넣습니다. 보호된 계정은 열리지 않습니다. 위의 '
                               '같은 도구입니다.',
                       'crumb': 'X',
                       'tool': True,
                       'howto': [('게시물 링크를 복사하세요', '공유에서 복사합니다. x.com과 twitter.com 모두 됩니다.'),
                                 ('목록을 붙여넣으세요', '최대 33개. 동영상과 사진을 남기려면 "자동"을 유지하세요.'),
                                 ('ZIP을 저장하세요', '"다운로드"를 누릅니다. 사진이 여러 장이면 장마다 파일이 됩니다.')],
                       'sections': [['어떤 X 링크가 되나요',
                                     '공개 게시물의 x.com과 twitter.com을 받습니다. 텍스트만 있는 게시물에는 저장할 파일이 없고, 그 행은 '
                                     'failures.txt에 들어갑니다. 보호된 계정이나 로그인 후에만 보이는 게시물은 건너뜁니다.'],
                                    ['동영상과 여러 장의 사진',
                                     '동영상은 무료에서 720p까지의 MP4가 됩니다. 첨부 사진은 순서대로 별도 파일입니다. MP3는 정지 이미지를 건너뜁니다.'],
                                    ['스레드나 프로필은 따라가지 않음',
                                     '필요한 게시물 링크를 붙여넣으세요. 계정이나 스레드 전체는 링크 하나만으로 가져오지 않습니다. 무료는 최대 33개입니다.'],
                                    ['다른 사이트와 같은 ZIP',
                                     'X 게시물을 Instagram이나 Reddit과 같은 보관 파일에 넣을 수 있습니다. 한 건씩 다루는 Twitter 도구에서는 이렇게 '
                                     '섞을 수 없습니다.'],
                                    ['행이 실패했을 때',
                                     '보호, 삭제, 또는 텍스트만이 원인입니다. 이유는 행에 나옵니다. <a href="/twitter-downloader/">X '
                                     '다운로더</a>, <a href="/twitter-photo-downloader/">사진</a>, <a '
                                     'href="/troubleshooting/">문제 해결</a>도 보세요.'],
                                    ['권리', '공개 게시물이라는 것은 다시 게시할 허락 그 자체가 아닙니다. 권리가 있는 것만 저장하세요.']],
                       'faq': [('x.com과 twitter.com은요?', '네, 둘 다입니다.'),
                               ('사진이 여러 장인 게시물은요?', '공개된 각 사진이 원래 순서로 별도 파일이 됩니다.'),
                               ('보호된 계정은요?', '아니요. 이 사이트는 로그인하지 않습니다.'),
                               ('프로필 전체는요?', '아니요. 필요한 각 게시물 링크를 붙여넣으세요.')]},
        '/how-to/pinterest/': {'title': '여러 Pinterest 핀을 한 번에 저장하는 방법',
                               'desc': '공개 Pinterest 핀(이미지, 캐러셀, 동영상)을 최대 33개까지 ZIP으로 저장하세요. 보드 전체는 따라가지 않습니다.',
                               'h1': '여러 Pinterest 핀을 한 번에 저장하는 방법',
                               'lead': '공개 핀 링크를 붙여넣고 이미지, 캐러셀 슬라이스, 또는 동영상을 ZIP에 저장합니다. 보드나 프로필 링크는 핀 전체를 가져오지 '
                                       '않습니다. 위의 같은 도구입니다.',
                               'crumb': 'Pinterest',
                               'tool': True,
                               'howto': [('각 핀 링크를 복사하세요', '공개 핀 페이지를 엽니다. 보드나 프로필이 아닙니다.'),
                                         ('목록을 만드세요', '최대 33개 핀. 다른 사이트도 섞을 수 있습니다. "자동"을 유지하세요.'),
                                         ('ZIP을 저장하세요', '"다운로드"를 누릅니다. 이미지는 이미지, 동영상은 MP4가 됩니다.')],
                               'sections': [['핀 단위이며, 보드 단위가 아닙니다',
                                             '필요한 각 핀 주소를 복사하세요. 보드, 프로필, 검색 결과는 따라가지 않습니다. Pinterest가 로그인을 요구하는 '
                                             '핀은 여기에서도 열리지 않습니다.'],
                                            ['이미지, 캐러셀, 동영상',
                                             '자동은 종류에 맞게 저장합니다. 동영상 핀은 무료에서 720p까지의 MP4입니다. 소리만이면 오디오(MP3), 192 '
                                             'kbps입니다. 캐러셀은 슬라이스마다 파일이 될 수 있습니다.'],
                                            ['여러 핀, 하나의 ZIP',
                                             '한 건씩 다루는 Pinterest 도구에서는 핀마다 반복합니다. 여기서는 목록이 하나의 작업이며, 무료는 최대 '
                                             '33개입니다.'],
                                            ['다른 사이트',
                                             '핀을 Flickr, Instagram, YouTube와 같은 ZIP에 넣을 수 있습니다. 이것이 일괄과 여러 사이트의 '
                                             '차이입니다.'],
                                            ['권리',
                                             '"공개 핀"은 다시 핀하거나 상업적으로 쓸 허가 그 자체가 아닙니다. 권리가 있는 것만 저장하세요. <a '
                                             'href="/terms/">이용약관</a>을 보세요.'],
                                            ['핀이 실패했을 때',
                                             '비공개, 삭제됨, 또는 보드 링크였을 수 있습니다. 이유는 행에 나옵니다. <a '
                                             'href="/pinterest-downloader/">Pinterest 다운로더</a>, <a '
                                             'href="/pinterest-video-downloader/">동영상</a>, <a '
                                             'href="/troubleshooting/">문제 해결</a>도 보세요.']],
                               'faq': [('보드 전체를 링크 하나로요?', '아니요. 각 핀 링크를 붙여넣으세요.'),
                                       ('이미지와 동영상을 같은 ZIP에?', '네. "자동"이면 됩니다.'),
                                       ('소리만은요?', '오디오(MP3)를 선택하세요. 192 kbps입니다.'),
                                       ('로그인이 필요한 핀은요?', '열리지 않습니다. 이 사이트는 Pinterest에 들어가지 않습니다.')]},
        '/how-to/reddit/': {'title': '여러 Reddit 게시물을 한 번에 저장하는 방법',
                            'desc': '공개 Reddit 동영상, 이미지, 갤러리를 최대 33개까지 ZIP으로 저장하세요. 텍스트만 있는 게시물에는 파일이 없습니다.',
                            'h1': '여러 Reddit 게시물을 한 번에 저장하는 방법',
                            'lead': '공개 Reddit 게시물 목록을 붙여넣고 동영상, 이미지, 갤러리 슬라이스를 ZIP에 저장합니다. 텍스트만 있는 게시물에는 저장할 파일이 '
                                    '없습니다. 위의 같은 도구입니다.',
                            'crumb': 'Reddit',
                            'tool': True,
                            'howto': [('게시물 링크를 복사하세요', '공개 게시물의 reddit.com 주소, 또는 Reddit이 보여주는 짧은 링크를 복사합니다.'),
                                      ('목록을 만드세요', '최대 33개. 갤러리나 다른 사이트도 넣을 수 있습니다. "자동"을 유지하세요.'),
                                      ('ZIP을 저장하세요', '"다운로드"를 누릅니다. 갤러리의 각 슬라이스는 별도 파일이 됩니다.')],
                            'sections': [['미디어 게시물만, 텍스트가 아님',
                                          '동영상, 이미지, 갤러리가 대상입니다. 텍스트만, 또는 링크만 있는 게시물에는 파일이 없고 그 행은 failures.txt에 '
                                          '들어가며 나머지는 이어집니다. 비공개, 삭제된 것, 로그인이 필요한 것은 건너뜁니다.'],
                                         ['갤러리는 슬라이스마다',
                                          '자동이면 공개 갤러리는 이미지 또는 동영상마다 원래 순서로 파일이 됩니다. MP3는 정지 이미지를 건너뛰므로 갤러리에서는 자동을 '
                                          '유지하세요.'],
                                         ['커뮤니티는 따라가지 않음',
                                          '이 페이지는 서브레딧이나 프로필을 링크 하나만으로 따라가지 않으며, 댓글도 저장하지 않습니다. 필요한 각 게시물을 무료에서는 '
                                          '최대 33개 붙여넣으세요.'],
                                         ['다른 사이트',
                                          'Reddit 링크를 Imgur, Flickr, YouTube와 같은 ZIP에 넣을 수 있습니다. 한 건씩 다루는 Reddit '
                                          '도구에서는 이렇게 섞을 수 없습니다.'],
                                         ['행이 실패했을 때',
                                          '텍스트만, 삭제됨, 비공개가 원인입니다. 이유는 행에 나옵니다. <a '
                                          'href="/reddit-downloader/">Reddit 다운로더</a>, <a '
                                          'href="/reddit-image-downloader/">이미지</a>, <a '
                                          'href="/troubleshooting/">문제 해결</a>도 보세요.'],
                                         ['권리', '이용자의 내용에는 그 사람의 규칙과 권리가 적용됩니다. 권리가 있는 것만 저장하세요.']],
                            'faq': [('계정이 필요하나요?', '아니요. 공개 게시물만 저장됩니다.'),
                                    ('갤러리는요?', '공개된 각 항목이 원래 순서로 별도 파일이 됩니다.'),
                                    ('텍스트만은요?', '파일이 만들어지지 않고, 그 행은 failures.txt에 들어갑니다.'),
                                    ('커뮤니티 전체는요?', '아니요. 각 게시물 링크를 붙여넣으세요.')]},
        '/how-to/vimeo/': {'title': '여러 Vimeo 동영상을 한 번에 저장하는 방법',
                           'desc': '공개 Vimeo 동영상을 최대 33개까지 MP4 또는 MP3로 ZIP에 저장하세요. 비밀번호가 걸린 영상은 대상이 아닙니다. 다른 사이트도 '
                                   '같은 목록에 넣을 수 있습니다.',
                           'h1': '여러 Vimeo 동영상을 한 번에 저장하는 방법',
                           'lead': '공개 Vimeo 동영상 목록을 붙여넣고 MP4 또는 MP3를 ZIP으로 저장합니다. 비밀번호가 걸린 영상, 비공개, 로그인이 필요한 영상은 '
                                   '건너뜁니다. 위의 같은 도구입니다.',
                           'crumb': 'Vimeo',
                           'tool': True,
                           'howto': [('공개 vimeo.com 링크를 복사하세요', '로그인 없이 재생되는 동영상 주소를 가져옵니다.'),
                                     ('목록을 만드세요', '최대 33개. YouTube도 같은 작업에 넣을 수 있습니다.'),
                                     ('ZIP을 저장하세요', '자동 또는 MP4는 영상, 오디오(MP3)는 192 kbps의 소리만입니다.')],
                           'sections': [['공개 Vimeo만',
                                         '공개 동영상이 대상입니다. 비밀번호가 걸린 영상, 비공개, 로그인이 필요한 것은 열리지 않습니다. 이 사이트는 Vimeo에 '
                                         '들어가지 않습니다.'],
                                        ['화질과 길이',
                                         '무료는 720p·약 10분, Premium은 원본이 있으면 1080p·약 60분입니다. 한도를 넘는 길이는 그 행만 거절됩니다.'],
                                        ['MP3', '오디오(MP3)는 공개 트랙을 192 kbps로 꺼내며 영상은 남기지 않습니다. 프레임 내보내기는 없습니다.'],
                                        ['다른 사이트',
                                         'Vimeo와 YouTube를 같은 ZIP에 넣을 수 있습니다. 한 건씩 다루는 Vimeo 도구에서는 이 목록을 만들 수 '
                                         '없습니다.'],
                                        ['행이 실패했을 때',
                                         '비밀번호, 삭제, 길이 초과가 원인입니다. 이유는 행에 나옵니다. <a href="/vimeo-downloader/">Vimeo '
                                         '다운로더</a>, <a href="/vimeo-to-mp3/">MP3</a>, <a '
                                         'href="/troubleshooting/">문제 해결</a>도 보세요.'],
                                        ['권리', '많은 작가는 다운로드를 끄거나 라이선스를 제한합니다. 권리가 있는 것만 저장하세요.']],
                           'faq': [('비밀번호가 걸린 영상은요?', '아니요. 비밀번호나 로그인 입력란은 없습니다.'),
                                   ('MP3 음질은요?', '192 kbps입니다.'),
                                   ('YouTube도 함께요?', '네. 목록은 하나, ZIP도 하나입니다.'),
                                   ('무료 길이는요?', '한 편당 약 10분입니다. Premium은 약 60분입니다.')]},
        '/how-to/dailymotion/': {'title': '여러 Dailymotion 동영상을 한 번에 저장하는 방법',
                                 'desc': '공개 Dailymotion 동영상을 최대 33개까지 ZIP으로 저장하세요. 로그인 없이는 288p만 나오는 경우가 많고, '
                                         'Premium도 그 이상의 화질은 만들지 않습니다.',
                                 'h1': '여러 Dailymotion 동영상을 한 번에 저장하는 방법',
                                 'lead': '공개 Dailymotion 동영상 목록을 붙여넣고 ZIP으로 저장합니다. 로그인 없이는 원본이 288p만인 경우가 많습니다. '
                                         'Premium은 그 공개 파일보다 선명한 영상을 만들지 않습니다. 위의 같은 도구입니다.',
                                 'crumb': 'Dailymotion',
                                 'tool': True,
                                 'howto': [('공개 링크를 복사하세요', '계정 없이 열리는 동영상 주소를 가져옵니다.'),
                                           ('목록을 만드세요', '최대 33개. 다른 사이트도 넣을 수 있습니다.'),
                                           ('ZIP을 저장하세요', '"다운로드"를 누릅니다. 받은 공개 파일이 ZIP에 들어갑니다.')],
                                 'sections': [['원본이 주는 화질만',
                                               '로그인 없는 Dailymotion은 288p만인 경우가 많습니다. 이 도구는 그 공개 파일을 저장합니다. 무료는 '
                                               '720p, Premium은 1080p까지 올라갈 수 있지만, 원본에 그 화질이 있을 때만입니다. Premium이 더 '
                                               '좋은 소스를 만들지는 않습니다.'],
                                              ['공개 동영상만',
                                               '이 사이트는 Dailymotion에 로그인하지 않습니다. 비공개나 로그인이 필요한 영상은 건너뜁니다.'],
                                              ['길이와 MP3', '무료는 약 10분, Premium은 약 60분입니다. 오디오(MP3)는 192 kbps입니다.'],
                                              ['다른 사이트',
                                               'Dailymotion을 YouTube나 Vimeo와 같은 ZIP에 넣을 수 있습니다. 무료는 최대 33개입니다.'],
                                              ['행이 실패했을 때',
                                               '비공개, 삭제, 길이 초과가 원인입니다. 이유는 행에 나옵니다. <a '
                                               'href="/dailymotion-downloader/">Dailymotion 다운로더</a>, <a '
                                               'href="/mp3-downloader/">MP3</a>, <a href="/troubleshooting/">문제 '
                                               '해결</a>도 보세요.'],
                                              ['권리', '권리가 있는 것만 저장하세요. 공개되어 있다는 것은 저장 허락 그 자체가 아닙니다.']],
                                 'faq': [('왜 1080p가 없나요?', '로그인 없이는 288p만인 경우가 많습니다. Premium은 더 좋은 소스를 만들지 않습니다.'),
                                         ('로그인하면 화질이 올라가나요?', '이 사이트는 로그인하지 않습니다.'),
                                         ('다른 사이트도요?', '네. ZIP은 하나입니다.'),
                                         ('MP3는요?', '오디오(MP3)를 선택하세요. 192 kbps입니다.')]},
        '/how-to/imgur/': {'title': '여러 Imgur 이미지를 한 번에 저장하는 방법',
                           'desc': '공개 Imgur 이미지, 동영상, 앨범을 최대 33개까지 ZIP으로 저장하세요. 공개 앨범은 예외로, 공개 이미지마다 파일 하나가 됩니다.',
                           'h1': '여러 Imgur 이미지를 한 번에 저장하는 방법',
                           'lead': '공개 Imgur 이미지, 동영상, 앨범을 붙여넣고 ZIP으로 저장합니다. 공개 앨범은 예외입니다. 공개된 각 이미지나 동영상이 별도 파일이 '
                                   '됩니다. 위의 같은 도구입니다.',
                           'crumb': 'Imgur',
                           'tool': True,
                           'howto': [('이미지, 동영상 또는 앨범 링크를 복사하세요', '공개 imgur.com 주소를 가져옵니다.'),
                                     ('목록을 만드세요', '최대 33개. Reddit이나 Flickr도 넣을 수 있습니다. "자동"을 유지하세요.'),
                                     ('ZIP을 저장하세요', '"다운로드"를 누릅니다. 공개 앨범의 각 항목은 원래 순서로 별도 파일이 됩니다.')],
                           'sections': [['앨범의 예외',
                                         '많은 사이트에서는 프로필이나 보드를 링크 하나만으로 따라가지 않습니다. 공개 Imgur 앨범은 다릅니다. 공개 앨범 링크는 공개된 '
                                         '이미지나 동영상마다 파일을 만듭니다. 단품 이미지나 동영상은 파일 하나입니다. 숨겨지거나 삭제된 것은 건너뜁니다.'],
                                        ['이미지와 동영상', '자동은 종류에 맞춥니다. MP3는 정지 이미지를 건너뛰므로 앨범에서는 자동을 유지하세요.'],
                                        ['여러 링크, 하나의 ZIP', '여러 앨범과 단품 파일을 무료에서는 최대 33개의 같은 작업에 넣을 수 있습니다.'],
                                        ['다른 사이트', 'Imgur를 Reddit이나 Flickr와 같은 ZIP에 넣을 수 있습니다. 이것이 일괄의 차이입니다.'],
                                        ['행이 실패했을 때',
                                         '숨김, 삭제, 비공개가 원인입니다. 이유는 행에 나옵니다. <a href="/imgur-downloader/">Imgur '
                                         '다운로더</a>, <a href="/reddit-image-downloader/">Reddit 이미지</a>, <a '
                                         'href="/troubleshooting/">문제 해결</a>도 보세요.'],
                                        ['권리', '공개 Imgur 라이브러리에는 권리로 보호된 내용이 들어 있을 수 있습니다. 권리가 있는 것만 저장하세요.']],
                           'faq': [('앨범 링크로 모든 이미지가 오나요?', '네. 로그인 없이 열리는 앨범이라면 그렇습니다.'),
                                   ('숨겨진 앨범은요?', '아니요. 이 사이트는 로그인하지 않습니다.'),
                                   ('MP3는요?', '이미지는 건너뜁니다. "자동"을 쓰세요.'),
                                   ('Reddit도 함께요?', '네. "자동"을 유지하고, ZIP은 하나입니다.')]},
        '/how-to/flickr/': {'title': '여러 Flickr 사진을 한 번에 저장하는 방법',
                            'desc': '공개 Flickr 사진을 최대 33개까지 ZIP으로 저장하세요. 포토스트림이나 앨범은 링크 하나만으로 따라가지 않습니다.',
                            'h1': '여러 Flickr 사진을 한 번에 저장하는 방법',
                            'lead': '공개 Flickr 사진 링크를 붙여넣고 이미지를 ZIP에 저장합니다. 포토스트림, 세트, 프로필 링크는 사진 전체를 가져오지 않습니다. '
                                    '위의 같은 도구입니다.',
                            'crumb': 'Flickr',
                            'tool': True,
                            'howto': [('각 사진 링크를 복사하세요', '사진의 flickr.com 주소를 가져옵니다. 세트나 프로필이 아닙니다.'),
                                      ('목록을 만드세요', '최대 33개. 다른 사이트도 넣을 수 있습니다. "자동"을 유지하세요.'),
                                      ('ZIP을 저장하세요', '"다운로드"를 누릅니다. 공개된 각 사진이 이미지 파일이 됩니다.')],
                            'sections': [['개별 사진만, 스트림 전체가 아님',
                                          '필요한 각 사진을 복사하세요. 포토스트림, 앨범, 프로필은 따라가지 않습니다. 비공개, 친구만, 가족만은 로그인하지 않으므로 '
                                          '건너뜁니다.'],
                                         ['형식', '자동은 이미지로 둡니다. MP3는 정지 이미지를 건너뛰므로 사진 목록에서는 고르지 마세요.'],
                                         ['여러 사진, 하나의 ZIP',
                                          '한 건씩 다루는 Flickr 도구에서는 사진마다 반복합니다. 여기서는 33개가 하나의 작업입니다.'],
                                         ['다른 사이트', 'Flickr를 Imgur나 Instagram과 같은 ZIP에 넣을 수 있습니다.'],
                                         ['라이선스',
                                          'Creative Commons인 것도, 모든 권리를 보유한 것도 있습니다. 라이선스를 읽으세요. "공개"만으로 모든 이용이 '
                                          '허락되는 것은 아닙니다.'],
                                         ['사진이 실패했을 때',
                                          '비공개, 삭제, 또는 세트 링크였을 수 있습니다. 이유는 행에 나옵니다. <a '
                                          'href="/flickr-downloader/">Flickr 다운로더</a>, <a '
                                          'href="/imgur-downloader/">Imgur</a>, <a href="/troubleshooting/">문제 '
                                          '해결</a>도 보세요.']],
                            'faq': [('포토스트림 전체는요?', '아니요. 각 사진 링크를 붙여넣으세요.'),
                                    ('계정이 필요하나요?', '아니요. 공개 사진만 저장됩니다.'),
                                    ('MP3는요?', '이미지는 건너뜁니다. "자동"을 유지하세요.'),
                                    ('Instagram도 함께요?', '네. ZIP은 하나입니다.')]},
        '/how-to/wikimedia/': {'title': '여러 Wikimedia 파일을 한 번에 저장하는 방법',
                               'desc': 'Wikimedia Commons나 Wikipedia의 현재 공개 파일을 최대 33개까지 ZIP으로 저장하세요. 이전 판, 문서, 분류 '
                                       '전체는 대상이 아닙니다.',
                               'h1': '여러 Wikimedia 파일을 한 번에 저장하는 방법',
                               'lead': 'Commons나 Wikipedia의 현재 파일 페이지 링크를 붙여넣고 ZIP으로 저장합니다. 이전 판, 문서, 분류 전체는 가져오지 '
                                       '않습니다. 위의 같은 도구입니다.',
                               'crumb': 'Wikimedia',
                               'tool': True,
                               'howto': [('파일 페이지 링크를 복사하세요',
                                          'Commons 또는 Wikipedia의 현재 파일 페이지를 엽니다. 분류나 문서가 아닙니다.'),
                                         ('목록을 만드세요', '최대 33개 파일 링크. "자동"을 유지하세요.'),
                                         ('ZIP을 저장하세요', '"다운로드"를 누릅니다. 각 링크의 현재 파일이 보관 파일에 들어갑니다.')],
                               'sections': [['현재 파일만, 이력이 아님',
                                             '파일 페이지가 로그인 없이 보여주는 파일을 저장합니다. 이전 판은 오지 않습니다. 문서나 분류 링크는 내용을 한꺼번에 '
                                             '가져오지 않습니다. 필요한 각 파일 페이지를 붙여넣으세요.'],
                                            ['이미지와 동영상',
                                             'Commons의 대부분은 이미지이며 이미지로 저장됩니다. 동영상이 있으면 자동은 동영상 파일로 둘 수 있습니다.'],
                                            ['여러 파일, 하나의 ZIP', '33개가 하나의 작업입니다. 다른 사이트도 같은 목록에 넣을 수 있습니다.'],
                                            ['라이선스와 표시',
                                             '많은 파일이 자유 라이선스이지만, 표시, 동일조건, 그 밖의 조건이 붙을 수 있습니다. 이 사이트는 라이선스 작업을 '
                                             '대신하지 않습니다. 파일 페이지의 라이선스를 읽으세요.'],
                                            ['행이 실패했을 때',
                                             '문서나 분류 링크였거나, 파일이 삭제된 경우가 있습니다. 이유는 행에 나옵니다. <a '
                                             'href="/wikimedia-downloader/">Wikimedia 다운로더</a>, <a '
                                             'href="/supported-sites/">지원 사이트</a>, <a href="/troubleshooting/">문제 '
                                             '해결</a>도 보세요.'],
                                            ['권리', '자유 라이선스에도 조건이 있습니다. 쓰기 전에 읽으세요.']],
                               'faq': [('분류 링크로 모든 파일이 오나요?', '아니요. 각 파일 페이지 링크가 필요합니다.'),
                                       ('이전 판은요?', '아니요. 현재 파일만입니다.'),
                                       ('문서 링크는요?', '문서 내용은 따라가지 않습니다.'),
                                       ('다른 사이트도요?', '네. "자동"을 유지하고, ZIP은 하나입니다.')]}},
 'pl': {'/how-to/youtube/': {'title': 'Jak zapisać wiele filmów YouTube naraz',
                             'desc': 'Publiczne filmy i Shorts YouTube, do 33 w ZIP-ie. Playlisty strona nie '
                                     'przegląda. Inne serwisy możesz dodać do tej samej listy.',
                             'h1': 'Jak zapisać wiele filmów YouTube naraz',
                             'lead': 'Ta strona to hurtowy downloader YouTube. Publiczne filmy i Shorts wklejasz '
                                     'darmowo do 33 i zapisujesz ZIP. Na listę możesz dodać też inne serwisy. To '
                                     'samo narzędzie jest powyżej.',
                             'crumb': 'YouTube',
                             'tool': True,
                             'howto': [('Skopiuj link każdego filmu',
                                        'Z udostępniania. youtu.be, watch i Shorts to tu ten sam rodzaj.'),
                                       ('Zrób listę',
                                        '„+ Dodaj link” albo kilka adresów w jednym polu. Link playlisty to tylko '
                                        'ten jeden film.'),
                                       ('Wybierz format i zapisz',
                                        'Auto albo MP4 to obraz, Dźwięk (MP3) to tylko dźwięk w 192 kbps. Naciśnij '
                                        '„Pobierz” i zapisz ZIP.')],
                             'sections': [['Jakie linki YouTube działają',
                                           'Publiczne watch, youtu.be i youtube.com/shorts. Film z playlisty '
                                           'zapisuje tylko ten film. Całego kanału ani playlisty strona nie '
                                           'przegląda. Ograniczenie wieku wymagające logowania Google, treści dla '
                                           'członków i prywatne filmy są pomijane.'],
                                          ['Nie zapisuj filmu po filmie',
                                           'Zwykły konwerter każe zapisać jeden tytuł i wracać po kolejny. Tutaj '
                                           'lista to jedno zadanie. Udane MP4 i MP3 trafiają do jednego ZIP-a, '
                                           'porażki do failures.txt, reszta idzie dalej.'],
                                          ['Jakość, długość, Shorts',
                                           'Darmowo do 720p. Shorts zostaje pionowy, limit to krótszy bok '
                                           '(720×1280). Premium dochodzi do 1080p, gdy jest w źródle. Powyżej '
                                           'około 10 minut za darmo albo około 60 w Premium odrzucany jest tylko '
                                           'ten wiersz. Możesz też wybrać 480p albo 360p. Gdy obraz i dźwięk są '
                                           'osobno, składamy jeden MP4.'],
                                          ['Inne serwisy na tej samej liście',
                                           'TikTok, Instagram i Vimeo mogą być w tym samym ZIP-ie. Gdy są zdjęcia, '
                                           'zostaw Auto. MP3 pomija zdjęcia.'],
                                          ['Gdy wiersz YouTube się nie uda',
                                           'Przyczyną bywa treść prywatna, usunięta, ograniczenie wieku albo '
                                           'długość. Powód widać w wierszu. Wklej tylko nieudane linki do nowej '
                                           'listy. Zobacz też <a href="/youtube-downloader/">downloader '
                                           'YouTube</a>, <a href="/youtube-shorts-downloader/">Shorts</a>, <a '
                                           'href="/youtube-to-mp3/">YouTube do MP3</a> i <a '
                                           'href="/troubleshooting/">rozwiązywanie problemów</a>.']],
                             'faq': [('Playlista jednym linkiem?',
                                      'Nie. Wklej link każdego filmu. Darmowo do 33 pozycji.'),
                                     ('Shorts i długi film w jednym ZIP-ie?', 'Tak. Shorts zostaje pionowy.'),
                                     ('Filmy z ograniczeniem wieku?',
                                      'Te, które wymagają logowania Google, są pomijane.'),
                                     ('Jakość MP3?', '192 kbps z publicznej ścieżki.')]},
        '/how-to/instagram/': {'title': 'Jak zapisać wiele postów Instagrama naraz',
                               'desc': 'Publiczne Reels, zdjęcia i karuzele, do 33 w ZIP-ie. Stories i Highlights '
                                       'odpadają. Inne serwisy możesz dodać do listy.',
                               'h1': 'Jak zapisać wiele postów Instagrama naraz',
                               'lead': 'Publiczne Reels, filmy, zdjęcia i karuzele wklejasz darmowo do 33 i '
                                       'zapisujesz ZIP. Stories i Highlights odpadają, bo strona się nie loguje. '
                                       'To samo narzędzie jest powyżej.',
                               'crumb': 'Instagram',
                               'tool': True,
                               'howto': [('Skopiuj publiczny post',
                                          'Z udostępniania albo „Kopiuj link” weź adres, który otworzy każdy.'),
                                         ('Zrób listę', 'Do 33 pozycji. Przy Reels i zdjęciach zostaw Auto.'),
                                         ('Zapisz ZIP',
                                          'Naciśnij „Pobierz”. Reels to MP4, zdjęcia to obrazy, a każdy slajd '
                                          'karuzeli to osobny plik.')],
                               'sections': [['Jakie linki Instagrama działają',
                                             'Publiczne Reels, filmy, zdjęcia i karuzele. Prywatne treści, Stories '
                                             'i Highlights są pomijane. Czego przeglądarka nie otworzy bez konta, '
                                             'tego tu też nie otworzysz.'],
                                            ['Reels, zdjęcia i karuzele w jednym zadaniu',
                                             'Auto dzieli pliki według rodzaju. Karuzela idzie slajd po slajdzie, '
                                             'w oryginalnej kolejności. Dźwięk (MP3) bierze tylko dźwięk filmu i '
                                             'pomija zdjęcia, więc przy mieszance zostaw Auto.'],
                                            ['Jakość i długość',
                                             'Darmowo film ma 720p i około 10 minut, pionowy Reel ma limit na '
                                             'krótszym boku. Premium dochodzi do 1080p i około 60 minut, gdy jest '
                                             'w źródle, ale prywatnych postów nie otworzy żaden plan.'],
                                            ['Inne serwisy w tym samym ZIP-ie',
                                             'YouTube Shorts i TikTok mogą być w tym samym archiwum. Downloader '
                                             'Instagrama na jeden link tego nie pozwala.'],
                                            ['Gdy wiersz Instagrama się zatrzyma',
                                             'Host może na chwilę ograniczyć żądania. Powód widać w wierszu. '
                                             'Poczekaj kilka minut i spróbuj ponownie tylko nieudane linki. Zobacz '
                                             'też <a href="/instagram-downloader/">downloader Instagram</a>, <a '
                                             'href="/instagram-reels-downloader/">Reels</a>, <a '
                                             'href="/instagram-photo-downloader/">zdjęcia</a> i <a '
                                             'href="/troubleshooting/">rozwiązywanie problemów</a>.'],
                                            ['Prawa',
                                             'Zapisuj tylko to, co sam zrobiłeś albo do czego masz prawo. '
                                             'Publiczny dostęp to nie zgoda sama w sobie. Zobacz <a '
                                             'href="/terms/">regulamin</a>.']],
                               'faq': [('Stories albo Highlights?', 'Nie. Strona się nie loguje.'),
                                       ('Czy karuzela się rozdziela?', 'Tak. W Autcie w oryginalnej kolejności.'),
                                       ('Inne serwisy?', 'Tak. Jedna lista, jeden ZIP.'),
                                       ('MP3 i zdjęcia?', 'MP3 pomija zdjęcia. Gdy są zdjęcia, zostaw Auto.')]},
        '/how-to/tiktok/': {'title': 'Jak zapisać wiele filmów TikToka naraz',
                            'desc': 'Publiczne filmy i slajdy TikToka, do 33 w ZIP-ie. Gdy jest plik odtwarzacza, '
                                    'często bez znaku wodnego.',
                            'h1': 'Jak zapisać wiele filmów TikToka naraz',
                            'lead': 'Wklej listę publicznych filmów lub slajdów TikToka i zapisz ZIP. Gdy TikTok '
                                    'oddaje plik odtwarzacza, często nie ma znaku wodnego. To nie jest narzędzie '
                                    'na jeden link. To samo pole jest powyżej.',
                            'crumb': 'TikTok',
                            'tool': True,
                            'howto': [('Skopiuj link', 'Z udostępniania. Działa vm.tiktok.com i tiktok.com.'),
                                      ('Wklej listę', 'Do 33 pozycji. Możesz dodać YouTube i inne serwisy.'),
                                      ('Zapisz ZIP', 'W Autcie film to MP4, slajd to obraz. Naciśnij „Pobierz”.')],
                            'sections': [['Jakie linki TikToka działają',
                                          'Publiczne filmy i slajdy ze zdjęciami. Krótki i zwykły link są '
                                          'przyjmowane. Prywatne, usunięte albo wymagające logowania są pomijane. '
                                          'Stories nie są obsługiwane. Sam profil nie otwiera całej zawartości.'],
                                         ['Jak jest ze znakiem wodnym',
                                          'W aplikacji logo bywa widoczne. Plik odtwarzacza często jest czystym '
                                          'MP4. To narzędzie bierze właśnie ten plik. Nie zamazuje logo. Jeśli '
                                          'TikTok odda tylko wersję z logo, taką dostaniesz. Nie ma przełącznika '
                                          '„zawsze czysta kopia”.'],
                                         ['Slajdy i MP3',
                                          'W Autcie publiczny slajd to osobny plik na każdą klatkę. MP3 pomija '
                                          'nieruchome zdjęcia, więc przy slajdach zostaw Auto. Sam dźwięk to '
                                          'Dźwięk (MP3), 192 kbps.'],
                                         ['Wiele linków i wiele serwisów',
                                          'Na stronie tylko do TikToka zapisujesz film po filmie. Tutaj 33 pozycje '
                                          'dają jeden ZIP, a Instagram i YouTube możesz dodać. Darmowo 720p, około '
                                          '10 minut, około 120 linków na godzinę.'],
                                         ['Gdy wiersz się nie uda',
                                          'Przyczyną bywa treść prywatna, usunięta albo krótki limit. Powód widać '
                                          'w wierszu i w failures.txt. Zobacz też <a '
                                          'href="/tiktok-downloader/">downloader TikTok</a>, <a '
                                          'href="/tiktok-photo-downloader/">zdjęcia</a>, <a '
                                          'href="/tiktok-to-mp3/">MP3</a> i <a '
                                          'href="/troubleshooting/">rozwiązywanie problemów</a>.'],
                                         ['Prawa',
                                          'Brak znaku wodnego to nie zgoda na użytek. Zapisuj tylko to, do czego '
                                          'masz prawo.']],
                            'faq': [('Zawsze bez znaku wodnego?',
                                     'Nie. Bierzemy plik odtwarzacza, często czysty, ale bez gwarancji.'),
                                    ('Slajdy?', 'W Autcie każdy publiczny slajd to osobny plik.'),
                                    ('Tylko TikTok?', 'Nie. Do jednego zadania możesz dodać 12 serwisów.'),
                                    ('Stories?', 'Nieobsługiwane. Strona się nie loguje.')]},
        '/how-to/facebook/': {'title': 'Jak zapisać wiele filmów Facebooka naraz',
                              'desc': 'Publiczne filmy i zdjęcia z Facebooka, do 33 w ZIP-ie. Film to jeden '
                                      'najlepszy plik (HD, jeśli jest). Inne serwisy możesz dodać do listy.',
                              'h1': 'Jak zapisać wiele filmów Facebooka naraz',
                              'lead': 'Wklej listę publicznych filmów albo zdjęć z Facebooka i zapisz ZIP. Strona '
                                      'się nie loguje, więc posty tylko dla znajomych i zamknięte grupy odpadają. '
                                      'To samo narzędzie jest powyżej.',
                              'crumb': 'Facebook',
                              'tool': True,
                              'howto': [('Skopiuj publiczny link',
                                         'Z udostępniania skopiuj facebook.com albo fb.watch. W oknie incognito '
                                         'sprawdź, czy otwiera się bez logowania.'),
                                        ('Zrób listę',
                                         'Do 33 pozycji. YouTube i Instagram mogą być w tym samym zadaniu.'),
                                        ('Zapisz ZIP',
                                         'W Autcie film to MP4, zdjęcie to obraz. Naciśnij „Pobierz”.')],
                              'sections': [['Jakie linki Facebooka działają',
                                            'Filmy i zdjęcia, które otworzy każdy. Publiczne Reels są traktowane '
                                            'jak film. Treści tylko dla znajomych, zamknięte grupy i to, co widać '
                                            'po zalogowaniu, są pomijane. Stories nie są obsługiwane.'],
                                           ['Tylko jeden najlepszy plik',
                                            'Z publicznego filmu zapisujemy jeden plik, w najlepszej jakości (HD, '
                                            'jeśli jest), nie SD i HD naraz. Gdy obraz i dźwięk są osobno, serwer '
                                            'składa jeden MP4. Darmowo 720p i około 10 minut.'],
                                           ['Posty ze zdjęciami',
                                            'W Autcie zdjęcie zostaje obrazem. Jeden link albumu nie otwiera '
                                            'całości. MP3 pomija zdjęcia.'],
                                           ['Adresy centrów danych',
                                            'Facebook często je odrzuca i to jest rzeczywisty limit. Powód widać w '
                                            'wierszu. Po chwili ponowna próba tylko nieudanych linków bywa '
                                            'skuteczna. Hasło tego nie zdejmie.'],
                                           ['Inne serwisy w tym samym ZIP-ie',
                                            'Linki Facebooka mogą być razem z YouTube albo Instagramem. Narzędzie '
                                            'na jeden link tego mieszania nie daje.'],
                                           ['Gdy wiersz się nie uda',
                                            'Przeczytaj powód, wyjmij udane pliki i spróbuj ponownie tylko '
                                            'pozostałe linki. Zobacz też <a '
                                            'href="/facebook-downloader/">downloader Facebook</a>, <a '
                                            'href="/facebook-photo-downloader/">zdjęcia</a> i <a '
                                            'href="/troubleshooting/">rozwiązywanie problemów</a>.']],
                              'faq': [('Czy potrzebuję konta?', 'Nie. Zapisują się tylko publiczne posty.'),
                                      ('SD i HD naraz?', 'Nie. Jeden najlepszy plik. HD, jeśli jest.'),
                                      ('Cały album?', 'Nie. Wklej link każdego posta.'),
                                      ('Dlaczego Facebook często się zatrzymuje?',
                                       'Często odrzuca adresy centrów danych. Powód widać w wierszu.')]},
        '/how-to/x/': {'title': 'Jak zapisać wiele postów X (Twitter) naraz',
                       'desc': 'Filmy i zdjęcia z publicznych postów X, do 33 w ZIP-ie. Działa x.com i '
                               'twitter.com.',
                       'h1': 'Jak zapisać wiele postów X naraz',
                       'lead': 'Wklej listę publicznych postów X (dawniej Twitter). Film trafia do ZIP-a jako MP4, '
                               'zdjęcie jako obraz. Chronione konta się nie otworzą. To samo narzędzie jest '
                               'powyżej.',
                       'crumb': 'X',
                       'tool': True,
                       'howto': [('Skopiuj link posta', 'Z udostępniania. Działa x.com i twitter.com.'),
                                 ('Wklej listę',
                                  'Do 33 pozycji. Żeby zostać przy filmie i zdjęciach, zostaw Auto.'),
                                 ('Zapisz ZIP', 'Naciśnij „Pobierz”. Przy kilku zdjęciach każde to osobny plik.')],
                       'sections': [['Jakie linki X działają',
                                     'Przyjmujemy x.com i twitter.com publicznych postów. Sam tekst nie daje '
                                     'pliku, ten wiersz trafia do failures.txt. Chronione konta i posty widoczne '
                                     'po zalogowaniu są pomijane.'],
                                    ['Film i kilka zdjęć',
                                     'Film darmowo to MP4 do 720p. Załączone zdjęcia idą osobno, w tej samej '
                                     'kolejności. MP3 pomija nieruchome zdjęcia.'],
                                    ['Wątku i profilu strona nie przegląda',
                                     'Wklej linki potrzebnych postów. Konta ani całego wątku jeden link nie '
                                     'otwiera. Darmowo do 33 pozycji.'],
                                    ['Inne serwisy w tym samym ZIP-ie',
                                     'Posty X mogą być razem z Instagramem albo Redditem. Narzędzie Twittera na '
                                     'jeden link tego mieszania nie daje.'],
                                    ['Gdy wiersz się nie uda',
                                     'Przyczyną bywa ochrona, usunięcie albo sam tekst. Powód widać w wierszu. '
                                     'Zobacz też <a href="/twitter-downloader/">downloader X</a>, <a '
                                     'href="/twitter-photo-downloader/">zdjęcia</a> i <a '
                                     'href="/troubleshooting/">rozwiązywanie problemów</a>.'],
                                    ['Prawa',
                                     'Publiczny post to nie zgoda na ponowną publikację sama w sobie. Zapisuj '
                                     'tylko to, do czego masz prawo.']],
                       'faq': [('x.com i twitter.com?', 'Tak, oba.'),
                               ('Post z wieloma zdjęciami?',
                                'Każde publiczne zdjęcie to osobny plik, w tej samej kolejności.'),
                               ('Chronione konto?', 'Nie. Strona się nie loguje.'),
                               ('Cały profil?', 'Nie. Wklej link każdego potrzebnego posta.')]},
        '/how-to/pinterest/': {'title': 'Jak zapisać wiele pinów Pinteresta naraz',
                               'desc': 'Publiczne piny Pinteresta (obrazy, karuzele, filmy), do 33 w ZIP-ie. Całej '
                                       'tablicy strona nie przegląda.',
                               'h1': 'Jak zapisać wiele pinów Pinteresta naraz',
                               'lead': 'Wklej linki publicznych pinów i zapisz obrazy, slajdy karuzeli albo filmy '
                                       'w ZIP-ie. Link tablicy albo profilu nie ściąga wszystkich pinów. To samo '
                                       'narzędzie jest powyżej.',
                               'crumb': 'Pinterest',
                               'tool': True,
                               'howto': [('Skopiuj link każdego pina',
                                          'Otwórz stronę publicznego pina, nie tablicy ani profilu.'),
                                         ('Zrób listę', 'Do 33 pinów. Możesz dodać inne serwisy. Zostaw Auto.'),
                                         ('Zapisz ZIP', 'Naciśnij „Pobierz”. Obraz zostaje obrazem, film MP4.')],
                               'sections': [['Piny, nie cała tablica',
                                             'Skopiuj adres każdego potrzebnego pina. Tablic, profili i wyników '
                                             'wyszukiwania strona nie przegląda. Pina, który Pinterest pokazuje '
                                             'dopiero po zalogowaniu, tu też nie otworzysz.'],
                                            ['Obrazy, karuzele, filmy',
                                             'Auto zapisuje według rodzaju. Film darmowo to MP4 do 720p. Sam '
                                             'dźwięk to Dźwięk (MP3), 192 kbps. Karuzela bywa rozdzielana na '
                                             'slajdy.'],
                                            ['Wiele pinów, jeden ZIP',
                                             'Narzędzie Pinteresta na jeden link każe powtarzać pin po pinie. '
                                             'Tutaj lista to jedno zadanie, darmowo do 33 pozycji.'],
                                            ['Inne serwisy',
                                             'Piny mogą być razem z Flickrem, Instagramem i YouTube. To jest '
                                             'różnica hurtu i wielu serwisów.'],
                                            ['Prawa',
                                             '„Publiczny pin” to nie zgoda na ponowne pinowanie ani użytek '
                                             'komercyjny. Zapisuj tylko to, do czego masz prawo. Zobacz <a '
                                             'href="/terms/">regulamin</a>.'],
                                            ['Gdy pin się nie uda',
                                             'Mógł być prywatny, usunięty albo był to link tablicy. Powód widać w '
                                             'wierszu. Zobacz też <a href="/pinterest-downloader/">downloader '
                                             'Pinterest</a>, <a href="/pinterest-video-downloader/">filmy</a> i <a '
                                             'href="/troubleshooting/">rozwiązywanie problemów</a>.']],
                               'faq': [('Cała tablica jednym linkiem?', 'Nie. Wklej link każdego pina.'),
                                       ('Obrazy i filmy w jednym ZIP-ie?', 'Tak, w Autcie.'),
                                       ('Tylko dźwięk?', 'Wybierz Dźwięk (MP3), 192 kbps.'),
                                       ('Piny wymagające logowania?',
                                        'Nie otworzą się. Strona nie wchodzi do Pinteresta.')]},
        '/how-to/reddit/': {'title': 'Jak zapisać wiele postów Reddita naraz',
                            'desc': 'Publiczne filmy, obrazy i galerie z Reddita, do 33 w ZIP-ie. Sam tekst nie '
                                    'daje pliku.',
                            'h1': 'Jak zapisać wiele postów Reddita naraz',
                            'lead': 'Wklej listę publicznych postów z Reddita i zapisz film, obrazy albo slajdy '
                                    'galerii w ZIP-ie. Sam tekst nie daje pliku. To samo narzędzie jest powyżej.',
                            'crumb': 'Reddit',
                            'tool': True,
                            'howto': [('Skopiuj link posta',
                                       'Weź publiczny adres reddit.com albo krótki link, który pokazuje Reddit.'),
                                      ('Zrób listę',
                                       'Do 33 pozycji. Możesz dodać galerie i inne serwisy. Zostaw Auto.'),
                                      ('Zapisz ZIP', 'Naciśnij „Pobierz”. Każdy slajd galerii to osobny plik.')],
                            'sections': [['Tylko media, nie sam tekst',
                                          'Działają filmy, obrazy i galerie. Sam tekst albo sam link nie daje '
                                          'pliku: ten wiersz trafia do failures.txt, reszta idzie dalej. Prywatne, '
                                          'usunięte i wymagające logowania są pomijane.'],
                                         ['Galeria slajd po slajdzie',
                                          'W Autcie publiczna galeria daje plik na każdy obraz albo film, w '
                                          'oryginalnej kolejności. MP3 pomija nieruchome zdjęcia, więc przy '
                                          'galeriach zostaw Auto.'],
                                         ['Społeczności strona nie przegląda',
                                          'Ta strona nie otwiera subreddita ani profilu jednym linkiem i nie '
                                          'zapisuje komentarzy. Wklej każdy potrzebny post, darmowo do 33 '
                                          'pozycji.'],
                                         ['Inne serwisy',
                                          'Linki Reddita mogą być razem z Imgurem, Flickrem i YouTube. Narzędzie '
                                          'Reddita na jeden link tego mieszania nie daje.'],
                                         ['Gdy wiersz się nie uda',
                                          'Przyczyną bywa sam tekst, usunięcie albo treść prywatna. Powód widać w '
                                          'wierszu. Zobacz też <a href="/reddit-downloader/">downloader '
                                          'Reddit</a>, <a href="/reddit-image-downloader/">obrazy</a> i <a '
                                          'href="/troubleshooting/">rozwiązywanie problemów</a>.'],
                                         ['Prawa',
                                          'Do treści użytkowników stosują się ich zasady i prawa. Zapisuj tylko '
                                          'to, do czego masz prawo.']],
                            'faq': [('Czy potrzebuję konta?', 'Nie. Zapisują się tylko publiczne posty.'),
                                    ('Galeria?', 'Każdy publiczny element to osobny plik, w tej samej kolejności.'),
                                    ('Sam tekst?', 'Plik nie powstaje, wiersz trafia do failures.txt.'),
                                    ('Cała społeczność?', 'Nie. Wklej link każdego posta.')]},
        '/how-to/vimeo/': {'title': 'Jak zapisać wiele filmów Vimeo naraz',
                           'desc': 'Publiczne filmy Vimeo, do 33, MP4 albo MP3 w ZIP-ie. Filmy z hasłem odpadają. '
                                   'Inne serwisy możesz dodać do listy.',
                           'h1': 'Jak zapisać wiele filmów Vimeo naraz',
                           'lead': 'Wklej listę publicznych filmów Vimeo i zapisz MP4 albo MP3 w ZIP-ie. Filmy z '
                                   'hasłem, prywatne i wymagające logowania są pomijane. To samo narzędzie jest '
                                   'powyżej.',
                           'crumb': 'Vimeo',
                           'tool': True,
                           'howto': [('Skopiuj publiczny link vimeo.com',
                                      'Weź adres filmu, który gra bez logowania.'),
                                     ('Zrób listę', 'Do 33 pozycji. YouTube może być w tym samym zadaniu.'),
                                     ('Zapisz ZIP',
                                      'Auto albo MP4 to obraz, Dźwięk (MP3) to tylko dźwięk w 192 kbps.')],
                           'sections': [['Tylko publiczne Vimeo',
                                         'Publiczne filmy. Filmy z hasłem, prywatne i wymagające logowania się nie '
                                         'otworzą. Strona nie wchodzi do Vimeo.'],
                                        ['Jakość i długość',
                                         'Darmowo 720p i około 10 minut, Premium 1080p i około 60 minut, gdy jest '
                                         'w źródle. Dłuższy film odrzuca tylko ten wiersz.'],
                                        ['MP3',
                                         'Dźwięk (MP3) wyciąga publiczną ścieżkę w 192 kbps i nie zostawia obrazu. '
                                         'Klatek nie eksportujemy.'],
                                        ['Inne serwisy',
                                         'Vimeo i YouTube mogą być w jednym ZIP-ie. Narzędzie Vimeo na jeden link '
                                         'takiej listy nie zrobi.'],
                                        ['Gdy wiersz się nie uda',
                                         'Przyczyną bywa hasło, usunięcie albo długość. Powód widać w wierszu. '
                                         'Zobacz też <a href="/vimeo-downloader/">downloader Vimeo</a>, <a '
                                         'href="/vimeo-to-mp3/">MP3</a> i <a '
                                         'href="/troubleshooting/">rozwiązywanie problemów</a>.'],
                                        ['Prawa',
                                         'Wielu autorów wyłącza pobieranie albo ogranicza licencję. Zapisuj tylko '
                                         'to, do czego masz prawo.']],
                           'faq': [('Film z hasłem?', 'Nie. Nie ma pola na hasło ani logowanie.'),
                                   ('Jakość MP3?', '192 kbps.'),
                                   ('YouTube razem?', 'Tak. Jedna lista, jeden ZIP.'),
                                   ('Darmowa długość?', 'Około 10 minut na film. Premium około 60.')]},
        '/how-to/dailymotion/': {'title': 'Jak zapisać wiele filmów Dailymotion naraz',
                                 'desc': 'Publiczne filmy Dailymotion, do 33 w ZIP-ie. Bez logowania często jest '
                                         'tylko 288p, a Premium ostrego źródła nie wymyśla.',
                                 'h1': 'Jak zapisać wiele filmów Dailymotion naraz',
                                 'lead': 'Wklej listę publicznych filmów Dailymotion i zapisz ZIP. Bez logowania '
                                         'źródło często daje tylko 288p. Premium nie zrobi ostrego obrazu ponad '
                                         'ten publiczny plik. To samo narzędzie jest powyżej.',
                                 'crumb': 'Dailymotion',
                                 'tool': True,
                                 'howto': [('Skopiuj publiczny link',
                                            'Weź adres filmu, który otwiera się bez konta.'),
                                           ('Zrób listę', 'Do 33 pozycji. Możesz dodać inne serwisy.'),
                                           ('Zapisz ZIP',
                                            'Naciśnij „Pobierz”. Do ZIP-a trafia otrzymany publiczny plik.')],
                                 'sections': [['Tylko jakość ze źródła',
                                               'Bez logowania Dailymotion często daje tylko 288p. To narzędzie '
                                               'zapisuje ten publiczny plik. Darmowo można dojść do 720p, w '
                                               'Premium do 1080p, ale tylko gdy taka jakość jest w źródle. Premium '
                                               'lepszego źródła nie tworzy.'],
                                              ['Tylko publiczne filmy',
                                               'Strona nie loguje się do Dailymotion. Prywatne i wymagające '
                                               'logowania filmy są pomijane.'],
                                              ['Długość i MP3',
                                               'Darmowo około 10 minut, Premium około 60. Dźwięk (MP3) to 192 '
                                               'kbps.'],
                                              ['Inne serwisy',
                                               'Dailymotion może być razem z YouTube albo Vimeo w jednym ZIP-ie. '
                                               'Darmowo do 33 pozycji.'],
                                              ['Gdy wiersz się nie uda',
                                               'Przyczyną bywa treść prywatna, usunięcie albo długość. Powód widać '
                                               'w wierszu. Zobacz też <a '
                                               'href="/dailymotion-downloader/">downloader Dailymotion</a>, <a '
                                               'href="/mp3-downloader/">MP3</a> i <a '
                                               'href="/troubleshooting/">rozwiązywanie problemów</a>.'],
                                              ['Prawa',
                                               'Zapisuj tylko to, do czego masz prawo. Publiczny dostęp to nie '
                                               'zgoda na zapis sama w sobie.']],
                                 'faq': [('Dlaczego nie ma 1080p?',
                                          'Bez logowania często jest tylko 288p. Premium lepszego źródła nie '
                                          'tworzy.'),
                                         ('Czy logowanie podniesie jakość?', 'Ta strona się nie loguje.'),
                                         ('Inne serwisy?', 'Tak. Jeden ZIP.'),
                                         ('MP3?', 'Wybierz Dźwięk (MP3), 192 kbps.')]},
        '/how-to/imgur/': {'title': 'Jak zapisać wiele obrazów Imgura naraz',
                           'desc': 'Publiczne obrazy, filmy i albumy Imgura, do 33 w ZIP-ie. Publiczny album to '
                                   'wyjątek: jeden plik na każde publiczne zdjęcie.',
                           'h1': 'Jak zapisać wiele obrazów Imgura naraz',
                           'lead': 'Wklej publiczne obrazy, filmy albo albumy Imgura i zapisz ZIP. Publiczny album '
                                   'jest wyjątkiem: każde publiczne zdjęcie albo film to osobny plik. To samo '
                                   'narzędzie jest powyżej.',
                           'crumb': 'Imgur',
                           'tool': True,
                           'howto': [('Skopiuj link obrazu, filmu albo albumu', 'Weź publiczny adres imgur.com.'),
                                     ('Zrób listę',
                                      'Do 33 pozycji. Możesz dodać Reddita albo Flickra. Zostaw Auto.'),
                                     ('Zapisz ZIP',
                                      'Naciśnij „Pobierz”. Elementy publicznego albumu idą osobno, w tej samej '
                                      'kolejności.')],
                           'sections': [['Wyjątek albumu',
                                         'W większości serwisów profil albo tablica nie otwiera się jednym '
                                         'linkiem. Publiczny album Imgura jest inny: link albumu daje plik na '
                                         'każde publiczne zdjęcie albo film. Pojedynczy obraz albo film to jeden '
                                         'plik. Ukryte i usunięte elementy są pomijane.'],
                                        ['Obrazy i filmy',
                                         'Auto dobiera typ. MP3 pomija nieruchome zdjęcia, więc przy albumach '
                                         'zostaw Auto.'],
                                        ['Wiele linków, jeden ZIP',
                                         'Kilka albumów i pojedynczych plików możesz wrzucić do jednego zadania, '
                                         'darmowo do 33 linków.'],
                                        ['Inne serwisy',
                                         'Imgur może być razem z Redditem albo Flickrem w jednym ZIP-ie. To jest '
                                         'różnica hurtu.'],
                                        ['Gdy wiersz się nie uda',
                                         'Przyczyną bywa ukrycie, usunięcie albo treść prywatna. Powód widać w '
                                         'wierszu. Zobacz też <a href="/imgur-downloader/">downloader Imgur</a>, '
                                         '<a href="/reddit-image-downloader/">obrazy Reddita</a> i <a '
                                         'href="/troubleshooting/">rozwiązywanie problemów</a>.'],
                                        ['Prawa',
                                         'W publicznym Imgure mogą być treści chronione prawem. Zapisuj tylko to, '
                                         'do czego masz prawo.']],
                           'faq': [('Czy link albumu da wszystkie zdjęcia?',
                                    'Tak, jeśli album otwiera się bez logowania.'),
                                   ('Ukryty album?', 'Nie. Strona się nie loguje.'),
                                   ('MP3?', 'Zdjęcia są pomijane. Użyj Auta.'),
                                   ('Reddit razem?', 'Tak. Zostaw Auto, jeden ZIP.')]},
        '/how-to/flickr/': {'title': 'Jak zapisać wiele zdjęć Flickra naraz',
                            'desc': 'Publiczne zdjęcia Flickra, do 33 w ZIP-ie. Photostreamu ani albumu jeden link '
                                    'nie otwiera.',
                            'h1': 'Jak zapisać wiele zdjęć Flickra naraz',
                            'lead': 'Wklej linki publicznych zdjęć Flickra i zapisz obrazy w ZIP-ie. Link '
                                    'photostreamu, zestawu albo profilu nie ściąga wszystkich zdjęć. To samo '
                                    'narzędzie jest powyżej.',
                            'crumb': 'Flickr',
                            'tool': True,
                            'howto': [('Skopiuj link każdego zdjęcia',
                                       'Weź adres flickr.com zdjęcia, nie zestawu ani profilu.'),
                                      ('Zrób listę', 'Do 33 pozycji. Możesz dodać inne serwisy. Zostaw Auto.'),
                                      ('Zapisz ZIP',
                                       'Naciśnij „Pobierz”. Każde publiczne zdjęcie to plik obrazu.')],
                            'sections': [['Pojedyncze zdjęcia, nie cały strumień',
                                          'Skopiuj każde potrzebne zdjęcie. Photostreamu, albumu ani profilu '
                                          'strona nie przegląda. Prywatne, tylko dla znajomych i tylko dla rodziny '
                                          'są pomijane, bo strona się nie loguje.'],
                                         ['Format',
                                          'Auto zostawia obraz. MP3 pomija nieruchome zdjęcia, więc przy liście '
                                          'zdjęć go nie wybieraj.'],
                                         ['Wiele zdjęć, jeden ZIP',
                                          'Narzędzie Flickra na jeden link każe powtarzać zdjęcie po zdjęciu. '
                                          'Tutaj 33 pozycje to jedno zadanie.'],
                                         ['Inne serwisy',
                                          'Flickr może być razem z Imgurem albo Instagramem w jednym ZIP-ie.'],
                                         ['Licencja',
                                          'Są zdjęcia Creative Commons i takie, które zachowują wszystkie prawa. '
                                          'Przeczytaj licencję. „Publiczne” samo w sobie nie zezwala na każdy '
                                          'użytek.'],
                                         ['Gdy zdjęcie się nie uda',
                                          'Mogło być prywatne, usunięte albo był to link zestawu. Powód widać w '
                                          'wierszu. Zobacz też <a href="/flickr-downloader/">downloader '
                                          'Flickr</a>, <a href="/imgur-downloader/">Imgur</a> i <a '
                                          'href="/troubleshooting/">rozwiązywanie problemów</a>.']],
                            'faq': [('Cały photostream?', 'Nie. Wklej link każdego zdjęcia.'),
                                    ('Czy potrzebuję konta?', 'Nie. Zapisują się tylko publiczne zdjęcia.'),
                                    ('MP3?', 'Zdjęcia są pomijane. Zostaw Auto.'),
                                    ('Instagram razem?', 'Tak. Jeden ZIP.')]},
        '/how-to/wikimedia/': {'title': 'Jak zapisać wiele plików Wikimedia naraz',
                               'desc': 'Bieżące publiczne pliki z Wikimedia Commons albo Wikipedii, do 33 w '
                                       'ZIP-ie. Stare wersje, artykuły i kategorie odpadają.',
                               'h1': 'Jak zapisać wiele plików Wikimedia naraz',
                               'lead': 'Wklej linki bieżących stron plików na Commons albo Wikipedii i zapisz ZIP. '
                                       'Starych wersji, artykułów i całych kategorii strona nie pobiera. To samo '
                                       'narzędzie jest powyżej.',
                               'crumb': 'Wikimedia',
                               'tool': True,
                               'howto': [('Skopiuj link strony pliku',
                                          'Otwórz bieżącą stronę pliku na Commons albo Wikipedii, nie kategorię '
                                          'ani artykuł.'),
                                         ('Zrób listę', 'Do 33 linków plików. Zostaw Auto.'),
                                         ('Zapisz ZIP',
                                          'Naciśnij „Pobierz”. Bieżący plik z każdego linku trafia do archiwum.')],
                               'sections': [['Tylko bieżący plik, nie historia',
                                             'Zapisujemy plik, który strona pliku pokazuje bez logowania. Stare '
                                             'wersje nie przychodzą. Link artykułu albo kategorii nie otwiera '
                                             'całej zawartości. Wklej każdą potrzebną stronę pliku.'],
                                            ['Obrazy i filmy',
                                             'Większość plików Commons to obrazy i tak są zapisywane. Gdy jest '
                                             'film, Auto może zostawić plik wideo.'],
                                            ['Wiele plików, jeden ZIP',
                                             '33 pozycje to jedno zadanie. Inne serwisy możesz dodać do tej samej '
                                             'listy.'],
                                            ['Licencja i oznaczenie',
                                             'Wiele plików ma wolną licencję, ale bywa wymóg oznaczenia, '
                                             'share-alike i inne warunki. Ta strona nie załatwia licencji za '
                                             'Ciebie. Przeczytaj licencję na stronie pliku.'],
                                            ['Gdy wiersz się nie uda',
                                             'Mógł to być link artykułu albo kategorii, albo plik został usunięty. '
                                             'Powód widać w wierszu. Zobacz też <a '
                                             'href="/wikimedia-downloader/">downloader Wikimedia</a>, <a '
                                             'href="/supported-sites/">obsługiwane serwisy</a> i <a '
                                             'href="/troubleshooting/">rozwiązywanie problemów</a>.'],
                                            ['Prawa',
                                             'Wolna licencja też ma warunki. Przeczytaj je, zanim użyjesz pliku.']],
                               'faq': [('Czy link kategorii da wszystkie pliki?',
                                        'Nie. Potrzebny jest link każdej strony pliku.'),
                                       ('Stara wersja?', 'Nie. Tylko bieżący plik.'),
                                       ('Link artykułu?', 'Treści artykułu strona nie przegląda.'),
                                       ('Inne serwisy?', 'Tak. Zostaw Auto, jeden ZIP.')]}},
 'nl': {'/how-to/youtube/': {'title': 'Zo sla je meerdere YouTube-video’s tegelijk op',
                             'desc': 'Openbare YouTube-video’s en Shorts, tot 33 in een ZIP. Een afspeellijst '
                                     'loopt de site niet af. Andere sites kun je aan dezelfde lijst toevoegen.',
                             'h1': 'Zo sla je meerdere YouTube-video’s tegelijk op',
                             'lead': 'Dit is de bulk-downloader voor YouTube. Openbare video’s en Shorts plak je '
                                     'gratis tot 33 en je slaat één ZIP op. Andere sites mogen in dezelfde lijst. '
                                     'Hetzelfde hulpmiddel staat hierboven.',
                             'crumb': 'YouTube',
                             'tool': True,
                             'howto': [('Kopieer de videolink',
                                        'Kopieer het adres van een openbare video of Short. Een afspeellijst of '
                                        'kanaal vervangt die losse links niet.'),
                                       ('Maak een lijst',
                                        'Tot 33 links op de gratis site. Instagram, TikTok of andere sites mogen '
                                        'ernaast.'),
                                       ('Kies het formaat en bewaar de ZIP',
                                        'Auto of Video (MP4) voor beeld, Audio (MP3) voor 192 kbps, daarna '
                                        '“Downloaden”.')],
                             'sections': [['Elke video een eigen link',
                                           'De site loopt een afspeellijst of kanaal niet als collectie af. Plak '
                                           'elke video of Short die je nodig hebt. Shorts vallen onder dezelfde '
                                           '720p-limiet op de korte zijde: verticaal tot 720×1280.'],
                                          ['Gratis en Premium',
                                           'Gratis ongeveer 10 minuten en 720p. Premium (28 $ per maand of 120 $ '
                                           'per jaar) gaat naar ongeveer 60 minuten en 1080p als de bron dat '
                                           'heeft, plus 100 links per taak.'],
                                          ['Wat wordt overgeslagen',
                                           'Privévideo’s, betaalde content en items met een leeftijdsbeperking die '
                                           'een Google-aanmelding vragen, gaan niet mee. De reden staat in de '
                                           'rij.'],
                                          ['De ZIP in de browser',
                                           'Geslaagde bestanden komen in één archief, samen met andere netwerken '
                                           'uit dezelfde lijst. Ongeveer een uur later wordt de serverkopie '
                                           'verwijderd.'],
                                          ['Als een rij mislukt',
                                           'Kijk in failures.txt en plak alleen die links opnieuw als ze openbaar '
                                           'zijn. Zie ook de <a href="/youtube-downloader/">YouTube-downloader</a> '
                                           'en <a href="/troubleshooting/">problemen oplossen</a>.']],
                             'faq': [('Opent één playlist alle video’s?', 'Nee. Elke video apart plakken.'),
                                     ('Ook Shorts?', 'Ja. De 720p-limiet geldt op de korte zijde.'),
                                     ('Leeftijdsbeperking?',
                                      'Als Google-aanmelding nodig is, wordt de rij overgeslagen.'),
                                     ('Andere sites in dezelfde ZIP?', 'Ja.')]},
        '/how-to/instagram/': {'title': 'Zo sla je meerdere Instagram-posts tegelijk op',
                               'desc': 'Openbare Reels, video’s, foto’s en carrousels, tot 33 in een ZIP. Stories '
                                       'en Highlights vallen af. Andere sites kun je toevoegen.',
                               'h1': 'Zo sla je meerdere Instagram-posts tegelijk op',
                               'lead': 'Plak openbare Instagram-links en sla Reels, foto’s of carrousels op in één '
                                       'ZIP. De site logt niet in, dus Stories en Highlights vallen af. Hetzelfde '
                                       'hulpmiddel staat hierboven.',
                               'crumb': 'Instagram',
                               'tool': True,
                               'howto': [('Kopieer een openbare postlink',
                                          'Reel, video, foto of carrousel. Een profiel haalt niet alle posts op.'),
                                         ('Zet tot 33 links in de lijst',
                                          'Gebruik “+ Link toevoegen” of plak meerdere adressen in één veld.'),
                                         ('Laat Auto aan en download',
                                          'Kies Audio (MP3) alleen voor videogeluid. Druk op “Downloaden”.')],
                               'sections': [['Wat wel en niet binnenkomt',
                                             'Openbare Reels, video’s, foto’s en carrousels. Een carrousel geeft '
                                             'een bestand per openbare dia. Stories, Highlights, privé-accounts en '
                                             'content alleen voor volgers vallen af.'],
                                            ['Profiel is geen collectie',
                                             'Een profiellink opent niet alle posts. Plak elke post die je nodig '
                                             'hebt. Andere netwerken mogen in dezelfde lijst.'],
                                            ['Formaat',
                                             'Auto past zich aan: MP4 voor video, afbeelding voor foto’s. MP3 is '
                                             '192 kbps van een openbaar videospoor en slaat stilstaande beelden '
                                             'over.'],
                                            ['Limieten',
                                             'Gratis 33 links, 720p en ongeveer 10 minuten. Advertenties staan '
                                             'momenteel uit. Premium verhoogt aantal, kwaliteit en duur.'],
                                            ['Als iets mislukt',
                                             'Vaak is de post privé of verwijderd. Zie <a '
                                             'href="/instagram-downloader/">Instagram-downloader</a> en <a '
                                             'href="/troubleshooting/">problemen oplossen</a>.']],
                               'faq': [('Stories of Highlights?', 'Nee.'),
                                       ('Een heel profiel?', 'Nee. Elke post apart.'),
                                       ('Carrousel?', 'Eén bestand per openbare dia.'),
                                       ('Andere sites ernaast?', 'Ja, één ZIP.')]},
        '/how-to/tiktok/': {'title': 'Zo sla je meerdere TikTok-video’s tegelijk op',
                            'desc': 'Openbare TikTok-video’s en dia’s, tot 33 in een ZIP. Als er een '
                                    'afspeelbestand is, vaak zonder watermerk. Andere sites kun je mengen.',
                            'h1': 'Zo sla je meerdere TikTok-video’s tegelijk op',
                            'lead': 'Plak openbare TikTok-video’s of fotodia’s, tot 33, en sla één ZIP op. Als '
                                    'TikTok een afspeelbestand geeft, zit er vaak geen watermerk op. Hetzelfde '
                                    'hulpmiddel staat hierboven.',
                            'crumb': 'TikTok',
                            'tool': True,
                            'howto': [('Kopieer de openbare TikTok-link',
                                       'Video of fotopost, niet het hele profiel.'),
                                      ('Maak een lijst',
                                       'Tot 33 items, eventueel gemengd met YouTube of Instagram.'),
                                      ('Download de ZIP',
                                       'Laat Auto staan, of kies MP4 of MP3, en druk op “Downloaden”.')],
                            'sections': [['Watermerk is vaak weg, niet altijd',
                                          'Als er een afspeelbestand is, komt de video vaak zonder watermerk '
                                          'binnen. Als alleen een versie mét watermerk publiek beschikbaar is, kan '
                                          'dat alsnog het bestand zijn.'],
                                         ['Video’s en dia’s',
                                          'Video’s worden MP4. Fotoposts geven een afbeelding per openbare dia. '
                                          'MP3 haalt 192 kbps en slaat stilstaande dia’s over.'],
                                         ['Geen profiel-crawl',
                                          'Een profiel- of collectielink haalt niet alle posts op. Plak elke link '
                                          'apart.'],
                                         ['Limieten',
                                          'Gratis 720p, ongeveer 10 minuten, 33 links. Privévideo’s vallen af '
                                          'omdat de site niet inlogt.'],
                                         ['Mislukte rijen',
                                          'De reden staat in de rij en in failures.txt. Zie de <a '
                                          'href="/tiktok-downloader/">TikTok-downloader</a>.']],
                            'faq': [('Altijd zonder watermerk?',
                                     'Vaak wel als er een afspeelbestand is, maar het is geen garantie.'),
                                    ('Fotodia’s?', 'Ja, in Auto.'),
                                    ('Een heel profiel?', 'Nee.'),
                                    ('Andere sites?', 'Ja.')]},
        '/how-to/facebook/': {'title': 'Zo sla je meerdere Facebook-video’s tegelijk op',
                              'desc': 'Openbare Facebook-video’s: één best bestand (HD als het er is), tot 33 in '
                                      'een ZIP. Privé- en groepsberichten vallen af.',
                              'h1': 'Zo sla je meerdere Facebook-video’s tegelijk op',
                              'lead': 'Plak openbare Facebook-video’s of foto’s en sla één ZIP op. Bij een video '
                                      'bewaart de site één best bestand, HD als dat publiek beschikbaar is. '
                                      'Hetzelfde hulpmiddel staat hierboven.',
                              'crumb': 'Facebook',
                              'tool': True,
                              'howto': [('Kopieer een openbare link',
                                         'Video of foto die zonder account zichtbaar is.'),
                                        ('Zet de links in de lijst',
                                         'Tot 33 op de gratis site, eventueel naast andere netwerken.'),
                                        ('Download met Auto',
                                         'Druk op “Downloaden”. Kies MP3 alleen als je het geluid van een video '
                                         'wilt.')],
                              'sections': [['Eén best bestand, geen SD plus HD',
                                            'Van een openbare Facebook-video komt één bestand: de beste publieke '
                                            'versie. Je krijgt niet twee kwaliteiten van dezelfde post.'],
                                           ['Wat afvalt',
                                            'Privéberichten, content alleen voor vrienden, veel groepsberichten en '
                                            'Stories of Highlights. De site logt niet in.'],
                                           ['Foto’s in dezelfde lijst',
                                            'Openbare foto’s worden afbeeldingen. Laat Auto aan als de lijst '
                                            'beelden bevat.'],
                                           ['Bulk en de ZIP',
                                            'Geslaagde items van Facebook en andere sites komen in één archief. De '
                                            'ZIP ontstaat in de browser.'],
                                           ['Als de rij faalt',
                                            'Controleer of de link in een privévenster zonder account opent. Zie '
                                            'de <a href="/facebook-downloader/">Facebook-downloader</a> en <a '
                                            'href="/troubleshooting/">problemen oplossen</a>.']],
                              'faq': [('Krijg ik SD en HD allebei?', 'Nee. Eén best bestand.'),
                                      ('Groepsvideo’s?', 'Alleen als de link zonder aanmelding openbaar is.'),
                                      ('Stories?', 'Nee.'),
                                      ('Andere sites ernaast?', 'Ja.')]},
        '/how-to/x/': {'title': 'Zo sla je meerdere posts van X tegelijk op',
                       'desc': 'Video’s en foto’s uit openbare posts op X, tot 33 in een ZIP. x.com en twitter.com '
                               'werken. Een profiel loopt de site niet af.',
                       'h1': 'Zo sla je meerdere posts van X tegelijk op',
                       'lead': 'Plak openbare posts van X met video of foto, van x.com of twitter.com, en sla één '
                               'ZIP op. Een profiel wordt niet als collectie afgelopen. Hetzelfde hulpmiddel staat '
                               'hierboven.',
                       'crumb': 'X',
                       'tool': True,
                       'howto': [('Kopieer de postlink',
                                  'Het adres van een openbare post, vanaf x.com of twitter.com.'),
                                 ('Maak een lijst', 'Tot 33 posts. Andere sites mogen ernaast.'),
                                 ('Bewaar de ZIP', 'Laat Auto staan en druk op “Downloaden”.')],
                       'sections': [['Beide domeinen',
                                     'x.com en twitter.com werken voor openbare posts. Beschermde accounts vallen '
                                     'af, omdat de site niet inlogt.'],
                                    ['Meerdere beelden in één post',
                                     'Auto geeft een bestand per openbaar beeld. Een video wordt MP4. Alleen tekst '
                                     'levert geen bestand op.'],
                                    ['Geen profiel-crawl',
                                     'Plak elke post apart. Een profiel- of zoeklink vervangt dat niet.'],
                                    ['MP3 optioneel',
                                     'Audio (MP3) is 192 kbps van een openbaar videospoor. Bij een lijst met '
                                     'foto’s laat je Auto aan.'],
                                    ['Mislukte rijen',
                                     'Vaak is de post beschermd of zonder media. Zie de <a '
                                     'href="/twitter-downloader/">X-downloader</a>.']],
                       'faq': [('Werkt twitter.com nog?', 'Ja.'),
                               ('Een heel profiel?', 'Nee.'),
                               ('Alleen tekst?', 'Dan komt er geen mediabestand.'),
                               ('Andere sites?', 'Ja, één ZIP.')]},
        '/how-to/pinterest/': {'title': 'Zo sla je meerdere Pinterest-pins tegelijk op',
                               'desc': 'Openbare Pinterest-pins (afbeeldingen, carrousels, video’s), tot 33 in een '
                                       'ZIP. Een heel bord loopt de site niet af.',
                               'h1': 'Zo sla je meerdere Pinterest-pins tegelijk op',
                               'lead': 'Plak openbare pins en sla afbeeldingen, carrousels of video’s op in één '
                                       'ZIP. Een bordlink opent niet alle pins. Hetzelfde hulpmiddel staat '
                                       'hierboven.',
                               'crumb': 'Pinterest',
                               'tool': True,
                               'howto': [('Kopieer de pinlink',
                                          'Het adres van de pin zelf, niet het bord of profiel.'),
                                         ('Zet pins in de lijst',
                                          'Tot 33 op de gratis site, eventueel gemengd met andere sites.'),
                                         ('Download met Auto',
                                          'Druk op “Downloaden” en bewaar de ZIP in de browser.')],
                               'sections': [['Pins, geen hele borden',
                                             'Elke pin heeft een eigen link nodig. Een bord, profiel of sectie '
                                             'wordt niet als collectie afgelopen.'],
                                            ['Beeld, carrousel of video',
                                             'Een stilstaande pin wordt een afbeelding. Een carrousel geeft een '
                                             'bestand per openbare dia. Een video-pin kan als MP4 binnenkomen.'],
                                            ['Formaatkeuze',
                                             'Laat Auto aan bij gemengde pins. Audio (MP3) is alleen zinvol bij '
                                             'een pin met een openbaar geluidsspoor.'],
                                            ['Limieten en mixen',
                                             'Gratis 33 links. YouTube of Instagram mag in dezelfde lijst; alles '
                                             'wat lukt, komt in één ZIP.'],
                                            ['Als een pin faalt',
                                             'De pin kan privé, verwijderd of onbereikbaar zijn. Zie de <a '
                                             'href="/pinterest-downloader/">Pinterest-downloader</a> en <a '
                                             'href="/troubleshooting/">problemen oplossen</a>.']],
                               'faq': [('Eén bordlink voor alles?', 'Nee. Elke pin apart.'),
                                       ('Ook video-pins?', 'Ja, in Auto.'),
                                       ('Carrousel?', 'Eén bestand per openbare dia.'),
                                       ('Andere sites ernaast?', 'Ja.')]},
        '/how-to/reddit/': {'title': 'Zo sla je meerdere Reddit-posts tegelijk op',
                            'desc': 'Openbare Reddit-video’s, afbeeldingen en galerijen, tot 33 in een ZIP. Alleen '
                                    'tekst levert geen bestand op.',
                            'h1': 'Zo sla je meerdere Reddit-posts tegelijk op',
                            'lead': 'Plak openbare Reddit-posts met video, afbeelding of galerij en sla één ZIP '
                                    'op. Een post met alleen tekst geeft geen bestand. Hetzelfde hulpmiddel staat '
                                    'hierboven.',
                            'crumb': 'Reddit',
                            'tool': True,
                            'howto': [('Kopieer de postlink met media',
                                       'Niet de startpagina van de subreddit, maar de post zelf.'),
                                      ('Maak een lijst', 'Tot 33 posts, eventueel naast andere netwerken.'),
                                      ('Laat Auto aan en download', 'Tekstposts zonder media mislukken bewust.')],
                            'sections': [['Media ja, platte tekst nee',
                                          'Video’s, afbeeldingen en galerijen worden bestanden. Alleen tekst of '
                                          'een link zonder openbaar mediabestand levert niets op.'],
                                         ['Galerijen',
                                          'Een openbare galerij geeft een bestand per openbaar beeld. De post telt '
                                          'als één link in de limiet van 33.'],
                                         ['Geen subreddit als collectie',
                                          'Een link naar een subreddit haalt niet alle posts op. Plak elke post '
                                          'apart.'],
                                         ['Wat afvalt',
                                          'Privé of afgeschermde posts die een account nodig hebben. De site logt '
                                          'niet in.'],
                                         ['Mislukte rijen',
                                          'Kijk in failures.txt. Zie de <a '
                                          'href="/reddit-downloader/">Reddit-downloader</a>.']],
                            'faq': [('Werkt een tekstpost?', 'Nee.'),
                                    ('Een hele subreddit?', 'Nee.'),
                                    ('Galerij: meerdere bestanden?', 'Ja, één per openbaar beeld.'),
                                    ('Andere sites?', 'Ja.')]},
        '/how-to/vimeo/': {'title': 'Zo sla je meerdere Vimeo-video’s tegelijk op',
                           'desc': 'Openbare Vimeo-video’s, tot 33, als MP4 of MP3 in een ZIP. Video’s met een '
                                   'wachtwoord vallen af. Andere sites kun je toevoegen.',
                           'h1': 'Zo sla je meerdere Vimeo-video’s tegelijk op',
                           'lead': 'Plak openbare Vimeo-video’s en sla ze op als MP4 of als MP3 van 192 kbps. '
                                   'Video’s met een wachtwoord vallen af. Hetzelfde hulpmiddel staat hierboven.',
                           'crumb': 'Vimeo',
                           'tool': True,
                           'howto': [('Kopieer de openbare Vimeo-link',
                                      'Alleen video’s die zonder wachtwoord zichtbaar zijn.'),
                                     ('Zet tot 33 links in de lijst', 'Andere sites mogen ernaast.'),
                                     ('Kies MP4 of MP3', 'Daarna “Downloaden” en de ZIP in de browser bewaren.')],
                           'sections': [['Geen wachtwoordveld',
                                         'De site logt niet in en vult geen wachtwoord in. Privé- of teamvideo’s '
                                         'vallen af.'],
                                        ['MP4 of MP3',
                                         'Auto of Video (MP4) bewaart het beeld. Audio (MP3) is 192 kbps van het '
                                         'openbare spoor.'],
                                        ['Limieten',
                                         'Gratis 720p en ongeveer 10 minuten. Premium kan 1080p geven als de bron '
                                         'dat heeft, en ongeveer 60 minuten.'],
                                        ['Geen kanaal-crawl',
                                         'Een kanaallink opent niet alle video’s. Plak elke video apart.'],
                                        ['Als het mislukt',
                                         'Vaak zit er een wachtwoord op of is de video privé. Zie de <a '
                                         'href="/vimeo-downloader/">Vimeo-downloader</a>.']],
                           'faq': [('Video met wachtwoord?', 'Nee.'),
                                   ('Ook MP3?', 'Ja, 192 kbps.'),
                                   ('Een heel kanaal?', 'Nee.'),
                                   ('Andere sites ernaast?', 'Ja.')]},
        '/how-to/dailymotion/': {'title': 'Zo sla je meerdere Dailymotion-video’s tegelijk op',
                                 'desc': 'Openbare Dailymotion-video’s, tot 33 in een ZIP. Zonder aanmelding vaak '
                                         'alleen 288p; Premium verzint geen scherpere bron.',
                                 'h1': 'Zo sla je meerdere Dailymotion-video’s tegelijk op',
                                 'lead': 'Plak openbare Dailymotion-video’s en sla ze op in één ZIP. Zonder '
                                         'aanmelding geeft de bron vaak alleen 288p, en Premium maakt daar geen '
                                         '1080p van. Hetzelfde hulpmiddel staat hierboven.',
                                 'crumb': 'Dailymotion',
                                 'tool': True,
                                 'howto': [('Kopieer de openbare videolink',
                                            'Een video die zonder account zichtbaar is.'),
                                           ('Maak een lijst', 'Tot 33 links, eventueel met andere netwerken.'),
                                           ('Download MP4 of MP3', 'Druk op “Downloaden” en bewaar de ZIP.')],
                                 'sections': [['Kwaliteit volgt de bron',
                                               'Zonder aanmelding is Dailymotion vaak 288p. Premium verhoogt de '
                                               'sitelimiet naar 1080p, maar verzint geen extra scherpte als de '
                                               'openbare bron 288p blijft.'],
                                              ['Alleen openbare video’s',
                                               'Privévideo’s of items die een Dailymotion-account nodig hebben, '
                                               'vallen af. De site logt niet in.'],
                                              ['MP3',
                                               'Audio (MP3) haalt 192 kbps van het openbare spoor. Het beeld wordt '
                                               'in die modus niet bewaard.'],
                                              ['Bulk in één ZIP',
                                               'Geslaagde Dailymotion-bestanden kunnen naast YouTube of andere '
                                               'sites in hetzelfde archief.'],
                                              ['Mislukte rijen',
                                               'Zie failures.txt en de <a '
                                               'href="/dailymotion-downloader/">Dailymotion-downloader</a> of <a '
                                               'href="/limits/">limieten</a>.']],
                                 'faq': [('Krijg ik 1080p met Premium?',
                                          'Alleen als de openbare bron dat al heeft. Vaak is het 288p.'),
                                         ('Ook MP3?', 'Ja.'),
                                         ('Een heel kanaal?', 'Nee. Elke video apart.'),
                                         ('Andere sites?', 'Ja.')]},
        '/how-to/imgur/': {'title': 'Zo sla je meerdere Imgur-beelden tegelijk op',
                           'desc': 'Openbare Imgur-beelden, video’s en albums, tot 33 in een ZIP. Een openbaar '
                                   'album is de uitzondering: één bestand per openbare foto.',
                           'h1': 'Zo sla je meerdere Imgur-beelden tegelijk op',
                           'lead': 'Plak openbare Imgur-beelden, video’s of albums en sla één ZIP op. Een openbaar '
                                   'album geeft één bestand per openbare afbeelding. Hetzelfde hulpmiddel staat '
                                   'hierboven.',
                           'crumb': 'Imgur',
                           'tool': True,
                           'howto': [('Kopieer de Imgur-link',
                                      'Een openbaar beeld, een video of een openbaar album.'),
                                     ('Zet de links in de lijst', 'Tot 33 links. Andere sites mogen ernaast.'),
                                     ('Download met Auto',
                                      'Bij een album komen de openbare beelden als aparte bestanden in de ZIP.')],
                           'sections': [['De album-uitzondering',
                                         'Playlists, borden, profielen en fotostreams loopt deze site niet af. Een '
                                         'openbaar Imgur-album wel: één bestand per openbare afbeelding. Verborgen '
                                         'items in het album vallen af.'],
                                        ['Losse beelden en video’s',
                                         'Een enkele openbare afbeelding wordt één bestand. Een openbare video kan '
                                         'als video binnenkomen. Laat Auto aan bij beelden.'],
                                        ['Wat de limiet telt',
                                         'Elke geplakte link telt als één item in de 33, ook als een album '
                                         'meerdere bestanden geeft.'],
                                        ['Rechten',
                                         'Niet elk Imgur-beeld is vrij herbruikbaar. Controleer de bron en de '
                                         'voorwaarden voordat je een bestand verder gebruikt.'],
                                        ['Als het mislukt',
                                         'Het album kan privé of verwijderd zijn. Zie de <a '
                                         'href="/imgur-downloader/">Imgur-downloader</a>.']],
                           'faq': [('Geeft een album meerdere bestanden?', 'Ja, één per openbare afbeelding.'),
                                   ('Verborgen albums?', 'Nee. Alleen wat zonder aanmelding openbaar is.'),
                                   ('Telt een album als één link?',
                                    'Ja, één link in de limiet, meerdere bestanden in de ZIP.'),
                                   ('Andere sites ernaast?', 'Ja.')]},
        '/how-to/flickr/': {'title': 'Zo sla je meerdere Flickr-foto’s tegelijk op',
                            'desc': 'Openbare Flickr-foto’s, tot 33 in een ZIP. Een fotostream of album opent één '
                                    'link niet. Andere sites kun je toevoegen.',
                            'h1': 'Zo sla je meerdere Flickr-foto’s tegelijk op',
                            'lead': 'Plak links van losse openbare Flickr-foto’s en sla ze op in één ZIP. Een '
                                    'fotostream, album of profiel loopt de site niet af. Hetzelfde hulpmiddel '
                                    'staat hierboven.',
                            'crumb': 'Flickr',
                            'tool': True,
                            'howto': [('Kopieer de fotopagina',
                                       'Het adres van één openbare foto, niet de fotostream.'),
                                      ('Maak een lijst van losse foto’s',
                                       'Tot 33 links, eventueel gemengd met Wikimedia of Instagram.'),
                                      ('Laat Auto aan en download',
                                       'Druk op “Downloaden” en bewaar de afbeeldingen.')],
                            'sections': [['Eén foto per link',
                                          'De site opent het huidige openbare beeldbestand van die pagina. Een '
                                          'fotostream, album of profiel wordt niet als collectie afgelopen.'],
                                         ['Alleen openbaar',
                                          'Privéfoto’s en cirkels die een Flickr-account vragen, vallen af. De '
                                          'site logt niet in.'],
                                         ['Licentie',
                                          'Veel Flickr-foto’s hebben een eigen licentie, soms met naamsvermelding '
                                          'of share-alike. Deze site lost die voorwaarden niet voor je op. Lees ze '
                                          'op de fotopagina.'],
                                         ['Bulk in één ZIP',
                                          'Geslaagde foto’s komen in hetzelfde archief als andere sites uit de '
                                          'lijst. De ZIP ontstaat in de browser.'],
                                         ['Mislukte rijen',
                                          'Zie failures.txt en de <a '
                                          'href="/flickr-downloader/">Flickr-downloader</a>.']],
                            'faq': [('Opent een album alle foto’s?', 'Nee. Elke fotopagina apart plakken.'),
                                    ('En de fotostream?', 'Die wordt niet als collectie afgelopen.'),
                                    ('Licentie geregeld?', 'Nee. Die lees je op de fotopagina.'),
                                    ('Andere sites ernaast?', 'Ja.')]},
        '/how-to/wikimedia/': {'title': 'Zo sla je meerdere Wikimedia-bestanden tegelijk op',
                               'desc': 'Huidige openbare bestanden van Wikimedia Commons of Wikipedia, tot 33 in '
                                       'een ZIP. Oude versies, artikelen en categorieën vallen af.',
                               'h1': 'Zo sla je meerdere Wikimedia-bestanden tegelijk op',
                               'lead': 'Plak links van huidige bestandspagina’s op Commons of Wikipedia en sla een '
                                       'ZIP op. Oude versies, artikelen en hele categorieën worden niet opgehaald. '
                                       'Hetzelfde hulpmiddel staat hierboven.',
                               'crumb': 'Wikimedia',
                               'tool': True,
                               'howto': [('Kopieer de huidige bestandslink',
                                          'De bestandspagina op Commons of Wikipedia, niet een categorie of '
                                          'artikel.'),
                                         ('Zet tot 33 bestandslinks in de lijst', 'Laat Auto staan.'),
                                         ('Download de ZIP',
                                          'Van elke link komt het huidige bestand in het archief.')],
                               'sections': [['Alleen het huidige bestand',
                                             'We bewaren wat de bestandspagina zonder aanmelding toont. Oude '
                                             'revisies komen niet mee. Een artikel- of categorielink opent niet de '
                                             'hele inhoud.'],
                                            ['Afbeeldingen en video’s',
                                             'De meeste Commons-bestanden zijn afbeeldingen. Als het een video is, '
                                             'kan Auto een videobestand bewaren.'],
                                            ['Meerdere bestanden, één ZIP',
                                             '33 items zijn één taak. Andere sites kun je aan dezelfde lijst '
                                             'toevoegen.'],
                                            ['Licentie en vermelding',
                                             'Veel bestanden hebben een vrije licentie, maar vaak met '
                                             'naamsvermelding, share-alike of andere eisen. Deze site regelt de '
                                             'licentie niet voor je. Lees die op de bestandspagina voordat je het '
                                             'bestand gebruikt.'],
                                            ['Als de rij mislukt',
                                             'Het kan een artikellink, een categorie of een verwijderd bestand '
                                             'zijn. Zie de <a '
                                             'href="/wikimedia-downloader/">Wikimedia-downloader</a>, <a '
                                             'href="/supported-sites/">ondersteunde sites</a> en <a '
                                             'href="/troubleshooting/">problemen oplossen</a>.'],
                                            ['Rechten',
                                             'Ook een vrije licentie heeft voorwaarden. Lees ze voordat je het '
                                             'bestand gebruikt.']],
                               'faq': [('Geeft een categorie alle bestanden?', 'Nee. Elke bestandspagina apart.'),
                                       ('Een oude versie?', 'Nee. Alleen het huidige bestand.'),
                                       ('Een artikellink?', 'De artikeltekst loopt de site niet af.'),
                                       ('Andere sites?', 'Ja. Laat Auto aan, één ZIP.')]}}}
