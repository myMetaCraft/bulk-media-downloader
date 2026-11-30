"""Guide translations for the eight wave-1 locales.

Pages: troubleshooting, limits, FAQ, bulk-download guide, supported sites,
and compare-downloaders. Facts match the English originals: no Stories or
Highlights, no login, mixed-network batches, one ZIP, ads currently off.
"""

GUIDES = {'es': {'/troubleshooting/': {'title': 'Solucionar errores de descarga en lote',
                              'desc': 'Qué hacer si falla un enlace: posts privados, límites de duración, '
                                      'bloqueos, filas fallidas y el ZIP. Explicado para este sitio.',
                              'h1': 'Solucionar errores de descarga en lote',
                              'lead': 'Si un enlace de la lista falla, los demás deberían terminarse igual. El '
                                      'motivo aparece en esa fila y en failures.txt dentro del ZIP. Esta página '
                                      'recoge los mensajes que este sitio muestra de verdad.',
                              'crumb': 'Errores de descarga',
                              'tool': True,
                              'howto': [('Pegue los enlaces públicos',
                                         'Añada o pegue las direcciones que fallaron, o una lista nueva, hasta 33 '
                                         'en la página gratuita.'),
                                        ('Descargue de nuevo',
                                         'Pulse Descargar y no cierre la pestaña. Si ya tiene la mayoría de los '
                                         'archivos, reintente solo las filas fallidas.'),
                                        ('Lea la fila y failures.txt',
                                         'El motivo está en esa fila y en failures.txt dentro del ZIP.')],
                              'sections': [['Lea la fila, no solo el ZIP',
                                            'Cada enlace tiene su propio estado. Una fila fallida no cancela el '
                                            'lote. Cuando el ZIP está listo, failures.txt lista las direcciones '
                                            'que no funcionaron. Reintente solo esos enlaces, o espere si el sitio '
                                            'está limitando las descargas.'],
                                           ['Publicaciones privadas, con inicio de sesión o con restricción de '
                                            'edad',
                                            'Este sitio nunca inicia sesión en YouTube, Instagram, TikTok ni en '
                                            'las demás redes. Si una publicación es privada, solo para amigos, '
                                            'solo para miembros o se muestra tras iniciar sesión, no se puede '
                                            'guardar. Los vídeos de YouTube con restricción de edad que piden una '
                                            'cuenta de Google se omiten por la misma razón. Las Stories y los '
                                            'Highlights no están admitidos. Use un enlace público que se abra en '
                                            'una ventana privada del navegador, sin cuenta.'],
                                           ['Duración, calidad y límite por hora',
                                            'En la página gratuita se rechaza un vídeo de más de unos 10 minutos, '
                                            'y la calidad llega hasta 720p (720×1280 en un Short vertical). Un '
                                            'lote se detiene en 33 enlaces. Desde una misma dirección puede '
                                            'iniciar unos 120 enlaces por hora. Premium permite unos 60 minutos, '
                                            '1080p y 100 enlaces a la vez, con 500 enlaces cada mes natural (UTC) '
                                            'en la cuenta con sesión iniciada. Tras ese tope mensual puede seguir '
                                            'descargando, con los límites gratuitos, hasta que el mes se '
                                            'reinicie.'],
                                           ['«El sitio está limitando las descargas ahora mismo»',
                                            'Instagram, y a veces otras redes, ralentizan o bloquean direcciones '
                                            'de centros de datos. Espere unos minutos y reintente solo las filas '
                                            'fallidas. No reenvíe toda la lista una y otra vez: también alcanzará '
                                            'el tope horario.'],
                                           ['«No se encontró nada para descargar en esta publicación»',
                                            'Puede que el post no tenga un archivo público, que el sitio haya '
                                            'cambiado la página, o que haya habido un fallo breve en YouTube. '
                                            'Reintente ese único enlace. Si sigue fallando, el archivo no está '
                                            'disponible para un visitante sin sesión.'],
                                           ['El ZIP no aparece',
                                            'Mantenga la pestaña abierta hasta que el navegador guarde el archivo. '
                                            'En un ordenador suele ir a Descargas. En iPhone, mire en Archivos. Si '
                                            'no se pudo crear el ZIP, la página lo indica; pulse Descargar otra '
                                            'vez. Los archivos que el servidor tuvo que guardar se borran '
                                            'aproximadamente una hora después de que el ZIP esté listo, así que '
                                            'guárdelo antes.',
                                            'Más detalle: <a href="/limits/">límites</a>, <a '
                                            'href="/how-to/youtube/">YouTube</a>, <a '
                                            'href="/how-to/instagram/">Instagram</a>, <a '
                                            'href="/how-to/tiktok/">TikTok</a>, <a href="/faq/">preguntas '
                                            'frecuentes</a>.']],
                              'faq': [('¿Por qué solo fallaron algunos enlaces?',
                                       'Cada enlace se trata por separado. Los posts privados, demasiado largos o '
                                       'bloqueados fallan; el resto entra en el ZIP.'),
                                      ('¿Puedo descargar Stories de Instagram?',
                                       'No. El sitio no inicia sesión, así que las Stories y los Highlights se '
                                       'omiten.'),
                                      ('Dailymotion se ve en baja calidad',
                                       'Sin iniciar sesión en Dailymotion, el archivo público suele ser de 288p. '
                                       'Es un límite de esa red, no un interruptor que falte en Premium.'),
                                      ('¿A quién pido un reembolso?',
                                       'Consulte la <a href="/refund/">política de reembolso</a>. El procesador de '
                                       'pagos del recibo gestiona los reembolsos.')]},
        '/limits/': {'title': 'Límites gratis y Premium de este sitio',
                     'desc': 'Límites reales: 33 o 100 enlaces, 720p o 1080p, 10 o 60 minutos, 120 enlaces por '
                             'hora y 500 al mes en la cuenta con sesión.',
                     'h1': 'Límites de descarga en este sitio',
                     'lead': 'Estos son los límites que el servidor aplica de verdad. Valen para todas las redes '
                             'admitidas, también en una lista mezclada.',
                     'crumb': 'Límites',
                     'tool': True,
                     'howto': [('Pegue los enlaces',
                                'Añada hasta 33 enlaces públicos en la página gratuita, o 100 con Premium.'),
                               ('Revise los límites',
                                'Un vídeo demasiado largo o pesado se rechaza; el resto de filas sigue.'),
                               ('Descargue un ZIP', 'Pulse Descargar y no cierre la pestaña.')],
                     'sections': [['Gratis, sin cuenta',
                                   '<ul><li>Hasta 33 enlaces en un lote.</li><li>Vídeo hasta 720p. En un vídeo '
                                   'vertical, como un Short de YouTube, eso son hasta 720×1280 (el tope es el lado '
                                   'más corto).</li><li>Unos 10 minutos por vídeo (600 segundos).</li><li>Unos 120 '
                                   'enlaces por hora desde una dirección.</li><li>Las fotos y las diapositivas de '
                                   'un carrusel se guardan como imágenes en modo Auto.</li><li>No hay inicio de '
                                   'sesión en Instagram, YouTube ni en las otras redes, así que las publicaciones '
                                   'privadas y las Stories se omiten.</li></ul>'],
                                  ['Premium',
                                   'Premium cuesta 28 $ al mes o 120 $ al año. Permite 100 enlaces a la vez, vídeo '
                                   'hasta 1080p y unos 60 minutos (3600 segundos) por vídeo. Su lote se ejecuta '
                                   'antes que los lotes gratuitos. El plan mensual y el anual incluyen 500 enlaces '
                                   'cada mes natural, contados en UTC en la cuenta con sesión iniciada. Tras ese '
                                   'tope, las descargas siguen con los límites gratuitos hasta que el mes se '
                                   'reinicie. Los anuncios están ahora apagados para todos los visitantes, también '
                                   'en la página gratuita.'],
                                  ['Lo que no es un límite del plan',
                                   'Una red puede seguir rechazando una petición pública: un rate limit de '
                                   'Instagram, un post borrado, un bloqueo por región o un archivo de Dailymotion '
                                   'que, sin iniciar sesión, es solo 288p. Premium no sube esas barreras. Los '
                                   'vídeos de YouTube con restricción de edad que piden una cuenta de Google '
                                   'siguen sin estar disponibles en ambos planes.',
                                   'Vea <a href="/pricing/">precios</a>, <a href="/troubleshooting/">errores de '
                                   'descarga</a> y las <a href="/faq/">preguntas frecuentes</a>.']],
                     'faq': [('¿Los 500 enlaces al mes valen si no he iniciado sesión?',
                              'El tope de 500 se cuenta en la cuenta con sesión. Un visitante sin sesión está '
                              'limitado por el lote de 33 y por el tope de unos 120 enlaces por hora.'),
                             ('¿Basta 720p para los Shorts?',
                              'Un Short es vertical. Hasta 720p en este sitio significa hasta 720×1280 en la '
                              'página gratuita, no un cuadrado a 360p.'),
                             ('¿Premium abre publicaciones privadas?',
                              'No. Ningún plan inicia sesión en las redes sociales.')]},
        '/faq/': {'title': 'Preguntas frecuentes | Bulk Media Downloader',
                  'desc': 'Respuestas sobre sitios compatibles, límites gratis, Premium a 28 $ al mes o 120 $ al '
                          'año, y el tope de 500 enlaces al mes.',
                  'h1': 'Preguntas frecuentes',
                  'lead': 'Respuestas cortas sobre el descargador en lote. El recuadro de abajo es el mismo de la '
                          'página de inicio: añada hasta 33 enlaces públicos y guarde un ZIP.',
                  'crumb': 'Preguntas frecuentes',
                  'tool': True,
                  'howto': [('Pegue los enlaces',
                             'Añada enlaces públicos de YouTube, Instagram, TikTok u otras redes admitidas, hasta '
                             '33 en la página gratuita.'),
                            ('Elija un formato', 'Deje Auto en una lista mezclada, o elija MP4 o MP3.'),
                            ('Descargue un ZIP',
                             'Pulse Descargar y no cierre la pestaña hasta que el navegador guarde el ZIP.')],
                  'sections': [['Guías por red',
                                '<ul><li><a href="/how-to/youtube/">Cómo descargar muchos vídeos de YouTube a la '
                                'vez</a></li><li><a href="/how-to/instagram/">Cómo descargar muchos vídeos y fotos '
                                'de Instagram a la vez</a></li><li><a href="/how-to/tiktok/">Cómo descargar muchos '
                                'vídeos de TikTok a la vez</a></li><li><a href="/how-to/facebook/">Cómo descargar '
                                'muchos vídeos de Facebook a la vez</a></li><li><a href="/how-to/x/">Cómo '
                                'descargar muchos vídeos de X a la vez</a></li><li><a '
                                'href="/how-to/pinterest/">Cómo descargar muchos pines de Pinterest a la '
                                'vez</a></li><li><a href="/how-to/reddit/">Cómo descargar muchos vídeos de Reddit '
                                'a la vez</a></li><li><a href="/how-to/vimeo/">Cómo descargar muchos vídeos de '
                                'Vimeo a la vez</a></li><li><a href="/how-to/dailymotion/">Cómo descargar muchos '
                                'vídeos de Dailymotion a la vez</a></li><li><a href="/how-to/imgur/">Cómo '
                                'descargar muchos archivos de Imgur a la vez</a></li><li><a '
                                'href="/how-to/flickr/">Cómo descargar muchas fotos de Flickr a la '
                                'vez</a></li><li><a href="/how-to/wikimedia/">Cómo descargar muchos archivos de '
                                'Wikimedia a la vez</a></li></ul>',
                                'Los precios y el recuento mensual de enlaces también están en la <a '
                                'href="/pricing/">página de precios</a>.']],
                  'faq': [('¿Qué hace Bulk Media Downloader?',
                           'Es un sitio que descarga una lista de enlaces públicos como un ZIP en su navegador. '
                           'Pegue los enlaces, pulse Descargar y guarde los archivos que funcionaron.'),
                          ('¿Qué sitios puedo usar?',
                           'YouTube, Instagram, TikTok, Facebook, X, Pinterest, Reddit, Vimeo, Dailymotion, '
                           'Wikimedia, Imgur y Flickr. También se aceptan otros enlaces públicos cuando el '
                           'descargador puede leerlos.'),
                          ('¿Es gratis?',
                           'Sí. La página gratuita permite 33 enlaces a la vez, vídeo hasta 720p y unos 10 minutos '
                           'por vídeo. Las fotos se guardan como imágenes cuando el sitio las ofrece.'),
                          ('¿Cuánto cuesta Premium?',
                           'Premium cuesta 28 $ al mes o 120 $ al año. Doce meses a 28 $ serían 336 $, así que el '
                           'plan anual es 120 $.'),
                          ('¿Cuántos enlaces incluye Premium?',
                           'Tanto el plan mensual como el anual incluyen 500 enlaces cada mes natural, contados en '
                           'UTC en la cuenta con sesión iniciada.'),
                          ('¿Qué ocurre después de 500 enlaces?',
                           'Las descargas siguen. Hasta que el mes se reinicie, el lote usa los límites gratuitos '
                           '(33 enlaces a la vez, 720p, unos 10 minutos). Los anuncios están ahora apagados para '
                           'todos los visitantes.'),
                          ('¿Tengo que instalar algo?',
                           'No. Abra el descargador en el navegador del teléfono o del ordenador.'),
                          ('¿Puedo descargar publicaciones privadas?',
                           'No. El sitio no inicia sesión. Las Stories y los posts que solo aparecen tras iniciar '
                           'sesión se omiten.'),
                          ('¿Qué estoy autorizado a descargar?',
                           'Solo el contenido que ha creado o que tiene derecho a guardar. Usted responde de lo '
                           'que descarga.'),
                          ('¿Dónde se guarda el ZIP?',
                           'Lo guarda su navegador, casi siempre en Descargas. En un iPhone se abre desde '
                           'Archivos.')]},
        '/bulk-download-guide/': {'title': 'Cómo descargar muchos vídeos a la vez',
                                  'desc': 'Cómo descargar muchos vídeos a la vez de YouTube, Instagram, TikTok y '
                                          'más: hasta 33 enlaces, varias redes y un solo ZIP.',
                                  'h1': 'Cómo descargar muchos vídeos a la vez',
                                  'lead': 'Este sitio es un descargador en lote para varias redes sociales, no una '
                                          'herramienta de un solo enlace ni una página solo de TikTok. Pegue hasta '
                                          '33 enlaces públicos, mezcle las redes y guarde un ZIP.',
                                  'crumb': 'Guía de descarga en lote',
                                  'tool': True,
                                  'howto': [('Copie enlaces públicos',
                                             'Use Compartir y Copiar enlace, o la barra de direcciones, en cada '
                                             'sitio.'),
                                            ('Monte la lista',
                                             'Añada hasta 33 enlaces, de una red o de varias, en cualquier orden.'),
                                            ('Descargue un ZIP',
                                             'Pulse Descargar. Los archivos correctos y failures.txt van en un '
                                             'solo ZIP.')],
                                  'sections': [['Por qué una lista gana a un enlace cada vez',
                                                'La mayoría de los descargadores, incluidos sitios conocidos solo '
                                                'de TikTok, toman una sola dirección y le dan un solo archivo. Si '
                                                'tiene veinte Reels, veinte TikToks y unos vídeos de YouTube, '
                                                'repetiría los mismos pasos decenas de veces. Aquí el trabajo es '
                                                'la lista: añada cada enlace, o pegue un bloque en un campo, y '
                                                'pulse Descargar una vez.'],
                                               ['Mezcle redes en el mismo ZIP',
                                                'Un lote puede incluir YouTube (vídeos y Shorts), Instagram '
                                                '(Reels, vídeos, fotos y carruseles), TikTok (vídeos y pases de '
                                                'fotos), Facebook, X, Pinterest, Reddit, Vimeo, Dailymotion, '
                                                'Wikimedia, Imgur y Flickr. Auto deja los vídeos en MP4 y las '
                                                'fotos como imágenes. Llega un ZIP a su navegador; las direcciones '
                                                'fallidas se listan en failures.txt.'],
                                               ['Pasos',
                                                '<ol><li>En cada sitio, abra la publicación pública y copie el '
                                                'enlace (Compartir y luego Copiar enlace, o la barra de '
                                                'direcciones).</li><li>Pegue el primer enlace. Pulse Añadir enlace '
                                                'para el siguiente, o pegue varios a la vez para que se separen en '
                                                'filas. La página gratuita admite 33 filas.</li><li>Deje Auto '
                                                'salvo que quiera solo MP4 o solo MP3.</li><li>Pulse Descargar y '
                                                'no cierre la pestaña hasta que el navegador guarde el '
                                                'ZIP.</li></ol>'],
                                               ['Límites que conviene tener en cuenta',
                                                'Gratis: 720p, unos 10 minutos por vídeo, 33 enlaces, unos 120 '
                                                'enlaces por hora desde una dirección. Premium (28 $ al mes o 120 '
                                                '$ al año): 1080p, unos 60 minutos, 100 enlaces a la vez, 500 '
                                                'enlaces cada mes natural en la cuenta con sesión. Las '
                                                'publicaciones privadas, las Stories y los vídeos que exigen '
                                                'inicio de sesión se omiten en ambos planes.',
                                                'Guías por sitio: <a href="/how-to/youtube/">YouTube</a>, <a '
                                                'href="/how-to/instagram/">Instagram</a>, <a '
                                                'href="/how-to/tiktok/">TikTok</a>, <a '
                                                'href="/how-to/facebook/">Facebook</a>, <a '
                                                'href="/how-to/x/">X</a>. También <a '
                                                'href="/supported-sites/">sitios compatibles</a> y <a '
                                                'href="/compare-downloaders/">cómo se compara con las herramientas '
                                                'de un solo enlace</a>.']],
                                  'faq': [('¿Puedo mezclar Instagram y YouTube en un mismo trabajo?',
                                           'Sí. Esa es la diferencia principal frente a un descargador de una sola '
                                           'red o de un solo enlace.'),
                                          ('¿Qué hay en el ZIP?',
                                           'Los archivos que funcionaron, con un nombre para distinguirlos, y '
                                           'failures.txt para las filas que no.'),
                                          ('¿Necesito una extensión?',
                                           'No. El recuadro de esta página es el descargador.')]},
        '/supported-sites/': {'title': 'Sitios compatibles para descarga en lote',
                              'desc': 'Sitios de este descargador: YouTube, Instagram, TikTok, Facebook, X, '
                                      'Pinterest, Reddit, Vimeo, Dailymotion, Wikimedia, Imgur y Flickr.',
                              'h1': 'Sitios compatibles para la descarga en lote',
                              'lead': 'Cada sitio de abajo puede compartir una misma lista, hasta 33 enlaces en la '
                                      'página gratuita, y terminar en un ZIP. Esto es un descargador en lote para '
                                      'varias redes, no una página solo de TikTok.',
                              'crumb': 'Sitios compatibles',
                              'tool': True,
                              'howto': [('Copie un enlace público',
                                         'Use un enlace de cualquier sitio de la lista de esta página.'),
                                        ('Pegue hasta 33 enlaces', 'Puede mezclar redes en un mismo lote.'),
                                        ('Descargue un ZIP', 'Pulse Descargar en el recuadro de arriba.')],
                              'sections': [['Redes de vídeo y foto',
                                            '<ul><li><a href="/youtube-downloader/">YouTube</a> — vídeos y Shorts '
                                            'públicos en MP4, o MP3. Un enlace de lista de reproducción guarda ese '
                                            'vídeo, no toda la lista. Se omiten los vídeos con restricción de edad '
                                            'que piden iniciar sesión.</li><li><a '
                                            'href="/instagram-downloader/">Instagram</a> — Reels, vídeos, fotos y '
                                            'diapositivas de carrusel públicos. No Stories, Highlights ni cuentas '
                                            'privadas.</li><li><a href="/tiktok-downloader/">TikTok</a> — vídeos '
                                            'públicos, casi siempre sin marca de agua cuando TikTok sirve ese '
                                            'archivo, y pases de fotos. No Stories.</li><li><a '
                                            'href="/facebook-downloader/">Facebook</a> — vídeos públicos (un solo '
                                            'archivo, HD si existe) y fotos públicas.</li><li><a '
                                            'href="/twitter-downloader/">X (Twitter)</a> — vídeos e imágenes '
                                            'públicos.</li><li><a href="/pinterest-downloader/">Pinterest</a> — '
                                            'pines públicos: imagen, diapositivas de carrusel o vídeo.</li><li><a '
                                            'href="/reddit-downloader/">Reddit</a> — vídeos, imágenes y galerías '
                                            'públicos, sin iniciar sesión en Reddit.</li><li><a '
                                            'href="/vimeo-downloader/">Vimeo</a> — vídeos públicos en MP4 o MP3. '
                                            'Se omiten los vídeos de Vimeo que exigen inicio de sesión.</li><li><a '
                                            'href="/dailymotion-downloader/">Dailymotion</a> — vídeos públicos. '
                                            'Sin iniciar sesión en Dailymotion, el archivo público suele ser solo '
                                            '288p.</li></ul>'],
                                           ['Bibliotecas de imágenes',
                                            '<ul><li><a href="/wikimedia-downloader/">Wikimedia</a> — el archivo '
                                            'actual de una página de archivo pública de Commons o Wikipedia, no '
                                            'revisiones antiguas.</li><li><a href="/imgur-downloader/">Imgur</a> — '
                                            'imágenes, álbumes y vídeos públicos.</li><li><a '
                                            'href="/flickr-downloader/">Flickr</a> — fotos públicas, también con '
                                            'enlaces cortos flic.kr.</li></ul>'],
                                           ['Lo que ningún plan puede añadir',
                                            'El sitio no inicia sesión, así que las publicaciones privadas, los '
                                            'vídeos solo para miembros y las Stories quedan fuera de alcance. '
                                            'Otros enlaces públicos pueden funcionar si el descargador puede '
                                            'leerlos, pero la lista de arriba es lo que probamos y documentamos. '
                                            'Descargue solo lo que tiene derecho a guardar.',
                                            '<a href="/bulk-download-guide/">Guía de descarga en lote</a> · <a '
                                            'href="/limits/">límites</a> · <a href="/how-to/youtube/">guías por '
                                            'sitio</a>']],
                              'faq': [('¿Puedo mezclar las doce redes en una lista?',
                                       'Sí. Hasta 33 enlaces en la página gratuita, de cualquier mezcla de sitios '
                                       'documentados, en un ZIP.'),
                                      ('¿Un enlace de lista, tablero o perfil descarga todo?',
                                       'No. Solo se guarda el archivo de esa dirección. Copie cada publicación o '
                                       'archivo que quiera.'),
                                      ('¿Están admitidas las Stories?',
                                       'No. El sitio no inicia sesión, así que las Stories, los Highlights y los '
                                       'posts privados se omiten.')]},
        '/compare-downloaders/': {'title': 'Descarga en lote frente a un solo enlace',
                                  'desc': 'En qué se diferencia este descargador de varias redes de las '
                                          'herramientas de un solo enlace o solo TikTok: 33 enlaces, redes '
                                          'mezcladas y un ZIP.',
                                  'h1': 'En lote y en varias redes, frente a un enlace cada vez',
                                  'lead': 'Muchos descargadores conocidos toman un solo enlace de una sola red. '
                                          'Este sitio está hecho para una lista: hasta 33 enlaces públicos, de '
                                          'varias redes sociales, guardados en un ZIP.',
                                  'crumb': 'Comparar descargadores',
                                  'tool': True,
                                  'howto': [('Pegue una lista, no un solo enlace',
                                             'Añada enlaces públicos de una o más redes admitidas, hasta 33 en la '
                                             'página gratuita.'),
                                            ('Descargue un ZIP',
                                             'Pulse Descargar. Las redes mezcladas siguen yendo a un solo '
                                             'archivo.')],
                                  'sections': [['Para qué sirve este sitio',
                                                'Si suele guardar muchos vídeos o fotos públicos —una carpeta de '
                                                'Reels, una mezcla de TikToks y clips de YouTube, un conjunto de '
                                                'archivos de Reddit o Flickr—, una herramienta de un solo enlace '
                                                'le hace repetir los mismos pasos de pegar y esperar en cada '
                                                'dirección. Aquí monta la lista una vez. Se admiten redes '
                                                'mezcladas. Las filas fallidas se informan; el resto termina '
                                                'igual.'],
                                               ['Lo que un sitio solo de TikTok hace bien',
                                                'Un descargador solo de TikTok puede ser una buena opción cuando '
                                                'tiene exactamente una dirección de TikTok y solo le importa esa '
                                                'red. Este sitio también guarda vídeos públicos de TikTok (y puede '
                                                'tomar muchos a la vez), pero no se limita a TikTok. Si necesita '
                                                'Instagram, YouTube, Facebook, X o una mezcla en el mismo trabajo, '
                                                'una página solo de TikTok no hará ese trabajo.'],
                                               ['Límites con franqueza',
                                                'Este sitio no inicia sesión, así que no puede guardar '
                                                'publicaciones privadas, Stories ni vídeos de YouTube con '
                                                'restricción de edad que piden una cuenta de Google. Algunos '
                                                'sitios de un solo enlace pueden parecer capaces de abrir un post '
                                                'protegido si usan cuentas propias; aquí no lo hacemos. '
                                                'Dailymotion suele ofrecer solo 288p sin iniciar sesión. La '
                                                'calidad gratuita se detiene en 720p y unos 10 minutos. Esas '
                                                'restricciones están documentadas en <a '
                                                'href="/limits/">límites</a> y en <a '
                                                'href="/troubleshooting/">errores de descarga</a>.'],
                                               ['Anuncios y extensiones',
                                                'Los anuncios están ahora apagados en todas las páginas. No hay '
                                                'redirección al cargar ni un intersticial a pantalla completa. No '
                                                'instala ninguna extensión del navegador. El ZIP se crea en su '
                                                'navegador.',
                                                'Abra el <a href="/">descargador en lote</a>, lea la <a '
                                                'href="/bulk-download-guide/">guía</a> o vaya a una página de red '
                                                'como <a href="/tiktok-downloader/">TikTok</a>, <a '
                                                'href="/instagram-downloader/">Instagram</a> o <a '
                                                'href="/youtube-downloader/">YouTube</a>.']],
                                  'faq': [('¿Esto es solo para TikTok?',
                                           'No. TikTok es una de las doce redes documentadas, y puede mezclarlas '
                                           'en un mismo lote.'),
                                          ('¿Cuántos enlaces puedo pegar?',
                                           '33 en la página gratuita, 100 con Premium, en un ZIP.'),
                                          ('¿Afirman ser más rápidos que cualquier otro sitio?',
                                           'No. La velocidad depende de la red de origen y del archivo. La '
                                           'diferencia que documentamos es la lista: muchos enlaces, varias redes, '
                                           'un ZIP.')]}},
 'pt': {'/troubleshooting/': {'title': 'Corrigir erros de download em lote',
                              'desc': 'O que fazer quando um link falha: posts privados, limites de duração, '
                                      'bloqueios, linhas com erro e o ZIP. Explicado para este site.',
                              'h1': 'Corrigir erros de download em lote',
                              'lead': 'Quando um link da lista falha, os outros ainda devem terminar. O motivo '
                                      'aparece nessa linha e no failures.txt dentro do ZIP. Esta página lista as '
                                      'mensagens que este site realmente mostra.',
                              'crumb': 'Erros de download',
                              'tool': True,
                              'howto': [('Cole os links públicos',
                                         'Adicione ou cole os endereços que falharam, ou uma lista nova, até 33 na '
                                         'página gratuita.'),
                                        ('Baixe de novo',
                                         'Toque em Baixar e mantenha a aba aberta. Se você já tem a maioria dos '
                                         'arquivos, tente de novo só as linhas que falharam.'),
                                        ('Leia a linha e o failures.txt',
                                         'O motivo está nessa linha e no failures.txt dentro do ZIP.')],
                              'sections': [['Leia a linha, não só o ZIP',
                                            'Cada link tem o próprio status. Uma linha com erro não cancela o '
                                            'lote. Quando o ZIP fica pronto, o failures.txt lista os endereços que '
                                            'não funcionaram. Tente de novo só esses links, ou espere se o site '
                                            'estiver limitando as transferências.'],
                                           ['Posts privados, com login ou com restrição de idade',
                                            'Este site nunca entra no YouTube, no Instagram, no TikTok nem nas '
                                            'outras redes. Se um post é privado, só para amigos, só para membros '
                                            'ou aparece depois do login, ele não pode ser salvo. Vídeos do YouTube '
                                            'com restrição de idade que pedem uma conta Google são pulados pelo '
                                            'mesmo motivo. Stories e Highlights não são suportados. Use um link '
                                            'público que abra numa janela anônima, sem conta.'],
                                           ['Duração, qualidade e limite por hora',
                                            'Na página gratuita, um vídeo com mais de cerca de 10 minutos é '
                                            'recusado, e a qualidade vai até 720p (720×1280 num Short vertical). '
                                            'Um lote para em 33 links. De um mesmo endereço você pode iniciar '
                                            'cerca de 120 links por hora. O Premium permite cerca de 60 minutos, '
                                            '1080p e 100 links de uma vez, com 500 links em cada mês civil (UTC) '
                                            'na conta com login. Depois desse teto mensal você ainda pode baixar, '
                                            'nos limites gratuitos, até o mês reiniciar.'],
                                           ['“O site está limitando os downloads agora”',
                                            'O Instagram, e às vezes outros sites, atrasam ou bloqueiam endereços '
                                            'de data center. Espere alguns minutos e tente de novo só as linhas '
                                            'que falharam. Não reenvie a lista inteira várias vezes, ou você '
                                            'também bate no teto por hora.'],
                                           ['“Nada para baixar foi encontrado neste post”',
                                            'O post pode não ter um arquivo público, o site pode ter mudado a '
                                            'página, ou pode ter ocorrido um erro curto no YouTube. Tente de novo '
                                            'só esse link. Se continuar falhando, o arquivo não está disponível '
                                            'para um visitante sem login.'],
                                           ['O ZIP não aparece',
                                            'Mantenha a aba aberta até o navegador salvar o arquivo. No computador '
                                            'ele costuma ir para Downloads. No iPhone, olhe em Arquivos. Se o ZIP '
                                            'não puder ser montado, a página avisa; toque em Baixar outra vez. Os '
                                            'arquivos que o servidor precisou guardar são apagados cerca de uma '
                                            'hora depois de o ZIP ficar pronto, então salve-o antes disso.',
                                            'Mais detalhes: <a href="/limits/">limites</a>, <a '
                                            'href="/how-to/youtube/">YouTube</a>, <a '
                                            'href="/how-to/instagram/">Instagram</a>, <a '
                                            'href="/how-to/tiktok/">TikTok</a>, <a href="/faq/">perguntas '
                                            'frequentes</a>.']],
                              'faq': [('Por que só alguns links falharam?',
                                       'Cada link é tratado sozinho. Posts privados, longos demais ou bloqueados '
                                       'falham; o resto ainda entra no ZIP.'),
                                      ('Posso baixar Stories do Instagram?',
                                       'Não. O site não faz login, então Stories e Highlights são pulados.'),
                                      ('O Dailymotion parece ter qualidade baixa',
                                       'Sem login no Dailymotion, o arquivo público costuma ser 288p. Isso é um '
                                       'limite da rede, não um ajuste que falte no Premium.'),
                                      ('A quem peço um reembolso?',
                                       'Veja a <a href="/refund/">política de reembolso</a>. O processador de '
                                       'pagamento do recibo trata dos reembolsos.')]},
        '/limits/': {'title': 'Limites grátis e Premium deste site',
                     'desc': 'Limites reais: 33 ou 100 links, 720p ou 1080p, 10 ou 60 minutos, 120 links por hora '
                             'e 500 por mês na conta com login.',
                     'h1': 'Limites de download neste site',
                     'lead': 'Estes são os limites que o servidor realmente aplica. Valem para todas as redes '
                             'suportadas, inclusive numa lista misturada.',
                     'crumb': 'Limites',
                     'tool': True,
                     'howto': [('Cole os links',
                                'Adicione até 33 links públicos na página gratuita, ou 100 com Premium.'),
                               ('Confira os limites',
                                'Um vídeo longo ou pesado demais é recusado; as outras linhas continuam.'),
                               ('Baixe um ZIP', 'Toque em Baixar e mantenha a aba aberta.')],
                     'sections': [['Grátis, sem conta',
                                   '<ul><li>Até 33 links num lote.</li><li>Vídeo até 720p. Num vídeo vertical, '
                                   'como um Short do YouTube, isso significa até 720×1280 (o teto é o lado mais '
                                   'curto).</li><li>Cerca de 10 minutos por vídeo (600 segundos).</li><li>Cerca de '
                                   '120 links por hora a partir de um endereço.</li><li>Fotos e slides de '
                                   'carrossel são salvos como imagens no modo Auto.</li><li>Não há login no '
                                   'Instagram, no YouTube nem nas outras redes, então posts privados e Stories são '
                                   'pulados.</li></ul>'],
                                  ['Premium',
                                   'O Premium custa US$ 28 por mês ou US$ 120 por ano. Permite 100 links de uma '
                                   'vez, vídeo até 1080p e cerca de 60 minutos (3600 segundos) por vídeo. Seu lote '
                                   'roda na frente dos lotes gratuitos. Os planos mensal e anual incluem 500 links '
                                   'em cada mês civil, contados em UTC na conta com login. Depois desse teto, os '
                                   'downloads continuam nos limites gratuitos até o mês reiniciar. Os anúncios '
                                   'estão desligados no momento para todos os visitantes, inclusive na página '
                                   'gratuita.'],
                                  ['O que não é limite do plano',
                                   'Um site ainda pode recusar um pedido público: limite de taxa do Instagram, um '
                                   'post apagado, um bloqueio por região ou um arquivo do Dailymotion que, sem '
                                   'login, é só 288p. O Premium não sobe essas barreiras. Vídeos do YouTube com '
                                   'restrição de idade que pedem login no Google continuam indisponíveis nos dois '
                                   'planos.',
                                   'Veja <a href="/pricing/">preços</a>, <a href="/troubleshooting/">erros de '
                                   'download</a> e as <a href="/faq/">perguntas frequentes</a>.']],
                     'faq': [('Os 500 links mensais valem se eu não estiver com login?',
                              'O teto de 500 é contado na conta com login. Um visitante sem login fica limitado '
                              'pelo lote de 33 e pelo teto de cerca de 120 links por hora.'),
                             ('720p chega para Shorts?',
                              'Um Short é vertical. Até 720p neste site significa até 720×1280 na página gratuita, '
                              'não um quadrado em 360p.'),
                             ('O Premium libera posts privados?',
                              'Não. Nenhum dos planos entra nas redes sociais.')]},
        '/faq/': {'title': 'Perguntas frequentes | Bulk Media Downloader',
                  'desc': 'Respostas sobre sites suportados, limites grátis, Premium a US$ 28 por mês ou US$ 120 '
                          'por ano, e o teto de 500 links por mês.',
                  'h1': 'Perguntas frequentes',
                  'lead': 'Respostas curtas sobre o downloader em lote. A caixa abaixo é a mesma da página '
                          'inicial: adicione até 33 links públicos e salve um ZIP.',
                  'crumb': 'Perguntas frequentes',
                  'tool': True,
                  'howto': [('Cole os links',
                             'Adicione links públicos do YouTube, Instagram, TikTok ou outras redes suportadas, '
                             'até 33 na página gratuita.'),
                            ('Escolha um formato', 'Deixe Auto numa lista misturada, ou escolha MP4 ou MP3.'),
                            ('Baixe um ZIP',
                             'Toque em Baixar e mantenha a aba aberta até o navegador salvar o ZIP.')],
                  'sections': [['Guias por rede',
                                '<ul><li><a href="/how-to/youtube/">Como baixar muitos vídeos do YouTube de uma '
                                'vez</a></li><li><a href="/how-to/instagram/">Como baixar muitos vídeos e fotos do '
                                'Instagram de uma vez</a></li><li><a href="/how-to/tiktok/">Como baixar muitos '
                                'vídeos do TikTok de uma vez</a></li><li><a href="/how-to/facebook/">Como baixar '
                                'muitos vídeos do Facebook de uma vez</a></li><li><a href="/how-to/x/">Como baixar '
                                'muitos vídeos do X de uma vez</a></li><li><a href="/how-to/pinterest/">Como '
                                'baixar muitos pins do Pinterest de uma vez</a></li><li><a '
                                'href="/how-to/reddit/">Como baixar muitos vídeos do Reddit de uma '
                                'vez</a></li><li><a href="/how-to/vimeo/">Como baixar muitos vídeos do Vimeo de '
                                'uma vez</a></li><li><a href="/how-to/dailymotion/">Como baixar muitos vídeos do '
                                'Dailymotion de uma vez</a></li><li><a href="/how-to/imgur/">Como baixar muitos '
                                'arquivos do Imgur de uma vez</a></li><li><a href="/how-to/flickr/">Como baixar '
                                'muitas fotos do Flickr de uma vez</a></li><li><a href="/how-to/wikimedia/">Como '
                                'baixar muitos arquivos do Wikimedia de uma vez</a></li></ul>',
                                'Os preços e a contagem mensal de links também estão na <a href="/pricing/">página '
                                'de preços</a>.']],
                  'faq': [('O que o Bulk Media Downloader faz?',
                           'É um site que baixa uma lista de links públicos como um ZIP no seu navegador. Cole os '
                           'links, toque em Baixar e salve os arquivos que funcionaram.'),
                          ('Quais sites posso usar?',
                           'YouTube, Instagram, TikTok, Facebook, X, Pinterest, Reddit, Vimeo, Dailymotion, '
                           'Wikimedia, Imgur e Flickr. Outros links públicos são aceitos quando o downloader '
                           'consegue lê-los.'),
                          ('É grátis?',
                           'Sim. A página gratuita permite 33 links de uma vez, vídeo até 720p e cerca de 10 '
                           'minutos por vídeo. As fotos são salvas como imagens quando o site as oferece.'),
                          ('Quanto custa o Premium?',
                           'O Premium custa US$ 28 por mês ou US$ 120 por ano. Doze meses a US$ 28 seriam US$ 336, '
                           'então o plano anual é US$ 120.'),
                          ('Quantos links o Premium inclui?',
                           'Tanto o plano mensal quanto o anual incluem 500 links em cada mês civil, contados em '
                           'UTC na conta com login.'),
                          ('O que acontece depois de 500 links?',
                           'Os downloads continuam. Até o mês reiniciar, o lote usa os limites gratuitos (33 links '
                           'de uma vez, 720p, cerca de 10 minutos). Os anúncios estão desligados no momento para '
                           'todos os visitantes.'),
                          ('Preciso instalar alguma coisa?',
                           'Não. Abra o downloader no navegador do celular ou do computador.'),
                          ('Posso baixar posts privados?',
                           'Não. O site não faz login. Stories e posts que só aparecem depois do login são '
                           'pulados.'),
                          ('O que tenho permissão para baixar?',
                           'Só o conteúdo que você criou ou tem o direito de guardar. Você é responsável pelo que '
                           'baixa.'),
                          ('Onde o ZIP é salvo?',
                           'O navegador salva, em geral em Downloads. No iPhone ele abre pelo app Arquivos.')]},
        '/bulk-download-guide/': {'title': 'Como baixar muitos vídeos de uma vez',
                                  'desc': 'Como baixar muitos vídeos de uma vez do YouTube, Instagram, TikTok e '
                                          'mais: até 33 links, várias redes e um único ZIP.',
                                  'h1': 'Como baixar muitos vídeos de uma vez',
                                  'lead': 'Este site é um downloader em lote para várias redes sociais, não uma '
                                          'ferramenta de um link só e não uma página só de TikTok. Cole até 33 '
                                          'links públicos, misture as redes e salve um ZIP.',
                                  'crumb': 'Guia de download em lote',
                                  'tool': True,
                                  'howto': [('Copie links públicos',
                                             'Use Compartilhar e Copiar link, ou a barra de endereços, em cada '
                                             'site.'),
                                            ('Monte a lista',
                                             'Adicione até 33 links, de uma rede ou de várias, em qualquer ordem.'),
                                            ('Baixe um ZIP',
                                             'Toque em Baixar. Os arquivos que deram certo e o failures.txt vão '
                                             'para um único ZIP.')],
                                  'sections': [['Por que uma lista ganha de um link de cada vez',
                                                'A maioria dos downloaders, inclusive sites conhecidos só de '
                                                'TikTok, pega um único endereço e devolve um único arquivo. Se '
                                                'você tem vinte Reels, vinte TikToks e alguns vídeos do YouTube, '
                                                'repetiria os mesmos passos dezenas de vezes. Aqui o trabalho é a '
                                                'lista: adicione cada link, ou cole um bloco num campo, e toque em '
                                                'Baixar uma vez.'],
                                               ['Misture redes no mesmo ZIP',
                                                'Um lote pode incluir YouTube (vídeos e Shorts), Instagram (Reels, '
                                                'vídeos, fotos e carrosséis), TikTok (vídeos e sequências de '
                                                'fotos), Facebook, X, Pinterest, Reddit, Vimeo, Dailymotion, '
                                                'Wikimedia, Imgur e Flickr. O Auto deixa os vídeos em MP4 e as '
                                                'fotos como imagens. Um ZIP chega no seu navegador; os endereços '
                                                'que falharam entram no failures.txt.'],
                                               ['Passos',
                                                '<ol><li>Em cada site, abra o post público e copie o link '
                                                '(Compartilhar e depois Copiar link, ou a barra de '
                                                'endereços).</li><li>Cole o primeiro link. Toque em Adicionar link '
                                                'para o próximo, ou cole vários de uma vez para que se separem em '
                                                'linhas. A página gratuita aceita 33 linhas.</li><li>Deixe Auto, a '
                                                'menos que queira só MP4 ou só MP3.</li><li>Toque em Baixar e '
                                                'mantenha a aba aberta até o navegador salvar o ZIP.</li></ol>'],
                                               ['Limites para se planejar',
                                                'Grátis: 720p, cerca de 10 minutos por vídeo, 33 links, cerca de '
                                                '120 links por hora a partir de um endereço. Premium (US$ 28 por '
                                                'mês ou US$ 120 por ano): 1080p, cerca de 60 minutos, 100 links de '
                                                'uma vez, 500 links em cada mês civil na conta com login. Posts '
                                                'privados, Stories e vídeos que exigem login são pulados nos dois '
                                                'planos.',
                                                'Guias por site: <a href="/how-to/youtube/">YouTube</a>, <a '
                                                'href="/how-to/instagram/">Instagram</a>, <a '
                                                'href="/how-to/tiktok/">TikTok</a>, <a '
                                                'href="/how-to/facebook/">Facebook</a>, <a '
                                                'href="/how-to/x/">X</a>. Também <a href="/supported-sites/">sites '
                                                'suportados</a> e <a href="/compare-downloaders/">como isto se '
                                                'compara com ferramentas de um link só</a>.']],
                                  'faq': [('Posso misturar Instagram e YouTube no mesmo trabalho?',
                                           'Sim. Essa é a diferença principal em relação a um downloader de uma só '
                                           'rede ou de um só link.'),
                                          ('O que vai no ZIP?',
                                           'Os arquivos que funcionaram, com nomes para distingui-los, e o '
                                           'failures.txt para as linhas que não.'),
                                          ('Preciso de uma extensão?',
                                           'Não. A caixa nesta página é o downloader.')]},
        '/supported-sites/': {'title': 'Sites suportados para download em lote',
                              'desc': 'Sites deste downloader: YouTube, Instagram, TikTok, Facebook, X, Pinterest, '
                                      'Reddit, Vimeo, Dailymotion, Wikimedia, Imgur e Flickr.',
                              'h1': 'Sites suportados para download em lote',
                              'lead': 'Cada site abaixo pode dividir a mesma lista, até 33 links na página '
                                      'gratuita, e terminar num ZIP. Isto é um downloader em lote para várias '
                                      'redes, não uma página só de TikTok.',
                              'crumb': 'Sites suportados',
                              'tool': True,
                              'howto': [('Copie um link público',
                                         'Use um link de qualquer site da lista desta página.'),
                                        ('Cole até 33 links', 'Você pode misturar redes num mesmo lote.'),
                                        ('Baixe um ZIP', 'Toque em Baixar na caixa acima.')],
                              'sections': [['Redes de vídeo e foto',
                                            '<ul><li><a href="/youtube-downloader/">YouTube</a> — vídeos e Shorts '
                                            'públicos em MP4, ou MP3. Um link de playlist salva aquele vídeo, não '
                                            'a playlist inteira. Vídeos com restrição de idade que pedem login são '
                                            'pulados.</li><li><a href="/instagram-downloader/">Instagram</a> — '
                                            'Reels, vídeos, fotos e slides de carrossel públicos. Sem Stories, '
                                            'Highlights ou contas privadas.</li><li><a '
                                            'href="/tiktok-downloader/">TikTok</a> — vídeos públicos, em geral sem '
                                            'marca d’água quando o TikTok serve esse arquivo, e sequências de '
                                            'fotos. Sem Stories.</li><li><a '
                                            'href="/facebook-downloader/">Facebook</a> — vídeos públicos (um '
                                            'arquivo, HD quando existe) e fotos públicas.</li><li><a '
                                            'href="/twitter-downloader/">X (Twitter)</a> — vídeos e imagens '
                                            'públicos.</li><li><a href="/pinterest-downloader/">Pinterest</a> — '
                                            'pins públicos: imagem, slides de carrossel ou vídeo.</li><li><a '
                                            'href="/reddit-downloader/">Reddit</a> — vídeos, imagens e galerias '
                                            'públicos, sem login no Reddit.</li><li><a '
                                            'href="/vimeo-downloader/">Vimeo</a> — vídeos públicos em MP4 ou MP3. '
                                            'Vídeos do Vimeo que exigem login são pulados.</li><li><a '
                                            'href="/dailymotion-downloader/">Dailymotion</a> — vídeos públicos. '
                                            'Sem login no Dailymotion, o arquivo público costuma ser só '
                                            '288p.</li></ul>'],
                                           ['Bibliotecas de imagens',
                                            '<ul><li><a href="/wikimedia-downloader/">Wikimedia</a> — o arquivo '
                                            'atual de uma página de arquivo pública do Commons ou da Wikipedia, '
                                            'não revisões antigas.</li><li><a href="/imgur-downloader/">Imgur</a> '
                                            '— imagens, álbuns e vídeos públicos.</li><li><a '
                                            'href="/flickr-downloader/">Flickr</a> — fotos públicas, inclusive '
                                            'links curtos flic.kr.</li></ul>'],
                                           ['O que nenhum plano consegue acrescentar',
                                            'O site não faz login, então posts privados, vídeos só para membros e '
                                            'Stories ficam fora de alcance. Outros links públicos ainda podem '
                                            'funcionar quando o downloader consegue lê-los, mas a lista acima é o '
                                            'que testamos e documentamos. Baixe só o que você tem o direito de '
                                            'guardar.',
                                            '<a href="/bulk-download-guide/">Guia de download em lote</a> · <a '
                                            'href="/limits/">limites</a> · <a href="/how-to/youtube/">guias por '
                                            'site</a>']],
                              'faq': [('Posso misturar as doze redes numa lista?',
                                       'Sim. Até 33 links na página gratuita, de qualquer mistura dos sites '
                                       'documentados, num ZIP.'),
                                      ('Um link de playlist, board ou perfil baixa tudo?',
                                       'Não. Só o arquivo daquele endereço é salvo. Copie cada post ou arquivo que '
                                       'você quiser.'),
                                      ('Stories são suportados?',
                                       'Não. O site não faz login, então Stories, Highlights e posts privados são '
                                       'pulados.')]},
        '/compare-downloaders/': {'title': 'Download em lote versus um único link',
                                  'desc': 'Como este downloader de várias redes difere das ferramentas de um link '
                                          'só ou só de TikTok: 33 links, redes misturadas e um ZIP.',
                                  'h1': 'Em lote e em várias redes, versus um link de cada vez',
                                  'lead': 'Muitos downloaders conhecidos pegam um único link de uma única rede. '
                                          'Este site foi feito para uma lista: até 33 links públicos, de várias '
                                          'redes sociais, salvos num ZIP.',
                                  'crumb': 'Comparar downloaders',
                                  'tool': True,
                                  'howto': [('Cole uma lista, não um link só',
                                             'Adicione links públicos de um ou mais sites suportados, até 33 na '
                                             'página gratuita.'),
                                            ('Baixe um ZIP',
                                             'Toque em Baixar. Redes misturadas ainda entram num único arquivo.')],
                                  'sections': [['Para que este site serve',
                                                'Se você costuma guardar muitos vídeos ou fotos públicos — uma '
                                                'pasta de Reels, uma mistura de TikToks e cortes do YouTube, um '
                                                'conjunto de arquivos do Reddit ou do Flickr —, uma ferramenta de '
                                                'um link só faz você repetir os mesmos passos de colar e esperar '
                                                'em cada endereço. Aqui você monta a lista uma vez. Redes '
                                                'misturadas são permitidas. As linhas com erro são informadas; o '
                                                'resto termina do mesmo jeito.'],
                                               ['O que um site só de TikTok faz bem',
                                                'Um downloader só de TikTok pode ser uma boa escolha quando você '
                                                'tem exatamente um endereço do TikTok e só se importa com essa '
                                                'rede. Este site também salva vídeos públicos do TikTok (e pode '
                                                'pegar muitos de uma vez), mas não se limita ao TikTok. Se você '
                                                'precisa de Instagram, YouTube, Facebook, X ou uma mistura no '
                                                'mesmo trabalho, uma página só de TikTok não faz esse trabalho.'],
                                               ['Limites com honestidade',
                                                'Este site não faz login, então não consegue salvar posts '
                                                'privados, Stories nem vídeos do YouTube com restrição de idade '
                                                'que pedem uma conta Google. Alguns sites de um link só podem '
                                                'parecer capazes de abrir um post protegido se usam contas '
                                                'próprias; aqui não fazemos isso. O Dailymotion costuma oferecer '
                                                'só 288p sem login. A qualidade gratuita para em 720p e cerca de '
                                                '10 minutos. Essas restrições estão em <a '
                                                'href="/limits/">limites</a> e em <a '
                                                'href="/troubleshooting/">erros de download</a>.'],
                                               ['Anúncios e extensões',
                                                'Os anúncios estão desligados no momento em todas as páginas. Não '
                                                'há redirecionamento ao carregar nem um intersticial em tela '
                                                'cheia. Você não instala extensão no navegador. O ZIP é montado no '
                                                'seu navegador.',
                                                'Abra o <a href="/">downloader em lote</a>, leia o <a '
                                                'href="/bulk-download-guide/">guia</a> ou vá a uma página de rede '
                                                'como <a href="/tiktok-downloader/">TikTok</a>, <a '
                                                'href="/instagram-downloader/">Instagram</a> ou <a '
                                                'href="/youtube-downloader/">YouTube</a>.']],
                                  'faq': [('Isto é só para TikTok?',
                                           'Não. O TikTok é uma das doze redes documentadas, e você pode '
                                           'misturá-las no mesmo lote.'),
                                          ('Quantos links posso colar?',
                                           '33 na página gratuita, 100 com Premium, num ZIP.'),
                                          ('Vocês afirmam ser mais rápidos que qualquer outro site?',
                                           'Não. A velocidade depende da rede de origem e do arquivo. A diferença '
                                           'que documentamos é a lista: muitos links, várias redes, um ZIP.')]}},
 'fr': {'/troubleshooting/': {'title': 'Corriger les erreurs de téléchargement par lots',
                              'desc': 'Que faire si un lien échoue : publications privées, limites de durée, '
                                      'blocages, lignes en échec et le ZIP. Propre à ce site.',
                              'h1': 'Corriger les erreurs de téléchargement par lots',
                              'lead': 'Quand un lien de la liste échoue, les autres doivent quand même se '
                                      'terminer. La raison figure sur cette ligne et dans failures.txt, à '
                                      'l’intérieur du ZIP. Cette page reprend les messages que ce site affiche '
                                      'réellement.',
                              'crumb': 'Erreurs de téléchargement',
                              'tool': True,
                              'howto': [('Collez les liens publics',
                                         'Ajoutez ou collez les adresses en échec, ou une nouvelle liste, jusqu’à '
                                         '33 sur la page gratuite.'),
                                        ('Téléchargez à nouveau',
                                         'Appuyez sur Télécharger et laissez l’onglet ouvert. Si vous avez déjà la '
                                         'plupart des fichiers, réessayez seulement les lignes en échec.'),
                                        ('Lisez la ligne et failures.txt',
                                         'La raison est sur cette ligne et dans failures.txt, à l’intérieur du '
                                         'ZIP.')],
                              'sections': [['Lisez la ligne, pas seulement le ZIP',
                                            'Chaque lien a son propre état. Une ligne en échec n’annule pas le '
                                            'lot. Quand le ZIP est prêt, failures.txt liste les adresses qui n’ont '
                                            'pas fonctionné. Réessayez uniquement ces liens, ou attendez si le '
                                            'site limite les téléchargements.'],
                                           ['Publications privées, avec connexion ou à restriction d’âge',
                                            'Ce site ne se connecte jamais à YouTube, Instagram, TikTok ni aux '
                                            'autres réseaux. Si une publication est privée, réservée aux amis, aux '
                                            'membres, ou visible seulement après une connexion, elle ne peut pas '
                                            'être enregistrée. Les vidéos YouTube à restriction d’âge qui '
                                            'demandent un compte Google sont ignorées pour la même raison. Les '
                                            'Stories et les Highlights ne sont pas pris en charge. Utilisez un '
                                            'lien public qui s’ouvre dans une fenêtre de navigation privée, sans '
                                            'compte.'],
                                           ['Durée, qualité et limite horaire',
                                            'Sur la page gratuite, une vidéo de plus d’environ 10 minutes est '
                                            'refusée, et la qualité s’arrête à 720p (720×1280 pour un Short '
                                            'vertical). Un lot s’arrête à 33 liens. Depuis une même adresse, vous '
                                            'pouvez lancer environ 120 liens par heure. Premium permet environ 60 '
                                            'minutes, la 1080p et 100 liens à la fois, avec 500 liens par mois '
                                            'civil (UTC) pour le compte connecté. Après ce plafond mensuel, vous '
                                            'pouvez encore télécharger, aux limites gratuites, jusqu’au changement '
                                            'de mois.'],
                                           ['« Le site limite les téléchargements en ce moment »',
                                            'Instagram, et parfois d’autres sites, ralentissent ou bloquent les '
                                            'adresses de centres de données. Attendez quelques minutes et '
                                            'réessayez seulement les lignes en échec. Ne renvoyez pas toute la '
                                            'liste encore et encore, sinon vous atteindrez aussi le plafond '
                                            'horaire.'],
                                           ['« Rien à télécharger n’a été trouvé dans cette publication »',
                                            'La publication peut n’avoir aucun fichier public, le site peut avoir '
                                            'changé la page, ou un court incident YouTube peut s’être produit. '
                                            'Réessayez ce seul lien. S’il échoue encore, le fichier n’est pas '
                                            'disponible pour un visiteur non connecté.'],
                                           ['Le ZIP n’apparaît pas',
                                            'Laissez l’onglet ouvert jusqu’à ce que le navigateur enregistre le '
                                            'fichier. Sur un ordinateur, il arrive en général dans '
                                            'Téléchargements. Sur iPhone, cherchez dans Fichiers. Si le ZIP n’a '
                                            'pas pu être créé, la page l’indique ; appuyez à nouveau sur '
                                            'Télécharger. Les fichiers que le serveur a dû conserver sont '
                                            'supprimés environ une heure après que le ZIP est prêt : '
                                            'enregistrez-le avant.',
                                            'Plus de détail : <a href="/limits/">limites</a>, <a '
                                            'href="/how-to/youtube/">YouTube</a>, <a '
                                            'href="/how-to/instagram/">Instagram</a>, <a '
                                            'href="/how-to/tiktok/">TikTok</a>, <a href="/faq/">questions '
                                            'fréquentes</a>.']],
                              'faq': [('Pourquoi seuls certains liens ont échoué ?',
                                       'Chaque lien est traité à part. Les publications privées, trop longues ou '
                                       'bloquées échouent ; le reste entre dans le ZIP.'),
                                      ('Puis-je télécharger des Stories Instagram ?',
                                       'Non. Le site ne se connecte pas, donc les Stories et les Highlights sont '
                                       'ignorés.'),
                                      ('Dailymotion semble de mauvaise qualité',
                                       'Sans connexion Dailymotion, le fichier public est souvent en 288p. C’est '
                                       'une limite de ce réseau, pas un réglage manquant de Premium.'),
                                      ('À qui demander un remboursement ?',
                                       'Voir la <a href="/refund/">politique de remboursement</a>. Le prestataire '
                                       'de paiement indiqué sur le reçu traite les remboursements.')]},
        '/limits/': {'title': 'Limites gratuites et Premium de ce site',
                     'desc': 'Limites réelles : 33 ou 100 liens, 720p ou 1080p, 10 ou 60 minutes, 120 liens par '
                             'heure et 500 par mois sur le compte connecté.',
                     'h1': 'Limites de téléchargement sur ce site',
                     'lead': 'Voici les limites que le serveur applique réellement. Elles valent pour tous les '
                             'réseaux pris en charge, y compris une liste mélangée.',
                     'crumb': 'Limites',
                     'tool': True,
                     'howto': [('Collez les liens',
                                'Ajoutez jusqu’à 33 liens publics sur la page gratuite, ou 100 avec Premium.'),
                               ('Vérifiez les limites',
                                'Une vidéo trop longue ou trop lourde est refusée ; les autres lignes se terminent '
                                'quand même.'),
                               ('Téléchargez un ZIP', 'Appuyez sur Télécharger et laissez l’onglet ouvert.')],
                     'sections': [['Gratuit, sans compte',
                                   '<ul><li>Jusqu’à 33 liens dans un lot.</li><li>Vidéo jusqu’en 720p. Pour une '
                                   'vidéo verticale, comme un Short YouTube, cela signifie jusqu’à 720×1280 (le '
                                   'plafond porte sur le petit côté).</li><li>Environ 10 minutes par vidéo (600 '
                                   'secondes).</li><li>Environ 120 liens par heure depuis une adresse.</li><li>Les '
                                   'photos et les diapositives d’un carrousel sont enregistrées comme images en '
                                   'mode Auto.</li><li>Pas de connexion à Instagram, YouTube ni aux autres sites, '
                                   'donc les publications privées et les Stories sont ignorées.</li></ul>'],
                                  ['Premium',
                                   'Premium coûte 28 $ par mois ou 120 $ par an. Il permet 100 liens à la fois, la '
                                   'vidéo jusqu’en 1080p, et environ 60 minutes (3600 secondes) par vidéo. Votre '
                                   'lot passe avant les lots gratuits. Les formules mensuelle et annuelle incluent '
                                   '500 liens par mois civil, comptés en UTC pour le compte connecté. Après ce '
                                   'plafond, les téléchargements continuent aux limites gratuites jusqu’au '
                                   'changement de mois. Les publicités sont actuellement désactivées pour tous les '
                                   'visiteurs, y compris sur la page gratuite.'],
                                  ['Ce qui n’est pas une limite du forfait',
                                   'Un site peut encore refuser une demande publique : limitation d’Instagram, '
                                   'publication supprimée, blocage régional, ou fichier Dailymotion qui, sans '
                                   'connexion, n’est qu’en 288p. Premium n’élève pas ces barrières. Les vidéos '
                                   'YouTube à restriction d’âge qui exigent un compte Google restent indisponibles '
                                   'sur les deux formules.',
                                   'Voir <a href="/pricing/">les tarifs</a>, <a href="/troubleshooting/">les '
                                   'erreurs de téléchargement</a> et la <a href="/faq/">FAQ</a>.']],
                     'faq': [('Les 500 liens mensuels s’appliquent-ils sans connexion ?',
                              'Le plafond de 500 est compté sur le compte connecté. Un visiteur non connecté est '
                              'limité par le lot de 33 et par le plafond d’environ 120 liens par heure.'),
                             ('720p suffit-il pour les Shorts ?',
                              'Un Short est vertical. Jusqu’en 720p sur ce site, cela signifie jusqu’à 720×1280 '
                              'sur la page gratuite, pas un carré en 360p.'),
                             ('Premium débloque-t-il les publications privées ?',
                              'Non. Aucune formule ne se connecte aux réseaux sociaux.')]},
        '/faq/': {'title': 'Questions fréquentes | Bulk Media Downloader',
                  'desc': 'Réponses sur les sites pris en charge, les limites gratuites, Premium à 28 $ par mois '
                          'ou 120 $ par an, et le plafond de 500 liens par mois.',
                  'h1': 'Questions fréquentes',
                  'lead': 'Réponses courtes sur le téléchargeur par lots. Le cadre ci-dessous est le même outil '
                          'que sur la page d’accueil : ajoutez jusqu’à 33 liens publics et enregistrez un ZIP.',
                  'crumb': 'Questions fréquentes',
                  'tool': True,
                  'howto': [('Collez les liens',
                             'Ajoutez des liens publics YouTube, Instagram, TikTok ou d’autres réseaux pris en '
                             'charge, jusqu’à 33 sur la page gratuite.'),
                            ('Choisissez un format',
                             'Laissez Auto pour une liste mélangée, ou choisissez MP4 ou MP3.'),
                            ('Téléchargez un ZIP',
                             'Appuyez sur Télécharger et laissez l’onglet ouvert jusqu’à ce que le navigateur '
                             'enregistre le ZIP.')],
                  'sections': [['Guides par réseau',
                                '<ul><li><a href="/how-to/youtube/">Comment télécharger plusieurs vidéos YouTube à '
                                'la fois</a></li><li><a href="/how-to/instagram/">Comment télécharger plusieurs '
                                'vidéos et photos Instagram à la fois</a></li><li><a '
                                'href="/how-to/tiktok/">Comment télécharger plusieurs vidéos TikTok à la '
                                'fois</a></li><li><a href="/how-to/facebook/">Comment télécharger plusieurs vidéos '
                                'Facebook à la fois</a></li><li><a href="/how-to/x/">Comment télécharger plusieurs '
                                'vidéos X à la fois</a></li><li><a href="/how-to/pinterest/">Comment télécharger '
                                'plusieurs épingles Pinterest à la fois</a></li><li><a '
                                'href="/how-to/reddit/">Comment télécharger plusieurs vidéos Reddit à la '
                                'fois</a></li><li><a href="/how-to/vimeo/">Comment télécharger plusieurs vidéos '
                                'Vimeo à la fois</a></li><li><a href="/how-to/dailymotion/">Comment télécharger '
                                'plusieurs vidéos Dailymotion à la fois</a></li><li><a '
                                'href="/how-to/imgur/">Comment télécharger plusieurs fichiers Imgur à la '
                                'fois</a></li><li><a href="/how-to/flickr/">Comment télécharger plusieurs photos '
                                'Flickr à la fois</a></li><li><a href="/how-to/wikimedia/">Comment télécharger '
                                'plusieurs fichiers Wikimedia à la fois</a></li></ul>',
                                'Les tarifs et le nombre mensuel de liens figurent aussi sur la <a '
                                'href="/pricing/">page des tarifs</a>.']],
                  'faq': [('Que fait Bulk Media Downloader ?',
                           'C’est un site qui télécharge une liste de liens publics sous forme d’un ZIP dans votre '
                           'navigateur. Collez les liens, appuyez sur Télécharger et enregistrez les fichiers qui '
                           'ont fonctionné.'),
                          ('Quels sites puis-je utiliser ?',
                           'YouTube, Instagram, TikTok, Facebook, X, Pinterest, Reddit, Vimeo, Dailymotion, '
                           'Wikimedia, Imgur et Flickr. D’autres liens publics sont acceptés lorsque le '
                           'téléchargeur peut les lire.'),
                          ('Est-ce gratuit ?',
                           'Oui. La page gratuite permet 33 liens à la fois, la vidéo jusqu’en 720p, et environ 10 '
                           'minutes par vidéo. Les photos sont enregistrées comme images lorsque le site les '
                           'fournit.'),
                          ('Combien coûte Premium ?',
                           'Premium coûte 28 $ par mois ou 120 $ par an. Douze mois à 28 $ feraient 336 $, donc la '
                           'formule annuelle est à 120 $.'),
                          ('Combien de liens Premium inclut-il ?',
                           'La formule mensuelle et la formule annuelle incluent 500 liens par mois civil, comptés '
                           'en UTC pour le compte connecté.'),
                          ('Que se passe-t-il après 500 liens ?',
                           'Les téléchargements continuent. Jusqu’au changement de mois, le lot utilise les '
                           'limites gratuites (33 liens à la fois, 720p, environ 10 minutes). Les publicités sont '
                           'actuellement désactivées pour tous les visiteurs.'),
                          ('Faut-il un logiciel à part ?',
                           'Non. Ouvrez le téléchargeur dans le navigateur du téléphone ou de l’ordinateur.'),
                          ('Puis-je télécharger des publications privées ?',
                           'Non. Le site ne se connecte pas. Les Stories et les publications visibles seulement '
                           'après une connexion sont ignorées.'),
                          ('Que puis-je télécharger ?',
                           'Uniquement le contenu que vous avez créé ou que vous avez le droit d’enregistrer. Vous '
                           'êtes responsable de ce que vous téléchargez.'),
                          ('Où le ZIP est-il enregistré ?',
                           'Votre navigateur l’enregistre, en général dans Téléchargements. Sur iPhone, il s’ouvre '
                           'via Fichiers.')]},
        '/bulk-download-guide/': {'title': 'Comment télécharger plusieurs vidéos à la fois',
                                  'desc': 'Comment télécharger plusieurs vidéos à la fois depuis YouTube, '
                                          'Instagram, TikTok et d’autres : jusqu’à 33 liens, plusieurs réseaux, un '
                                          'ZIP.',
                                  'h1': 'Comment télécharger plusieurs vidéos à la fois',
                                  'lead': 'Ce site est un téléchargeur par lots pour plusieurs réseaux sociaux, '
                                          'pas un outil à un lien et pas une page réservée à TikTok. Collez '
                                          'jusqu’à 33 liens publics, mélangez les réseaux et enregistrez un ZIP.',
                                  'crumb': 'Guide de téléchargement par lots',
                                  'tool': True,
                                  'howto': [('Copiez des liens publics',
                                             'Utilisez Partager puis Copier le lien, ou la barre d’adresse, sur '
                                             'chaque site.'),
                                            ('Constituez la liste',
                                             'Ajoutez jusqu’à 33 liens, d’un seul réseau ou de plusieurs, dans '
                                             'n’importe quel ordre.'),
                                            ('Téléchargez un ZIP',
                                             'Appuyez sur Télécharger. Les fichiers réussis et failures.txt vont '
                                             'dans un seul ZIP.')],
                                  'sections': [['Pourquoi une liste vaut mieux qu’un lien à la fois',
                                                'La plupart des téléchargeurs, y compris des sites connus réservés '
                                                'à TikTok, prennent une seule adresse et vous remettent un seul '
                                                'fichier. Si vous avez vingt Reels, vingt TikTok et quelques '
                                                'vidéos YouTube, vous répéteriez les mêmes gestes des dizaines de '
                                                'fois. Ici, le travail c’est la liste : ajoutez chaque lien, ou '
                                                'collez un bloc dans un champ, et appuyez une fois sur '
                                                'Télécharger.'],
                                               ['Mélangez les réseaux dans le même ZIP',
                                                'Un lot peut inclure YouTube (vidéos et Shorts), Instagram (Reels, '
                                                'vidéos, photos, carrousels), TikTok (vidéos et diaporamas photo), '
                                                'Facebook, X, Pinterest, Reddit, Vimeo, Dailymotion, Wikimedia, '
                                                'Imgur et Flickr. Auto garde les vidéos en MP4 et les photos comme '
                                                'images. Un ZIP arrive dans votre navigateur ; les adresses en '
                                                'échec sont listées dans failures.txt.'],
                                               ['Étapes',
                                                '<ol><li>Sur chaque site, ouvrez la publication publique et copiez '
                                                'le lien (Partager puis Copier le lien, ou la barre '
                                                'd’adresse).</li><li>Collez le premier lien. Appuyez sur Ajouter '
                                                'un lien pour le suivant, ou collez plusieurs liens d’un coup pour '
                                                'qu’ils se séparent en lignes. La page gratuite accepte 33 '
                                                'lignes.</li><li>Laissez Auto, sauf si vous voulez uniquement du '
                                                'MP4 ou uniquement du MP3.</li><li>Appuyez sur Télécharger et '
                                                'laissez l’onglet ouvert jusqu’à ce que le navigateur enregistre '
                                                'le ZIP.</li></ol>'],
                                               ['Limites à prévoir',
                                                'Gratuit : 720p, environ 10 minutes par vidéo, 33 liens, environ '
                                                '120 liens par heure depuis une adresse. Premium (28 $ par mois ou '
                                                '120 $ par an) : 1080p, environ 60 minutes, 100 liens à la fois, '
                                                '500 liens par mois civil pour le compte connecté. Les '
                                                'publications privées, les Stories et les vidéos qui exigent une '
                                                'connexion sont ignorées sur les deux formules.',
                                                'Guides par site : <a href="/how-to/youtube/">YouTube</a>, <a '
                                                'href="/how-to/instagram/">Instagram</a>, <a '
                                                'href="/how-to/tiktok/">TikTok</a>, <a '
                                                'href="/how-to/facebook/">Facebook</a>, <a '
                                                'href="/how-to/x/">X</a>. Aussi <a href="/supported-sites/">les '
                                                'sites pris en charge</a> et <a href="/compare-downloaders/">la '
                                                'comparaison avec les outils à un seul lien</a>.']],
                                  'faq': [('Puis-je mélanger Instagram et YouTube dans le même travail ?',
                                           'Oui. C’est la principale différence avec un téléchargeur limité à un '
                                           'réseau ou à un seul lien.'),
                                          ('Que contient le ZIP ?',
                                           'Les fichiers qui ont fonctionné, nommés pour les distinguer, et '
                                           'failures.txt pour les lignes en échec.'),
                                          ('Faut-il une extension ?',
                                           'Non. Le cadre de cette page est le téléchargeur.')]},
        '/supported-sites/': {'title': 'Sites pris en charge pour le téléchargement par lots',
                              'desc': 'Sites de ce téléchargeur : YouTube, Instagram, TikTok, Facebook, X, '
                                      'Pinterest, Reddit, Vimeo, Dailymotion, Wikimedia, Imgur et Flickr.',
                              'h1': 'Sites pris en charge pour le téléchargement par lots',
                              'lead': 'Chaque site ci-dessous peut partager une même liste, jusqu’à 33 liens sur '
                                      'la page gratuite, et aboutir dans un ZIP. C’est un téléchargeur par lots '
                                      'multi-réseaux, pas une page réservée à TikTok.',
                              'crumb': 'Sites pris en charge',
                              'tool': True,
                              'howto': [('Copiez un lien public',
                                         'Utilisez un lien de n’importe quel site de la liste de cette page.'),
                                        ('Collez jusqu’à 33 liens',
                                         'Vous pouvez mélanger les réseaux dans un même lot.'),
                                        ('Téléchargez un ZIP', 'Appuyez sur Télécharger dans le cadre ci-dessus.')],
                              'sections': [['Réseaux vidéo et photo',
                                            '<ul><li><a href="/youtube-downloader/">YouTube</a> — vidéos et Shorts '
                                            'publics en MP4, ou en MP3. Un lien de playlist enregistre cette '
                                            'vidéo, pas toute la liste. Les vidéos à restriction d’âge qui exigent '
                                            'une connexion sont ignorées.</li><li><a '
                                            'href="/instagram-downloader/">Instagram</a> — Reels, vidéos, photos '
                                            'et diapositives de carrousel publics. Pas de Stories, de Highlights '
                                            'ni de comptes privés.</li><li><a '
                                            'href="/tiktok-downloader/">TikTok</a> — vidéos publiques, en général '
                                            'sans filigrane lorsque TikTok sert ce fichier, et diaporamas photo. '
                                            'Pas de Stories.</li><li><a href="/facebook-downloader/">Facebook</a> '
                                            '— vidéos publiques (un seul fichier, HD s’il existe) et photos '
                                            'publiques.</li><li><a href="/twitter-downloader/">X (Twitter)</a> — '
                                            'vidéos et images publiques.</li><li><a '
                                            'href="/pinterest-downloader/">Pinterest</a> — épingles publiques : '
                                            'image, diapositives de carrousel ou vidéo.</li><li><a '
                                            'href="/reddit-downloader/">Reddit</a> — vidéos, images et galeries '
                                            'publiques, sans connexion Reddit.</li><li><a '
                                            'href="/vimeo-downloader/">Vimeo</a> — vidéos publiques en MP4 ou MP3. '
                                            'Les vidéos Vimeo qui exigent une connexion sont ignorées.</li><li><a '
                                            'href="/dailymotion-downloader/">Dailymotion</a> — vidéos publiques. '
                                            'Sans connexion Dailymotion, le fichier public est souvent seulement '
                                            'en 288p.</li></ul>'],
                                           ['Bibliothèques d’images',
                                            '<ul><li><a href="/wikimedia-downloader/">Wikimedia</a> — le fichier '
                                            'actuel d’une page de fichier publique de Commons ou de Wikipédia, pas '
                                            'les anciennes révisions.</li><li><a '
                                            'href="/imgur-downloader/">Imgur</a> — images, albums et vidéos '
                                            'publics.</li><li><a href="/flickr-downloader/">Flickr</a> — photos '
                                            'publiques, y compris les liens courts flic.kr.</li></ul>'],
                                           ['Ce qu’aucune formule ne peut ajouter',
                                            'Le site ne se connecte pas, donc les publications privées, les vidéos '
                                            'réservées aux membres et les Stories restent hors de portée. D’autres '
                                            'liens publics peuvent encore fonctionner si le téléchargeur peut les '
                                            'lire, mais la liste ci-dessus est ce que nous testons et documentons. '
                                            'Ne téléchargez que ce que vous avez le droit d’enregistrer.',
                                            '<a href="/bulk-download-guide/">Guide de téléchargement par lots</a> '
                                            '· <a href="/limits/">limites</a> · <a href="/how-to/youtube/">guides '
                                            'par site</a>']],
                              'faq': [('Puis-je mélanger les douze réseaux dans une liste ?',
                                       'Oui. Jusqu’à 33 liens sur la page gratuite, de n’importe quel mélange des '
                                       'sites documentés, dans un ZIP.'),
                                      ['Un lien de playlist, de tableau ou de profil télécharge-t-il tout ?',
                                       'Non. Seul le fichier de cette adresse est enregistré. Copiez chaque '
                                       'publication ou fichier voulu.'],
                                      ('Les Stories sont-elles prises en charge ?',
                                       'Non. Le site ne se connecte pas, donc les Stories, les Highlights et les '
                                       'publications privées sont ignorés.')]},
        '/compare-downloaders/': {'title': 'Téléchargement par lots ou lien unique',
                                  'desc': 'Ce qui distingue ce téléchargeur multi-réseaux des outils à un lien ou '
                                          'réservés à TikTok : 33 liens, réseaux mélangés, un ZIP.',
                                  'h1': 'Par lots et multi-réseaux, face à un lien à la fois',
                                  'lead': 'Beaucoup de téléchargeurs connus prennent un seul lien d’un seul '
                                          'réseau. Ce site est conçu pour une liste : jusqu’à 33 liens publics, '
                                          'issus de plusieurs réseaux sociaux, enregistrés dans un ZIP.',
                                  'crumb': 'Comparer les téléchargeurs',
                                  'tool': True,
                                  'howto': [('Collez une liste, pas un seul lien',
                                             'Ajoutez des liens publics d’un ou plusieurs sites pris en charge, '
                                             'jusqu’à 33 sur la page gratuite.'),
                                            ('Téléchargez un ZIP',
                                             'Appuyez sur Télécharger. Les réseaux mélangés aboutissent quand même '
                                             'dans une seule archive.')],
                                  'sections': [['À quoi sert ce site',
                                                'Si vous enregistrez souvent beaucoup de vidéos ou de photos '
                                                'publiques — un dossier de Reels, un mélange de TikTok et '
                                                'd’extraits YouTube, un ensemble de fichiers Reddit ou Flickr —, '
                                                'un outil à un seul lien vous fait répéter les mêmes gestes de '
                                                'collage et d’attente pour chaque adresse. Ici, vous constituez la '
                                                'liste une fois. Les réseaux mélangés sont autorisés. Les lignes '
                                                'en échec sont signalées ; le reste se termine quand même.'],
                                               ['Ce qu’un site réservé à TikTok fait bien',
                                                'Un téléchargeur réservé à TikTok peut convenir quand vous avez '
                                                'exactement une adresse TikTok et que seul ce réseau vous '
                                                'intéresse. Ce site enregistre aussi les vidéos TikTok publiques '
                                                '(et peut en prendre plusieurs à la fois), mais il ne se limite '
                                                'pas à TikTok. Si vous avez besoin d’Instagram, de YouTube, de '
                                                'Facebook, de X ou d’un mélange dans le même travail, une page '
                                                'réservée à TikTok ne fera pas ce travail.'],
                                               ['Des limites franches',
                                                'Ce site ne se connecte pas, il ne peut donc pas enregistrer les '
                                                'publications privées, les Stories, ni les vidéos YouTube à '
                                                'restriction d’âge qui exigent un compte Google. Certains sites à '
                                                'un lien peuvent sembler ouvrir une publication protégée s’ils '
                                                'utilisent leurs propres comptes ; nous ne le faisons pas ici. '
                                                'Dailymotion fournit souvent seulement de la 288p sans connexion. '
                                                'La qualité gratuite s’arrête à 720p et environ 10 minutes. Ces '
                                                'contraintes sont documentées dans <a href="/limits/">limites</a> '
                                                'et <a href="/troubleshooting/">erreurs de téléchargement</a>.'],
                                               ['Publicités et extensions',
                                                'Les publicités sont actuellement désactivées sur toutes les '
                                                'pages. Il n’y a pas de redirection au chargement ni '
                                                'd’interstitiel plein écran. Vous n’installez pas d’extension de '
                                                'navigateur. Le ZIP est créé dans votre navigateur.',
                                                'Ouvrez le <a href="/">téléchargeur par lots</a>, lisez le <a '
                                                'href="/bulk-download-guide/">guide</a>, ou allez sur une page '
                                                'réseau comme <a href="/tiktok-downloader/">TikTok</a>, <a '
                                                'href="/instagram-downloader/">Instagram</a> ou <a '
                                                'href="/youtube-downloader/">YouTube</a>.']],
                                  'faq': [('Est-ce uniquement pour TikTok ?',
                                           'Non. TikTok est l’un des douze sites documentés, et vous pouvez les '
                                           'mélanger dans un même lot.'),
                                          ('Combien de liens puis-je coller ?',
                                           '33 sur la page gratuite, 100 avec Premium, dans un ZIP.'),
                                          ('Affirmez-vous être plus rapides que tous les autres sites ?',
                                           'Non. La vitesse dépend du site source et du fichier. La différence que '
                                           'nous documentons, c’est la liste : beaucoup de liens, plusieurs '
                                           'réseaux, un ZIP.')]}},
 'de': {'/troubleshooting/': {'title': 'Fehler bei Sammeldownloads beheben',
                              'desc': 'Was tun, wenn ein Link scheitert: private Beiträge, Längenlimits, Sperren, '
                                      'fehlgeschlagene Zeilen und die ZIP. Genau für diese Seite.',
                              'h1': 'Fehler bei Sammeldownloads beheben',
                              'lead': 'Wenn ein Link in der Liste scheitert, sollen die anderen trotzdem fertig '
                                      'werden. Der Grund steht in dieser Zeile und in failures.txt in der ZIP. '
                                      'Diese Seite nennt die Meldungen, die diese Website wirklich zeigt.',
                              'crumb': 'Download-Fehler',
                              'tool': True,
                              'howto': [('Öffentliche Links einfügen',
                                         'Fügen Sie die gescheiterten Adressen oder eine neue Liste ein, bis zu 33 '
                                         'auf der kostenlosen Seite.'),
                                        ('Erneut herunterladen',
                                         'Tippen Sie auf Herunterladen und lassen Sie den Tab offen. Wenn die '
                                         'meisten Dateien schon da sind, versuchen Sie nur die fehlgeschlagenen '
                                         'Zeilen erneut.'),
                                        ('Zeile und failures.txt lesen',
                                         'Der Grund steht in dieser Zeile und in failures.txt in der ZIP.')],
                              'sections': [['Die Zeile lesen, nicht nur die ZIP',
                                            'Jeder Link hat seinen eigenen Status. Eine fehlgeschlagene Zeile '
                                            'bricht den Auftrag nicht ab. Wenn die ZIP fertig ist, listet '
                                            'failures.txt die Adressen, die nicht funktioniert haben. Versuchen '
                                            'Sie nur diese Links erneut, oder warten Sie, wenn die Seite Downloads '
                                            'drosselt.'],
                                           ['Private, anmeldepflichtige oder altersbeschränkte Beiträge',
                                            'Diese Seite meldet sich nie bei YouTube, Instagram, TikTok oder den '
                                            'anderen Netzen an. Ist ein Beitrag privat, nur für Freunde, nur für '
                                            'Mitglieder oder erst nach einer Anmeldung sichtbar, kann er nicht '
                                            'gespeichert werden. Altersbeschränkte YouTube-Videos, die ein '
                                            'Google-Konto verlangen, werden aus demselben Grund übersprungen. '
                                            'Stories und Highlights werden nicht unterstützt. Nutzen Sie einen '
                                            'öffentlichen Link, der in einem privaten Browserfenster ohne Konto '
                                            'öffnet.'],
                                           ['Länge, Qualität und Stundenlimit',
                                            'Auf der kostenlosen Seite wird ein Video länger als etwa 10 Minuten '
                                            'abgelehnt, und die Qualität endet bei 720p (720×1280 bei einem '
                                            'Hochformat-Short). Ein Auftrag endet bei 33 Links. Von einer Adresse '
                                            'aus können Sie etwa 120 Links pro Stunde starten. Premium erlaubt '
                                            'etwa 60 Minuten, 1080p und 100 Links auf einmal, mit 500 Links je '
                                            'Kalendermonat (UTC) für das angemeldete Konto. Nach dieser '
                                            'Monatskappe können Sie weiterladen, zu den kostenlosen Limits, bis '
                                            'der Monat neu beginnt.'],
                                           ['„Die Seite begrenzt Downloads gerade“',
                                            'Instagram und manchmal andere Seiten verlangsamen oder sperren '
                                            'Rechenzentrumsadressen. Warten Sie ein paar Minuten und versuchen Sie '
                                            'nur die fehlgeschlagenen Zeilen erneut. Senden Sie nicht immer wieder '
                                            'die ganze Liste, sonst erreichen Sie auch die Stundenkappe.'],
                                           ['„In diesem Beitrag wurde nichts zum Download gefunden“',
                                            'Der Beitrag hat vielleicht keine öffentliche Datei, die Seite hat '
                                            'sich geändert, oder es gab eine kurze YouTube-Störung. Versuchen Sie '
                                            'nur diesen Link erneut. Scheitert er weiter, ist die Datei für einen '
                                            'nicht angemeldeten Besucher nicht erreichbar.'],
                                           ['Die ZIP erscheint nicht',
                                            'Lassen Sie den Tab offen, bis der Browser die Datei speichert. Am '
                                            'Computer landet sie meist unter Downloads. Auf dem iPhone schauen Sie '
                                            'in Dateien. Konnte die ZIP nicht erzeugt werden, sagt die Seite das; '
                                            'tippen Sie erneut auf Herunterladen. Dateien, die der Server '
                                            'zwischenspeichern musste, werden etwa eine Stunde nach fertiger ZIP '
                                            'gelöscht — speichern Sie sie vorher.',
                                            'Mehr dazu: <a href="/limits/">Limits</a>, <a '
                                            'href="/how-to/youtube/">YouTube</a>, <a '
                                            'href="/how-to/instagram/">Instagram</a>, <a '
                                            'href="/how-to/tiktok/">TikTok</a>, <a href="/faq/">häufige '
                                            'Fragen</a>.']],
                              'faq': [('Warum sind nur einige Links gescheitert?',
                                       'Jeder Link wird für sich behandelt. Private, zu lange oder gesperrte '
                                       'Beiträge scheitern; der Rest landet trotzdem in der ZIP.'),
                                      ('Kann ich Instagram-Stories herunterladen?',
                                       'Nein. Die Seite meldet sich nicht an, deshalb werden Stories und '
                                       'Highlights übersprungen.'),
                                      ('Dailymotion wirkt schlecht in der Qualität',
                                       'Ohne Dailymotion-Anmeldung ist die öffentliche Datei oft nur 288p. Das ist '
                                       'ein Limit dieses Netzes, kein fehlender Premium-Schalter.'),
                                      ('Wen frage ich nach einer Erstattung?',
                                       'Siehe die <a href="/refund/">Erstattungsrichtlinie</a>. Der '
                                       'Zahlungsanbieter auf der Quittung bearbeitet Erstattungen.')]},
        '/limits/': {'title': 'Kostenlose und Premium-Limits dieser Seite',
                     'desc': 'Tatsächliche Limits: 33 oder 100 Links, 720p oder 1080p, 10 oder 60 Minuten, 120 '
                             'Links pro Stunde und 500 im Monat am Konto.',
                     'h1': 'Download-Limits auf dieser Seite',
                     'lead': 'Das sind die Limits, die der Server wirklich durchsetzt. Sie gelten für jedes '
                             'unterstützte Netz, auch in einer gemischten Liste.',
                     'crumb': 'Limits',
                     'tool': True,
                     'howto': [('Links einfügen',
                                'Fügen Sie auf der kostenlosen Seite bis zu 33 öffentliche Links hinzu, oder 100 '
                                'mit Premium.'),
                               ('Limits prüfen',
                                'Ein zu langes oder zu großes Video wird abgelehnt; die anderen Zeilen werden '
                                'trotzdem fertig.'),
                               ('Eine ZIP herunterladen',
                                'Tippen Sie auf Herunterladen und lassen Sie den Tab offen.')],
                     'sections': [['Kostenlos, ohne Konto',
                                   '<ul><li>Bis zu 33 Links in einem Auftrag.</li><li>Video bis 720p. Bei einem '
                                   'Hochformat-Video wie einem YouTube-Short heißt das bis zu 720×1280 (die Kappe '
                                   'gilt für die kürzere Seite).</li><li>Etwa 10 Minuten pro Video (600 '
                                   'Sekunden).</li><li>Etwa 120 Links pro Stunde von einer Adresse.</li><li>Fotos '
                                   'und Karussell-Folien werden im Auto-Modus als Bilder '
                                   'gespeichert.</li><li>Keine Anmeldung bei Instagram, YouTube oder den anderen '
                                   'Seiten, deshalb werden private Beiträge und Stories übersprungen.</li></ul>'],
                                  ['Premium',
                                   'Premium kostet 28 $ im Monat oder 120 $ im Jahr. Es erlaubt 100 Links auf '
                                   'einmal, Video bis 1080p und etwa 60 Minuten (3600 Sekunden) pro Video. Ihr '
                                   'Auftrag läuft vor kostenlosen Aufträgen. Der Monats- und der Jahresplan '
                                   'enthalten 500 Links je Kalendermonat, gezählt in UTC für das angemeldete '
                                   'Konto. Nach dieser Kappe laufen Downloads zu den kostenlosen Limits weiter, '
                                   'bis der Monat neu beginnt. Werbung ist derzeit für alle Besucher aus, auch auf '
                                   'der kostenlosen Seite.'],
                                  ['Was kein Tarif-Limit ist',
                                   'Eine Seite kann eine öffentliche Anfrage trotzdem ablehnen: '
                                   'Instagram-Drosselung, ein gelöschter Beitrag, eine Regionssperre oder eine '
                                   'Dailymotion-Datei, die ohne Anmeldung nur 288p ist. Premium hebt diese Hürden '
                                   'nicht. Altersbeschränkte YouTube-Videos, die ein Google-Konto brauchen, '
                                   'bleiben in beiden Tarifen unerreichbar.',
                                   'Siehe <a href="/pricing/">Preise</a>, <a '
                                   'href="/troubleshooting/">Download-Fehler</a> und die <a href="/faq/">häufigen '
                                   'Fragen</a>.']],
                     'faq': [('Gelten die 500 Monatslinks ohne Anmeldung?',
                              'Die Kappe von 500 wird am angemeldeten Konto gezählt. Ein nicht angemeldeter '
                              'Besucher ist durch den 33-Link-Auftrag und die Kappe von etwa 120 Links pro Stunde '
                              'begrenzt.'),
                             ('Reicht 720p für Shorts?',
                              'Ein Short ist hochkant. Bis 720p heißt auf dieser Seite bis zu 720×1280 auf der '
                              'kostenlosen Seite, nicht ein 360p-Quadrat.'),
                             ('Schaltet Premium private Beiträge frei?',
                              'Nein. Kein Tarif meldet sich bei den sozialen Netzen an.')]},
        '/faq/': {'title': 'Häufige Fragen | Bulk Media Downloader',
                  'desc': 'Antworten zu unterstützten Seiten, kostenlosen Limits, Premium für 28 $ im Monat oder '
                          '120 $ im Jahr und der Kappe von 500 Links im Monat.',
                  'h1': 'Häufig gestellte Fragen',
                  'lead': 'Kurze Antworten zum Sammel-Downloader. Das Feld unten ist dasselbe Werkzeug wie auf der '
                          'Startseite: fügen Sie bis zu 33 öffentliche Links hinzu und speichern Sie eine ZIP.',
                  'crumb': 'Häufige Fragen',
                  'tool': True,
                  'howto': [('Links einfügen',
                             'Fügen Sie öffentliche YouTube-, Instagram-, TikTok- oder andere unterstützte Links '
                             'hinzu, bis zu 33 auf der kostenlosen Seite.'),
                            ('Ein Format wählen',
                             'Lassen Sie Auto bei einer gemischten Liste, oder wählen Sie MP4 oder MP3.'),
                            ('Eine ZIP herunterladen',
                             'Tippen Sie auf Herunterladen und lassen Sie den Tab offen, bis der Browser die ZIP '
                             'speichert.')],
                  'sections': [['Anleitungen nach Netz',
                                '<ul><li><a href="/how-to/youtube/">Mehrere YouTube-Videos auf einmal '
                                'herunterladen</a></li><li><a href="/how-to/instagram/">Mehrere Instagram-Videos '
                                'und -Fotos auf einmal herunterladen</a></li><li><a href="/how-to/tiktok/">Mehrere '
                                'TikTok-Videos auf einmal herunterladen</a></li><li><a '
                                'href="/how-to/facebook/">Mehrere Facebook-Videos auf einmal '
                                'herunterladen</a></li><li><a href="/how-to/x/">Mehrere X-Videos auf einmal '
                                'herunterladen</a></li><li><a href="/how-to/pinterest/">Mehrere Pinterest-Pins auf '
                                'einmal herunterladen</a></li><li><a href="/how-to/reddit/">Mehrere Reddit-Videos '
                                'auf einmal herunterladen</a></li><li><a href="/how-to/vimeo/">Mehrere '
                                'Vimeo-Videos auf einmal herunterladen</a></li><li><a '
                                'href="/how-to/dailymotion/">Mehrere Dailymotion-Videos auf einmal '
                                'herunterladen</a></li><li><a href="/how-to/imgur/">Mehrere Imgur-Dateien auf '
                                'einmal herunterladen</a></li><li><a href="/how-to/flickr/">Mehrere Flickr-Fotos '
                                'auf einmal herunterladen</a></li><li><a href="/how-to/wikimedia/">Mehrere '
                                'Wikimedia-Dateien auf einmal herunterladen</a></li></ul>',
                                'Preise und die monatliche Linkzahl stehen auch auf der <a '
                                'href="/pricing/">Preisseite</a>.']],
                  'faq': [('Was macht Bulk Media Downloader?',
                           'Es ist eine Website, die eine Liste öffentlicher Links als eine ZIP in Ihrem Browser '
                           'herunterlädt. Fügen Sie die Links ein, tippen Sie auf Herunterladen und speichern Sie '
                           'die Dateien, die funktioniert haben.'),
                          ('Welche Seiten kann ich nutzen?',
                           'YouTube, Instagram, TikTok, Facebook, X, Pinterest, Reddit, Vimeo, Dailymotion, '
                           'Wikimedia, Imgur und Flickr. Andere öffentliche Links werden angenommen, wenn der '
                           'Downloader sie lesen kann.'),
                          ('Ist es kostenlos?',
                           'Ja. Die kostenlose Seite erlaubt 33 Links auf einmal, Video bis 720p und etwa 10 '
                           'Minuten pro Video. Fotos werden als Bilder gespeichert, wenn die Seite sie liefert.'),
                          ('Was kostet Premium?',
                           'Premium kostet 28 $ im Monat oder 120 $ im Jahr. Zwölf Monate zu 28 $ wären 336 $, der '
                           'Jahresplan kostet also 120 $.'),
                          ('Wie viele Links enthält Premium?',
                           'Sowohl der Monats- als auch der Jahresplan enthalten 500 Links je Kalendermonat, '
                           'gezählt in UTC für das angemeldete Konto.'),
                          ('Was passiert nach 500 Links?',
                           'Downloads laufen weiter. Bis der Monat neu beginnt, nutzt der Auftrag die kostenlosen '
                           'Limits (33 Links auf einmal, 720p, etwa 10 Minuten). Werbung ist derzeit für alle '
                           'Besucher aus.'),
                          ('Muss ich etwas installieren?',
                           'Nein. Öffnen Sie den Downloader im Browser des Telefons oder Computers.'),
                          ('Kann ich private Beiträge herunterladen?',
                           'Nein. Die Seite meldet sich nicht an. Stories und Beiträge, die erst nach einer '
                           'Anmeldung erscheinen, werden übersprungen.'),
                          ('Was darf ich herunterladen?',
                           'Nur Inhalte, die Sie erstellt haben oder die Sie speichern dürfen. Sie verantworten, '
                           'was Sie herunterladen.'),
                          ('Wo wird die ZIP gespeichert?',
                           'Ihr Browser speichert sie, meist unter Downloads. Auf einem iPhone öffnet sie sich '
                           'über Dateien.')]},
        '/bulk-download-guide/': {'title': 'Viele Videos auf einmal herunterladen',
                                  'desc': 'So laden Sie viele Videos auf einmal von YouTube, Instagram, TikTok und '
                                          'mehr: bis zu 33 Links, gemischte Netze, eine ZIP.',
                                  'h1': 'Viele Videos auf einmal herunterladen',
                                  'lead': 'Diese Seite ist ein Sammel-Downloader für mehrere soziale Netze, kein '
                                          'Einzellink-Werkzeug und keine reine TikTok-Seite. Fügen Sie bis zu 33 '
                                          'öffentliche Links ein, mischen Sie die Netze und speichern Sie eine '
                                          'ZIP.',
                                  'crumb': 'Leitfaden zum Sammeldownload',
                                  'tool': True,
                                  'howto': [('Öffentliche Links kopieren',
                                             'Nutzen Sie Teilen und Link kopieren oder die Adressleiste, auf jeder '
                                             'Seite.'),
                                            ('Die Liste aufbauen',
                                             'Fügen Sie bis zu 33 Links hinzu, von einem Netz oder von mehreren, '
                                             'in beliebiger Reihenfolge.'),
                                            ('Eine ZIP herunterladen',
                                             'Tippen Sie auf Herunterladen. Erfolgreiche Dateien und failures.txt '
                                             'landen in einer ZIP.')],
                                  'sections': [['Warum eine Liste besser ist als ein Link nach dem anderen',
                                                'Die meisten Downloader, auch bekannte reine TikTok-Seiten, nehmen '
                                                'eine einzige Adresse und geben eine einzige Datei zurück. Haben '
                                                'Sie zwanzig Reels, zwanzig TikToks und ein paar YouTube-Videos, '
                                                'wiederholen Sie dieselben Schritte dutzendfach. Hier ist die '
                                                'Liste die Aufgabe: fügen Sie jeden Link hinzu oder einen Block in '
                                                'ein Feld, und tippen Sie einmal auf Herunterladen.'],
                                               ['Netze in derselben ZIP mischen',
                                                'Ein Auftrag kann YouTube (Videos und Shorts), Instagram (Reels, '
                                                'Videos, Fotos, Karussells), TikTok (Videos und Foto-Diashows), '
                                                'Facebook, X, Pinterest, Reddit, Vimeo, Dailymotion, Wikimedia, '
                                                'Imgur und Flickr enthalten. Auto lässt Videos als MP4 und Fotos '
                                                'als Bilder. Eine ZIP kommt in Ihrem Browser an; gescheiterte '
                                                'Adressen stehen in failures.txt.'],
                                               ['Schritte',
                                                '<ol><li>Öffnen Sie auf jeder Seite den öffentlichen Beitrag und '
                                                'kopieren Sie den Link (Teilen, dann Link kopieren, oder die '
                                                'Adressleiste).</li><li>Fügen Sie den ersten Link ein. Tippen Sie '
                                                'auf Link hinzufügen für den nächsten, oder fügen Sie mehrere '
                                                'Links auf einmal ein, damit sie sich in Zeilen teilen. Die '
                                                'kostenlose Seite erlaubt 33 Zeilen.</li><li>Lassen Sie Auto, '
                                                'außer Sie wollen nur MP4 oder nur MP3.</li><li>Tippen Sie auf '
                                                'Herunterladen und lassen Sie den Tab offen, bis der Browser die '
                                                'ZIP speichert.</li></ol>'],
                                               ['Limits, die Sie einplanen sollten',
                                                'Kostenlos: 720p, etwa 10 Minuten pro Video, 33 Links, etwa 120 '
                                                'Links pro Stunde von einer Adresse. Premium (28 $ im Monat oder '
                                                '120 $ im Jahr): 1080p, etwa 60 Minuten, 100 Links auf einmal, 500 '
                                                'Links je Kalendermonat für das angemeldete Konto. Private '
                                                'Beiträge, Stories und Videos, die eine Anmeldung verlangen, '
                                                'werden in beiden Tarifen übersprungen.',
                                                'Anleitungen nach Seite: <a href="/how-to/youtube/">YouTube</a>, '
                                                '<a href="/how-to/instagram/">Instagram</a>, <a '
                                                'href="/how-to/tiktok/">TikTok</a>, <a '
                                                'href="/how-to/facebook/">Facebook</a>, <a '
                                                'href="/how-to/x/">X</a>. Auch <a '
                                                'href="/supported-sites/">unterstützte Seiten</a> und <a '
                                                'href="/compare-downloaders/">der Vergleich mit '
                                                'Einzellink-Tools</a>.']],
                                  'faq': [('Kann ich Instagram und YouTube in einem Auftrag mischen?',
                                           'Ja. Das ist der Hauptunterschied zu einem Downloader für nur ein Netz '
                                           'oder nur einen Link.'),
                                          ('Was steckt in der ZIP?',
                                           'Die Dateien, die funktioniert haben, so benannt, dass Sie sie '
                                           'unterscheiden können, plus failures.txt für die Zeilen, die nicht '
                                           'geklappt haben.'),
                                          ('Brauche ich eine Erweiterung?',
                                           'Nein. Das Feld auf dieser Seite ist der Downloader.')]},
        '/supported-sites/': {'title': 'Unterstützte Seiten für den Sammeldownload',
                              'desc': 'Seiten dieses Downloaders: YouTube, Instagram, TikTok, Facebook, X, '
                                      'Pinterest, Reddit, Vimeo, Dailymotion, Wikimedia, Imgur und Flickr.',
                              'h1': 'Unterstützte Seiten für den Sammeldownload',
                              'lead': 'Jede Seite unten kann dieselbe Liste teilen, bis zu 33 Links auf der '
                                      'kostenlosen Seite, und in einer ZIP landen. Das ist ein Sammel-Downloader '
                                      'für mehrere Netze, keine reine TikTok-Seite.',
                              'crumb': 'Unterstützte Seiten',
                              'tool': True,
                              'howto': [('Einen öffentlichen Link kopieren',
                                         'Nutzen Sie einen Link von einer unterstützten Seite aus der Liste auf '
                                         'dieser Seite.'),
                                        ('Bis zu 33 Links einfügen', 'Sie können Netze in einem Auftrag mischen.'),
                                        ('Eine ZIP herunterladen', 'Tippen Sie oben im Feld auf Herunterladen.')],
                              'sections': [['Video- und Foto-Netze',
                                            '<ul><li><a href="/youtube-downloader/">YouTube</a> — öffentliche '
                                            'Videos und Shorts als MP4 oder MP3. Ein Playlist-Link speichert '
                                            'dieses eine Video, nicht die ganze Liste. Altersbeschränkte Videos, '
                                            'die eine Anmeldung verlangen, werden übersprungen.</li><li><a '
                                            'href="/instagram-downloader/">Instagram</a> — öffentliche Reels, '
                                            'Videobeiträge, Fotos und Karussell-Folien. Keine Stories, Highlights '
                                            'oder privaten Konten.</li><li><a '
                                            'href="/tiktok-downloader/">TikTok</a> — öffentliche Videos, meist '
                                            'ohne Wasserzeichen, wenn TikTok diese Datei ausliefert, und '
                                            'Foto-Diashows. Keine Stories.</li><li><a '
                                            'href="/facebook-downloader/">Facebook</a> — öffentliche Videos (eine '
                                            'Datei, HD wenn vorhanden) und öffentliche Fotos.</li><li><a '
                                            'href="/twitter-downloader/">X (Twitter)</a> — öffentliche Videos und '
                                            'Bilder.</li><li><a href="/pinterest-downloader/">Pinterest</a> — '
                                            'öffentliche Pins: Bild, Karussell-Folien oder Video.</li><li><a '
                                            'href="/reddit-downloader/">Reddit</a> — öffentliche Videos, Bilder '
                                            'und Galerien, ohne Reddit-Anmeldung.</li><li><a '
                                            'href="/vimeo-downloader/">Vimeo</a> — öffentliche Videos als MP4 oder '
                                            'MP3. Nur nach Anmeldung sichtbare Vimeo-Videos werden '
                                            'übersprungen.</li><li><a '
                                            'href="/dailymotion-downloader/">Dailymotion</a> — öffentliche Videos. '
                                            'Ohne Dailymotion-Anmeldung ist die öffentliche Datei oft nur '
                                            '288p.</li></ul>'],
                                           ['Bildarchive',
                                            '<ul><li><a href="/wikimedia-downloader/">Wikimedia</a> — die aktuelle '
                                            'öffentliche Datei einer Commons- oder Wikipedia-Dateiseite, keine '
                                            'alten Versionen.</li><li><a href="/imgur-downloader/">Imgur</a> — '
                                            'öffentliche Bilder, Alben und Videos.</li><li><a '
                                            'href="/flickr-downloader/">Flickr</a> — öffentliche Fotos, auch mit '
                                            'kurzen flic.kr-Links.</li></ul>'],
                                           ['Was kein Tarif ergänzen kann',
                                            'Die Seite meldet sich nicht an, deshalb bleiben private Beiträge, '
                                            'Mitglieder-Videos und Stories unerreichbar. Andere öffentliche Links '
                                            'können trotzdem funktionieren, wenn der Downloader sie lesen kann, '
                                            'aber die Liste oben ist das, was wir testen und dokumentieren. Laden '
                                            'Sie nur herunter, was Sie speichern dürfen.',
                                            '<a href="/bulk-download-guide/">Leitfaden zum Sammeldownload</a> · <a '
                                            'href="/limits/">Limits</a> · <a href="/how-to/youtube/">Anleitungen '
                                            'nach Seite</a>']],
                              'faq': [('Kann ich alle zwölf Netze in einer Liste mischen?',
                                       'Ja. Bis zu 33 Links auf der kostenlosen Seite, aus jeder Mischung der '
                                       'dokumentierten Seiten, in einer ZIP.'),
                                      ('Lädt ein Playlist-, Board- oder Profil-Link alles herunter?',
                                       'Nein. Es wird nur die Datei dieser Adresse gespeichert. Kopieren Sie jeden '
                                       'gewünschten Beitrag oder jede Datei.'),
                                      ('Werden Stories unterstützt?',
                                       'Nein. Die Seite meldet sich nicht an, deshalb werden Stories, Highlights '
                                       'und private Beiträge übersprungen.')]},
        '/compare-downloaders/': {'title': 'Sammeldownload im Vergleich zum Einzellink',
                                  'desc': 'Worin sich dieser Multi-Netz-Downloader von Einzellink- oder reinen '
                                          'TikTok-Tools unterscheidet: 33 Links, gemischte Netze, eine ZIP.',
                                  'h1': 'Sammeldownload und mehrere Netze, statt eines Links nach dem anderen',
                                  'lead': 'Viele bekannte Downloader nehmen einen einzigen Link aus einem einzigen '
                                          'Netz. Diese Seite ist für eine Liste gebaut: bis zu 33 öffentliche '
                                          'Links, aus mehreren sozialen Netzen, gespeichert als eine ZIP.',
                                  'crumb': 'Downloader vergleichen',
                                  'tool': True,
                                  'howto': [('Eine Liste einfügen, nicht einen Link',
                                             'Fügen Sie öffentliche Links von einer oder mehreren unterstützten '
                                             'Seiten hinzu, bis zu 33 auf der kostenlosen Seite.'),
                                            ('Eine ZIP herunterladen',
                                             'Tippen Sie auf Herunterladen. Gemischte Netze landen trotzdem in '
                                             'einem Archiv.')],
                                  'sections': [['Wofür diese Seite da ist',
                                                'Wenn Sie regelmäßig viele öffentliche Videos oder Fotos speichern '
                                                '— einen Ordner voll Reels, eine Mischung aus TikToks und '
                                                'YouTube-Clips, eine Reihe Reddit- oder Flickr-Dateien — zwingt '
                                                'Sie ein Einzellink-Tool, dieselben Schritte aus Einfügen und '
                                                'Warten für jede Adresse zu wiederholen. Hier bauen Sie die Liste '
                                                'einmal. Gemischte Netze sind erlaubt. Fehlgeschlagene Zeilen '
                                                'werden gemeldet; der Rest wird trotzdem fertig.'],
                                               ['Was eine reine TikTok-Seite gut kann',
                                                'Ein reiner TikTok-Downloader kann passen, wenn Sie genau eine '
                                                'TikTok-Adresse haben und nur dieses Netz brauchen. Diese Seite '
                                                'speichert öffentliche TikTok-Videos ebenfalls (und kann viele auf '
                                                'einmal nehmen), ist aber nicht auf TikTok beschränkt. Wenn Sie '
                                                'Instagram, YouTube, Facebook, X oder eine Mischung im selben '
                                                'Auftrag brauchen, erledigt eine reine TikTok-Seite diese Aufgabe '
                                                'nicht.'],
                                               ['Ehrlich benannte Limits',
                                                'Diese Seite meldet sich nicht an und kann deshalb keine privaten '
                                                'Beiträge, keine Stories und keine altersbeschränkten '
                                                'YouTube-Videos speichern, die ein Google-Konto brauchen. Manche '
                                                'Einzellink-Seiten scheinen einen geschützten Beitrag zu öffnen, '
                                                'wenn sie eigene Konten nutzen; das tun wir hier nicht. '
                                                'Dailymotion liefert ohne Anmeldung oft nur 288p. Die kostenlose '
                                                'Qualität endet bei 720p und etwa 10 Minuten. Diese Grenzen stehen '
                                                'unter <a href="/limits/">Limits</a> und <a '
                                                'href="/troubleshooting/">Download-Fehler</a>.'],
                                               ['Werbung und Erweiterungen',
                                                'Werbung ist derzeit auf allen Seiten aus. Es gibt keine '
                                                'Weiterleitung beim Laden und kein vollflächiges Interstitial. Sie '
                                                'installieren keine Browser-Erweiterung. Die ZIP entsteht in Ihrem '
                                                'Browser.',
                                                'Öffnen Sie den <a href="/">Sammel-Downloader</a>, lesen Sie den '
                                                '<a href="/bulk-download-guide/">Leitfaden</a> oder gehen Sie zu '
                                                'einer Netzseite wie <a href="/tiktok-downloader/">TikTok</a>, <a '
                                                'href="/instagram-downloader/">Instagram</a> oder <a '
                                                'href="/youtube-downloader/">YouTube</a>.']],
                                  'faq': [('Ist das nur für TikTok?',
                                           'Nein. TikTok ist eines von zwölf dokumentierten Netzen, und Sie können '
                                           'sie in einem Auftrag mischen.'),
                                          ('Wie viele Links kann ich einfügen?',
                                           '33 auf der kostenlosen Seite, 100 mit Premium, in einer ZIP.'),
                                          ('Behaupten Sie, schneller als jede andere Seite zu sein?',
                                           'Nein. Die Geschwindigkeit hängt vom Quellnetz und von der Datei ab. '
                                           'Der Unterschied, den wir festhalten, ist die Liste: viele Links, '
                                           'mehrere Netze, eine ZIP.')]}},
 'it': {'/troubleshooting/': {'title': 'Risolvere gli errori di download in blocco',
                              'desc': 'Cosa fare se un link non va: post privati, limiti di durata, blocchi, righe '
                                      'non riuscite e lo ZIP. Spiegato per questo sito.',
                              'h1': 'Risolvere gli errori di download in blocco',
                              'lead': 'Quando un link dell’elenco non va a buon fine, gli altri devono comunque '
                                      'terminare. Il motivo è su quella riga e in failures.txt dentro lo ZIP. '
                                      'Questa pagina elenca i messaggi che questo sito mostra davvero.',
                              'crumb': 'Errori di download',
                              'tool': True,
                              'howto': [('Incolla i link pubblici',
                                         'Aggiungi o incolla gli indirizzi che non hanno funzionato, o un elenco '
                                         'nuovo, fino a 33 nella pagina gratuita.'),
                                        ('Scarica di nuovo',
                                         'Tocca Scarica e tieni aperta la scheda. Se hai già la maggior parte dei '
                                         'file, riprova solo le righe non riuscite.'),
                                        ('Leggi la riga e failures.txt',
                                         'Il motivo è su quella riga e in failures.txt dentro lo ZIP.')],
                              'sections': [['Leggi la riga, non solo lo ZIP',
                                            'Ogni link ha un proprio stato. Una riga non riuscita non annulla il '
                                            'lotto. Quando lo ZIP è pronto, failures.txt elenca gli indirizzi che '
                                            'non hanno funzionato. Riprova solo quei link, oppure aspetta se il '
                                            'sito sta limitando i download.'],
                                           ['Post privati, con accesso o con limite di età',
                                            'Questo sito non accede mai a YouTube, Instagram, TikTok o alle altre '
                                            'reti. Se un post è privato, solo per gli amici, solo per i membri o '
                                            'visibile dopo l’accesso, non si può salvare. I video YouTube con '
                                            'limite di età che chiedono un account Google vengono saltati per lo '
                                            'stesso motivo. Stories e Highlights non sono supportati. Usa un link '
                                            'pubblico che si apre in una finestra privata del browser, senza '
                                            'account.'],
                                           ['Durata, qualità e limite orario',
                                            'Nella pagina gratuita un video più lungo di circa 10 minuti viene '
                                            'rifiutato e la qualità arriva fino a 720p (720×1280 per uno Short '
                                            'verticale). Un lotto si ferma a 33 link. Dallo stesso indirizzo puoi '
                                            'avviare circa 120 link all’ora. Premium consente circa 60 minuti, '
                                            '1080p e 100 link alla volta, con 500 link ogni mese solare (UTC) per '
                                            'l’account con accesso. Dopo quel tetto mensile puoi continuare a '
                                            'scaricare, con i limiti gratuiti, fino al reset del mese.'],
                                           ['«Il sito sta limitando i download in questo momento»',
                                            'Instagram, e a volte altri siti, rallentano o bloccano gli indirizzi '
                                            'dei data center. Aspetta qualche minuto e riprova solo le righe non '
                                            'riuscite. Non reinviare tutto l’elenco più e più volte, altrimenti '
                                            'raggiungerai anche il tetto orario.'],
                                           ['«In questo post non è stato trovato nulla da scaricare»',
                                            'Il post potrebbe non avere un file pubblico, il sito potrebbe aver '
                                            'cambiato la pagina, oppure si è verificato un breve problema su '
                                            'YouTube. Riprova solo quel link. Se continua a fallire, il file non è '
                                            'disponibile per un visitatore senza accesso.'],
                                           ['Lo ZIP non compare',
                                            'Tieni aperta la scheda finché il browser non salva il file. Sul '
                                            'computer di solito finisce in Download. Su iPhone, guarda in File. Se '
                                            'lo ZIP non può essere creato, la pagina lo indica; tocca di nuovo '
                                            'Scarica. I file che il server ha dovuto tenere vengono cancellati '
                                            'circa un’ora dopo che lo ZIP è pronto, quindi salvalo prima.',
                                            'Più dettagli: <a href="/limits/">limiti</a>, <a '
                                            'href="/how-to/youtube/">YouTube</a>, <a '
                                            'href="/how-to/instagram/">Instagram</a>, <a '
                                            'href="/how-to/tiktok/">TikTok</a>, <a href="/faq/">domande '
                                            'frequenti</a>.']],
                              'faq': [('Perché sono falliti solo alcuni link?',
                                       'Ogni link viene trattato da solo. I post privati, troppo lunghi o bloccati '
                                       'falliscono; il resto entra comunque nello ZIP.'),
                                      ('Posso scaricare le Stories di Instagram?',
                                       'No. Il sito non effettua l’accesso, quindi Stories e Highlights vengono '
                                       'saltati.'),
                                      ('Dailymotion si vede in bassa qualità',
                                       'Senza accesso a Dailymotion il file pubblico è spesso a 288p. È un limite '
                                       'di quella rete, non un’opzione Premium mancante.'),
                                      ('A chi chiedo un rimborso?',
                                       'Vedi la <a href="/refund/">politica di rimborso</a>. Il gestore dei '
                                       'pagamenti indicato sulla ricevuta si occupa dei rimborsi.')]},
        '/limits/': {'title': 'Limiti gratuiti e Premium di questo sito',
                     'desc': 'Limiti reali: 33 o 100 link, 720p o 1080p, 10 o 60 minuti, 120 link all’ora e 500 al '
                             'mese sull’account con accesso.',
                     'h1': 'Limiti di download su questo sito',
                     'lead': 'Questi sono i limiti che il server applica davvero. Valgono per tutte le reti '
                             'supportate, anche in un elenco misto.',
                     'crumb': 'Limiti',
                     'tool': True,
                     'howto': [('Incolla i link',
                                'Aggiungi fino a 33 link pubblici nella pagina gratuita, o 100 con Premium.'),
                               ('Controlla i limiti',
                                'Un video troppo lungo o troppo pesante viene rifiutato; le altre righe finiscono '
                                'lo stesso.'),
                               ('Scarica uno ZIP', 'Tocca Scarica e tieni aperta la scheda.')],
                     'sections': [['Gratuito, senza account',
                                   '<ul><li>Fino a 33 link in un lotto.</li><li>Video fino a 720p. Per un video '
                                   'verticale, come uno Short di YouTube, significa fino a 720×1280 (il tetto è il '
                                   'lato più corto).</li><li>Circa 10 minuti per video (600 '
                                   'secondi).</li><li>Circa 120 link all’ora da un indirizzo.</li><li>Foto e '
                                   'diapositive di un carosello vengono salvate come immagini in modalità '
                                   'Auto.</li><li>Nessun accesso a Instagram, YouTube o agli altri siti, quindi i '
                                   'post privati e le Stories vengono saltati.</li></ul>'],
                                  ['Premium',
                                   'Premium costa 28 $ al mese o 120 $ all’anno. Consente 100 link alla volta, '
                                   'video fino a 1080p e circa 60 minuti (3600 secondi) per video. Il tuo lotto '
                                   'parte prima dei lotti gratuiti. Il piano mensile e quello annuale includono '
                                   '500 link ogni mese solare, conteggiati in UTC per l’account con accesso. Dopo '
                                   'quel tetto i download continuano con i limiti gratuiti fino al reset del mese. '
                                   'Gli annunci sono al momento disattivati per tutti i visitatori, anche nella '
                                   'pagina gratuita.'],
                                  ['Cosa non è un limite del piano',
                                   'Un sito può comunque rifiutare una richiesta pubblica: un limite di frequenza '
                                   'di Instagram, un post cancellato, un blocco regionale o un file Dailymotion '
                                   'che, senza accesso, è solo a 288p. Premium non alza queste barriere. I video '
                                   'YouTube con limite di età che richiedono un account Google restano '
                                   'indisponibili in entrambi i piani.',
                                   'Vedi <a href="/pricing/">prezzi</a>, <a href="/troubleshooting/">errori di '
                                   'download</a> e le <a href="/faq/">domande frequenti</a>.']],
                     'faq': [('I 500 link mensili valgono se non ho fatto l’accesso?',
                              'Il tetto di 500 si conta sull’account con accesso. Un visitatore senza accesso è '
                              'limitato dal lotto di 33 e dal tetto di circa 120 link all’ora.'),
                             ('720p basta per gli Short?',
                              'Uno Short è verticale. Fino a 720p su questo sito significa fino a 720×1280 nella '
                              'pagina gratuita, non un quadrato a 360p.'),
                             ('Premium sblocca i post privati?', 'No. Nessun piano accede ai social network.')]},
        '/faq/': {'title': 'Domande frequenti | Bulk Media Downloader',
                  'desc': 'Risposte su siti supportati, limiti gratuiti, Premium a 28 $ al mese o 120 $ all’anno e '
                          'il tetto di 500 link al mese.',
                  'h1': 'Domande frequenti',
                  'lead': 'Risposte brevi sul downloader in blocco. Il riquadro qui sotto è lo stesso della pagina '
                          'iniziale: aggiungi fino a 33 link pubblici e salva uno ZIP.',
                  'crumb': 'Domande frequenti',
                  'tool': True,
                  'howto': [('Incolla i link',
                             'Aggiungi link pubblici di YouTube, Instagram, TikTok o altre reti supportate, fino a '
                             '33 nella pagina gratuita.'),
                            ('Scegli un formato', 'Lascia Auto in un elenco misto, oppure scegli MP4 o MP3.'),
                            ('Scarica uno ZIP',
                             'Tocca Scarica e tieni aperta la scheda finché il browser non salva lo ZIP.')],
                  'sections': [['Guide per rete',
                                '<ul><li><a href="/how-to/youtube/">Come scaricare molti video di YouTube in una '
                                'volta</a></li><li><a href="/how-to/instagram/">Come scaricare molti video e foto '
                                'di Instagram in una volta</a></li><li><a href="/how-to/tiktok/">Come scaricare '
                                'molti video di TikTok in una volta</a></li><li><a href="/how-to/facebook/">Come '
                                'scaricare molti video di Facebook in una volta</a></li><li><a '
                                'href="/how-to/x/">Come scaricare molti video di X in una volta</a></li><li><a '
                                'href="/how-to/pinterest/">Come scaricare molti pin di Pinterest in una '
                                'volta</a></li><li><a href="/how-to/reddit/">Come scaricare molti video di Reddit '
                                'in una volta</a></li><li><a href="/how-to/vimeo/">Come scaricare molti video di '
                                'Vimeo in una volta</a></li><li><a href="/how-to/dailymotion/">Come scaricare '
                                'molti video di Dailymotion in una volta</a></li><li><a href="/how-to/imgur/">Come '
                                'scaricare molti file di Imgur in una volta</a></li><li><a '
                                'href="/how-to/flickr/">Come scaricare molte foto di Flickr in una '
                                'volta</a></li><li><a href="/how-to/wikimedia/">Come scaricare molti file di '
                                'Wikimedia in una volta</a></li></ul>',
                                'I prezzi e il conteggio mensile dei link sono anche nella <a '
                                'href="/pricing/">pagina dei prezzi</a>.']],
                  'faq': [('Che cosa fa Bulk Media Downloader?',
                           'È un sito che scarica un elenco di link pubblici come uno ZIP nel browser. Incolla i '
                           'link, tocca Scarica e salva i file che hanno funzionato.'),
                          ('Quali siti posso usare?',
                           'YouTube, Instagram, TikTok, Facebook, X, Pinterest, Reddit, Vimeo, Dailymotion, '
                           'Wikimedia, Imgur e Flickr. Altri link pubblici vengono accettati quando il downloader '
                           'riesce a leggerli.'),
                          ('È gratis?',
                           'Sì. La pagina gratuita consente 33 link alla volta, video fino a 720p e circa 10 '
                           'minuti per video. Le foto vengono salvate come immagini quando il sito le fornisce.'),
                          ('Quanto costa Premium?',
                           'Premium costa 28 $ al mese o 120 $ all’anno. Dodici mesi a 28 $ sarebbero 336 $, '
                           'quindi il piano annuale è 120 $.'),
                          ('Quanti link include Premium?',
                           'Sia il piano mensile sia quello annuale includono 500 link ogni mese solare, '
                           'conteggiati in UTC per l’account con accesso.'),
                          ('Che succede dopo 500 link?',
                           'I download continuano. Fino al reset del mese, il lotto usa i limiti gratuiti (33 link '
                           'alla volta, 720p, circa 10 minuti). Gli annunci sono al momento disattivati per tutti '
                           'i visitatori.'),
                          ('Devo installare qualcosa?',
                           'No. Apri il downloader nel browser del telefono o del computer.'),
                          ('Posso scaricare post privati?',
                           'No. Il sito non effettua l’accesso. Le Stories e i post che compaiono solo dopo '
                           'l’accesso vengono saltati.'),
                          ('Che cosa ho il diritto di scaricare?',
                           'Solo i contenuti che hai creato o che hai il diritto di conservare. Sei responsabile '
                           'di ciò che scarichi.'),
                          ('Dove viene salvato lo ZIP?',
                           'Lo salva il browser, di solito in Download. Su iPhone si apre da File.')]},
        '/bulk-download-guide/': {'title': 'Come scaricare molti video in una volta',
                                  'desc': 'Come scaricare molti video in una volta da YouTube, Instagram, TikTok e '
                                          'altri: fino a 33 link, più reti e un solo ZIP.',
                                  'h1': 'Come scaricare molti video in una volta',
                                  'lead': 'Questo sito è un downloader in blocco per diverse reti sociali, non uno '
                                          'strumento da un solo link e non una pagina solo per TikTok. Incolla '
                                          'fino a 33 link pubblici, mescola le reti e salva uno ZIP.',
                                  'crumb': 'Guida al download in blocco',
                                  'tool': True,
                                  'howto': [('Copia link pubblici',
                                             'Usa Condividi e Copia link, oppure la barra degli indirizzi, su ogni '
                                             'sito.'),
                                            ('Prepara l’elenco',
                                             'Aggiungi fino a 33 link, di una rete o di più reti, in qualsiasi '
                                             'ordine.'),
                                            ('Scarica uno ZIP',
                                             'Tocca Scarica. I file riusciti e failures.txt finiscono in un solo '
                                             'ZIP.')],
                                  'sections': [['Perché un elenco batte un link alla volta',
                                                'La maggior parte dei downloader, compresi siti noti solo per '
                                                'TikTok, prende un solo indirizzo e ti consegna un solo file. Se '
                                                'hai venti Reel, venti TikTok e alcuni video di YouTube, '
                                                'ripeteresti gli stessi passaggi decine di volte. Qui il lavoro è '
                                                'l’elenco: aggiungi ogni link, o incolla un blocco in un campo, e '
                                                'tocca Scarica una volta.'],
                                               ['Mescola le reti nello stesso ZIP',
                                                'Un lotto può includere YouTube (video e Shorts), Instagram (Reel, '
                                                'video, foto, caroselli), TikTok (video e sequenze di foto), '
                                                'Facebook, X, Pinterest, Reddit, Vimeo, Dailymotion, Wikimedia, '
                                                'Imgur e Flickr. Auto lascia i video in MP4 e le foto come '
                                                'immagini. Uno ZIP arriva nel browser; gli indirizzi non riusciti '
                                                'sono elencati in failures.txt.'],
                                               ['Passaggi',
                                                '<ol><li>Su ogni sito, apri il post pubblico e copia il link '
                                                '(Condividi e poi Copia link, o la barra degli '
                                                'indirizzi).</li><li>Incolla il primo link. Tocca Aggiungi link '
                                                'per il successivo, oppure incolla più link insieme perché si '
                                                'dividano in righe. La pagina gratuita accetta 33 '
                                                'righe.</li><li>Lascia Auto, a meno che tu voglia solo MP4 o solo '
                                                'MP3.</li><li>Tocca Scarica e tieni aperta la scheda finché il '
                                                'browser non salva lo ZIP.</li></ol>'],
                                               ['Limiti da tenere presenti',
                                                'Gratis: 720p, circa 10 minuti per video, 33 link, circa 120 link '
                                                'all’ora da un indirizzo. Premium (28 $ al mese o 120 $ all’anno): '
                                                '1080p, circa 60 minuti, 100 link alla volta, 500 link ogni mese '
                                                'solare per l’account con accesso. Post privati, Stories e video '
                                                'che richiedono l’accesso vengono saltati in entrambi i piani.',
                                                'Guide per sito: <a href="/how-to/youtube/">YouTube</a>, <a '
                                                'href="/how-to/instagram/">Instagram</a>, <a '
                                                'href="/how-to/tiktok/">TikTok</a>, <a '
                                                'href="/how-to/facebook/">Facebook</a>, <a '
                                                'href="/how-to/x/">X</a>. Anche <a href="/supported-sites/">siti '
                                                'supportati</a> e <a href="/compare-downloaders/">il confronto con '
                                                'gli strumenti da un solo link</a>.']],
                                  'faq': [('Posso mescolare Instagram e YouTube nello stesso lavoro?',
                                           'Sì. Questa è la differenza principale rispetto a un downloader di una '
                                           'sola rete o di un solo link.'),
                                          ('Che c’è nello ZIP?',
                                           'I file che hanno funzionato, con un nome per distinguerli, e '
                                           'failures.txt per le righe che non sono andate a buon fine.'),
                                          ('Serve un’estensione?',
                                           'No. Il riquadro in questa pagina è il downloader.')]},
        '/supported-sites/': {'title': 'Siti supportati per il download in blocco',
                              'desc': 'Siti di questo downloader: YouTube, Instagram, TikTok, Facebook, X, '
                                      'Pinterest, Reddit, Vimeo, Dailymotion, Wikimedia, Imgur e Flickr.',
                              'h1': 'Siti supportati per il download in blocco',
                              'lead': 'Ogni sito qui sotto può condividere lo stesso elenco, fino a 33 link nella '
                                      'pagina gratuita, e finire in uno ZIP. Questo è un downloader in blocco per '
                                      'più reti, non una pagina solo per TikTok.',
                              'crumb': 'Siti supportati',
                              'tool': True,
                              'howto': [('Copia un link pubblico',
                                         'Usa un link di qualsiasi sito dell’elenco in questa pagina.'),
                                        ('Incolla fino a 33 link', 'Puoi mescolare le reti in un solo lotto.'),
                                        ('Scarica uno ZIP', 'Tocca Scarica nel riquadro qui sopra.')],
                              'sections': [['Reti di video e foto',
                                            '<ul><li><a href="/youtube-downloader/">YouTube</a> — video e Shorts '
                                            'pubblici in MP4, o MP3. Un link a una playlist salva quel video, non '
                                            'l’intera lista. I video con limite di età che richiedono l’accesso '
                                            'vengono saltati.</li><li><a '
                                            'href="/instagram-downloader/">Instagram</a> — Reel, post video, foto '
                                            'e diapositive di carosello pubblici. Non Stories, Highlights o '
                                            'account privati.</li><li><a href="/tiktok-downloader/">TikTok</a> — '
                                            'video pubblici, in genere senza filigrana quando TikTok fornisce quel '
                                            'file, e sequenze di foto. Non Stories.</li><li><a '
                                            'href="/facebook-downloader/">Facebook</a> — video pubblici (un solo '
                                            'file, HD se esiste) e foto pubbliche.</li><li><a '
                                            'href="/twitter-downloader/">X (Twitter)</a> — video e immagini '
                                            'pubblici.</li><li><a href="/pinterest-downloader/">Pinterest</a> — '
                                            'pin pubblici: immagine, diapositive di carosello o video.</li><li><a '
                                            'href="/reddit-downloader/">Reddit</a> — video, immagini e gallerie '
                                            'pubblici, senza accesso a Reddit.</li><li><a '
                                            'href="/vimeo-downloader/">Vimeo</a> — video pubblici in MP4 o MP3. I '
                                            'video Vimeo che richiedono l’accesso vengono saltati.</li><li><a '
                                            'href="/dailymotion-downloader/">Dailymotion</a> — video pubblici. '
                                            'Senza accesso a Dailymotion il file pubblico è spesso solo a '
                                            '288p.</li></ul>'],
                                           ['Archivi di immagini',
                                            '<ul><li><a href="/wikimedia-downloader/">Wikimedia</a> — il file '
                                            'attuale di una pagina file pubblica di Commons o Wikipedia, non le '
                                            'revisioni vecchie.</li><li><a href="/imgur-downloader/">Imgur</a> — '
                                            'immagini, album e video pubblici.</li><li><a '
                                            'href="/flickr-downloader/">Flickr</a> — foto pubbliche, anche con i '
                                            'link corti flic.kr.</li></ul>'],
                                           ['Cosa nessun piano può aggiungere',
                                            'Il sito non effettua l’accesso, quindi post privati, video solo per i '
                                            'membri e Stories restano fuori portata. Altri link pubblici possono '
                                            'comunque funzionare se il downloader riesce a leggerli, ma l’elenco '
                                            'qui sopra è ciò che testiamo e documentiamo. Scarica solo ciò che hai '
                                            'il diritto di conservare.',
                                            '<a href="/bulk-download-guide/">Guida al download in blocco</a> · <a '
                                            'href="/limits/">limiti</a> · <a href="/how-to/youtube/">guide per '
                                            'sito</a>']],
                              'faq': [('Posso mescolare le dodici reti in un elenco?',
                                       'Sì. Fino a 33 link nella pagina gratuita, da qualsiasi mix dei siti '
                                       'documentati, in uno ZIP.'),
                                      ('Un link a playlist, bacheca o profilo scarica tutto?',
                                       'No. Viene salvato solo il file di quell’indirizzo. Copia ogni post o file '
                                       'che vuoi.'),
                                      ('Le Stories sono supportate?',
                                       'No. Il sito non effettua l’accesso, quindi Stories, Highlights e post '
                                       'privati vengono saltati.')]},
        '/compare-downloaders/': {'title': 'Download in blocco rispetto a un solo link',
                                  'desc': 'Come questo downloader multi-rete differisce dagli strumenti da un solo '
                                          'link o solo TikTok: 33 link, reti miste, uno ZIP.',
                                  'h1': 'In blocco e su più reti, rispetto a un link alla volta',
                                  'lead': 'Molti downloader noti prendono un solo link da una sola rete. Questo '
                                          'sito è pensato per un elenco: fino a 33 link pubblici, da diverse reti '
                                          'sociali, salvati in uno ZIP.',
                                  'crumb': 'Confronta i downloader',
                                  'tool': True,
                                  'howto': [('Incolla un elenco, non un solo link',
                                             'Aggiungi link pubblici da uno o più siti supportati, fino a 33 nella '
                                             'pagina gratuita.'),
                                            ('Scarica uno ZIP',
                                             'Tocca Scarica. Le reti miste finiscono comunque in un solo '
                                             'archivio.')],
                                  'sections': [['A che cosa serve questo sito',
                                                'Se salvi spesso molti video o foto pubblici — una cartella di '
                                                'Reel, un mix di TikTok e clip di YouTube, un insieme di file di '
                                                'Reddit o Flickr — uno strumento da un solo link ti fa ripetere '
                                                'gli stessi passaggi di incolla e attesa per ogni indirizzo. Qui '
                                                'prepari l’elenco una volta. Le reti miste sono ammesse. Le righe '
                                                'non riuscite vengono segnalate; il resto termina lo stesso.'],
                                               ['Che cosa fa bene un sito solo per TikTok',
                                                'Un downloader solo per TikTok può essere una buona scelta quando '
                                                'hai esattamente un indirizzo TikTok e ti interessa solo quella '
                                                'rete. Questo sito salva anche i video TikTok pubblici (e può '
                                                'prenderne molti alla volta), ma non è limitato a TikTok. Se ti '
                                                'servono Instagram, YouTube, Facebook, X o un mix nello stesso '
                                                'lavoro, una pagina solo per TikTok non fa quel lavoro.'],
                                               ['Limiti detti con chiarezza',
                                                'Questo sito non effettua l’accesso, quindi non può salvare post '
                                                'privati, Stories o video YouTube con limite di età che richiedono '
                                                'un account Google. Alcuni siti da un solo link possono sembrare '
                                                'in grado di aprire un post protetto se usano account propri; qui '
                                                'non lo facciamo. Dailymotion offre spesso solo 288p senza '
                                                'accesso. La qualità gratuita si ferma a 720p e circa 10 minuti. '
                                                'Queste restrizioni sono in <a href="/limits/">limiti</a> e in <a '
                                                'href="/troubleshooting/">errori di download</a>.'],
                                               ['Annunci ed estensioni',
                                                'Gli annunci sono al momento disattivati su tutte le pagine. Non '
                                                'c’è un reindirizzamento al caricamento né un interstiziale a '
                                                'tutto schermo. Non installi un’estensione del browser. Lo ZIP '
                                                'viene creato nel tuo browser.',
                                                'Apri il <a href="/">downloader in blocco</a>, leggi la <a '
                                                'href="/bulk-download-guide/">guida</a> oppure vai a una pagina di '
                                                'rete come <a href="/tiktok-downloader/">TikTok</a>, <a '
                                                'href="/instagram-downloader/">Instagram</a> o <a '
                                                'href="/youtube-downloader/">YouTube</a>.']],
                                  'faq': [('È solo per TikTok?',
                                           'No. TikTok è una delle dodici reti documentate e puoi mescolarle nello '
                                           'stesso lotto.'),
                                          ('Quanti link posso incollare?',
                                           '33 nella pagina gratuita, 100 con Premium, in uno ZIP.'),
                                          ('Sostenete di essere più veloci di qualsiasi altro sito?',
                                           'No. La velocità dipende dalla rete di origine e dal file. La '
                                           'differenza che documentiamo è l’elenco: molti link, più reti, uno '
                                           'ZIP.')]}},
 'id': {'/troubleshooting/': {'title': 'Memperbaiki error unduhan massal',
                              'desc': 'Yang harus dilakukan jika tautan gagal: postingan pribadi, batas durasi, '
                                      'pembatasan, baris gagal, dan ZIP. Khusus untuk situs ini.',
                              'h1': 'Memperbaiki error unduhan massal',
                              'lead': 'Jika satu tautan dalam daftar gagal, yang lain tetap harus selesai. '
                                      'Alasannya ada di baris itu dan di failures.txt di dalam ZIP. Halaman ini '
                                      'mencantumkan pesan yang benar-benar ditampilkan situs ini.',
                              'crumb': 'Error unduhan',
                              'tool': True,
                              'howto': [('Tempel tautan publik',
                                         'Tambahkan atau tempel alamat yang gagal, atau daftar baru, hingga 33 di '
                                         'halaman gratis.'),
                                        ('Unduh lagi',
                                         'Ketuk Unduh dan biarkan tab tetap terbuka. Jika sebagian besar berkas '
                                         'sudah ada, coba lagi hanya baris yang gagal.'),
                                        ('Baca baris dan failures.txt',
                                         'Alasannya ada di baris itu dan di failures.txt di dalam ZIP.')],
                              'sections': [['Baca barisnya, bukan hanya ZIP-nya',
                                            'Setiap tautan punya status sendiri. Baris yang gagal tidak '
                                            'membatalkan batch. Saat ZIP siap, failures.txt mencantumkan alamat '
                                            'yang tidak berhasil. Coba lagi hanya tautan itu, atau tunggu jika '
                                            'situs sedang membatasi unduhan.'],
                                           ['Postingan pribadi, yang perlu masuk, atau yang dibatasi usia',
                                            'Situs ini tidak pernah masuk ke YouTube, Instagram, TikTok, atau '
                                            'jaringan lain. Jika postingan bersifat pribadi, hanya untuk teman, '
                                            'hanya untuk anggota, atau hanya muncul setelah masuk, berkas itu '
                                            'tidak dapat disimpan. Video YouTube yang dibatasi usia dan meminta '
                                            'akun Google dilewati karena alasan yang sama. Stories dan Highlights '
                                            'tidak didukung. Gunakan tautan publik yang terbuka di jendela pribadi '
                                            'browser, tanpa akun.'],
                                           ['Durasi, kualitas, dan batas per jam',
                                            'Di halaman gratis, video yang lebih panjang dari sekitar 10 menit '
                                            'ditolak, dan kualitas berhenti di 720p (720×1280 untuk Short '
                                            'vertikal). Satu batch berhenti di 33 tautan. Dari satu alamat Anda '
                                            'dapat memulai sekitar 120 tautan per jam. Premium mengizinkan sekitar '
                                            '60 menit, 1080p, dan 100 tautan sekaligus, dengan 500 tautan setiap '
                                            'bulan kalender (UTC) untuk akun yang sudah masuk. Setelah batas '
                                            'bulanan itu Anda tetap dapat mengunduh, dengan batas gratis, sampai '
                                            'bulan dimulai lagi.'],
                                           ['“Situs sedang membatasi unduhan saat ini”',
                                            'Instagram, dan kadang situs lain, memperlambat atau memblokir alamat '
                                            'pusat data. Tunggu beberapa menit dan coba lagi hanya baris yang '
                                            'gagal. Jangan kirim ulang seluruh daftar berulang-ulang, atau Anda '
                                            'juga akan mencapai batas per jam.'],
                                           ['“Tidak ada yang dapat diunduh di postingan ini”',
                                            'Postingan itu mungkin tidak punya berkas publik, situsnya mungkin '
                                            'sudah berubah, atau terjadi gangguan singkat di YouTube. Coba lagi '
                                            'tautan itu saja. Jika terus gagal, berkas itu tidak tersedia bagi '
                                            'pengunjung yang tidak masuk.'],
                                           ['ZIP tidak muncul',
                                            'Biarkan tab tetap terbuka sampai browser menyimpan berkasnya. Di '
                                            'komputer biasanya masuk ke Downloads. Di iPhone, lihat di File. Jika '
                                            'ZIP tidak dapat dibuat, halaman akan mengatakannya; ketuk Unduh lagi. '
                                            'Berkas yang harus disimpan server dihapus sekitar satu jam setelah '
                                            'ZIP siap, jadi simpan ZIP-nya sebelumnya.',
                                            'Detail lainnya: <a href="/limits/">batas</a>, <a '
                                            'href="/how-to/youtube/">YouTube</a>, <a '
                                            'href="/how-to/instagram/">Instagram</a>, <a '
                                            'href="/how-to/tiktok/">TikTok</a>, <a href="/faq/">pertanyaan '
                                            'umum</a>.']],
                              'faq': [('Mengapa hanya sebagian tautan yang gagal?',
                                       'Setiap tautan ditangani sendiri. Postingan pribadi, terlalu panjang, atau '
                                       'yang diblokir gagal; yang lain tetap masuk ke ZIP.'),
                                      ('Bisakah saya mengunduh Stories Instagram?',
                                       'Tidak. Situs ini tidak masuk, jadi Stories dan Highlights dilewati.'),
                                      ('Dailymotion terlihat kualitasnya rendah',
                                       'Tanpa masuk ke Dailymotion, berkas publik sering hanya 288p. Itu batas '
                                       'jaringan itu, bukan sakelar Premium yang hilang.'),
                                      ('Kepada siapa saya meminta pengembalian dana?',
                                       'Lihat <a href="/refund/">kebijakan pengembalian dana</a>. Pemroses '
                                       'pembayaran pada tanda terima yang menangani pengembalian.')]},
        '/limits/': {'title': 'Batas gratis dan Premium di situs ini',
                     'desc': 'Batas yang benar-benar berlaku: 33 atau 100 tautan, 720p atau 1080p, 10 atau 60 '
                             'menit, 120 tautan per jam, dan 500 per bulan.',
                     'h1': 'Batas unduhan di situs ini',
                     'lead': 'Ini adalah batas yang benar-benar ditegakkan server. Berlaku untuk semua jaringan '
                             'yang didukung, termasuk daftar campuran.',
                     'crumb': 'Batas',
                     'tool': True,
                     'howto': [('Tempel tautannya',
                                'Tambahkan hingga 33 tautan publik di halaman gratis, atau 100 dengan Premium.'),
                               ('Periksa batasnya',
                                'Video yang terlalu panjang atau terlalu besar ditolak; baris lain tetap selesai.'),
                               ('Unduh satu ZIP', 'Ketuk Unduh dan biarkan tab tetap terbuka.')],
                     'sections': [['Gratis, tanpa akun',
                                   '<ul><li>Hingga 33 tautan dalam satu batch.</li><li>Video hingga 720p. Untuk '
                                   'video vertikal seperti YouTube Short, itu berarti hingga 720×1280 (batasnya '
                                   'adalah sisi yang lebih pendek).</li><li>Sekitar 10 menit per video (600 '
                                   'detik).</li><li>Sekitar 120 tautan per jam dari satu alamat.</li><li>Foto dan '
                                   'slide karusel disimpan sebagai gambar dalam mode Auto.</li><li>Tidak ada masuk '
                                   'ke Instagram, YouTube, atau situs lain, jadi postingan pribadi dan Stories '
                                   'dilewati.</li></ul>'],
                                  ['Premium',
                                   'Premium berharga US$28 per bulan atau US$120 per tahun. Mengizinkan 100 tautan '
                                   'sekaligus, video hingga 1080p, dan sekitar 60 menit (3600 detik) per video. '
                                   'Batch Anda berjalan mendahului batch gratis. Paket bulanan dan tahunan '
                                   'mencakup 500 tautan setiap bulan kalender, dihitung dalam UTC untuk akun yang '
                                   'sudah masuk. Setelah batas itu, unduhan berlanjut dengan batas gratis sampai '
                                   'bulan dimulai lagi. Iklan saat ini dimatikan untuk semua pengunjung, termasuk '
                                   'di halaman gratis.'],
                                  ['Yang bukan batas paket',
                                   'Sebuah situs tetap dapat menolak permintaan publik: pembatasan Instagram, '
                                   'postingan yang dihapus, pemblokiran wilayah, atau berkas Dailymotion yang '
                                   'tanpa masuk hanya 288p. Premium tidak menaikkan hambatan itu. Video YouTube '
                                   'yang dibatasi usia dan membutuhkan akun Google tetap tidak tersedia di kedua '
                                   'paket.',
                                   'Lihat <a href="/pricing/">harga</a>, <a href="/troubleshooting/">error '
                                   'unduhan</a>, dan <a href="/faq/">pertanyaan umum</a>.']],
                     'faq': [('Apakah 500 tautan per bulan berlaku jika saya belum masuk?',
                              'Batas 500 dihitung pada akun yang sudah masuk. Pengunjung yang belum masuk dibatasi '
                              'oleh batch 33 tautan dan batas sekitar 120 tautan per jam.'),
                             ('Apakah 720p cukup untuk Shorts?',
                              'Short bersifat vertikal. Hingga 720p di situs ini berarti hingga 720×1280 di '
                              'halaman gratis, bukan kotak 360p.'),
                             ('Apakah Premium membuka postingan pribadi?',
                              'Tidak. Tidak ada paket yang masuk ke jejaring sosial.')]},
        '/faq/': {'title': 'Pertanyaan umum | Bulk Media Downloader',
                  'desc': 'Jawaban tentang situs yang didukung, batas gratis, Premium US$28 per bulan atau US$120 '
                          'per tahun, dan batas 500 tautan per bulan.',
                  'h1': 'Pertanyaan yang sering diajukan',
                  'lead': 'Jawaban singkat tentang pengunduh massal. Kotak di bawah adalah alat yang sama seperti '
                          'di beranda: tambahkan hingga 33 tautan publik dan simpan satu ZIP.',
                  'crumb': 'Pertanyaan umum',
                  'tool': True,
                  'howto': [('Tempel tautannya',
                             'Tambahkan tautan publik YouTube, Instagram, TikTok, atau jaringan lain yang '
                             'didukung, hingga 33 di halaman gratis.'),
                            ('Pilih format', 'Biarkan Auto untuk daftar campuran, atau pilih MP4 atau MP3.'),
                            ('Unduh satu ZIP',
                             'Ketuk Unduh dan biarkan tab tetap terbuka sampai browser menyimpan ZIP.')],
                  'sections': [['Panduan per jaringan',
                                '<ul><li><a href="/how-to/youtube/">Cara mengunduh banyak video YouTube '
                                'sekaligus</a></li><li><a href="/how-to/instagram/">Cara mengunduh banyak video '
                                'dan foto Instagram sekaligus</a></li><li><a href="/how-to/tiktok/">Cara mengunduh '
                                'banyak video TikTok sekaligus</a></li><li><a href="/how-to/facebook/">Cara '
                                'mengunduh banyak video Facebook sekaligus</a></li><li><a href="/how-to/x/">Cara '
                                'mengunduh banyak video X sekaligus</a></li><li><a href="/how-to/pinterest/">Cara '
                                'mengunduh banyak pin Pinterest sekaligus</a></li><li><a '
                                'href="/how-to/reddit/">Cara mengunduh banyak video Reddit '
                                'sekaligus</a></li><li><a href="/how-to/vimeo/">Cara mengunduh banyak video Vimeo '
                                'sekaligus</a></li><li><a href="/how-to/dailymotion/">Cara mengunduh banyak video '
                                'Dailymotion sekaligus</a></li><li><a href="/how-to/imgur/">Cara mengunduh banyak '
                                'berkas Imgur sekaligus</a></li><li><a href="/how-to/flickr/">Cara mengunduh '
                                'banyak foto Flickr sekaligus</a></li><li><a href="/how-to/wikimedia/">Cara '
                                'mengunduh banyak berkas Wikimedia sekaligus</a></li></ul>',
                                'Harga dan jumlah tautan bulanan juga ada di <a href="/pricing/">halaman '
                                'harga</a>.']],
                  'faq': [('Apa yang dilakukan Bulk Media Downloader?',
                           'Ini adalah situs yang mengunduh daftar tautan publik sebagai satu ZIP di browser Anda. '
                           'Tempel tautannya, ketuk Unduh, dan simpan berkas yang berhasil.'),
                          ('Situs mana yang dapat saya gunakan?',
                           'YouTube, Instagram, TikTok, Facebook, X, Pinterest, Reddit, Vimeo, Dailymotion, '
                           'Wikimedia, Imgur, dan Flickr. Tautan publik lain diterima jika pengunduh dapat '
                           'membacanya.'),
                          ('Apakah ini gratis?',
                           'Ya. Halaman gratis mengizinkan 33 tautan sekaligus, video hingga 720p, dan sekitar 10 '
                           'menit per video. Foto disimpan sebagai gambar jika situs menyediakannya.'),
                          ('Berapa harga Premium?',
                           'Premium seharga US$28 per bulan atau US$120 per tahun. Dua belas bulan seharga US$28 '
                           'akan menjadi US$336, jadi paket tahunan adalah US$120.'),
                          ('Berapa banyak tautan yang termasuk Premium?',
                           'Paket bulanan dan tahunan sama-sama mencakup 500 tautan setiap bulan kalender, '
                           'dihitung dalam UTC untuk akun yang sudah masuk.'),
                          ('Apa yang terjadi setelah 500 tautan?',
                           'Unduhan tetap berlanjut. Sampai bulan dimulai lagi, batch menggunakan batas gratis (33 '
                           'tautan sekaligus, 720p, sekitar 10 menit). Iklan saat ini dimatikan untuk semua '
                           'pengunjung.'),
                          ('Apakah saya perlu memasang sesuatu?',
                           'Tidak. Buka pengunduh di browser ponsel atau komputer.'),
                          ('Bisakah saya mengunduh postingan pribadi?',
                           'Tidak. Situs ini tidak masuk. Stories dan postingan yang hanya muncul setelah masuk '
                           'dilewati.'),
                          ('Apa yang boleh saya unduh?',
                           'Hanya konten yang Anda buat atau yang berhak Anda simpan. Anda bertanggung jawab atas '
                           'apa yang Anda unduh.'),
                          ('ZIP disimpan di mana?',
                           'Browser Anda yang menyimpannya, biasanya di Downloads. Di iPhone, buka lewat File.')]},
        '/bulk-download-guide/': {'title': 'Cara mengunduh banyak video sekaligus',
                                  'desc': 'Cara mengunduh banyak video sekaligus dari YouTube, Instagram, TikTok, '
                                          'dan lainnya: hingga 33 tautan, banyak jaringan, satu ZIP.',
                                  'h1': 'Cara mengunduh banyak video sekaligus',
                                  'lead': 'Situs ini adalah pengunduh massal untuk beberapa jejaring sosial, bukan '
                                          'alat satu tautan dan bukan halaman khusus TikTok. Tempel hingga 33 '
                                          'tautan publik, campur jaringannya, dan simpan satu ZIP.',
                                  'crumb': 'Panduan unduhan massal',
                                  'tool': True,
                                  'howto': [('Salin tautan publik',
                                             'Gunakan Bagikan lalu Salin tautan, atau bilah alamat, di setiap '
                                             'situs.'),
                                            ('Susun daftarnya',
                                             'Tambahkan hingga 33 tautan, dari satu jaringan atau beberapa, dalam '
                                             'urutan apa pun.'),
                                            ('Unduh satu ZIP',
                                             'Ketuk Unduh. Berkas yang berhasil dan failures.txt masuk ke satu '
                                             'ZIP.')],
                                  'sections': [['Mengapa daftar lebih baik daripada satu tautan demi satu tautan',
                                                'Sebagian besar pengunduh, termasuk situs terkenal yang hanya '
                                                'untuk TikTok, mengambil satu alamat dan memberikan satu berkas. '
                                                'Jika Anda punya dua puluh Reel, dua puluh TikTok, dan beberapa '
                                                'video YouTube, Anda akan mengulang langkah yang sama puluhan '
                                                'kali. Di sini, daftar itulah pekerjaannya: tambahkan setiap '
                                                'tautan, atau tempel satu blok ke satu kolom, lalu ketuk Unduh '
                                                'sekali.'],
                                               ['Campur jaringan dalam ZIP yang sama',
                                                'Satu batch dapat mencakup YouTube (video dan Shorts), Instagram '
                                                '(Reel, video, foto, karusel), TikTok (video dan rangkaian foto), '
                                                'Facebook, X, Pinterest, Reddit, Vimeo, Dailymotion, Wikimedia, '
                                                'Imgur, dan Flickr. Auto menjaga video sebagai MP4 dan foto '
                                                'sebagai gambar. Satu ZIP tiba di browser Anda; alamat yang gagal '
                                                'tercantum di failures.txt.'],
                                               ['Langkah-langkah',
                                                '<ol><li>Di setiap situs, buka postingan publik dan salin '
                                                'tautannya (Bagikan lalu Salin tautan, atau bilah '
                                                'alamat).</li><li>Tempel tautan pertama. Ketuk Tambah tautan untuk '
                                                'yang berikutnya, atau tempel beberapa tautan sekaligus agar '
                                                'terbagi menjadi baris. Halaman gratis memungkinkan 33 '
                                                'baris.</li><li>Biarkan Auto, kecuali Anda hanya ingin MP4 atau '
                                                'hanya MP3.</li><li>Ketuk Unduh dan biarkan tab tetap terbuka '
                                                'sampai browser menyimpan ZIP.</li></ol>'],
                                               ['Batas yang perlu direncanakan',
                                                'Gratis: 720p, sekitar 10 menit per video, 33 tautan, sekitar 120 '
                                                'tautan per jam dari satu alamat. Premium (US$28 per bulan atau '
                                                'US$120 per tahun): 1080p, sekitar 60 menit, 100 tautan sekaligus, '
                                                '500 tautan setiap bulan kalender untuk akun yang sudah masuk. '
                                                'Postingan pribadi, Stories, dan video yang memerlukan masuk '
                                                'dilewati di kedua paket.',
                                                'Panduan per situs: <a href="/how-to/youtube/">YouTube</a>, <a '
                                                'href="/how-to/instagram/">Instagram</a>, <a '
                                                'href="/how-to/tiktok/">TikTok</a>, <a '
                                                'href="/how-to/facebook/">Facebook</a>, <a '
                                                'href="/how-to/x/">X</a>. Juga <a href="/supported-sites/">situs '
                                                'yang didukung</a> dan <a '
                                                'href="/compare-downloaders/">perbandingan dengan alat satu '
                                                'tautan</a>.']],
                                  'faq': [('Bisakah saya mencampur Instagram dan YouTube dalam satu pekerjaan?',
                                           'Ya. Itulah perbedaan utama dibanding pengunduh satu jaringan atau satu '
                                           'tautan.'),
                                          ('Apa isi ZIP-nya?',
                                           'Berkas yang berhasil, diberi nama agar mudah dibedakan, plus '
                                           'failures.txt untuk baris yang gagal.'),
                                          ('Apakah saya perlu ekstensi?',
                                           'Tidak. Kotak di halaman ini adalah pengunduhnya.')]},
        '/supported-sites/': {'title': 'Situs yang didukung untuk unduhan massal',
                              'desc': 'Situs pengunduh ini: YouTube, Instagram, TikTok, Facebook, X, Pinterest, '
                                      'Reddit, Vimeo, Dailymotion, Wikimedia, Imgur, dan Flickr.',
                              'h1': 'Situs yang didukung untuk unduhan massal',
                              'lead': 'Setiap situs di bawah dapat berbagi satu daftar, hingga 33 tautan di '
                                      'halaman gratis, dan masuk ke satu ZIP. Ini pengunduh massal multi-jaringan, '
                                      'bukan halaman khusus TikTok.',
                              'crumb': 'Situs yang didukung',
                              'tool': True,
                              'howto': [('Salin tautan publik',
                                         'Gunakan tautan dari salah satu situs dalam daftar di halaman ini.'),
                                        ('Tempel hingga 33 tautan',
                                         'Anda dapat mencampur jaringan dalam satu batch.'),
                                        ('Unduh satu ZIP', 'Ketuk Unduh di kotak di atas.')],
                              'sections': [['Jaringan video dan foto',
                                            '<ul><li><a href="/youtube-downloader/">YouTube</a> — video dan Shorts '
                                            'publik sebagai MP4, atau MP3. Tautan playlist menyimpan video itu '
                                            'saja, bukan seluruh daftar. Video yang dibatasi usia dan memerlukan '
                                            'masuk dilewati.</li><li><a '
                                            'href="/instagram-downloader/">Instagram</a> — Reel, postingan video, '
                                            'foto, dan slide karusel publik. Bukan Stories, Highlights, atau akun '
                                            'pribadi.</li><li><a href="/tiktok-downloader/">TikTok</a> — video '
                                            'publik, biasanya tanpa tanda air ketika TikTok menyajikan berkas itu, '
                                            'dan rangkaian foto. Bukan Stories.</li><li><a '
                                            'href="/facebook-downloader/">Facebook</a> — video publik (satu '
                                            'berkas, HD jika ada) dan foto publik.</li><li><a '
                                            'href="/twitter-downloader/">X (Twitter)</a> — video dan gambar '
                                            'publik.</li><li><a href="/pinterest-downloader/">Pinterest</a> — pin '
                                            'publik: gambar, slide karusel, atau video.</li><li><a '
                                            'href="/reddit-downloader/">Reddit</a> — video, gambar, dan galeri '
                                            'publik, tanpa masuk ke Reddit.</li><li><a '
                                            'href="/vimeo-downloader/">Vimeo</a> — video publik sebagai MP4 atau '
                                            'MP3. Video Vimeo yang hanya bisa dibuka setelah masuk '
                                            'dilewati.</li><li><a href="/dailymotion-downloader/">Dailymotion</a> '
                                            '— video publik. Tanpa masuk ke Dailymotion, berkas publik sering '
                                            'hanya 288p.</li></ul>'],
                                           ['Pustaka gambar',
                                            '<ul><li><a href="/wikimedia-downloader/">Wikimedia</a> — berkas '
                                            'terkini dari halaman berkas publik Commons atau Wikipedia, bukan '
                                            'revisi lama.</li><li><a href="/imgur-downloader/">Imgur</a> — gambar, '
                                            'album, dan video publik.</li><li><a '
                                            'href="/flickr-downloader/">Flickr</a> — foto publik, termasuk tautan '
                                            'pendek flic.kr.</li></ul>'],
                                           ['Yang tidak dapat ditambahkan paket mana pun',
                                            'Situs ini tidak masuk, jadi postingan pribadi, video khusus anggota, '
                                            'dan Stories tetap di luar jangkauan. Tautan publik lain masih bisa '
                                            'berfungsi jika pengunduh dapat membacanya, tetapi daftar di atas '
                                            'adalah yang kami uji dan dokumentasikan. Unduh hanya yang berhak Anda '
                                            'simpan.',
                                            '<a href="/bulk-download-guide/">Panduan unduhan massal</a> · <a '
                                            'href="/limits/">batas</a> · <a href="/how-to/youtube/">panduan per '
                                            'situs</a>']],
                              'faq': [('Bisakah saya mencampur dua belas jaringan dalam satu daftar?',
                                       'Ya. Hingga 33 tautan di halaman gratis, dari campuran situs yang '
                                       'didokumentasikan, dalam satu ZIP.'),
                                      ('Apakah tautan playlist, papan, atau profil mengunduh semuanya?',
                                       'Tidak. Hanya berkas dari alamat itu yang disimpan. Salin setiap postingan '
                                       'atau berkas yang Anda inginkan.'),
                                      ('Apakah Stories didukung?',
                                       'Tidak. Situs ini tidak masuk, jadi Stories, Highlights, dan postingan '
                                       'pribadi dilewati.')]},
        '/compare-downloaders/': {'title': 'Unduhan massal versus satu tautan',
                                  'desc': 'Perbedaan pengunduh multi-jaringan ini dari alat satu tautan atau '
                                          'khusus TikTok: 33 tautan, jaringan campuran, satu ZIP.',
                                  'h1': 'Massal dan multi-jaringan, versus satu tautan demi satu tautan',
                                  'lead': 'Banyak pengunduh populer mengambil satu tautan dari satu jaringan. '
                                          'Situs ini dibuat untuk sebuah daftar: hingga 33 tautan publik, dari '
                                          'beberapa jejaring sosial, disimpan sebagai satu ZIP.',
                                  'crumb': 'Bandingkan pengunduh',
                                  'tool': True,
                                  'howto': [('Tempel sebuah daftar, bukan satu tautan',
                                             'Tambahkan tautan publik dari satu atau beberapa situs yang didukung, '
                                             'hingga 33 di halaman gratis.'),
                                            ('Unduh satu ZIP',
                                             'Ketuk Unduh. Jaringan campuran tetap masuk ke satu arsip.')],
                                  'sections': [['Untuk apa situs ini',
                                                'Jika Anda sering menyimpan banyak video atau foto publik — folder '
                                                'Reel, campuran TikTok dan klip YouTube, kumpulan berkas Reddit '
                                                'atau Flickr — alat satu tautan membuat Anda mengulang langkah '
                                                'tempel-dan-tunggu yang sama untuk setiap alamat. Di sini Anda '
                                                'menyusun daftar sekali. Jaringan campuran diperbolehkan. Baris '
                                                'yang gagal dilaporkan; yang lain tetap selesai.'],
                                               ['Yang dilakukan dengan baik oleh situs khusus TikTok',
                                                'Pengunduh khusus TikTok bisa menjadi pilihan tepat jika Anda '
                                                'punya tepat satu alamat TikTok dan hanya peduli pada jaringan '
                                                'itu. Situs ini juga menyimpan video TikTok publik (dan dapat '
                                                'mengambil banyak sekaligus), tetapi tidak terbatas pada TikTok. '
                                                'Jika Anda membutuhkan Instagram, YouTube, Facebook, X, atau '
                                                'campuran dalam pekerjaan yang sama, halaman khusus TikTok tidak '
                                                'akan mengerjakan itu.'],
                                               ['Batas yang jujur',
                                                'Situs ini tidak masuk, jadi tidak dapat menyimpan postingan '
                                                'pribadi, Stories, atau video YouTube yang dibatasi usia dan '
                                                'membutuhkan akun Google. Beberapa situs satu tautan mungkin '
                                                'tampak mampu membuka postingan yang terkunci jika mereka memakai '
                                                'akun sendiri; kami tidak melakukan itu di sini. Dailymotion '
                                                'sering hanya menyediakan 288p tanpa masuk. Kualitas gratis '
                                                'berhenti di 720p dan sekitar 10 menit. Batasan itu '
                                                'didokumentasikan di <a href="/limits/">batas</a> dan <a '
                                                'href="/troubleshooting/">error unduhan</a>.'],
                                               ['Iklan dan ekstensi',
                                                'Iklan saat ini dimatikan di setiap halaman. Tidak ada pengalihan '
                                                'saat memuat dan tidak ada iklan layar penuh. Anda tidak memasang '
                                                'ekstensi browser. ZIP dibuat di browser Anda.',
                                                'Buka <a href="/">pengunduh massal</a>, baca <a '
                                                'href="/bulk-download-guide/">panduannya</a>, atau buka halaman '
                                                'jaringan seperti <a href="/tiktok-downloader/">TikTok</a>, <a '
                                                'href="/instagram-downloader/">Instagram</a>, atau <a '
                                                'href="/youtube-downloader/">YouTube</a>.']],
                                  'faq': [('Apakah ini hanya untuk TikTok?',
                                           'Tidak. TikTok adalah salah satu dari dua belas situs yang '
                                           'didokumentasikan, dan Anda dapat mencampurnya dalam satu batch.'),
                                          ('Berapa banyak tautan yang dapat saya tempel?',
                                           '33 di halaman gratis, 100 dengan Premium, dalam satu ZIP.'),
                                          ('Apakah Anda mengklaim lebih cepat daripada setiap situs lain?',
                                           'Tidak. Kecepatan tergantung pada situs sumber dan berkasnya. Perbedaan '
                                           'yang kami dokumentasikan adalah daftarnya: banyak tautan, beberapa '
                                           'jaringan, satu ZIP.')]}},
 'tr': {'/troubleshooting/': {'title': 'Toplu indirme hatalarını giderme',
                              'desc': 'Bir bağlantı başarısız olursa ne yapmalı: özel gönderiler, süre sınırları, '
                                      'engeller, başarısız satırlar ve ZIP. Bu siteye özel.',
                              'h1': 'Toplu indirme hatalarını giderme',
                              'lead': 'Listedeki bir bağlantı başarısız olsa da diğerleri yine de bitmelidir. '
                                      'Nedeni o satırda ve ZIP içindeki failures.txt dosyasında yazar. Bu sayfa, '
                                      'bu sitenin gerçekten gösterdiği iletileri listeler.',
                              'crumb': 'İndirme hataları',
                              'tool': True,
                              'howto': [('Herkese açık bağlantıları yapıştırın',
                                         'Başarısız adresleri veya yeni bir listeyi ekleyin; ücretsiz sayfada en '
                                         'fazla 33 bağlantı.'),
                                        ('Yeniden indirin',
                                         'İndir’e dokunun ve sekmeyi açık tutun. Dosyaların çoğu zaten elinizdeyse '
                                         'yalnızca başarısız satırları yeniden deneyin.'),
                                        ('Satırı ve failures.txt dosyasını okuyun',
                                         'Neden o satırda ve ZIP içindeki failures.txt dosyasında yazar.')],
                              'sections': [['Yalnızca ZIP’e değil, satıra bakın',
                                            'Her bağlantının kendi durumu vardır. Başarısız bir satır parti işini '
                                            'iptal etmez. ZIP hazır olduğunda failures.txt, çalışmayan adresleri '
                                            'listeler. Yalnızca o bağlantıları yeniden deneyin veya site '
                                            'indirmeleri kısıtlıyorsa bekleyin.'],
                                           ['Özel, giriş gerektiren veya yaş sınırlı gönderiler',
                                            'Bu site YouTube, Instagram, TikTok veya diğer ağlara asla giriş '
                                            'yapmaz. Bir gönderi özelse, yalnızca arkadaşlara veya üyelere açıksa '
                                            'ya da yalnızca girişten sonra görünüyorsa kaydedilemez. Google hesabı '
                                            'isteyen yaş sınırlı YouTube videoları aynı nedenle atlanır. Stories '
                                            've Highlights desteklenmez. Hesapsız, gizli pencerede açılan herkese '
                                            'açık bir bağlantı kullanın.'],
                                           ['Süre, kalite ve saatlik sınır',
                                            'Ücretsiz sayfada yaklaşık 10 dakikadan uzun bir video reddedilir ve '
                                            'kalite 720p’de durur (dikey bir Short için 720×1280). Bir parti 33 '
                                            'bağlantıda biter. Aynı adresten saatte yaklaşık 120 bağlantı '
                                            'başlatabilirsiniz. Premium yaklaşık 60 dakikaya, 1080p’ye ve bir '
                                            'seferde 100 bağlantıya izin verir; oturum açık hesap için her takvim '
                                            'ayında (UTC) 500 bağlantı vardır. Bu aylık tavanın ardından, ay '
                                            'yenilenene kadar ücretsiz sınırlarla indirmeye devam edebilirsiniz.'],
                                           ['“Site şu anda indirmeleri kısıtlıyor”',
                                            'Instagram ve bazen diğer siteler, veri merkezi adreslerini yavaşlatır '
                                            'veya engeller. Birkaç dakika bekleyin ve yalnızca başarısız satırları '
                                            'yeniden deneyin. Tüm listeyi tekrar tekrar göndermeyin; saatlik '
                                            'tavana da çarparsınız.'],
                                           ['“Bu gönderide indirilecek bir şey bulunamadı”',
                                            'Gönderide herkese açık bir dosya olmayabilir, site sayfayı '
                                            'değiştirmiş olabilir veya kısa bir YouTube aksaklığı olmuş olabilir. '
                                            'Yalnızca o bağlantıyı yeniden deneyin. Sürekli başarısız olursa, '
                                            'dosya oturum açmamış bir ziyaretçi için kullanılabilir değildir.'],
                                           ['ZIP görünmüyor',
                                            'Tarayıcı dosyayı kaydedene kadar sekmeyi açık tutun. Bilgisayarda '
                                            'genellikle İndirilenler klasörüne düşer. iPhone’da Dosyalar’a bakın. '
                                            'ZIP oluşturulamazsa sayfa bunu söyler; İndir’e yeniden dokunun. '
                                            'Sunucunun tutmak zorunda kaldığı dosyalar, ZIP hazır olduktan '
                                            'yaklaşık bir saat sonra silinir; bu yüzden ZIP’i o zamandan önce '
                                            'kaydedin.',
                                            'Daha fazla ayrıntı: <a href="/limits/">sınırlar</a>, <a '
                                            'href="/how-to/youtube/">YouTube</a>, <a '
                                            'href="/how-to/instagram/">Instagram</a>, <a '
                                            'href="/how-to/tiktok/">TikTok</a>, <a href="/faq/">sık sorulan '
                                            'sorular</a>.']],
                              'faq': [('Neden yalnızca bazı bağlantılar başarısız oldu?',
                                       'Her bağlantı kendi başına işlenir. Özel, fazla uzun veya engellenmiş '
                                       'gönderiler başarısız olur; gerisi yine ZIP’e girer.'),
                                      ('Instagram Stories indirebilir miyim?',
                                       'Hayır. Site giriş yapmaz, bu yüzden Stories ve Highlights atlanır.'),
                                      ('Dailymotion düşük kaliteli görünüyor',
                                       'Dailymotion’a giriş olmadan herkese açık dosya çoğu zaman yalnızca '
                                       '288p’dir. Bu o ağın sınırıdır, eksik bir Premium anahtarı değildir.'),
                                      ('İadeyi kime sorabilirim?',
                                       '<a href="/refund/">İade politikasına</a> bakın. Makbuzdaki ödeme işlemcisi '
                                       'iadeleri yürütür.')]},
        '/limits/': {'title': 'Bu sitedeki ücretsiz ve Premium sınırlar',
                     'desc': 'Gerçek sınırlar: 33 veya 100 bağlantı, 720p veya 1080p, 10 veya 60 dakika, saatte '
                             '120 bağlantı ve hesapta ayda 500.',
                     'h1': 'Bu sitedeki indirme sınırları',
                     'lead': 'Bunlar sunucunun gerçekten uyguladığı sınırlardır. Desteklenen her ağ için, karışık '
                             'bir listede de geçerlidir.',
                     'crumb': 'Sınırlar',
                     'tool': True,
                     'howto': [('Bağlantıları yapıştırın',
                                'Ücretsiz sayfada en fazla 33 herkese açık bağlantı ekleyin, Premium ile 100.'),
                               ('Sınırları kontrol edin',
                                'Çok uzun veya çok büyük bir video reddedilir; diğer satırlar yine biter.'),
                               ('Bir ZIP indirin', 'İndir’e dokunun ve sekmeyi açık tutun.')],
                     'sections': [['Ücretsiz, hesapsız',
                                   '<ul><li>Bir partide en fazla 33 bağlantı.</li><li>Video en fazla 720p. YouTube '
                                   'Short gibi dikey bir videoda bu, en fazla 720×1280 demektir (tavan kısa '
                                   'kenardadır).</li><li>Video başına yaklaşık 10 dakika (600 saniye).</li><li>Bir '
                                   'adresten saatte yaklaşık 120 bağlantı.</li><li>Fotoğraflar ve karusel '
                                   'slaytları Auto kipinde resim olarak kaydedilir.</li><li>Instagram, YouTube '
                                   'veya diğer sitelere giriş yoktur, bu yüzden özel gönderiler ve Stories '
                                   'atlanır.</li></ul>'],
                                  ['Premium',
                                   'Premium ayda 28 $ veya yılda 120 $ tutar. Bir seferde 100 bağlantıya, 1080p '
                                   'videoya ve video başına yaklaşık 60 dakikaya (3600 saniye) izin verir. '
                                   'Partiniz ücretsiz partilerden önce çalışır. Aylık ve yıllık plan, oturum açık '
                                   'hesap için her takvim ayında UTC ile sayılan 500 bağlantı içerir. Bu tavandan '
                                   'sonra indirmeler, ay yenilenene kadar ücretsiz sınırlarla sürer. Reklamlar şu '
                                   'anda tüm ziyaretçiler için, ücretsiz sayfa dahil, kapalıdır.'],
                                  ['Plan sınırı olmayan şeyler',
                                   'Bir site yine de herkese açık bir isteği reddedebilir: Instagram hız sınırı, '
                                   'silinmiş bir gönderi, bölge engeli veya giriş olmadan yalnızca 288p olan bir '
                                   'Dailymotion dosyası. Premium bu engelleri yükseltmez. Google hesabı isteyen '
                                   'yaş sınırlı YouTube videoları her iki planda da kullanılamaz.',
                                   '<a href="/pricing/">Fiyatlara</a>, <a href="/troubleshooting/">indirme '
                                   'hatalarına</a> ve <a href="/faq/">sık sorulan sorulara</a> bakın.']],
                     'faq': [('Ayda 500 bağlantı, oturum açık değilken de geçerli midir?',
                              '500’lük tavan, oturum açık hesapta sayılır. Oturum açmamış bir ziyaretçi 33’lük '
                              'parti ve saatte yaklaşık 120 bağlantı tavanıyla sınırlıdır.'),
                             ('Shorts için 720p yeterli midir?',
                              'Short dikeydir. Bu sitede 720p’ye kadar, ücretsiz sayfada 720×1280’e kadar '
                              'demektir; 360p’lik bir kare değil.'),
                             ('Premium özel gönderileri açar mı?',
                              'Hayır. Hiçbir plan sosyal ağlara giriş yapmaz.')]},
        '/faq/': {'title': 'Sık sorulan sorular | Bulk Media Downloader',
                  'desc': 'Desteklenen siteler, ücretsiz sınırlar, ayda 28 $ veya yılda 120 $ tutan Premium ve '
                          'ayda 500 bağlantılık tavan hakkında yanıtlar.',
                  'h1': 'Sık sorulan sorular',
                  'lead': 'Toplu indirici hakkında kısa yanıtlar. Aşağıdaki kutu, ana sayfadakiyle aynı araçtır: '
                          'en fazla 33 herkese açık bağlantı ekleyin ve bir ZIP kaydedin.',
                  'crumb': 'Sık sorulan sorular',
                  'tool': True,
                  'howto': [('Bağlantıları yapıştırın',
                             'YouTube, Instagram, TikTok veya diğer desteklenen herkese açık bağlantıları ekleyin; '
                             'ücretsiz sayfada en fazla 33.'),
                            ('Bir biçim seçin', 'Karışık bir listede Auto’yu bırakın veya MP4 ya da MP3 seçin.'),
                            ('Bir ZIP indirin',
                             'İndir’e dokunun ve tarayıcı ZIP’i kaydedene kadar sekmeyi açık tutun.')],
                  'sections': [['Ağa göre kılavuzlar',
                                '<ul><li><a href="/how-to/youtube/">Birden fazla YouTube videosunu bir kerede '
                                'indirme</a></li><li><a href="/how-to/instagram/">Birden fazla Instagram videosunu '
                                've fotoğrafını bir kerede indirme</a></li><li><a href="/how-to/tiktok/">Birden '
                                'fazla TikTok videosunu bir kerede indirme</a></li><li><a '
                                'href="/how-to/facebook/">Birden fazla Facebook videosunu bir kerede '
                                'indirme</a></li><li><a href="/how-to/x/">Birden fazla X videosunu bir kerede '
                                'indirme</a></li><li><a href="/how-to/pinterest/">Birden fazla Pinterest pinini '
                                'bir kerede indirme</a></li><li><a href="/how-to/reddit/">Birden fazla Reddit '
                                'videosunu bir kerede indirme</a></li><li><a href="/how-to/vimeo/">Birden fazla '
                                'Vimeo videosunu bir kerede indirme</a></li><li><a '
                                'href="/how-to/dailymotion/">Birden fazla Dailymotion videosunu bir kerede '
                                'indirme</a></li><li><a href="/how-to/imgur/">Birden fazla Imgur dosyasını bir '
                                'kerede indirme</a></li><li><a href="/how-to/flickr/">Birden fazla Flickr '
                                'fotoğrafını bir kerede indirme</a></li><li><a href="/how-to/wikimedia/">Birden '
                                'fazla Wikimedia dosyasını bir kerede indirme</a></li></ul>',
                                'Fiyatlar ve aylık bağlantı sayısı <a href="/pricing/">fiyat sayfasında</a> da '
                                'vardır.']],
                  'faq': [('Bulk Media Downloader ne yapar?',
                           'Tarayıcınızda herkese açık bağlantılardan oluşan bir listeyi tek ZIP olarak indiren '
                           'bir sitedir. Bağlantıları yapıştırın, İndir’e dokunun ve çalışan dosyaları kaydedin.'),
                          ('Hangi siteleri kullanabilirim?',
                           'YouTube, Instagram, TikTok, Facebook, X, Pinterest, Reddit, Vimeo, Dailymotion, '
                           'Wikimedia, Imgur ve Flickr. İndirici okuyabildiğinde diğer herkese açık bağlantılar da '
                           'kabul edilir.'),
                          ('Ücretsiz midir?',
                           'Evet. Ücretsiz sayfa bir seferde 33 bağlantıya, 720p’ye kadar videoya ve video başına '
                           'yaklaşık 10 dakikaya izin verir. Siteler sunduğunda fotoğraflar resim olarak '
                           'kaydedilir.'),
                          ('Premium ne kadar tutar?',
                           'Premium ayda 28 $ veya yılda 120 $ tutar. 28 $’dan on iki ay 336 $ eder, bu yüzden '
                           'yıllık plan 120 $’dır.'),
                          ('Premium kaç bağlantı içerir?',
                           'Hem aylık hem yıllık plan, oturum açık hesap için her takvim ayında UTC ile sayılan '
                           '500 bağlantı içerir.'),
                          ('500 bağlantıdan sonra ne olur?',
                           'İndirmeler sürer. Ay yenilenene kadar parti ücretsiz sınırları kullanır (bir seferde '
                           '33 bağlantı, 720p, yaklaşık 10 dakika). Reklamlar şu anda tüm ziyaretçiler için '
                           'kapalıdır.'),
                          ('Bir şey yüklemem gerekir mi?',
                           'Hayır. İndiriciyi telefon veya bilgisayar tarayıcısında açın.'),
                          ('Özel gönderi indirebilir miyim?',
                           'Hayır. Site giriş yapmaz. Stories ve yalnızca girişten sonra görünen gönderiler '
                           'atlanır.'),
                          ('Neleri indirme hakkım var?',
                           'Yalnızca sizin oluşturduğunuz veya saklama hakkınız olan içerik. İndirdiğiniz '
                           'şeylerden siz sorumlusunuz.'),
                          ('ZIP nereye kaydedilir?',
                           'Tarayıcınız kaydeder, genellikle İndirilenler’e. iPhone’da Dosyalar üzerinden '
                           'açılır.')]},
        '/bulk-download-guide/': {'title': 'Birden fazla videoyu bir kerede indirme',
                                  'desc': 'YouTube, Instagram, TikTok ve daha fazlasından birden fazla videoyu bir '
                                          'kerede indirme: 33 bağlantıya kadar, karışık ağlar, tek ZIP.',
                                  'h1': 'Birden fazla videoyu bir kerede indirme',
                                  'lead': 'Bu site birkaç sosyal ağ için toplu bir indiricidir; tek bağlantılı bir '
                                          'araç veya yalnızca TikTok sayfası değildir. En fazla 33 herkese açık '
                                          'bağlantı yapıştırın, ağları karıştırın ve bir ZIP kaydedin.',
                                  'crumb': 'Toplu indirme kılavuzu',
                                  'tool': True,
                                  'howto': [('Herkese açık bağlantıları kopyalayın',
                                             'Her sitede Paylaş ve Bağlantıyı kopyala’yı veya adres çubuğunu '
                                             'kullanın.'),
                                            ('Listeyi oluşturun',
                                             'Bir veya birkaç ağdan, herhangi bir sırayla, en fazla 33 bağlantı '
                                             'ekleyin.'),
                                            ('Bir ZIP indirin',
                                             'İndir’e dokunun. Başarılı dosyalar ve failures.txt tek ZIP’e '
                                             'girer.')],
                                  'sections': [['Neden bir liste, tek tek bağlantıdan iyidir',
                                                'Çoğu indirici, bilinen yalnızca TikTok siteleri dahil, tek bir '
                                                'adres alır ve size tek bir dosya verir. Yirmi Reel, yirmi TikTok '
                                                've birkaç YouTube videonuz varsa aynı adımları onlarca kez '
                                                'tekrarlarsınız. Burada iş listedir: her bağlantıyı ekleyin veya '
                                                'bir alana bir blok yapıştırın ve bir kez İndir’e dokunun.'],
                                               ['Ağları aynı ZIP’te karıştırın',
                                                'Bir parti YouTube (videolar ve Shorts), Instagram (Reel, '
                                                'videolar, fotoğraflar, karuseller), TikTok (videolar ve fotoğraf '
                                                'gösterileri), Facebook, X, Pinterest, Reddit, Vimeo, Dailymotion, '
                                                'Wikimedia, Imgur ve Flickr içerebilir. Auto, videoları MP4, '
                                                'fotoğrafları resim olarak bırakır. Tarayıcınıza bir ZIP gelir; '
                                                'başarısız adresler failures.txt içinde listelenir.'],
                                               ['Adımlar',
                                                '<ol><li>Her sitede herkese açık gönderiyi açın ve bağlantıyı '
                                                'kopyalayın (Paylaş, sonra Bağlantıyı kopyala veya adres '
                                                'çubuğu).</li><li>İlk bağlantıyı yapıştırın. Sonraki için Bağlantı '
                                                'ekle’ye dokunun veya birkaç bağlantıyı birden yapıştırın ki '
                                                'satırlara ayrılsın. Ücretsiz sayfa 33 satıra izin '
                                                'verir.</li><li>Yalnızca MP4 veya yalnızca MP3 istemiyorsanız '
                                                'Auto’yu bırakın.</li><li>İndir’e dokunun ve tarayıcı ZIP’i '
                                                'kaydedene kadar sekmeyi açık tutun.</li></ol>'],
                                               ['Planlamanız gereken sınırlar',
                                                'Ücretsiz: 720p, video başına yaklaşık 10 dakika, 33 bağlantı, bir '
                                                'adresten saatte yaklaşık 120 bağlantı. Premium (ayda 28 $ veya '
                                                'yılda 120 $): 1080p, yaklaşık 60 dakika, bir seferde 100 '
                                                'bağlantı, oturum açık hesap için her takvim ayında 500 bağlantı. '
                                                'Özel gönderiler, Stories ve giriş isteyen videolar her iki planda '
                                                'da atlanır.',
                                                'Site kılavuzları: <a href="/how-to/youtube/">YouTube</a>, <a '
                                                'href="/how-to/instagram/">Instagram</a>, <a '
                                                'href="/how-to/tiktok/">TikTok</a>, <a '
                                                'href="/how-to/facebook/">Facebook</a>, <a '
                                                'href="/how-to/x/">X</a>. Ayrıca <a '
                                                'href="/supported-sites/">desteklenen siteler</a> ve <a '
                                                'href="/compare-downloaders/">tek bağlantılı araçlarla '
                                                'karşılaştırma</a>.']],
                                  'faq': [('Instagram ile YouTube’u aynı işte karıştırabilir miyim?',
                                           'Evet. Tek ağlı veya tek bağlantılı bir indiriciden asıl fark budur.'),
                                          ('ZIP’te ne vardır?',
                                           'Çalışan dosyalar, ayırt edebileceğiniz adlarla, ve başarısız satırlar '
                                           'için failures.txt.'),
                                          ('Bir eklenti gerekir mi?',
                                           'Hayır. Bu sayfadaki kutu indiricinin kendisidir.')]},
        '/supported-sites/': {'title': 'Toplu indirme için desteklenen siteler',
                              'desc': 'Bu indiricinin siteleri: YouTube, Instagram, TikTok, Facebook, X, '
                                      'Pinterest, Reddit, Vimeo, Dailymotion, Wikimedia, Imgur ve Flickr.',
                              'h1': 'Toplu indirme için desteklenen siteler',
                              'lead': 'Aşağıdaki her site aynı listeyi paylaşabilir, ücretsiz sayfada en fazla 33 '
                                      'bağlantı, ve tek ZIP’te toplanır. Bu, çok ağlı bir toplu indiricidir; '
                                      'yalnızca TikTok sayfası değildir.',
                              'crumb': 'Desteklenen siteler',
                              'tool': True,
                              'howto': [('Herkese açık bir bağlantı kopyalayın',
                                         'Bu sayfadaki listeden desteklenen herhangi bir sitenin bağlantısını '
                                         'kullanın.'),
                                        ('En fazla 33 bağlantı yapıştırın',
                                         'Ağları aynı partide karıştırabilirsiniz.'),
                                        ('Bir ZIP indirin', 'Yukarıdaki kutuda İndir’e dokunun.')],
                              'sections': [['Video ve fotoğraf ağları',
                                            '<ul><li><a href="/youtube-downloader/">YouTube</a> — herkese açık '
                                            'videolar ve Shorts, MP4 veya MP3 olarak. Bir oynatma listesi '
                                            'bağlantısı o videoyu kaydeder, listenin tamamını değil. Giriş isteyen '
                                            'yaş sınırlı videolar atlanır.</li><li><a '
                                            'href="/instagram-downloader/">Instagram</a> — herkese açık Reel’ler, '
                                            'video gönderileri, fotoğraflar ve karusel slaytları. Stories, '
                                            'Highlights veya özel hesaplar yok.</li><li><a '
                                            'href="/tiktok-downloader/">TikTok</a> — herkese açık videolar, TikTok '
                                            'o dosyayı sunduğunda genellikle filigransız, ve fotoğraf gösterileri. '
                                            'Stories yok.</li><li><a href="/facebook-downloader/">Facebook</a> — '
                                            'herkese açık videolar (varsa HD, tek dosya) ve herkese açık '
                                            'fotoğraflar.</li><li><a href="/twitter-downloader/">X (Twitter)</a> — '
                                            'herkese açık videolar ve görseller.</li><li><a '
                                            'href="/pinterest-downloader/">Pinterest</a> — herkese açık pinler: '
                                            'resim, karusel slaytları veya video.</li><li><a '
                                            'href="/reddit-downloader/">Reddit</a> — herkese açık videolar, '
                                            'görseller ve galeriler, Reddit’e giriş olmadan.</li><li><a '
                                            'href="/vimeo-downloader/">Vimeo</a> — herkese açık videolar, MP4 veya '
                                            'MP3. Yalnızca girişle açılan Vimeo videoları atlanır.</li><li><a '
                                            'href="/dailymotion-downloader/">Dailymotion</a> — herkese açık '
                                            'videolar. Dailymotion’a giriş olmadan herkese açık dosya çoğu zaman '
                                            'yalnızca 288p’dir.</li></ul>'],
                                           ['Görsel arşivleri',
                                            '<ul><li><a href="/wikimedia-downloader/">Wikimedia</a> — Commons veya '
                                            'Wikipedia dosya sayfasındaki güncel herkese açık dosya, eski sürümler '
                                            'değil.</li><li><a href="/imgur-downloader/">Imgur</a> — herkese açık '
                                            'görseller, albümler ve videolar.</li><li><a '
                                            'href="/flickr-downloader/">Flickr</a> — herkese açık fotoğraflar, '
                                            'kısa flic.kr bağlantıları dahil.</li></ul>'],
                                           ['Hiçbir planın ekleyemeyeceği şeyler',
                                            'Site giriş yapmaz, bu yüzden özel gönderiler, yalnızca üyelere açık '
                                            'videolar ve Stories erişimin dışında kalır. İndirici okuyabildiğinde '
                                            'diğer herkese açık bağlantılar yine de çalışabilir, ancak yukarıdaki '
                                            'liste test edip belgelediğimiz listedir. Yalnızca saklama hakkınız '
                                            'olanı indirin.',
                                            '<a href="/bulk-download-guide/">Toplu indirme kılavuzu</a> · <a '
                                            'href="/limits/">sınırlar</a> · <a href="/how-to/youtube/">site '
                                            'kılavuzları</a>']],
                              'faq': [('On iki ağı bir listede karıştırabilir miyim?',
                                       'Evet. Ücretsiz sayfada, belgelenen sitelerin herhangi bir karışımından, en '
                                       'fazla 33 bağlantı, tek ZIP’te.'),
                                      ('Oynatma listesi, pano veya profil bağlantısı her şeyi indirir mi?',
                                       'Hayır. Yalnızca o adresin dosyası kaydedilir. İstediğiniz her gönderiyi '
                                       'veya dosyayı kopyalayın.'),
                                      ('Stories desteklenir mi?',
                                       'Hayır. Site giriş yapmaz, bu yüzden Stories, Highlights ve özel gönderiler '
                                       'atlanır.')]},
        '/compare-downloaders/': {'title': 'Toplu indirme ile tek bağlantının farkı',
                                  'desc': 'Bu çok ağlı toplu indiricinin tek bağlantılı veya yalnızca TikTok '
                                          'araçlarından farkı: 33 bağlantı, karışık ağlar, tek ZIP.',
                                  'h1': 'Toplu ve çok ağlı indirme, tek tek bağlantıya karşı',
                                  'lead': 'Birçok tanınmış indirici, tek bir ağdan tek bir bağlantı alır. Bu site '
                                          'bir liste için kurulmuştur: birkaç sosyal ağdan en fazla 33 herkese '
                                          'açık bağlantı, tek ZIP olarak kaydedilir.',
                                  'crumb': 'İndiricileri karşılaştırın',
                                  'tool': True,
                                  'howto': [('Tek bağlantı değil, bir liste yapıştırın',
                                             'Bir veya daha fazla desteklenen siteden herkese açık bağlantı '
                                             'ekleyin; ücretsiz sayfada en fazla 33.'),
                                            ('Bir ZIP indirin',
                                             'İndir’e dokunun. Karışık ağlar yine tek arşive girer.')],
                                  'sections': [['Bu site ne işe yarar',
                                                'Herkese açık birçok videoyu veya fotoğrafı düzenli '
                                                'kaydediyorsanız — bir Reel klasörü, TikTok ve YouTube kliplerinin '
                                                'karışımı, bir dizi Reddit veya Flickr dosyası — tek bağlantılı '
                                                'bir araç, her adres için aynı yapıştır-bekle adımlarını '
                                                'tekrarlamanızı ister. Burada listeyi bir kez kurarsınız. Karışık '
                                                'ağlara izin vardır. Başarısız satırlar bildirilir; gerisi yine '
                                                'biter.'],
                                               ['Yalnızca TikTok sitesinin iyi yaptığı şey',
                                                'Yalnızca TikTok indiricisi, tam olarak bir TikTok adresiniz varsa '
                                                've yalnızca o ağı önemsiyorsanız iyi bir seçim olabilir. Bu site '
                                                'de herkese açık TikTok videolarını kaydeder (ve bir kerede '
                                                'birçoğunu alabilir) ama TikTok ile sınırlı değildir. Aynı işte '
                                                'Instagram, YouTube, Facebook, X veya bir karışım gerekiyorsa, '
                                                'yalnızca TikTok sayfası o işi yapmaz.'],
                                               ['Dürüst sınırlar',
                                                'Bu site giriş yapmaz, bu yüzden özel gönderileri, Stories’i veya '
                                                'Google hesabı isteyen yaş sınırlı YouTube videolarını kaydedemez. '
                                                'Bazı tek bağlantılı siteler, kendi hesaplarını kullanıyorlarsa '
                                                'korumalı bir gönderiyi açıyor gibi görünebilir; biz burada bunu '
                                                'yapmayız. Dailymotion giriş olmadan çoğu zaman yalnızca 288p '
                                                'sunar. Ücretsiz kalite 720p ve yaklaşık 10 dakikada durur. Bu '
                                                'kısıtlar <a href="/limits/">sınırlar</a> ve <a '
                                                'href="/troubleshooting/">indirme hataları</a> sayfalarında '
                                                'belgelenir.'],
                                               ['Reklamlar ve eklentiler',
                                                'Reklamlar şu anda her sayfada kapalıdır. Yüklemede yönlendirme ve '
                                                'tam ekran geçiş reklamı yoktur. Bir tarayıcı eklentisi '
                                                'yüklemezsiniz. ZIP tarayıcınızda oluşturulur.',
                                                '<a href="/">Toplu indiriciyi</a> açın, <a '
                                                'href="/bulk-download-guide/">kılavuzu</a> okuyun veya <a '
                                                'href="/tiktok-downloader/">TikTok</a>, <a '
                                                'href="/instagram-downloader/">Instagram</a> ya da <a '
                                                'href="/youtube-downloader/">YouTube</a> gibi bir ağ sayfasına '
                                                'gidin.']],
                                  'faq': [('Bu yalnızca TikTok için midir?',
                                           'Hayır. TikTok, belgelenen on iki siteden biridir ve bunları aynı '
                                           'partide karıştırabilirsiniz.'),
                                          ('Kaç bağlantı yapıştırabilirim?',
                                           'Ücretsiz sayfada 33, Premium ile 100, tek ZIP’te.'),
                                          ('Her siteden daha hızlı olduğunuzu mu iddia ediyorsunuz?',
                                           'Hayır. Hız, kaynak siteye ve dosyaya bağlıdır. Belgelediğimiz fark '
                                           'listedir: birçok bağlantı, birkaç ağ, bir ZIP.')]}},
 'ru': {'/troubleshooting/': {'title': 'Как исправить ошибки массовой загрузки',
                              'desc': 'Что делать, если ссылка не сработала: закрытые посты, лимит длительности, '
                                      'ограничения, неудачные строки и ZIP. Именно для этого сайта.',
                              'h1': 'Как исправить ошибки массовой загрузки',
                              'lead': 'Если одна ссылка в списке не сработала, остальные всё равно должны '
                                      'завершиться. Причина указана в этой строке и в failures.txt внутри ZIP. На '
                                      'этой странице собраны сообщения, которые сайт действительно показывает.',
                              'crumb': 'Ошибки загрузки',
                              'tool': True,
                              'howto': [('Вставьте открытые ссылки',
                                         'Добавьте или вставьте адреса, которые не сработали, или новый список — '
                                         'до 33 на бесплатной странице.'),
                                        ('Скачайте снова',
                                         'Нажмите «Скачать» и не закрывайте вкладку. Если большая часть файлов уже '
                                         'есть, повторите только неудачные строки.'),
                                        ('Прочитайте строку и failures.txt',
                                         'Причина указана в этой строке и в failures.txt внутри ZIP.')],
                              'sections': [['Смотрите строку, а не только ZIP',
                                            'У каждой ссылки свой статус. Неудачная строка не отменяет пакет. '
                                            'Когда ZIP готов, в failures.txt перечислены адреса, которые не '
                                            'сработали. Повторите только эти ссылки или подождите, если сайт '
                                            'ограничивает загрузки.'],
                                           ['Закрытые посты, вход в аккаунт и возрастное ограничение',
                                            'Этот сайт никогда не входит в YouTube, Instagram, TikTok и другие '
                                            'сети. Если пост закрытый, только для друзей, только для участников '
                                            'или виден после входа, его нельзя сохранить. Видео YouTube с '
                                            'возрастным ограничением, которые просят аккаунт Google, пропускаются '
                                            'по той же причине. Stories и Highlights не поддерживаются. '
                                            'Используйте открытую ссылку, которая открывается в приватном окне '
                                            'браузера без аккаунта.'],
                                           ['Длительность, качество и лимит в час',
                                            'На бесплатной странице видео длиннее примерно 10 минут отклоняется, а '
                                            'качество останавливается на 720p (720×1280 для вертикального Short). '
                                            'Пакет ограничен 33 ссылками. С одного адреса можно начать примерно '
                                            '120 ссылок в час. Premium позволяет около 60 минут, 1080p и 100 '
                                            'ссылок за раз, а также 500 ссылок каждый календарный месяц (UTC) для '
                                            'аккаунта со входом. После этого месячного потолка можно продолжать '
                                            'скачивать по бесплатным лимитам, пока месяц не начнётся заново.'],
                                           ['«Сайт сейчас ограничивает загрузки»',
                                            'Instagram и иногда другие сайты замедляют или блокируют адреса '
                                            'центров обработки данных. Подождите несколько минут и повторите '
                                            'только неудачные строки. Не отправляйте весь список снова и снова — '
                                            'иначе вы упрётесь ещё и в часовой лимит.'],
                                           ['«В этом посте нечего скачивать»',
                                            'В посте может не быть открытого файла, сайт мог изменить страницу, '
                                            'или произошёл короткий сбой YouTube. Повторите только эту ссылку. '
                                            'Если она снова не срабатывает, файл недоступен посетителю без входа.'],
                                           ['ZIP не появляется',
                                            'Не закрывайте вкладку, пока браузер не сохранит файл. На компьютере '
                                            'он обычно попадает в «Загрузки». На iPhone смотрите в «Файлы». Если '
                                            'ZIP не удалось собрать, страница об этом напишет; нажмите «Скачать» '
                                            'ещё раз. Файлы, которые сервер должен был хранить, удаляются примерно '
                                            'через час после готовности ZIP, поэтому сохраните архив заранее.',
                                            'Подробнее: <a href="/limits/">лимиты</a>, <a '
                                            'href="/how-to/youtube/">YouTube</a>, <a '
                                            'href="/how-to/instagram/">Instagram</a>, <a '
                                            'href="/how-to/tiktok/">TikTok</a>, <a href="/faq/">часто задаваемые '
                                            'вопросы</a>.']],
                              'faq': [('Почему не сработали только некоторые ссылки?',
                                       'Каждая ссылка обрабатывается отдельно. Закрытые, слишком длинные или '
                                       'заблокированные посты не проходят; остальные всё равно попадают в ZIP.'),
                                      ('Можно ли скачать Stories из Instagram?',
                                       'Нет. Сайт не входит в аккаунт, поэтому Stories и Highlights пропускаются.'),
                                      ('У Dailymotion низкое качество',
                                       'Без входа в Dailymotion открытый файл часто бывает только 288p. Это '
                                       'ограничение самой сети, а не отсутствующий переключатель Premium.'),
                                      ('К кому обращаться за возвратом?',
                                       'См. <a href="/refund/">политику возврата</a>. Возвратами занимается '
                                       'платёжный сервис, указанный в квитанции.')]},
        '/limits/': {'title': 'Бесплатные и Premium-лимиты этого сайта',
                     'desc': 'Реальные лимиты: 33 или 100 ссылок, 720p или 1080p, 10 или 60 минут, 120 ссылок в '
                             'час и 500 в месяц на аккаунте со входом.',
                     'h1': 'Лимиты загрузки на этом сайте',
                     'lead': 'Это лимиты, которые сервер действительно применяет. Они действуют для всех '
                             'поддерживаемых сетей, в том числе в смешанном списке.',
                     'crumb': 'Лимиты',
                     'tool': True,
                     'howto': [('Вставьте ссылки',
                                'Добавьте до 33 открытых ссылок на бесплатной странице или 100 с Premium.'),
                               ('Проверьте лимиты',
                                'Слишком длинное или тяжёлое видео отклоняется; остальные строки всё равно '
                                'завершаются.'),
                               ('Скачайте один ZIP', 'Нажмите «Скачать» и не закрывайте вкладку.')],
                     'sections': [['Бесплатно, без аккаунта',
                                   '<ul><li>До 33 ссылок в одном пакете.</li><li>Видео до 720p. Для вертикального '
                                   'ролика, например YouTube Short, это до 720×1280 (ограничение по короткой '
                                   'стороне).</li><li>Около 10 минут на видео (600 секунд).</li><li>Около 120 '
                                   'ссылок в час с одного адреса.</li><li>Фото и слайды карусели сохраняются как '
                                   'изображения в режиме «Авто».</li><li>Входа в Instagram, YouTube и другие сайты '
                                   'нет, поэтому закрытые посты и Stories пропускаются.</li></ul>'],
                                  ['Premium',
                                   'Premium стоит 28 $ в месяц или 120 $ в год. Он позволяет 100 ссылок за раз, '
                                   'видео до 1080p и около 60 минут (3600 секунд) на видео. Ваш пакет запускается '
                                   'раньше бесплатных. И месячный, и годовой тариф включают 500 ссылок каждый '
                                   'календарный месяц, которые считаются по UTC для аккаунта со входом. После '
                                   'этого потолка загрузки продолжаются по бесплатным лимитам, пока месяц не '
                                   'начнётся заново. Реклама сейчас отключена для всех посетителей, в том числе на '
                                   'бесплатной странице.'],
                                  ['Что не является лимитом тарифа',
                                   'Сайт всё равно может отклонить открытый запрос: ограничение частоты Instagram, '
                                   'удалённый пост, региональная блокировка или файл Dailymotion, который без '
                                   'входа бывает только 288p. Premium эти барьеры не поднимает. Видео YouTube с '
                                   'возрастным ограничением, для которых нужен аккаунт Google, недоступны в обоих '
                                   'тарифах.',
                                   'См. <a href="/pricing/">цены</a>, <a href="/troubleshooting/">ошибки '
                                   'загрузки</a> и <a href="/faq/">часто задаваемые вопросы</a>.']],
                     'faq': [('Действуют ли 500 ссылок в месяц, если я не вошёл?',
                              'Потолок в 500 считается на аккаунте со входом. Посетитель без входа ограничен '
                              'пакетом из 33 ссылок и потолком около 120 ссылок в час.'),
                             ('Хватает ли 720p для Shorts?',
                              'Short вертикальный. «До 720p» на этом сайте означает до 720×1280 на бесплатной '
                              'странице, а не квадрат 360p.'),
                             ('Открывает ли Premium закрытые посты?',
                              'Нет. Ни один тариф не входит в социальные сети.')]},
        '/faq/': {'title': 'Частые вопросы | Bulk Media Downloader',
                  'desc': 'Ответы о поддерживаемых сайтах, бесплатных лимитах, Premium за 28 $ в месяц или 120 $ в '
                          'год и потолке 500 ссылок в месяц.',
                  'h1': 'Часто задаваемые вопросы',
                  'lead': 'Короткие ответы о массовом загрузчике. Поле ниже — тот же инструмент, что на главной: '
                          'добавьте до 33 открытых ссылок и сохраните один ZIP.',
                  'crumb': 'Частые вопросы',
                  'tool': True,
                  'howto': [('Вставьте ссылки',
                             'Добавьте открытые ссылки YouTube, Instagram, TikTok или других поддерживаемых сетей '
                             '— до 33 на бесплатной странице.'),
                            ('Выберите формат', 'Оставьте «Авто» для смешанного списка или выберите MP4 или MP3.'),
                            ('Скачайте один ZIP',
                             'Нажмите «Скачать» и не закрывайте вкладку, пока браузер не сохранит ZIP.')],
                  'sections': [['Руководства по сетям',
                                '<ul><li><a href="/how-to/youtube/">Как скачать сразу много видео с '
                                'YouTube</a></li><li><a href="/how-to/instagram/">Как скачать сразу много видео и '
                                'фото из Instagram</a></li><li><a href="/how-to/tiktok/">Как скачать сразу много '
                                'видео с TikTok</a></li><li><a href="/how-to/facebook/">Как скачать сразу много '
                                'видео с Facebook</a></li><li><a href="/how-to/x/">Как скачать сразу много видео с '
                                'X</a></li><li><a href="/how-to/pinterest/">Как скачать сразу много пинов с '
                                'Pinterest</a></li><li><a href="/how-to/reddit/">Как скачать сразу много видео с '
                                'Reddit</a></li><li><a href="/how-to/vimeo/">Как скачать сразу много видео с '
                                'Vimeo</a></li><li><a href="/how-to/dailymotion/">Как скачать сразу много видео с '
                                'Dailymotion</a></li><li><a href="/how-to/imgur/">Как скачать сразу много файлов с '
                                'Imgur</a></li><li><a href="/how-to/flickr/">Как скачать сразу много фото с '
                                'Flickr</a></li><li><a href="/how-to/wikimedia/">Как скачать сразу много файлов с '
                                'Wikimedia</a></li></ul>',
                                'Цены и месячный счётчик ссылок также есть на <a href="/pricing/">странице '
                                'тарифов</a>.']],
                  'faq': [('Что делает Bulk Media Downloader?',
                           'Это сайт, который скачивает список открытых ссылок одним ZIP в вашем браузере. '
                           'Вставьте ссылки, нажмите «Скачать» и сохраните файлы, которые удалось получить.'),
                          ('Какие сайты можно использовать?',
                           'YouTube, Instagram, TikTok, Facebook, X, Pinterest, Reddit, Vimeo, Dailymotion, '
                           'Wikimedia, Imgur и Flickr. Другие открытые ссылки принимаются, если загрузчик может их '
                           'прочитать.'),
                          ('Это бесплатно?',
                           'Да. Бесплатная страница позволяет 33 ссылки за раз, видео до 720p и около 10 минут на '
                           'видео. Фото сохраняются как изображения, если сайт их отдаёт.'),
                          ('Сколько стоит Premium?',
                           'Premium стоит 28 $ в месяц или 120 $ в год. Двенадцать месяцев по 28 $ были бы 336 $, '
                           'поэтому годовой тариф — 120 $.'),
                          ('Сколько ссылок включает Premium?',
                           'И месячный, и годовой тариф включают 500 ссылок каждый календарный месяц, которые '
                           'считаются по UTC для аккаунта со входом.'),
                          ('Что происходит после 500 ссылок?',
                           'Загрузки продолжаются. До начала нового месяца пакет идёт по бесплатным лимитам (33 '
                           'ссылки за раз, 720p, около 10 минут). Реклама сейчас отключена для всех посетителей.'),
                          ('Нужно ли что-то устанавливать?',
                           'Нет. Откройте загрузчик в браузере телефона или компьютера.'),
                          ('Можно ли скачивать закрытые посты?',
                           'Нет. Сайт не входит в аккаунт. Stories и посты, которые видны только после входа, '
                           'пропускаются.'),
                          ('Что мне разрешено скачивать?',
                           'Только контент, который вы создали или имеете право сохранять. Вы отвечаете за то, что '
                           'скачиваете.'),
                          ('Куда сохраняется ZIP?',
                           'Его сохраняет браузер, обычно в папку «Загрузки». На iPhone он открывается через '
                           '«Файлы».')]},
        '/bulk-download-guide/': {'title': 'Как скачать сразу много видео',
                                  'desc': 'Как скачать сразу много видео с YouTube, Instagram, TikTok и других '
                                          'сетей: до 33 ссылок, смешанные сети, один ZIP.',
                                  'h1': 'Как скачать сразу много видео',
                                  'lead': 'Этот сайт — массовый загрузчик для нескольких социальных сетей, а не '
                                          'инструмент на одну ссылку и не страница только для TikTok. Вставьте до '
                                          '33 открытых ссылок, смешайте сети и сохраните один ZIP.',
                                  'crumb': 'Руководство по массовой загрузке',
                                  'tool': True,
                                  'howto': [('Скопируйте открытые ссылки',
                                             'На каждом сайте используйте «Поделиться» и «Копировать ссылку» или '
                                             'адресную строку.'),
                                            ('Соберите список',
                                             'Добавьте до 33 ссылок — из одной сети или из нескольких, в любом '
                                             'порядке.'),
                                            ('Скачайте один ZIP',
                                             'Нажмите «Скачать». Удачные файлы и failures.txt попадут в один '
                                             'ZIP.')],
                                  'sections': [['Почему список удобнее, чем по одной ссылке',
                                                'Большинство загрузчиков, в том числе известные сайты только для '
                                                'TikTok, берут один адрес и отдают один файл. Если у вас двадцать '
                                                'Reels, двадцать TikTok и несколько роликов YouTube, те же шаги '
                                                'пришлось бы повторять десятки раз. Здесь работа — это список: '
                                                'добавьте каждую ссылку или вставьте блок в одно поле и нажмите '
                                                '«Скачать» один раз.'],
                                               ['Смешивайте сети в одном ZIP',
                                                'В пакет можно включить YouTube (видео и Shorts), Instagram '
                                                '(Reels, видео, фото, карусели), TikTok (видео и фотослайды), '
                                                'Facebook, X, Pinterest, Reddit, Vimeo, Dailymotion, Wikimedia, '
                                                'Imgur и Flickr. «Авто» оставляет видео как MP4, а фото как '
                                                'изображения. ZIP приходит в браузер; неудачные адреса перечислены '
                                                'в failures.txt.'],
                                               ['Шаги',
                                                '<ol><li>На каждом сайте откройте открытый пост и скопируйте '
                                                'ссылку («Поделиться», затем «Копировать ссылку», или адресная '
                                                'строка).</li><li>Вставьте первую ссылку. Нажмите «Добавить '
                                                'ссылку» для следующей или вставьте сразу несколько, чтобы они '
                                                'разделились на строки. Бесплатная страница допускает 33 '
                                                'строки.</li><li>Оставьте «Авто», если вам не нужны только MP4 или '
                                                'только MP3.</li><li>Нажмите «Скачать» и не закрывайте вкладку, '
                                                'пока браузер не сохранит ZIP.</li></ol>'],
                                               ['Какие лимиты закладывать',
                                                'Бесплатно: 720p, около 10 минут на видео, 33 ссылки, около 120 '
                                                'ссылок в час с одного адреса. Premium (28 $ в месяц или 120 $ в '
                                                'год): 1080p, около 60 минут, 100 ссылок за раз, 500 ссылок каждый '
                                                'календарный месяц для аккаунта со входом. Закрытые посты, Stories '
                                                'и видео, для которых нужен вход, пропускаются в обоих тарифах.',
                                                'Руководства по сайтам: <a href="/how-to/youtube/">YouTube</a>, <a '
                                                'href="/how-to/instagram/">Instagram</a>, <a '
                                                'href="/how-to/tiktok/">TikTok</a>, <a '
                                                'href="/how-to/facebook/">Facebook</a>, <a '
                                                'href="/how-to/x/">X</a>. Также <a '
                                                'href="/supported-sites/">поддерживаемые сайты</a> и <a '
                                                'href="/compare-downloaders/">сравнение с инструментами на одну '
                                                'ссылку</a>.']],
                                  'faq': [('Можно ли смешать Instagram и YouTube в одном задании?',
                                           'Да. В этом и главное отличие от загрузчика одной сети или одной '
                                           'ссылки.'),
                                          ('Что внутри ZIP?',
                                           'Файлы, которые удалось получить, с именами, по которым их можно '
                                           'отличить, и failures.txt для строк, которые не сработали.'),
                                          ('Нужно ли расширение?',
                                           'Нет. Поле на этой странице и есть загрузчик.')]},
        '/supported-sites/': {'title': 'Поддерживаемые сайты для массовой загрузки',
                              'desc': 'Сайты этого загрузчика: YouTube, Instagram, TikTok, Facebook, X, Pinterest, '
                                      'Reddit, Vimeo, Dailymotion, Wikimedia, Imgur и Flickr.',
                              'h1': 'Поддерживаемые сайты для массовой загрузки',
                              'lead': 'Каждый сайт ниже может быть в одном списке — до 33 ссылок на бесплатной '
                                      'странице — и попасть в один ZIP. Это массовый загрузчик для нескольких '
                                      'сетей, а не страница только для TikTok.',
                              'crumb': 'Поддерживаемые сайты',
                              'tool': True,
                              'howto': [('Скопируйте открытую ссылку',
                                         'Возьмите ссылку с любого сайта из списка на этой странице.'),
                                        ('Вставьте до 33 ссылок', 'Сети можно смешивать в одном пакете.'),
                                        ('Скачайте один ZIP', 'Нажмите «Скачать» в поле выше.')],
                              'sections': [['Сети видео и фото',
                                            '<ul><li><a href="/youtube-downloader/">YouTube</a> — открытые видео и '
                                            'Shorts в MP4 или MP3. Ссылка на видео в плейлисте сохраняет только '
                                            'это видео, не весь список. Видео с возрастным ограничением, которые '
                                            'требуют входа, пропускаются.</li><li><a '
                                            'href="/instagram-downloader/">Instagram</a> — открытые Reels, '
                                            'видеопосты, фото и слайды карусели. Не Stories, Highlights и не '
                                            'закрытые аккаунты.</li><li><a href="/tiktok-downloader/">TikTok</a> — '
                                            'открытые видео, обычно без водяного знака, если TikTok отдаёт такой '
                                            'файл, и фотослайды. Не Stories.</li><li><a '
                                            'href="/facebook-downloader/">Facebook</a> — открытые видео (один '
                                            'файл, HD если есть) и открытые фото.</li><li><a '
                                            'href="/twitter-downloader/">X (Twitter)</a> — открытые видео и '
                                            'изображения.</li><li><a href="/pinterest-downloader/">Pinterest</a> — '
                                            'открытые пины: картинка, слайды карусели или видео.</li><li><a '
                                            'href="/reddit-downloader/">Reddit</a> — открытые видео, изображения и '
                                            'галереи без входа в Reddit.</li><li><a '
                                            'href="/vimeo-downloader/">Vimeo</a> — открытые видео в MP4 или MP3. '
                                            'Видео Vimeo, доступные только после входа, пропускаются.</li><li><a '
                                            'href="/dailymotion-downloader/">Dailymotion</a> — открытые видео. Без '
                                            'входа в Dailymotion открытый файл часто бывает только '
                                            '288p.</li></ul>'],
                                           ['Библиотеки изображений',
                                            '<ul><li><a href="/wikimedia-downloader/">Wikimedia</a> — текущий '
                                            'открытый файл со страницы файла Commons или Википедии, не старые '
                                            'версии.</li><li><a href="/imgur-downloader/">Imgur</a> — открытые '
                                            'изображения, альбомы и видео.</li><li><a '
                                            'href="/flickr-downloader/">Flickr</a> — открытые фото, в том числе '
                                            'короткие ссылки flic.kr.</li></ul>'],
                                           ['Чего не добавит ни один тариф',
                                            'Сайт не входит в аккаунты, поэтому закрытые посты, видео только для '
                                            'участников и Stories остаются недоступны. Другие открытые ссылки всё '
                                            'же могут сработать, если загрузчик их читает, но список выше — это '
                                            'то, что мы проверяем и документируем. Скачивайте только то, что '
                                            'имеете право сохранять.',
                                            '<a href="/bulk-download-guide/">Руководство по массовой загрузке</a> '
                                            '· <a href="/limits/">лимиты</a> · <a '
                                            'href="/how-to/youtube/">руководства по сайтам</a>']],
                              'faq': [('Можно ли смешать все двенадцать сетей в одном списке?',
                                       'Да. До 33 ссылок на бесплатной странице, из любой смеси документированных '
                                       'сайтов, в одном ZIP.'),
                                      ('Скачивает ли ссылка на плейлист, доску или профиль всё сразу?',
                                       'Нет. Сохраняется только файл по этому адресу. Скопируйте каждый нужный '
                                       'пост или файл.'),
                                      ('Поддерживаются ли Stories?',
                                       'Нет. Сайт не входит в аккаунт, поэтому Stories, Highlights и закрытые '
                                       'посты пропускаются.')]},
        '/compare-downloaders/': {'title': 'Массовая загрузка и загрузка по одной ссылке',
                                  'desc': 'Чем этот загрузчик нескольких сетей отличается от инструментов на одну '
                                          'ссылку или только TikTok: 33 ссылки, смесь сетей, один ZIP.',
                                  'h1': 'Массово и из нескольких сетей, а не по одной ссылке',
                                  'lead': 'Многие известные загрузчики берут одну ссылку из одной сети. Этот сайт '
                                          'сделан для списка: до 33 открытых ссылок из нескольких социальных '
                                          'сетей, сохранённых одним ZIP.',
                                  'crumb': 'Сравнение загрузчиков',
                                  'tool': True,
                                  'howto': [('Вставьте список, а не одну ссылку',
                                             'Добавьте открытые ссылки с одного или нескольких поддерживаемых '
                                             'сайтов — до 33 на бесплатной странице.'),
                                            ('Скачайте один ZIP',
                                             'Нажмите «Скачать». Смешанные сети всё равно попадут в один архив.')],
                                  'sections': [['Для чего этот сайт',
                                                'Если вы регулярно сохраняете много открытых видео или фото — '
                                                'папку Reels, смесь TikTok и роликов YouTube, набор файлов с '
                                                'Reddit или Flickr, — инструмент на одну ссылку заставляет '
                                                'повторять одни и те же шаги «вставить и ждать» для каждого '
                                                'адреса. Здесь вы собираете список один раз. Смешанные сети '
                                                'разрешены. Неудачные строки отмечаются; остальные всё равно '
                                                'завершаются.'],
                                               ['Что хорошо делает сайт только для TikTok',
                                                'Загрузчик только для TikTok может подойти, если у вас ровно один '
                                                'адрес TikTok и вас интересует только эта сеть. Этот сайт тоже '
                                                'сохраняет открытые видео TikTok (и может взять много сразу), но '
                                                'не ограничен TikTok. Если в одном задании нужны Instagram, '
                                                'YouTube, Facebook, X или смесь, страница только для TikTok эту '
                                                'работу не сделает.'],
                                               ['Честные ограничения',
                                                'Этот сайт не входит в аккаунты, поэтому не может сохранять '
                                                'закрытые посты, Stories и видео YouTube с возрастным '
                                                'ограничением, для которых нужен аккаунт Google. Некоторые сайты '
                                                'на одну ссылку могут выглядеть так, будто открывают защищённый '
                                                'пост, если используют собственные аккаунты; здесь мы этого не '
                                                'делаем. Dailymotion без входа часто даёт только 288p. Бесплатное '
                                                'качество останавливается на 720p и примерно 10 минутах. Эти '
                                                'ограничения описаны в разделах <a href="/limits/">лимиты</a> и <a '
                                                'href="/troubleshooting/">ошибки загрузки</a>.'],
                                               ['Реклама и расширения',
                                                'Реклама сейчас отключена на всех страницах. Нет перенаправления '
                                                'при загрузке и нет полноэкранного межстраничного объявления. '
                                                'Расширение браузера ставить не нужно. ZIP собирается в вашем '
                                                'браузере.',
                                                'Откройте <a href="/">массовый загрузчик</a>, прочитайте <a '
                                                'href="/bulk-download-guide/">руководство</a> или перейдите на '
                                                'страницу сети, например <a href="/tiktok-downloader/">TikTok</a>, '
                                                '<a href="/instagram-downloader/">Instagram</a> или <a '
                                                'href="/youtube-downloader/">YouTube</a>.']],
                                  'faq': [('Это только для TikTok?',
                                           'Нет. TikTok — одна из двенадцати документированных сетей, и их можно '
                                           'смешивать в одном пакете.'),
                                          ('Сколько ссылок можно вставить?',
                                           '33 на бесплатной странице, 100 с Premium, в одном ZIP.'),
                                          ('Вы утверждаете, что быстрее любого другого сайта?',
                                           'Нет. Скорость зависит от исходного сайта и файла. Разница, которую мы '
                                           'фиксируем, — это список: много ссылок, несколько сетей, один ZIP.')]}},
 'hi': {'/troubleshooting/': {'title': 'डाउनलोड त्रुटियाँ: पंक्ति क्यों असफल हुई',
                              'desc': 'failures.txt, निजी पोस्ट, समय सीमा, Facebook ब्लॉक और आयु-सीमित YouTube। '
                                      'असफल लिंक दोहराएँ; बाकी ZIP पूरा होता है।',
                              'h1': 'जब कोई लिंक डाउनलोड न हो',
                              'lead': 'एक असफल पंक्ति पूरे बैच को नहीं रोकती। कारण उस पंक्ति पर और ZIP के '
                                      'failures.txt में लिखा जाता है। नीचे आम कारण और अगला कदम हैं। ऊपर वही टूल है '
                                      'जो होम पर है।',
                              'crumb': 'त्रुटियाँ',
                              'tool': True,
                              'howto': [('पंक्ति और failures.txt पढ़ें',
                                         'जो लिंक असफल हुई, उसका संदेश देखें। वही पाठ ZIP के failures.txt में होता '
                                         'है।'),
                                        ('केवल असफल लिंक दोहराएँ',
                                         'जो फ़ाइलें बन गईं उन्हें ZIP से निकाल लें। केवल बची लिंक नई सूची में '
                                         'चिपकाएँ।'),
                                        ('सीमा या लॉग इन जाँचें',
                                         'वीडियो आपके प्लान से लंबा तो हो सकता है, या साइट लॉग इन माँगती हो। निजी '
                                         'पोस्ट यहाँ नहीं खुलते।')],
                              'sections': [['एक पंक्ति असफल, बाकी पूरा',
                                            'यह डाउनलोडर सूची को एक काम मानता है। जो फ़ाइलें बनती हैं वे एक ZIP '
                                            'में जाती हैं। जो लिंक असफल रहती है वह failures.txt में लिखी जाती है, '
                                            'और बाकी पंक्तियाँ चलती रहती हैं। पूरा बैच रद्द करने की ज़रूरत नहीं।'],
                                           ['निजी पोस्ट, Stories और लॉग इन',
                                            'साइट किसी नेटवर्क में लॉग इन नहीं करती। निजी Instagram, सुरक्षित X '
                                            'खाते, बंद Facebook समूह, पासवर्ड वाले Vimeo, और सदस्य-केवल YouTube '
                                            'छूट जाते हैं। Stories और हाइलाइट्स समर्थित नहीं हैं। अगर बिना खाते '
                                            'ब्राउज़र पोस्ट न खोले, तो यह टूल भी नहीं खोलेगा।'],
                                           ['समय, गुणवत्ता और घंटे की सीमा',
                                            'मुफ़्त पेज पर वीडियो लगभग 10 मिनट और 720p तक है, एक बैच में 33 लिंक, '
                                            'और एक पते से लगभग 120 लिंक प्रति घंटा। उससे लंबा या बड़ा वीडियो केवल '
                                            'उसी पंक्ति में अस्वीकृत होता है। प्रीमियम सीमाएँ बढ़ाता है: देखें <a '
                                            'href="/limits/">सीमाएँ</a> और <a href="/pricing/">कीमतें</a>।'],
                                           ['Facebook और डेटा-सेंटर पते',
                                            'Facebook अक्सर डेटा-सेंटर पते को मना कर देता है। यह वास्तविक सीमा है। '
                                            'पंक्ति पर कारण दिखता है। थोड़ी देर बाद केवल वे लिंक दोहराना कभी-कभी '
                                            'मदद करता है। पासवर्ड भेजना काम नहीं करेगा — साइट उसे माँगती भी नहीं।'],
                                           ['आयु-सीमित YouTube',
                                            'जो YouTube वीडियो या Shorts Google लॉग इन माँगते हैं, वे छूट जाते '
                                            'हैं। साइट YouTube में प्रवेश नहीं करती। अन्य सार्वजनिक वीडियो उसी '
                                            'सूची में पूरे हो सकते हैं।'],
                                           ['ZIP और सर्वर प्रतियाँ',
                                            'ZIP आपके ब्राउज़र में बनता है। टैब खुला रखें जब तक फ़ाइल न सहेज ली '
                                            'जाए। जो फ़ाइलें सर्वर को रखनी पड़ती हैं, वे ZIP तैयार होने के लगभग एक '
                                            'घंटे बाद हट जाती हैं। अगर ब्राउज़र ZIP न बना सके, पेज पर संदेश आता '
                                            'है; फिर कोशिश करें।',
                                            'देखें <a href="/faq/">अक्सर पूछे जाने वाले प्रश्न</a>, <a '
                                            'href="/supported-sites/">समर्थित साइटें</a>, <a href="/">बल्क '
                                            'डाउनलोडर</a>।']],
                              'faq': [('failures.txt क्या है?',
                                       'ZIP के अंदर एक छोटी पाठ फ़ाइल, जिसमें वे लिंक और कारण होते हैं जो इस बैच '
                                       'में नहीं बने। बाकी फ़ाइलें उसी संग्रह में रहती हैं।'),
                                      ('क्या मैं केवल असफल लिंक दोहरा सकता हूँ?',
                                       'हाँ। सफल फ़ाइलें निकाल लें, नई सूची में केवल बची लिंक चिपकाएँ।'),
                                      ('Stories क्यों नहीं मिलतीं?',
                                       'साइट लॉग इन नहीं करती, इसलिए Stories और हाइलाइट्स समर्थित नहीं हैं।'),
                                      ('Facebook बार-बार क्यों रुकता है?',
                                       'Facebook अक्सर डेटा-सेंटर पते रोकता है। कारण पंक्ति पर लिखा होता है; थोड़ी '
                                       'देर बाद केवल वे लिंक दोहराएँ।')]},
        '/limits/': {'title': 'सीमाएँ: मुफ़्त और प्रीमियम प्लान',
                     'desc': 'मुफ़्त: 33 लिंक, 720p, लगभग 10 मिनट, घंटे में लगभग 120। प्रीमियम 28 $ प्रति माह या '
                             '120 $ प्रति वर्ष: 100 लिंक, 1080p, 60 मिनट, महीने में 500।',
                     'h1': 'मुफ़्त और प्रीमियम सीमाएँ',
                     'lead': 'मुफ़्त पेज पर एक साथ 33 लिंक, वीडियो 720p और लगभग 10 मिनट तक, एक पते से लगभग 120 '
                             'लिंक प्रति घंटा। प्रीमियम 28 $ प्रति माह या 120 $ प्रति वर्ष है। नीचे की तालिका वही '
                             'है जो अन्य पेजों पर है।',
                     'crumb': 'सीमाएँ',
                     'tool': True,
                     'howto': [],
                     'sections': [['मुफ़्त पेज क्या देता है',
                                   'एक बैच में 33 लिंक तक। वीडियो 720p तक; खड़े Short या Reel पर सीमा छोटी भुजा पर '
                                   'है (720×1280)। हर वीडियो लगभग 10 मिनट तक। एक नेटवर्क पते से लगभग 120 लिंक '
                                   'प्रति घंटा। फ़ोटो और कैरसेल ऑटो पर चित्र बनते हैं। खाता ज़रूरी नहीं। इस समय '
                                   'विज्ञापन बंद हैं।'],
                                  ['प्रीमियम क्या बदलता है',
                                   'एक साथ 100 लिंक, वीडियो 1080p तक, लगभग 60 मिनट, और आपका बैच मुफ़्त बैचों से '
                                   'पहले चलता है। साइन-इन खाते के लिए प्रत्येक कैलेंडर माह (UTC) में 500 लिंक। उस '
                                   'सीमा के बाद भी आप डाउनलोड कर सकते हैं, मुफ़्त सीमाओं पर, जब तक महीना रीसेट न '
                                   'हो। मासिक योजना 28 $ प्रति माह है, वार्षिक 120 $ प्रति वर्ष (10 $ प्रति माह, '
                                   '64% बचत)।',
                                   'प्रीमियम निजी पोस्ट, Stories या लॉग इन नहीं खोलता। Dailymotion पर वह तेज़ '
                                   'स्रोत नहीं गढ़ता, अगर सार्वजनिक फ़ाइल केवल 288p हो।'],
                                  ['जो दोनों प्लान नहीं करते',
                                   'साइट लॉग इन नहीं करती। प्लेलिस्ट, बोर्ड, प्रोफ़ाइल या फ़ोटोस्ट्रीम एक लिंक से '
                                   'नहीं घूमते (Imgur एल्बम अपवाद है: हर सार्वजनिक छवि एक फ़ाइल)। Wikimedia पर '
                                   'केवल वर्तमान फ़ाइल बचती है, पुराने संस्करण नहीं। Facebook वीडियो से एक सबसे '
                                   'अच्छी फ़ाइल बचती है, HD अगर हो।',
                                   'देखें <a href="/pricing/">कीमतें</a>, <a '
                                   'href="/troubleshooting/">त्रुटियाँ</a>, <a href="/faq/">प्रश्न</a>।']],
                     'faq': [('500 मासिक लिंक खत्म होने पर?',
                              'आप तब भी डाउनलोड कर सकते हैं, मुफ़्त बैच आकार, गुणवत्ता और अवधि पर, जब तक कैलेंडर '
                              'माह (UTC) रीसेट न हो।'),
                             ('क्या प्रीमियम निजी पोस्ट खोलता है?',
                              'नहीं। दोनों प्लान में लॉग इन नहीं है, इसलिए निजी पोस्ट, Stories और हाइलाइट्स छूटते '
                              'हैं।'),
                             ('घंटे की सीमा किसे लगती है?',
                              'मुफ़्त पते पर लगभग 120 लिंक प्रति घंटा। प्रीमियम बैच मुफ़्त बैचों से पहले चलता है; '
                              'मासिक 500 की टोपी साइन-इन खाते पर लगती है।')]},
        '/faq/': {'title': 'अक्सर पूछे प्रश्न | Bulk Media Downloader',
                  'desc': 'समर्थित साइटें, मुफ़्त सीमाएँ, प्रीमियम 28 $ प्रति माह या 120 $ प्रति वर्ष, और कैलेंडर '
                          'माह में 500 लिंक की टोपी — छोटे उत्तर।',
                  'h1': 'अक्सर पूछे जाने वाले प्रश्न',
                  'lead': 'बल्क डाउनलोडर पर छोटे उत्तर। नीचे वही बॉक्स है जो होम पेज पर है: लिंक चिपकाएँ और एक ZIP '
                          'सहेजें।',
                  'crumb': 'अक्सर पूछे जाने वाले प्रश्न',
                  'tool': True,
                  'howto': [('लिंक चिपकाएँ', 'खुले वीडियो या फ़ोटो की लिंक कॉपी करें और बॉक्स में डालें, 33 तक।'),
                            ('प्रारूप चुनें', 'मिश्रित सूची पर ऑटो रखें। केवल ध्वनि हो तो ऑडियो (MP3)।'),
                            ('ZIP सहेजें', 'डाउनलोड दबाएँ और टैब खुला रखें जब तक ब्राउज़र फ़ाइल न सहेज ले।')],
                  'sections': [['सबसे पहले यही जानना उपयोगी है',
                                'यह साइट एक बल्क मीडिया डाउनलोडर है: कई सार्वजनिक लिंक, बारह नेटवर्क तक, एक ZIP। '
                                'यह एक्सटेंशन या ऐप नहीं है। यह लॉग इन नहीं करता। मुफ़्त सीमाएँ और प्रीमियम कीमतें '
                                '<a href="/limits/">सीमाएँ</a> और <a href="/pricing/">कीमतें</a> पर पूरी हैं। नीचे '
                                'बार-बार आने वाले प्रश्न हैं।']],
                  'faq': [('कौन सी साइटें समर्थित हैं?',
                           'YouTube, Instagram, TikTok, Facebook, X, Pinterest, Reddit, Vimeo, Dailymotion, '
                           'Wikimedia, Imgur और Flickr। उन्हें एक सूची में मिलाया जा सकता है। विवरण: <a '
                           'href="/supported-sites/">समर्थित साइटें</a>।'),
                          ('क्या यह मुफ़्त है?',
                           'हाँ। मुफ़्त पेज पर 33 लिंक, वीडियो 720p और लगभग 10 मिनट, एक पते से लगभग 120 लिंक प्रति '
                           'घंटा। खाता नहीं चाहिए।'),
                          ('प्रीमियम की कीमत?',
                           '28 $ प्रति माह या 120 $ प्रति वर्ष। एक साथ 100 लिंक, 1080p, लगभग 60 मिनट, प्राथमिकता '
                           'कतार, और साइन-इन खाते के लिए प्रत्येक कैलेंडर माह (UTC) में 500 लिंक।'),
                          ('क्या एक्सटेंशन या ऐप चाहिए?',
                           'नहीं। यह वेबपेज ब्राउज़र में चलता है, फ़ोन या कंप्यूटर पर। कुछ इंस्टॉल नहीं करना।'),
                          ('निजी पोस्ट या Stories?',
                           'नहीं। साइट लॉग इन नहीं करती। Stories और हाइलाइट्स समर्थित नहीं हैं।'),
                          ('MP3 की गुणवत्ता?',
                           '192 kbps, खुली ध्वनि ट्रैक से। फ़ोटो MP3 मोड में छूटते हैं; तब ऑटो इस्तेमाल करें।'),
                          ('ZIP कहाँ बनता है?',
                           'आपके ब्राउज़र में। सर्वर की अस्थायी प्रतियाँ ZIP तैयार होने के लगभग एक घंटे बाद हटती '
                           'हैं।'),
                          ('एक लिंक असफल हो तो?',
                           'कारण उस पंक्ति और failures.txt में होता है। बाकी बैच चलता रहता है। देखें <a '
                           'href="/troubleshooting/">त्रुटियाँ</a>।'),
                          ('क्या विज्ञापन हैं?', 'इस समय हर आगंतुक के लिए विज्ञापन बंद हैं।'),
                          ('क्या यह कानूनी है?',
                           'केवल तभी, जब आपके पास अधिकार हों। अपनी फ़ाइलें या वे फ़ाइलें सहेजें जिनका लाइसेंस '
                           'अनुमति दे। देखें <a href="/terms/">नियम</a>।')]},
        '/bulk-download-guide/': {'title': 'बल्क डाउनलोड गाइड: कई लिंक, एक ZIP',
                                  'desc': 'एक साथ कई वीडियो या फ़ोटो कैसे डाउनलोड करें: सूची बनाएँ, नेटवर्क '
                                          'मिलाएँ, प्रारूप चुनें, और एक ZIP सहेजें।',
                                  'h1': 'कई फ़ाइलें एक साथ कैसे डाउनलोड करें',
                                  'lead': 'बल्क डाउनलोड का मतलब है कई सार्वजनिक लिंक एक काम में, और सफल फ़ाइलें एक '
                                          'ZIP में। यह गाइड उसी टूल को समझाती है जो होम पर है, बारह नेटवर्क तक।',
                                  'crumb': 'बल्क डाउनलोड गाइड',
                                  'tool': True,
                                  'howto': [('लिंक इकट्ठा करें',
                                             'हर चाहिए पोस्ट पर शेयर और लिंक कॉपी करें। एक फ़ील्ड में कई पते '
                                             'चिपकाने पर वे पंक्तियों में बँट जाते हैं।'),
                                            ('प्रारूप चुनें',
                                             'मिश्रित वीडियो और फ़ोटो पर ऑटो। केवल ध्वनि पर ऑडियो (MP3)। केवल '
                                             'वीडियो फ़ाइल पर वीडियो (MP4)।'),
                                            ('एक ZIP सहेजें',
                                             'डाउनलोड दबाएँ। सफल फ़ाइलें एक संग्रह में आती हैं; असफल लिंक '
                                             'failures.txt में।')],
                                  'sections': [['सूची ही काम है',
                                                'एक-लिंक वाले डाउनलोडर हर पते पर पेस्ट और इंतज़ार दोहराते हैं। '
                                                'यहाँ आप 33 तक लिंक जोड़ते हैं (प्रीमियम पर 100) और एक बार डाउनलोड '
                                                'दबाते हैं। जब होस्ट अनुमति दे, ब्राउज़र फ़ाइल सीधे लाता है। जब '
                                                'नहीं, सर्वर स्ट्रीम करता है या चित्र और ध्वनि जोड़ता है; ZIP फिर '
                                                'भी ब्राउज़र में बनता है।'],
                                               ['नेटवर्क मिलाना',
                                                'YouTube, Instagram, TikTok, Facebook, X, Pinterest, Reddit, '
                                                'Vimeo, Dailymotion, Wikimedia, Imgur और Flickr एक सूची में बैठ '
                                                'सकते हैं। यही बात इस साइट को केवल-TikTok या केवल-Instagram टूल से '
                                                'अलग करती है। प्लेलिस्ट, बोर्ड और प्रोफ़ाइल एक लिंक से नहीं घूमते; '
                                                'Imgur एल्बम अपवाद है।'],
                                               ['प्रारूप और फ़ोटो',
                                                'ऑटो लिंक के अनुसार MP4 या चित्र रखता है। ऑडियो (MP3) ध्वनि 192 '
                                                'kbps पर निकालता है और स्थिर छवियाँ छोड़ देता है। अगर सूची में '
                                                'फ़ोटो हैं, ऑटो रखें। कैरसेल और गैलरी ऑटो पर हर स्लाइड की एक फ़ाइल '
                                                'देते हैं।'],
                                               ['सीमाएँ और अगला कदम',
                                                'मुफ़्त पेज: 720p, लगभग 10 मिनट, 33 लिंक, घंटे में लगभग 120। निजी '
                                                'पोस्ट और Stories नहीं। एक असफल पंक्ति बाकी को नहीं रोकती।',
                                                'देखें <a href="/limits/">सीमाएँ</a>, <a '
                                                'href="/how-to/youtube/">नेटवर्क गाइड</a>, <a '
                                                'href="/compare-downloaders/">अन्य टूल से अंतर</a>।']],
                                  'faq': [('एक ZIP में कितने लिंक?',
                                           'मुफ़्त पेज पर 33, प्रीमियम पर 100। साइन-इन प्रीमियम खाते की मासिक टोपी '
                                           '500 लिंक प्रति कैलेंडर माह (UTC) है।'),
                                          ('क्या मैं साइटें मिला सकता हूँ?',
                                           'हाँ। बारह समर्थित नेटवर्क एक बैच में आ सकते हैं।'),
                                          ('असफल लिंक ZIP में?',
                                           'फ़ाइल नहीं, लेकिन failures.txt में कारण लिखा होता है। सफल फ़ाइलें उसी '
                                           'संग्रह में रहती हैं।')]},
        '/supported-sites/': {'title': 'समर्थित साइटें: 12 नेटवर्क एक बैच में',
                              'desc': 'YouTube, Instagram, TikTok, Facebook, X, Pinterest, Reddit, Vimeo, '
                                      'Dailymotion, Wikimedia, Imgur और Flickr — एक सूची में, एक ZIP में।',
                              'h1': 'कौन सी साइटें एक साथ चलती हैं',
                              'lead': 'यह डाउनलोडर बारह नेटवर्क के खुले लिंक पढ़ता है और उन्हें एक बैच में मिला '
                                      'सकता है। बैज केवल तभी दिखता है जब सर्वर उस तरह की फ़ाइल वाकई सहेजता है। '
                                      'नीचे वही टूल है।',
                              'crumb': 'समर्थित साइटें',
                              'tool': True,
                              'howto': [('नेटवर्क चुनें', 'नीचे संक्षेप पढ़ें, या होम पर प्लेटफ़ॉर्म कार्ड खोलें।'),
                                        ('खुली लिंक चिपकाएँ',
                                         'विभिन्न साइटों की लिंक एक सूची में आ सकती हैं, मुफ़्त पेज पर 33 तक।'),
                                        ('एक ZIP सहेजें', 'ऑटो मिश्रित प्रकारों को सही फ़ाइल में रखता है।')],
                              'sections': [['वीडियो और मिश्रित नेटवर्क',
                                            'YouTube: वीडियो और Shorts, MP4 या MP3; प्लेलिस्ट क्रॉल नहीं; '
                                            'आयु-सीमित वीडियो जिनके लिए लॉग इन चाहिए, छूटते हैं। TikTok: वीडियो '
                                            'अक्सर बिना वॉटरमार्क प्लेयर फ़ाइल के, और फ़ोटो स्लाइडशो; Stories '
                                            'नहीं। Vimeo: केवल खुले वीडियो, पासवर्ड नहीं। Dailymotion: खुले '
                                            'वीडियो; बिना लॉग इन अक्सर 288p, और प्रीमियम तेज़ स्रोत नहीं गढ़ता।'],
                                           ['फ़ोटो, कैरसेल और एल्बम',
                                            'Instagram: Reels, वीडियो, फ़ोटो, कैरसेल; Stories और हाइलाइट्स नहीं। '
                                            'Facebook: खुले वीडियो और फ़ोटो; एक वीडियो से एक सबसे अच्छी फ़ाइल; '
                                            'अक्सर डेटा-सेंटर पते रुकते हैं। X: खुली पोस्ट पर वीडियो और छवियाँ; '
                                            'x.com और twitter.com; सुरक्षित खाते नहीं। Pinterest: पिन, पूरा बोर्ड '
                                            'नहीं। Reddit: वीडियो, छवियाँ, गैलरी; टेक्स्ट पोस्ट में फ़ाइल नहीं। '
                                            'Imgur: छवियाँ, वीडियो, और एल्बम की हर सार्वजनिक फ़ाइल। Flickr: खुली '
                                            'फ़ोटो, फ़ोटोस्ट्रीम क्रॉल नहीं। Wikimedia: वर्तमान फ़ाइल, पुराने '
                                            'संस्करण या श्रेणियाँ नहीं।'],
                                           ['जो कोई साइट यहाँ नहीं खोलती',
                                            'निजी पोस्ट, लॉग इन के पीछे की सामग्री, और Stories। यह सूची पूर्ण वादा '
                                            'नहीं है कि हर सार्वजनिक URL हमेशा चलेगा: होस्ट फ़ाइल रोक सकता है, और '
                                            'पंक्ति कारण दिखाएगी।',
                                            'देखें <a href="/">बल्क डाउनलोडर</a>, <a '
                                            'href="/how-to/youtube/">गाइड</a>, <a '
                                            'href="/compare-downloaders/">तुलना</a>।']],
                              'faq': [('क्या मैं 12 नेटवर्क एक ZIP में मिला सकता हूँ?',
                                       'हाँ, जब लिंक सार्वजनिक हों और डाउनलोडर उन्हें पढ़ सके, मुफ़्त पेज पर 33 '
                                       'तक।'),
                                      ('Stories या हाइलाइट्स?', 'किसी भी नेटवर्क पर नहीं। साइट लॉग इन नहीं करती।'),
                                      ('अन्य साइटें?',
                                       'कुछ अन्य सार्वजनिक लिंक भी चल सकते हैं, अगर डाउनलोडर उन्हें पढ़े। ऊपर बारह '
                                       'वे हैं जिनके लिए पेज और गाइड हैं।')]},
        '/compare-downloaders/': {'title': 'अन्य डाउनलोडर से यह कैसे अलग है',
                                  'desc': 'एक-लिंक या एक-नेटवर्क टूल की तुलना में: 12 साइटें एक बैच में, एक ZIP, '
                                          'और इस समय बिना विज्ञापन। दावे तथ्यों पर हैं, स्कोर पर नहीं।',
                                  'h1': 'बल्क डाउनलोडर और एक-लिंक टूल',
                                  'lead': 'कई लोकप्रिय डाउनलोडर एक नेटवर्क और एक लिंक पर केंद्रित हैं। यह साइट कई '
                                          'सार्वजनिक लिंक, बारह नेटवर्क तक, एक ZIP में सहेजती है। नीचे का अंतर '
                                          'तथ्यात्मक है; हम हर साइट से तेज़ होने का दावा नहीं करते।',
                                  'crumb': 'तुलना',
                                  'tool': True,
                                  'howto': [],
                                  'sections': [['एक सूची, कई नेटवर्क',
                                                'ssstik जैसे टूल मुख्यतः TikTok और अक्सर एक लिंक पर केंद्रित होते '
                                                'हैं। कुछ अन्य साइटें Instagram या कई नेटवर्क कवर करती हैं, लेकिन '
                                                'आमतौर पर एक बार में एक पता। यहाँ आप YouTube, Instagram, TikTok और '
                                                'अन्य को एक ही काम में मिला सकते हैं, मुफ़्त पेज पर 33 लिंक तक, और '
                                                'सफल फ़ाइलें एक ZIP में आती हैं।'],
                                               ['ZIP, असफल पंक्तियाँ, कोई लॉग इन नहीं',
                                                'ZIP ब्राउज़र में बनता है। असफल लिंक failures.txt में लिखी जाती '
                                                'हैं, बाकी सूची पूरी होती है। साइट लॉग इन नहीं करती, इसलिए निजी '
                                                'पोस्ट और Stories नहीं मिलते — यह सीमा साफ़ कही जाती है, छिपी '
                                                'सफलता नहीं।'],
                                               ['विज्ञापन और कीमत',
                                                'इस समय हर आगंतुक के लिए विज्ञापन बंद हैं। मुफ़्त सीमाएँ 33 लिंक, '
                                                '720p और लगभग 10 मिनट हैं। प्रीमियम 28 $ प्रति माह या 120 $ प्रति '
                                                'वर्ष पर अधिक लिंक और 1080p देता है। हम प्रतियोगियों के स्कोर नहीं '
                                                'गढ़ते, और यह नहीं कहते कि यह पृष्ठ हर दूसरी साइट से तेज़ है। '
                                                'YouTube जैसे कुछ स्रोत प्रॉक्सी के कारण धीमे हो सकते हैं।'],
                                               ['कब दूसरा टूल ठीक हो',
                                                'अगर आपको एक ही TikTok लिंक चाहिए और आप उस साइट के इंटरफ़ेस से '
                                                'परिचित हैं, तो एक-लिंक टूल काफ़ी हो सकता है। अगर आपको कई नेटवर्क '
                                                'की सूची और एक संग्रह चाहिए, तो यह पेज उसी काम के लिए बना है।',
                                                'देखें <a href="/bulk-download-guide/">बल्क गाइड</a>, <a '
                                                'href="/supported-sites/">समर्थित साइटें</a>, <a '
                                                'href="/limits/">सीमाएँ</a>।']],
                                  'faq': [('क्या आप सबसे तेज़ हैं?',
                                           'हम यह दावा नहीं करते। समय स्रोत, प्रॉक्सी और फ़ाइल आकार पर निर्भर करता '
                                           'है। फ़ायदा सूची और एक ZIP है, हर लिंक का वादा किया स्कोर नहीं।'),
                                          ('ssstik से क्या अंतर है?',
                                           'ssstik मुख्यतः TikTok पर केंद्रित है। यह साइट बारह नेटवर्क और बल्क ZIP '
                                           'संभालती है, न कि केवल एक TikTok लिंक।'),
                                          ('क्या विज्ञापन हैं?',
                                           'इस समय बंद हैं। प्रतियोगी साइटों पर अक्सर विज्ञापन होते हैं; उनकी '
                                           'वर्तमान स्थिति उनके पेज पर जाँचें।')]}},
 'vi': {'/troubleshooting/': {'title': 'Lỗi tải: vì sao một dòng thất bại',
                              'desc': 'failures.txt, bài riêng tư, giới hạn thời lượng, chặn Facebook và YouTube '
                                      'giới hạn độ tuổi. Thử lại các liên kết thất bại; ZIP còn lại vẫn hoàn tất.',
                              'h1': 'Khi một liên kết không tải được',
                              'lead': 'Một dòng thất bại không dừng cả lô. Lý do được ghi trên dòng đó và trong '
                                      'failures.txt của ZIP. Dưới đây là các nguyên nhân thường gặp và bước tiếp '
                                      'theo. Ở trên là cùng công cụ với trang chủ.',
                              'crumb': 'Lỗi',
                              'tool': True,
                              'howto': [('Đọc dòng và failures.txt',
                                         'Xem thông báo của liên kết thất bại. Cùng văn bản nằm trong failures.txt '
                                         'của ZIP.'),
                                        ('Chỉ thử lại các liên kết thất bại',
                                         'Lấy các tệp đã tạo ra khỏi ZIP. Chỉ dán các liên kết còn lại vào danh '
                                         'sách mới.'),
                                        ('Kiểm tra giới hạn hoặc đăng nhập',
                                         'Video có thể dài hơn gói của bạn, hoặc trang yêu cầu đăng nhập. Bài '
                                         'riêng tư không mở được ở đây.')],
                              'sections': [['Một dòng thất bại, phần còn lại hoàn tất',
                                            'Trình tải này coi danh sách là một việc. Các tệp tạo được vào một '
                                            'ZIP. Liên kết thất bại được ghi vào failures.txt, các dòng khác vẫn '
                                            'chạy. Không cần hủy cả lô.'],
                                           ['Bài riêng tư, Stories và đăng nhập',
                                            'Trang không đăng nhập bất kỳ mạng nào. Instagram riêng tư, tài khoản '
                                            'X được bảo vệ, nhóm Facebook kín, Vimeo có mật khẩu, và YouTube chỉ '
                                            'dành cho thành viên bị bỏ qua. Stories và Highlights không được hỗ '
                                            'trợ. Nếu trình duyệt không mở bài khi chưa có tài khoản, công cụ này '
                                            'cũng không mở được.'],
                                           ['Giới hạn thời lượng, chất lượng và theo giờ',
                                            'Trên trang miễn phí, video khoảng 10 phút và tối đa 720p, 33 liên kết '
                                            'mỗi lô, và khoảng 120 liên kết mỗi giờ từ một địa chỉ. Video dài hơn '
                                            'hoặc lớn hơn chỉ bị từ chối trên dòng đó. Premium nâng giới hạn: xem '
                                            '<a href="/limits/">giới hạn</a> và <a href="/pricing/">giá</a>.'],
                                           ['Facebook và địa chỉ trung tâm dữ liệu',
                                            'Facebook thường từ chối địa chỉ trung tâm dữ liệu. Đó là giới hạn '
                                            'thật. Lý do hiện trên dòng. Đợi rồi chỉ thử lại các liên kết đó đôi '
                                            'khi hữu ích. Gửi mật khẩu sẽ không giúp — trang không hỏi mật khẩu.'],
                                           ['YouTube giới hạn độ tuổi',
                                            'Video hoặc Shorts YouTube yêu cầu đăng nhập Google bị bỏ qua. Trang '
                                            'không vào YouTube. Các video công khai khác trong cùng danh sách vẫn '
                                            'có thể hoàn tất.'],
                                           ['ZIP và bản sao trên máy chủ',
                                            'ZIP được tạo trong trình duyệt. Hãy để tab mở cho đến khi tệp được '
                                            'lưu. Các tệp máy chủ phải giữ lại sẽ bị xóa khoảng một giờ sau khi '
                                            'ZIP sẵn sàng. Nếu trình duyệt không tạo được ZIP, trang hiện thông '
                                            'báo; hãy thử lại.',
                                            'Xem <a href="/faq/">câu hỏi thường gặp</a>, <a '
                                            'href="/supported-sites/">các trang được hỗ trợ</a>, <a href="/">trình '
                                            'tải hàng loạt</a>.']],
                              'faq': [('failures.txt là gì?',
                                       'Một tệp văn bản ngắn trong ZIP, liệt kê các liên kết và lý do không tạo '
                                       'được trong lô này. Các tệp thành công vẫn ở trong cùng kho lưu trữ.'),
                                      ('Tôi chỉ thử lại các liên kết thất bại được không?',
                                       'Có. Lấy các tệp thành công ra, rồi chỉ dán các liên kết còn lại vào danh '
                                       'sách mới.'),
                                      ('Vì sao không có Stories?',
                                       'Trang không đăng nhập, nên Stories và Highlights không được hỗ trợ.'),
                                      ('Vì sao Facebook thường dừng?',
                                       'Facebook thường chặn địa chỉ trung tâm dữ liệu. Lý do nằm trên dòng; đợi '
                                       'rồi chỉ thử lại các liên kết đó.')]},
        '/limits/': {'title': 'Giới hạn: gói miễn phí và Premium',
                     'desc': 'Miễn phí: 33 liên kết, 720p, khoảng 10 phút, khoảng 120 mỗi giờ. Premium 28 $ mỗi '
                             'tháng hoặc 120 $ mỗi năm: 100 liên kết, 1080p, 60 phút, 500 mỗi tháng.',
                     'h1': 'Giới hạn miễn phí và Premium',
                     'lead': 'Trên trang miễn phí: 33 liên kết một lúc, video tối đa 720p và khoảng 10 phút, '
                             'khoảng 120 liên kết mỗi giờ từ một địa chỉ. Premium là 28 $ mỗi tháng hoặc 120 $ mỗi '
                             'năm. Bảng dưới đây giống các trang khác.',
                     'crumb': 'Giới hạn',
                     'tool': True,
                     'howto': [],
                     'sections': [['Trang miễn phí cho gì',
                                   'Tối đa 33 liên kết mỗi lô. Video tối đa 720p; với Short hoặc Reel dọc, giới '
                                   'hạn là cạnh ngắn hơn (720×1280). Mỗi video khoảng 10 phút. Khoảng 120 liên kết '
                                   'mỗi giờ từ một địa chỉ mạng. Ảnh và carousel thành hình khi để Tự động. Không '
                                   'cần tài khoản. Quảng cáo hiện đang tắt.'],
                                  ['Premium thay đổi gì',
                                   '100 liên kết một lúc, video tối đa 1080p, khoảng 60 phút, và lô của bạn chạy '
                                   'trước các lô miễn phí. Với tài khoản đã đăng nhập: 500 liên kết mỗi tháng lịch '
                                   '(UTC). Sau giới hạn đó bạn vẫn tải được, với giới hạn miễn phí, cho đến khi '
                                   'tháng đặt lại. Gói tháng là 28 $ mỗi tháng, gói năm là 120 $ mỗi năm (10 $ mỗi '
                                   'tháng, tiết kiệm 64%).',
                                   'Premium không mở bài riêng tư, Stories hay đăng nhập. Trên Dailymotion, '
                                   'Premium không tạo ra nguồn sắc hơn nếu tệp công khai chỉ là 288p.'],
                                  ['Điều cả hai gói đều không làm',
                                   'Trang không đăng nhập. Danh sách phát, bảng, hồ sơ hoặc photostream không bị '
                                   'quét từ một liên kết (album Imgur là ngoại lệ: mỗi hình công khai một tệp). '
                                   'Trên Wikimedia chỉ tệp hiện tại được lưu, không phải bản cũ. Từ video Facebook '
                                   'chỉ lưu một tệp tốt nhất, HD nếu có.',
                                   'Xem <a href="/pricing/">giá</a>, <a href="/troubleshooting/">lỗi</a>, <a '
                                   'href="/faq/">câu hỏi</a>.']],
                     'faq': [('Hết 500 liên kết tháng thì sao?',
                              'Bạn vẫn tải được, với kích thước lô, chất lượng và thời lượng miễn phí, cho đến khi '
                              'tháng lịch (UTC) đặt lại.'),
                             ('Premium có mở bài riêng tư không?',
                              'Không. Cả hai gói đều không đăng nhập, nên bài riêng tư, Stories và Highlights bị '
                              'bỏ qua.'),
                             ('Giới hạn theo giờ áp dụng cho ai?',
                              'Khoảng 120 liên kết mỗi giờ trên địa chỉ miễn phí. Lô Premium chạy trước các lô '
                              'miễn phí; trần 500 mỗi tháng áp dụng cho tài khoản đã đăng nhập.')]},
        '/faq/': {'title': 'Câu hỏi thường gặp | Bulk Media Downloader',
                  'desc': 'Câu trả lời ngắn về các trang được hỗ trợ, giới hạn miễn phí, Premium 28 $ mỗi tháng '
                          'hoặc 120 $ mỗi năm, và trần 500 liên kết mỗi tháng lịch.',
                  'h1': 'Câu hỏi thường gặp',
                  'lead': 'Câu trả lời ngắn về trình tải hàng loạt. Ô bên dưới giống trang chủ: dán liên kết và '
                          'lưu một ZIP.',
                  'crumb': 'Câu hỏi thường gặp',
                  'tool': True,
                  'howto': [('Dán liên kết', 'Sao chép liên kết video hoặc ảnh mở và đưa vào ô, tối đa 33.'),
                            ('Chọn định dạng',
                             'Để Tự động với danh sách hỗn hợp. Chỉ cần tiếng thì chọn Âm thanh (MP3).'),
                            ('Lưu ZIP', 'Nhấn Tải xuống và để tab mở cho đến khi trình duyệt lưu tệp.')],
                  'sections': [['Những điều hữu ích cần biết trước',
                                'Đây là trình tải phương tiện hàng loạt: nhiều liên kết công khai, tối đa mười hai '
                                'mạng, một ZIP. Đây không phải tiện ích hay ứng dụng. Trang không đăng nhập. Giới '
                                'hạn miễn phí và giá Premium nằm đủ ở <a href="/limits/">giới hạn</a> và <a '
                                'href="/pricing/">giá</a>. Dưới đây là các câu hỏi thường gặp.']],
                  'faq': [('Những trang nào được hỗ trợ?',
                           'YouTube, Instagram, TikTok, Facebook, X, Pinterest, Reddit, Vimeo, Dailymotion, '
                           'Wikimedia, Imgur và Flickr. Chúng có thể chung một danh sách. Chi tiết: <a '
                           'href="/supported-sites/">các trang được hỗ trợ</a>.'),
                          ('Có miễn phí không?',
                           'Có. Trên trang miễn phí: 33 liên kết, video 720p và khoảng 10 phút, khoảng 120 liên '
                           'kết mỗi giờ từ một địa chỉ. Không cần tài khoản.'),
                          ('Giá Premium?',
                           '28 $ mỗi tháng hoặc 120 $ mỗi năm. 100 liên kết một lúc, 1080p, khoảng 60 phút, hàng '
                           'đợi ưu tiên, và 500 liên kết mỗi tháng lịch (UTC) với tài khoản đã đăng nhập.'),
                          ('Có cần tiện ích hay ứng dụng không?',
                           'Không. Đây là trang web chạy trong trình duyệt, trên điện thoại hoặc máy tính. Không '
                           'cần cài gì.'),
                          ('Bài riêng tư hoặc Stories?',
                           'Không. Trang không đăng nhập. Stories và Highlights không được hỗ trợ.'),
                          ('Chất lượng MP3?',
                           '192 kbps, từ kênh tiếng mở. Ảnh bị bỏ qua ở chế độ MP3; khi đó hãy dùng Tự động.'),
                          ('ZIP được tạo ở đâu?',
                           'Trong trình duyệt của bạn. Bản sao tạm trên máy chủ bị xóa khoảng một giờ sau khi ZIP '
                           'sẵn sàng.'),
                          ('Nếu một liên kết thất bại?',
                           'Lý do nằm trên dòng đó và trong failures.txt. Phần còn lại của lô vẫn chạy. Xem <a '
                           'href="/troubleshooting/">lỗi</a>.'),
                          ('Có quảng cáo không?', 'Hiện đang tắt với mọi khách.'),
                          ('Việc này có hợp pháp không?',
                           'Chỉ khi bạn có quyền. Hãy lưu tệp của bạn hoặc tệp được giấy phép cho phép. Xem <a '
                           'href="/terms/">điều khoản</a>.')]},
        '/bulk-download-guide/': {'title': 'Hướng dẫn tải hàng loạt: nhiều liên kết, một ZIP',
                                  'desc': 'Cách tải nhiều video hoặc ảnh cùng lúc: lập danh sách, trộn mạng, chọn '
                                          'định dạng, và lưu một ZIP.',
                                  'h1': 'Cách tải nhiều tệp cùng lúc',
                                  'lead': 'Tải hàng loạt nghĩa là nhiều liên kết công khai trong một việc, và các '
                                          'tệp thành công vào một ZIP. Hướng dẫn này giải thích cùng công cụ trên '
                                          'trang chủ, tối đa mười hai mạng.',
                                  'crumb': 'Hướng dẫn tải hàng loạt',
                                  'tool': True,
                                  'howto': [('Thu thập liên kết',
                                             'Trên mỗi bài bạn cần, chọn Chia sẻ rồi Sao chép liên kết. Dán nhiều '
                                             'địa chỉ vào một ô thì chúng tách thành từng dòng.'),
                                            ('Chọn định dạng',
                                             'Tự động khi xen video và ảnh. Âm thanh (MP3) khi chỉ cần tiếng. '
                                             'Video (MP4) khi chỉ cần tệp video.'),
                                            ('Lưu một ZIP',
                                             'Nhấn Tải xuống. Các tệp thành công vào một kho lưu trữ; liên kết '
                                             'thất bại vào failures.txt.')],
                                  'sections': [['Danh sách chính là công việc',
                                                'Trình tải một liên kết bắt bạn dán và chờ từng địa chỉ. Ở đây bạn '
                                                'thêm tối đa 33 liên kết (100 với Premium) và nhấn Tải xuống một '
                                                'lần. Khi máy chủ tệp cho phép, trình duyệt tải trực tiếp. Khi '
                                                'không, máy chủ truyền hoặc ghép hình và tiếng; ZIP vẫn được tạo '
                                                'trong trình duyệt.'],
                                               ['Trộn mạng',
                                                'YouTube, Instagram, TikTok, Facebook, X, Pinterest, Reddit, '
                                                'Vimeo, Dailymotion, Wikimedia, Imgur và Flickr có thể chung một '
                                                'danh sách. Đó là điểm khác với công cụ chỉ dành cho TikTok hoặc '
                                                'chỉ Instagram. Danh sách phát, bảng và hồ sơ không bị quét từ một '
                                                'liên kết; album Imgur là ngoại lệ.'],
                                               ['Định dạng và ảnh',
                                                'Tự động giữ MP4 hoặc hình tùy liên kết. Âm thanh (MP3) trích '
                                                'tiếng ở 192 kbps và bỏ hình tĩnh. Nếu danh sách có ảnh, hãy để Tự '
                                                'động. Carousel và bộ sưu tập, với Tự động, cho một tệp mỗi '
                                                'slide.'],
                                               ['Giới hạn và bước tiếp',
                                                'Trang miễn phí: 720p, khoảng 10 phút, 33 liên kết, khoảng 120 mỗi '
                                                'giờ. Không gồm bài riêng tư và Stories. Một dòng thất bại không '
                                                'dừng phần còn lại.',
                                                'Xem <a href="/limits/">giới hạn</a>, <a '
                                                'href="/how-to/youtube/">hướng dẫn theo mạng</a>, <a '
                                                'href="/compare-downloaders/">khác gì các công cụ một liên '
                                                'kết</a>.']],
                                  'faq': [('Bao nhiêu liên kết trong một ZIP?',
                                           '33 trên trang miễn phí, 100 với Premium. Trần tháng của tài khoản '
                                           'Premium đã đăng nhập là 500 liên kết mỗi tháng lịch (UTC).'),
                                          ('Tôi có trộn các trang được không?',
                                           'Có. Mười hai mạng được hỗ trợ có thể chung một lô.'),
                                          ('Liên kết thất bại có trong ZIP không?',
                                           'Không có tệp, nhưng lý do được ghi trong failures.txt. Các tệp thành '
                                           'công vẫn ở trong cùng kho lưu trữ.')]},
        '/supported-sites/': {'title': 'Các trang được hỗ trợ: 12 mạng trong một lô',
                              'desc': 'YouTube, Instagram, TikTok, Facebook, X, Pinterest, Reddit, Vimeo, '
                                      'Dailymotion, Wikimedia, Imgur và Flickr — một danh sách, một ZIP.',
                              'h1': 'Những trang nào chạy cùng lúc',
                              'lead': 'Trình tải này đọc liên kết mở từ mười hai mạng và có thể trộn chúng trong '
                                      'một lô. Huy hiệu chỉ hiện khi máy chủ thực sự lưu loại tệp đó. Công cụ '
                                      'giống hệt ở dưới.',
                              'crumb': 'Các trang được hỗ trợ',
                              'tool': True,
                              'howto': [('Chọn mạng', 'Đọc tóm tắt bên dưới, hoặc mở thẻ nền tảng trên trang chủ.'),
                                        ('Dán liên kết mở',
                                         'Liên kết từ các trang khác nhau có thể chung một danh sách, tối đa 33 '
                                         'trên trang miễn phí.'),
                                        ('Lưu một ZIP', 'Tự động giữ mỗi loại đúng tệp.')],
                              'sections': [['Video và mạng hỗn hợp',
                                            'YouTube: video và Shorts, MP4 hoặc MP3; không quét danh sách phát; '
                                            'video giới hạn độ tuổi cần đăng nhập bị bỏ qua. TikTok: video thường '
                                            'từ tệp trình phát không thủy ấn, và trình chiếu ảnh; không gồm '
                                            'Stories. Vimeo: chỉ video mở, không mật khẩu. Dailymotion: video mở; '
                                            'không đăng nhập thường chỉ 288p, và Premium không tạo ra nguồn sắc '
                                            'hơn.'],
                                           ['Ảnh, carousel và album',
                                            'Instagram: Reels, video, ảnh, carousel; không gồm Stories và '
                                            'Highlights. Facebook: video và ảnh mở; một tệp tốt nhất mỗi video; '
                                            'thường bị chặn địa chỉ trung tâm dữ liệu. X: video và hình trên bài '
                                            'mở; x.com và twitter.com; không gồm tài khoản được bảo vệ. Pinterest: '
                                            'ghim, không phải cả bảng. Reddit: video, hình, bộ sưu tập; bài chữ '
                                            'không có tệp. Imgur: hình, video, và mỗi tệp công khai trong album. '
                                            'Flickr: ảnh mở, không quét photostream. Wikimedia: tệp hiện tại, '
                                            'không phải bản cũ hay danh mục.'],
                                           ['Điều không mạng nào mở ở đây',
                                            'Bài riêng tư, nội dung sau đăng nhập, và Stories. Danh sách này không '
                                            'hứa mọi URL công khai luôn chạy: máy chủ tệp có thể chặn, và dòng sẽ '
                                            'hiện lý do.',
                                            'Xem <a href="/">trình tải hàng loạt</a>, <a '
                                            'href="/how-to/youtube/">hướng dẫn</a>, <a '
                                            'href="/compare-downloaders/">so sánh</a>.']],
                              'faq': [('Tôi có trộn 12 mạng trong một ZIP được không?',
                                       'Có, khi các liên kết công khai và trình tải đọc được chúng, tối đa 33 trên '
                                       'trang miễn phí.'),
                                      ('Stories hoặc Highlights?',
                                       'Không, trên bất kỳ mạng nào. Trang không đăng nhập.'),
                                      ('Các trang khác?',
                                       'Một số liên kết công khai khác cũng có thể chạy, nếu trình tải đọc được. '
                                       'Mười hai trang trên là những trang có trang riêng và hướng dẫn.')]},
        '/compare-downloaders/': {'title': 'Trình tải này khác các công cụ khác thế nào',
                                  'desc': 'So với công cụ một liên kết hoặc một mạng: 12 trang trong một lô, một '
                                          'ZIP, và hiện không có quảng cáo. Các khẳng định dựa trên sự thật, không '
                                          'phải điểm số.',
                                  'h1': 'Trình tải hàng loạt và công cụ một liên kết',
                                  'lead': 'Nhiều trình tải phổ biến tập trung vào một mạng và một liên kết. Trang '
                                          'này lưu nhiều liên kết công khai, tối đa mười hai mạng, trong một ZIP. '
                                          'Khác biệt dưới đây là sự thật; chúng tôi không khẳng định nhanh hơn mọi '
                                          'trang khác.',
                                  'crumb': 'So sánh',
                                  'tool': True,
                                  'howto': [],
                                  'sections': [['Một danh sách, nhiều mạng',
                                                'Các công cụ như ssstik chủ yếu tập trung vào TikTok và thường là '
                                                'một liên kết. Một số trang khác phủ Instagram hoặc nhiều mạng, '
                                                'nhưng thường một địa chỉ mỗi lần. Ở đây bạn có thể trộn YouTube, '
                                                'Instagram, TikTok và các mạng khác trong cùng một việc, tối đa 33 '
                                                'liên kết trên trang miễn phí, và các tệp thành công vào một ZIP.'],
                                               ['ZIP, dòng thất bại, không đăng nhập',
                                                'ZIP được tạo trong trình duyệt. Liên kết thất bại được ghi vào '
                                                'failures.txt, phần còn lại của danh sách hoàn tất. Trang không '
                                                'đăng nhập, nên bài riêng tư và Stories không có — giới hạn này '
                                                'được nói rõ, không phải thành công giấu.'],
                                               ['Quảng cáo và giá',
                                                'Hiện quảng cáo đang tắt với mọi khách. Giới hạn miễn phí là 33 '
                                                'liên kết, 720p và khoảng 10 phút. Premium với 28 $ mỗi tháng hoặc '
                                                '120 $ mỗi năm cho nhiều liên kết hơn và 1080p. Chúng tôi không '
                                                'bịa điểm số đối thủ, và không nói rằng trang này nhanh hơn mọi '
                                                'trang khác. Một số nguồn như YouTube có thể chậm hơn vì proxy.'],
                                               ['Khi nào công cụ khác vẫn ổn',
                                                'Nếu bạn chỉ cần một liên kết TikTok và đã quen giao diện trang '
                                                'đó, công cụ một liên kết có thể đủ. Nếu bạn cần một danh sách '
                                                'nhiều mạng và một kho lưu trữ, trang này được làm cho việc đó.',
                                                'Xem <a href="/bulk-download-guide/">hướng dẫn hàng loạt</a>, <a '
                                                'href="/supported-sites/">các trang được hỗ trợ</a>, <a '
                                                'href="/limits/">giới hạn</a>.']],
                                  'faq': [('Các bạn có phải nhanh nhất không?',
                                           'Chúng tôi không khẳng định điều đó. Thời gian phụ thuộc vào nguồn, '
                                           'proxy và kích thước tệp. Lợi thế là danh sách và một ZIP, không phải '
                                           'điểm số hứa cho từng liên kết.'),
                                          ('Khác ssstik thế nào?',
                                           'ssstik chủ yếu tập trung vào TikTok. Trang này xử lý mười hai mạng và '
                                           'ZIP hàng loạt, không chỉ một liên kết TikTok.'),
                                          ('Có quảng cáo không?',
                                           'Hiện đang tắt. Các trang đối thủ thường có quảng cáo; hãy kiểm tra '
                                           'trạng thái hiện tại trên trang của họ.')]}},
 'ar': {'/troubleshooting/': {'title': 'أخطاء التنزيل: لماذا فشل صف',
                              'desc': 'failures.txt والمنشورات الخاصة وحدود المدة وحجب Facebook وYouTube مقيد '
                                      'العمر. أعد الروابط الفاشلة؛ يكتمل ZIP للبقية.',
                              'h1': 'عندما لا يُنزَّل رابط',
                              'lead': 'صف فاشل لا يوقف الدفعة كلها. يُكتب السبب في ذلك الصف وفي failures.txt داخل '
                                      'ZIP. أدناه أسباب شائعة والخطوة التالية. في الأعلى الأداة نفسها في الصفحة '
                                      'الرئيسية.',
                              'crumb': 'الأخطاء',
                              'tool': True,
                              'howto': [('اقرأ الصف وfailures.txt',
                                         'انظر رسالة الرابط الفاشل. النص نفسه موجود في failures.txt داخل ZIP.'),
                                        ('أعد فقط الروابط الفاشلة',
                                         'أخرج الملفات التي أُنشئت من ZIP. الصق فقط الروابط المتبقية في قائمة '
                                         'جديدة.'),
                                        ('تحقق من الحد أو تسجيل الدخول',
                                         'قد يكون الفيديو أطول من خطتك، أو يطلب الموقع تسجيل دخول. المنشورات '
                                         'الخاصة لا تُفتح هنا.')],
                              'sections': [['صف فاشل والبقية تكتمل',
                                            'تعامل هذه الأداة القائمة كمهمة واحدة. تدخل الملفات المنشأة إلى ZIP. '
                                            'يُكتب الرابط الفاشل في failures.txt وتستمر الصفوف الأخرى. لا حاجة '
                                            'لإلغاء الدفعة كلها.'],
                                           ['منشورات خاصة وStories وتسجيل الدخول',
                                            'الموقع لا يسجّل الدخول إلى أي شبكة. تُتخطى Instagram الخاصة وحسابات X '
                                            'المحمية ومجموعات Facebook المغلقة وVimeo بكلمة مرور وYouTube للأعضاء '
                                            'فقط. Stories وHighlights غير مدعومة. إذا لم يفتح المتصفح المنشور بلا '
                                            'حساب فلن تفتحه هذه الأداة أيضًا.'],
                                           ['حدود المدة والجودة والساعة',
                                            'في الصفحة المجانية الفيديو نحو 10 دقائق وحتى 720p، و33 رابطًا في '
                                            'الدفعة، ونحو 120 رابطًا في الساعة من عنوان واحد. يُرفض الفيديو الأطول '
                                            'أو الأكبر في ذلك الصف فقط. ترفع Premium الحدود: انظر <a '
                                            'href="/limits/">الحدود</a> و<a href="/pricing/">الأسعار</a>.'],
                                           ['Facebook وعناوين مراكز البيانات',
                                            'كثيرًا ما يرفض Facebook عناوين مراكز البيانات. هذا حد حقيقي. يظهر '
                                            'السبب في الصف. الانتظار ثم إعادة تلك الروابط فقط قد يساعد أحيانًا. '
                                            'إرسال كلمة المرور لن يفيد — الموقع لا يطلبها.'],
                                           ['YouTube مقيد العمر',
                                            'تُتخطى فيديوهات أو Shorts YouTube التي تتطلب تسجيل دخول Google. '
                                            'الموقع لا يدخل YouTube. يمكن أن تكتمل الفيديوهات العامة الأخرى في '
                                            'القائمة نفسها.'],
                                           ['ZIP ونسخ الخادم',
                                            'يُنشأ ZIP في المتصفح. اترك التبويب مفتوحًا حتى يُحفظ الملف. تُحذف '
                                            'الملفات التي يضطر الخادم إلى الاحتفاظ بها بعد نحو ساعة من جاهزية ZIP. '
                                            'إذا تعذّر على المتصفح إنشاء ZIP تظهر رسالة؛ أعد المحاولة.',
                                            'انظر <a href="/faq/">الأسئلة الشائعة</a> و<a '
                                            'href="/supported-sites/">المواقع المدعومة</a> و<a href="/">المنزّل '
                                            'الجماعي</a>.']],
                              'faq': [('ما هو failures.txt؟',
                                       'ملف نصي قصير داخل ZIP يسرد الروابط والأسباب التي لم تُنشأ في هذه الدفعة. '
                                       'تبقى الملفات الناجحة في الأرشيف نفسه.'),
                                      ('هل يمكنني إعادة الروابط الفاشلة فقط؟',
                                       'نعم. أخرج الملفات الناجحة ثم الصق فقط الروابط المتبقية في قائمة جديدة.'),
                                      ('لماذا لا توجد Stories؟',
                                       'الموقع لا يسجّل الدخول، لذلك Stories وHighlights غير مدعومة.'),
                                      ('لماذا يتوقف Facebook كثيرًا؟',
                                       'غالبًا ما يحجب Facebook عناوين مراكز البيانات. السبب في الصف؛ انتظر ثم أعد '
                                       'تلك الروابط فقط.')]},
        '/limits/': {'title': 'الحدود: الخطة المجانية وPremium',
                     'desc': 'مجاني: 33 رابطًا و720p ونحو 10 دقائق ونحو 120 في الساعة. Premium بـ 28 $ شهريًا أو '
                             '120 $ سنويًا: 100 رابط و1080p و60 دقيقة و500 في الشهر.',
                     'h1': 'حدود المجاني وPremium',
                     'lead': 'في الصفحة المجانية: 33 رابطًا دفعة واحدة، فيديو حتى 720p ونحو 10 دقائق، ونحو 120 '
                             'رابطًا في الساعة من عنوان واحد. خطة Premium بـ 28 $ شهريًا أو 120 $ سنويًا. الجدول '
                             'أدناه هو نفسه في الصفحات الأخرى.',
                     'crumb': 'الحدود',
                     'tool': True,
                     'howto': [],
                     'sections': [['ماذا تعطي الصفحة المجانية',
                                   'حتى 33 رابطًا في الدفعة. فيديو حتى 720p؛ مع Short أو Reel عمودي الحد هو الضلع '
                                   'الأقصر (720×1280). كل فيديو نحو 10 دقائق. نحو 120 رابطًا في الساعة من عنوان '
                                   'شبكة واحد. تصبح الصور والـ carousel صورًا مع «تلقائي». لا يلزم حساب. الإعلانات '
                                   'متوقفة حاليًا.'],
                                  ['ماذا تغيّر Premium',
                                   '100 رابط دفعة واحدة، فيديو حتى 1080p، نحو 60 دقيقة، ودفعتك تسبق الدفعات '
                                   'المجانية. للحساب المسجّل الدخول: 500 رابط في كل شهر ميلادي (UTC). بعد ذلك الحد '
                                   'ما زلت تستطيع التنزيل بالحدود المجانية إلى أن يُعاد تعيين الشهر. الخطة الشهرية '
                                   '28 $ شهريًا، والسنوية 120 $ سنويًا (10 $ شهريًا، توفير 64%).',
                                   'لا تفتح Premium منشورات خاصة أو Stories أو تسجيل دخول. على Dailymotion لا '
                                   'تخترع مصدرًا أحدّ إذا كان الملف العام 288p فقط.'],
                                  ['ما لا تفعله الخطتان',
                                   'الموقع لا يسجّل الدخول. لا زحف إلى قوائم التشغيل أو اللوحات أو الملفات الشخصية '
                                   'أو تدفق الصور من رابط واحد (ألبوم Imgur استثناء: كل صورة عامة ملف). على '
                                   'Wikimedia يُحفظ الملف الحالي فقط لا النسخ القديمة. من فيديو Facebook يُحفظ ملف '
                                   'واحد أفضل، بدقة HD إن وُجدت.',
                                   'انظر <a href="/pricing/">الأسعار</a> و<a href="/troubleshooting/">الأخطاء</a> '
                                   'و<a href="/faq/">الأسئلة</a>.']],
                     'faq': [('ماذا بعد نفاد 500 رابط شهريًا؟',
                              'ما زلت تستطيع التنزيل بحجم الدفعة والجودة والمدة المجانية إلى أن يُعاد تعيين الشهر '
                              'الميلادي (UTC).'),
                             ('هل تفتح Premium منشورات خاصة؟',
                              'لا. الخطتان بلا تسجيل دخول، لذلك تُتخطى المنشورات الخاصة وStories وHighlights.'),
                             ('على من ينطبق حد الساعة؟',
                              'نحو 120 رابطًا في الساعة على العنوان المجاني. تسبق دفعات Premium الدفعات المجانية؛ '
                              'وينطبق سقف الـ 500 الشهري على الحساب المسجّل الدخول.')]},
        '/faq/': {'title': 'أسئلة شائعة | Bulk Media Downloader',
                  'desc': 'إجابات قصيرة عن المواقع المدعومة والحدود المجانية وPremium بـ 28 $ شهريًا أو 120 $ '
                          'سنويًا وسقف 500 رابط في الشهر الميلادي.',
                  'h1': 'أسئلة شائعة',
                  'lead': 'إجابات قصيرة عن المنزّل الجماعي. المربع أدناه هو نفسه في الصفحة الرئيسية: الصق الروابط '
                          'واحفظ ZIP.',
                  'crumb': 'أسئلة شائعة',
                  'tool': True,
                  'howto': [('الصق الروابط', 'انسخ روابط فيديوهات أو صور مفتوحة وضعها في المربع، حتى 33.'),
                            ('اختر التنسيق', 'اترك «تلقائي» للقائمة المختلطة. للصوت فقط اختر صوت (MP3).'),
                            ('احفظ ZIP', 'اضغط تنزيل واترك التبويب مفتوحًا حتى يحفظ المتصفح الملف.')],
                  'sections': [['ما يفيد معرفته أولًا',
                                'هذا منزّل وسائط جماعي: عدة روابط عامة، حتى اثنتي عشرة شبكة، في ZIP واحد. ليست '
                                'إضافة ولا تطبيقًا. الموقع لا يسجّل الدخول. الحدود المجانية وأسعار Premium كاملة '
                                'في <a href="/limits/">الحدود</a> و<a href="/pricing/">الأسعار</a>. أدناه أسئلة '
                                'متكررة.']],
                  'faq': [('أي مواقع مدعومة؟',
                           'YouTube وInstagram وTikTok وFacebook وX وPinterest وReddit وVimeo وDailymotion '
                           'وWikimedia وImgur وFlickr. يمكن أن تشترك في قائمة واحدة. التفاصيل: <a '
                           'href="/supported-sites/">المواقع المدعومة</a>.'),
                          ('هل هو مجاني؟',
                           'نعم. في الصفحة المجانية: 33 رابطًا وفيديو 720p ونحو 10 دقائق ونحو 120 رابطًا في الساعة '
                           'من عنوان واحد. لا يلزم حساب.'),
                          ('سعر Premium؟',
                           '28 $ شهريًا أو 120 $ سنويًا. 100 رابط دفعة واحدة و1080p ونحو 60 دقيقة وطابور أولوية '
                           'و500 رابط في كل شهر ميلادي (UTC) للحساب المسجّل الدخول.'),
                          ('هل أحتاج إضافة أو تطبيقًا؟',
                           'لا. هذه صفحة ويب تعمل في المتصفح على هاتف أو حاسوب. لا تثبّت شيئًا.'),
                          ('منشورات خاصة أو Stories؟',
                           'لا. الموقع لا يسجّل الدخول. Stories وHighlights غير مدعومة.'),
                          ('جودة MP3؟',
                           '192 kbps من المسار الصوتي المفتوح. تُتخطى الصور في وضع MP3؛ استخدم «تلقائي» حينها.'),
                          ('أين يُنشأ ZIP؟',
                           'في متصفحك. تُحذف النسخ المؤقتة على الخادم بعد نحو ساعة من جاهزية ZIP.'),
                          ('إذا فشل رابط؟',
                           'السبب في ذلك الصف وفي failures.txt. تستمر بقية الدفعة. انظر <a '
                           'href="/troubleshooting/">الأخطاء</a>.'),
                          ('هل هناك إعلانات؟', 'متوقفة حاليًا لكل زائر.'),
                          ('هل هذا قانوني؟',
                           'فقط إذا كان لك الحق. احفظ ملفاتك أو الملفات التي يسمح الترخيص بها. انظر <a '
                           'href="/terms/">الشروط</a>.')]},
        '/bulk-download-guide/': {'title': 'دليل التنزيل الجماعي: عدة روابط وZIP واحد',
                                  'desc': 'كيف تنزّل عدة فيديوهات أو صور دفعة واحدة: أنشئ قائمة واخلط الشبكات '
                                          'واختر التنسيق واحفظ ZIP.',
                                  'h1': 'كيف تنزّل عدة ملفات دفعة واحدة',
                                  'lead': 'التنزيل الجماعي يعني عدة روابط عامة في مهمة واحدة، والملفات الناجحة في '
                                          'ZIP واحد. يشرح هذا الدليل الأداة نفسها في الصفحة الرئيسية، حتى اثنتي '
                                          'عشرة شبكة.',
                                  'crumb': 'دليل التنزيل الجماعي',
                                  'tool': True,
                                  'howto': [('اجمع الروابط',
                                             'على كل منشور تحتاجه اختر مشاركة ثم انسخ الرابط. لصق عدة عناوين في '
                                             'حقل واحد يقسمها إلى أسطر.'),
                                            ('اختر التنسيق',
                                             '«تلقائي» عند خلط فيديو وصور. صوت (MP3) للصوت فقط. فيديو (MP4) لملف '
                                             'الفيديو فقط.'),
                                            ('احفظ ZIP واحدًا',
                                             'اضغط تنزيل. تدخل الملفات الناجحة أرشيفًا واحدًا؛ والروابط الفاشلة '
                                             'إلى failures.txt.')],
                                  'sections': [['القائمة هي المهمة',
                                                'منزّل الرابط الواحد يجبرك على اللصق والانتظار لكل عنوان. هنا تضيف '
                                                'حتى 33 رابطًا (100 مع Premium) وتضغط تنزيل مرة واحدة. عندما يسمح '
                                                'مضيف الملف يجلبه المتصفح مباشرة. وإلا يبثّه الخادم أو يدمج الصورة '
                                                'والصوت؛ ويُنشأ ZIP مع ذلك في المتصفح.'],
                                               ['خلط الشبكات',
                                                'يمكن أن تشترك YouTube وInstagram وTikTok وFacebook وX وPinterest '
                                                'وReddit وVimeo وDailymotion وWikimedia وImgur وFlickr في قائمة '
                                                'واحدة. هذا ما يميز الموقع عن أدوات TikTok فقط أو Instagram فقط. '
                                                'لا زحف إلى قوائم التشغيل أو اللوحات أو الملفات الشخصية من رابط '
                                                'واحد؛ ألبوم Imgur استثناء.'],
                                               ['التنسيق والصور',
                                                'يبقي «تلقائي» MP4 أو صورة حسب الرابط. يستخرج صوت (MP3) الصوت '
                                                'بمعدل 192 kbps ويتجاوز الصور الثابتة. إذا وُجدت صور في القائمة '
                                                'فاترك «تلقائي». يعطي الـ carousel والمعرض، مع «تلقائي»، ملفًا لكل '
                                                'شريحة.'],
                                               ['الحدود والخطوة التالية',
                                                'الصفحة المجانية: 720p ونحو 10 دقائق و33 رابطًا ونحو 120 في '
                                                'الساعة. بلا منشورات خاصة وبلا Stories. صف فاشل لا يوقف البقية.',
                                                'انظر <a href="/limits/">الحدود</a> و<a '
                                                'href="/how-to/youtube/">أدلة الشبكات</a> و<a '
                                                'href="/compare-downloaders/">الفرق عن أدوات الرابط الواحد</a>.']],
                                  'faq': [('كم رابطًا في ZIP واحد؟',
                                           '33 في الصفحة المجانية و100 مع Premium. سقف الشهر لحساب Premium المسجّل '
                                           'الدخول هو 500 رابط في كل شهر ميلادي (UTC).'),
                                          ('هل يمكنني خلط المواقع؟',
                                           'نعم. يمكن أن تشترك الشبكات الاثنتا عشرة المدعومة في دفعة واحدة.'),
                                          ('هل تدخل الروابط الفاشلة ZIP؟',
                                           'لا ملف، لكن السبب يُكتب في failures.txt. تبقى الملفات الناجحة في '
                                           'الأرشيف نفسه.')]},
        '/supported-sites/': {'title': 'المواقع المدعومة: 12 شبكة في دفعة واحدة',
                              'desc': 'YouTube وInstagram وTikTok وFacebook وX وPinterest وReddit وVimeo '
                                      'وDailymotion وWikimedia وImgur وFlickr — قائمة واحدة وملف ZIP واحد.',
                              'h1': 'أي مواقع تعمل معًا',
                              'lead': 'تقرأ هذه الأداة روابط مفتوحة من اثنتي عشرة شبكة ويمكن خلطها في دفعة واحدة. '
                                      'تظهر الشارة فقط عندما يحفظ الخادم ذلك النوع من الملفات فعلًا. الأداة نفسها '
                                      'أدناه.',
                              'crumb': 'المواقع المدعومة',
                              'tool': True,
                              'howto': [('اختر شبكة',
                                         'اقرأ الملخص أدناه، أو افتح بطاقة المنصة في الصفحة الرئيسية.'),
                                        ('الصق روابط مفتوحة',
                                         'يمكن أن تشترك روابط مواقع مختلفة في قائمة واحدة، حتى 33 في الصفحة '
                                         'المجانية.'),
                                        ('احفظ ZIP واحدًا', 'يبقي «تلقائي» كل نوع في الملف الصحيح.')],
                              'sections': [['فيديو وشبكات مختلطة',
                                            'YouTube: فيديوهات وShorts، MP4 أو MP3؛ لا زحف إلى قوائم التشغيل؛ '
                                            'تُتخطى الفيديوهات مقيدة العمر التي تحتاج تسجيل دخول. TikTok: فيديو '
                                            'غالبًا من ملف مشغّل بلا علامة مائية، وعروض صور؛ بلا Stories. Vimeo: '
                                            'فيديوهات مفتوحة فقط، بلا كلمة مرور. Dailymotion: فيديوهات مفتوحة؛ بلا '
                                            'تسجيل دخول غالبًا 288p، وPremium لا تخترع مصدرًا أحدّ.'],
                                           ['صور وcarousel وألبومات',
                                            'Instagram: Reels وفيديو وصور وcarousel؛ بلا Stories وHighlights. '
                                            'Facebook: فيديو وصور مفتوحة؛ ملف واحد أفضل لكل فيديو؛ غالبًا ما تُحجب '
                                            'عناوين مراكز البيانات. X: فيديو وصور في منشورات مفتوحة؛ x.com '
                                            'وtwitter.com؛ بلا حسابات محمية. Pinterest: دبابيس لا اللوحة كلها. '
                                            'Reddit: فيديو وصور ومعارض؛ المنشور النصي لا ملف فيه. Imgur: صور '
                                            'وفيديو وكل ملف عام في الألبوم. Flickr: صور مفتوحة بلا زحف إلى تدفق '
                                            'الصور. Wikimedia: الملف الحالي لا النسخ القديمة أو التصنيفات.'],
                                           ['ما لا تفتحه أي شبكة هنا',
                                            'المنشورات الخاصة والمحتوى وراء تسجيل الدخول وStories. هذه القائمة '
                                            'ليست وعدًا بأن كل عنوان عام سيعمل دائمًا: قد يحجب مضيف الملف، وسيظهر '
                                            'السبب في الصف.',
                                            'انظر <a href="/">المنزّل الجماعي</a> و<a '
                                            'href="/how-to/youtube/">الأدلة</a> و<a '
                                            'href="/compare-downloaders/">المقارنة</a>.']],
                              'faq': [('هل يمكن خلط 12 شبكة في ZIP واحد؟',
                                       'نعم، عندما تكون الروابط عامة وتستطيع الأداة قراءتها، حتى 33 في الصفحة '
                                       'المجانية.'),
                                      ('Stories أو Highlights؟', 'لا، على أي شبكة. الموقع لا يسجّل الدخول.'),
                                      ('مواقع أخرى؟',
                                       'قد تعمل بعض الروابط العامة الأخرى إذا قرأتها الأداة. الاثنتا عشرة أعلاه هي '
                                       'التي لها صفحات وأدلة.')]},
        '/compare-downloaders/': {'title': 'كيف تختلف هذه الأداة عن منزّلات أخرى',
                                  'desc': 'مقارنة بأدوات رابط واحد أو شبكة واحدة: 12 موقعًا في دفعة وZIP واحد وبلا '
                                          'إعلانات حاليًا. الادعاءات وقائع لا درجات.',
                                  'h1': 'المنزّل الجماعي وأدوات الرابط الواحد',
                                  'lead': 'تركز كثير من أدوات التنزيل الشائعة على شبكة واحدة ورابط واحد. يحفظ هذا '
                                          'الموقع عدة روابط عامة، حتى اثنتي عشرة شبكة، في ZIP واحد. الفرق أدناه '
                                          'وقائعي؛ لا ندّعي أننا أسرع من كل موقع آخر.',
                                  'crumb': 'مقارنة',
                                  'tool': True,
                                  'howto': [],
                                  'sections': [['قائمة واحدة وشبكات عدة',
                                                'تركز أدوات مثل ssstik أساسًا على TikTok وغالبًا على رابط واحد. '
                                                'تغطي مواقع أخرى Instagram أو شبكات عدة، لكن عادة عنوانًا واحدًا '
                                                'في كل مرة. هنا يمكنك خلط YouTube وInstagram وTikTok وشبكات أخرى '
                                                'في المهمة نفسها، حتى 33 رابطًا في الصفحة المجانية، وتدخل الملفات '
                                                'الناجحة ZIP واحدًا.'],
                                               ['ZIP وصفوف فاشلة وبلا تسجيل دخول',
                                                'يُنشأ ZIP في المتصفح. تُكتب الروابط الفاشلة في failures.txt '
                                                'وتكتمل بقية القائمة. الموقع لا يسجّل الدخول، لذلك لا منشورات خاصة '
                                                'ولا Stories — يُقال هذا الحد بوضوح لا كنجاح مخفي.'],
                                               ['الإعلانات والسعر',
                                                'الإعلانات متوقفة حاليًا لكل زائر. الحدود المجانية 33 رابطًا و720p '
                                                'ونحو 10 دقائق. تعطي Premium بـ 28 $ شهريًا أو 120 $ سنويًا المزيد '
                                                'من الروابط و1080p. لا نختلق درجات للمنافسين، ولا نقول إن هذه '
                                                'الصفحة أسرع من كل موقع آخر. قد تكون بعض المصادر مثل YouTube أبطأ '
                                                'بسبب الوكيل.'],
                                               ['متى تظل أداة أخرى مناسبة',
                                                'إذا كنت تحتاج رابط TikTok واحدًا وتعرف واجهة ذلك الموقع، فقد تكفي '
                                                'أداة الرابط الواحد. إذا احتجت قائمة متعددة الشبكات وأرشيفًا '
                                                'واحدًا، فقد صُممت هذه الصفحة لذلك.',
                                                'انظر <a href="/bulk-download-guide/">الدليل الجماعي</a> و<a '
                                                'href="/supported-sites/">المواقع المدعومة</a> و<a '
                                                'href="/limits/">الحدود</a>.']],
                                  'faq': [('هل أنتم الأسرع؟',
                                           'لا ندّعي ذلك. يعتمد الوقت على المصدر والوكيل وحجم الملف. الميزة هي '
                                           'القائمة وZIP واحد، لا درجة موعودة لكل رابط.'),
                                          ('ما الفرق عن ssstik؟',
                                           'يركز ssstik أساسًا على TikTok. يعالج هذا الموقع اثنتي عشرة شبكة وZIPًا '
                                           'جماعيًا، لا رابط TikTok واحدًا فقط.'),
                                          ('هل هناك إعلانات؟',
                                           'متوقفة حاليًا. غالبًا ما توجد إعلانات في مواقع المنافسين؛ تحقق من '
                                           'حالتهم الحالية على صفحاتهم.')]}},
 'ja': {'/troubleshooting/': {'title': 'うまくいかないとき：失敗した行の直し方',
                              'desc': '失敗したリンクの理由の読み方と、やり直す範囲の絞り方。非公開、長さ、画質、Facebookの拒否、テキストだけの投稿など、よくある原因を説明します。',
                              'h1': '失敗した行を直す',
                              'lead': '1本が失敗しても、リスト全体は止まりません。理由は画面のその行と、ZIP内のfailures.txtに出ます。成功したファイルは書庫に残ります。下の同じツールで、失敗したリンクだけを貼り直せます。',
                              'crumb': 'トラブルシューティング',
                              'tool': True,
                              'sections': [['まず理由を読む',
                                            '行には、非公開、削除済み、ログインが必要、長さが上限を超えた、対応していない種類、ファイルが取れない、などと出ることがあります。テキストだけのRedditや、写真だけの行に音声（MP3）を選んだ場合は、保存するファイルがありません。成功分をZIPから取り出し、失敗したアドレスだけを新しいリストに貼ってください。'],
                                           ['非公開、ログイン、Stories',
                                            'このサイトはどのネットワークにも入りません。非公開、友だち限定、パスワード付き、保護されたアカウント、Googleログインが必要な年齢制限のYouTube、Stories、ハイライトは、やり直しても開きません。ブラウザのシークレットウィンドウで、アカウントなしに開くか確認してください。'],
                                           ['長さ、画質、件数',
                                            '無料は約10分と720p、一度に33件、1つのアドレスから1時間あたり約120件です。それを超えるとその行、またはしばらくの間、拒否されます。Premiumは約60分、1080p（元にあれば）、一度に100件まで上がりますが、元にない画質は作りません。Dailymotionはログインなしで288pだけのことが多いです。'],
                                           ['特定のサイトで止まりやすいとき',
                                            'Facebookはデータセンターのアドレスを拒むことがよくあります。InstagramやTikTokも、短い間リクエストを制限することがあります。数分待って、失敗したリンクだけを再実行すると、通ることがあります。パスワードを入れても、ここの制限は解けません。'],
                                           ['ZIPとブラウザ',
                                            'ZIPはブラウザで作ります。ページを閉じると、作成中の書庫は途切れることがあります。準備ができた約1時間後に、サーバー上のコピーは削除されます。書けない、または途中で止まったときは、同じリストでもう一度試してください。']],
                              'faq': [('1本の失敗で全部止まりますか？', 'いいえ。失敗した行はfailures.txtに入り、残りは最後まで進みます。'),
                                      ('パスワードを入れられますか？', 'いいえ。入力欄はありません。公開されているものだけです。'),
                                      ('なぜFacebookだけ失敗しやすいのですか？', 'データセンターのアドレスを拒むことが多いです。理由は行に出ます。'),
                                      ('ZIPが途中で止まりました。', 'ページを開いたままにして、もう一度試してください。サーバー上のコピーは、準備後約1時間で削除されます。')]},
        '/limits/': {'title': '制限：無料とPremiumで違うもの',
                     'desc': '無料は33件、720p、約10分、1時間あたり約120件。Premiumは28 $ 毎月、または 120 $ 毎年で、100件、1080p、約60分、暦月500件です。',
                     'h1': 'このサイトの制限',
                     'lead': '無料とPremiumの差は、1回の件数、画質、長さ、処理の順番、月間の件数です。どちらもログインせず、非公開投稿やStoriesは開きません。下の表がこのサイトの制限です。同じツールは上にあります。',
                     'crumb': '制限',
                     'tool': True,
                     'sections': [['無料ページ',
                                   '一度に33件のリンク、動画は最大720p（縦型のShortやReelは短い辺が上限で、720×1280）、長さは約10分、1つのアドレスから1時間あたり約120件です。アカウントは不要です。広告は現在オフです。月間の無料件数に別の上限はありませんが、1回の件数と時間あたりの制限は適用されます。'],
                                  ['Premium',
                                   '料金は28 $ 毎月、または 120 $ '
                                   '毎年です。一度に100件、1080p（元のファイルにあれば）、約60分、無料の処理より先に進みます。サインインしたアカウントは暦月（UTC）ごとに500件、その後は月が変わるまで無料の制限です。年払いは10 '
                                   '$ 毎月相当で、28 $ を12回払う336 $より64%少ない金額です。'],
                                  ['Premiumでも変わらないこと',
                                   '非公開、Stories、ハイライト、パスワード付き、Googleログインが必要な年齢制限は、どちらでも開きません。Dailymotionで元が288pだけなら、Premiumも1080pは作りません。再生リストやボード、プロフィールは、どちらでも全体をたどりません。'],
                                  ['ZIPと保存期間',
                                   'ZIPはブラウザで作ります。失敗した行はfailures.txtに入ります。準備ができた約1時間後に、サーバー上のコピーは削除されます。']],
                     'faq': [('無料だけでも使えますか？', 'はい。33件、720p、約10分、アカウントなしで使えます。'),
                             ('500件を超えると？', 'その暦月（UTC）が終わるまで、無料の制限になります。'),
                             ('広告はありますか？', '現在オフです。'),
                             ('Premiumなら非公開も開きますか？', 'いいえ。どちらもログインしません。')]},
        '/faq/': {'title': 'よくある質問：一括ダウンローダーについて',
                  'desc': '件数、画質、MP3、Stories、再生リスト、ZIP、無料とPremiumなど、Bulk Media Downloaderについてのよくある質問に答えます。',
                  'h1': 'よくある質問',
                  'lead': '公開リンクをまとめて保存するときの、よくある質問です。下のツールで、今すぐリストを試せます。料金の詳細は料金ページ、失敗した行の直し方はトラブルシューティングにあります。',
                  'crumb': 'よくある質問',
                  'tool': True,
                  'sections': [['アカウントと件数',
                                '無料ページにアカウントは不要です。一度に33件、1つのアドレスから1時間あたり約120件です。Premium（28 $ 毎月、または 120 $ '
                                '毎年）は一度に100件、サインインすると暦月（UTC）500件です。'],
                               ['画質、長さ、MP3',
                                '無料は720pと約10分、Premiumは元にあれば1080pと約60分です。音声（MP3）は公開トラックを192 '
                                'kbpsで取ります。Dailymotionはログインなしで288pだけのことが多く、Premiumでもそれ以上は作りません。'],
                               ['対象外になるもの',
                                '非公開、Stories、ハイライト、パスワード付き、Googleログインが必要な年齢制限のYouTubeは対象外です。再生リスト、ボード、プロフィール、フォトストリームは全体をたどりません。例外は公開のImgurアルバムです。Wikimediaは現在のファイルだけです。'],
                               ['ZIPの作り方', 'ZIPはブラウザで作ります。失敗はfailures.txtに入り、残りは続きます。準備後約1時間で、サーバー上のコピーは削除されます。']],
                  'faq': [('Storiesやハイライトは？', 'いいえ。どのサイトでも、ログインしないため対象外です。'),
                          ('再生リストを1本のリンクで？', 'いいえ。必要な各本のリンクを貼ってください。公開のImgurアルバムだけが例外です。'),
                          ('MP3の音質は？', '192 kbpsです。'),
                          ('広告はありますか？', '現在オフです。'),
                          ('失敗しても他のファイルは残りますか？', 'はい。成功分はZIPに残り、失敗分はfailures.txtに書かれます。')]},
        '/bulk-download-guide/': {'title': '一括ダウンロードの案内：リストからZIPまで',
                                  'desc': '複数の公開リンクを1つのリストにまとめ、形式を選び、ZIPで受け取る手順。33件まで、12サイトを混ぜられます。失敗した行の扱いも説明します。',
                                  'h1': '複数のリンクを1つのZIPにまとめる',
                                  'lead': '一括の意味は、1件ずつ保存を繰り返さないことです。公開リンクのリストを作り、「ダウンロード」を一度押し、ブラウザでZIPを受け取ります。下の同じツールです。',
                                  'crumb': '一括ダウンロード案内',
                                  'tool': True,
                                  'sections': [['リストが1つの作業',
                                                '成功した動画、音、写真は1つの書庫に入ります。失敗した行はfailures.txtに書かれ、残りは最後まで進みます。12のサイトを同じリストに混ぜられます。これが、1件ずつのツールとの違いです。'],
                                               ['形式の選び方',
                                                '自動（動画または写真）は、動画をMP4、写真を画像のままにします。カルーセルやギャラリー、公開のImgurアルバムは、公開スライスごとにファイルになります。音声（MP3）は192 '
                                                'kbpsの音だけを取り、静止画はスキップします。'],
                                               ['上限を超えないために',
                                                '無料は720p、約10分、33件、1時間あたり約120件です。長い動画や件数の多いリストは、Premium（28 $ 毎月、または '
                                                '120 $ 毎年）の100件、1080p、約60分が向きます。元にない画質は、どのプランでも作りません。'],
                                               ['終わったあと',
                                                'ZIPはブラウザで作ります。準備ができた約1時間後に、サーバー上のコピーは削除されます。失敗したリンクだけを、新しいリストに貼ってやり直せます。']],
                                  'faq': [('何サイトを混ぜられますか？', '同じリストに12サイトまで入れられます。'),
                                          ('無料は何件まで？', '一度に33件です。Premiumは100件です。'),
                                          ('失敗した行は？', 'failures.txtに入り、成功分はZIPに残ります。'),
                                          ('ページを閉じてもよいですか？', 'ZIPの作成中は開いたままにしてください。')],
                                  'howto': [('公開リンクを集める', '必要な各投稿や動画のアドレスをコピーします。再生リストやボードでは全体をたどりません。'),
                                            ('1つのリストに貼る', '「+ リンクを追加」を使うか、1つの欄に複数のアドレスを貼ります。無料は最大33件です。'),
                                            ('形式を選んでZIPを保存する', '混在なら自動、音だけなら音声（MP3）。ページを開いたまま、「ダウンロード」を押します。')]},
        '/supported-sites/': {'title': '対応サイト：12のネットワークと対象外',
                              'desc': 'YouTube、Instagram、TikTok、Facebook、X、Pinterest、Reddit、Vimeo、Dailymotion、Imgur、Flickr、Wikimediaで保存できるものと、対象外のものを一覧にします。',
                              'h1': '対応しているサイト',
                              'lead': 'このダウンローダーは、次の12サイトの公開リンクを、同じリストで扱います。ログインが必要なもの、Stories、ハイライトは対象外です。下のツールで、今すぐ混ぜて試せます。',
                              'crumb': '対応サイト',
                              'tool': True,
                              'sections': [['動画と短い縦型',
                                            'YouTubeの公開動画とShorts、Instagramの公開Reelsと動画、公開のTikTok、Facebook、X、Vimeo、Dailymotion、Pinterestの動画ピンが対象です。無料は720p（縦型は短い辺が上限）、Premiumは元にあれば1080pです。Dailymotionはログインなしで288pだけのことが多いです。'],
                                           ['写真、カルーセル、アルバム',
                                            'Instagramの写真とカルーセル、TikTokのスライド、FacebookとXの公開写真、Pinterestのピン、Redditの画像とギャラリー、Flickrの個別写真、Imgurの画像と公開アルバム、Wikimediaの現在のファイルが対象です。公開のImgurアルバムだけが、リンク1本で中の公開画像を分けます。'],
                                           ['対象外',
                                            '非公開、パスワード付き、保護されたアカウント、閉じたグループ、Googleログインが必要な年齢制限、Stories、ハイライト、テキストだけの投稿、再生リストやボード、プロフィール、フォトストリーム、Wikimediaの古い版やカテゴリ全体は対象外です。この一覧は、将来の対応を約束するものではありません。']],
                              'faq': [('ログインが必要な投稿は？', 'いいえ。公開されていて、アカウントなしで開くものだけです。'),
                                      ('Storiesやハイライトは？', 'どのサイトでも非対応です。'),
                                      ('12サイトを同じZIPに？', 'はい。同じリストに貼れます。'),
                                      ('アルバムはどれが例外ですか？', '公開のImgurアルバムだけが、中の公開画像を1枚ずつ保存します。')]},
        '/compare-downloaders/': {'title': 'このダウンローダーが他のツールと違うところ',
                                  'desc': 'Bulk Media '
                                          'Downloaderは、12サイトの公開リンクを1つのリストにまとめ、ZIPで返します。TikTok専用ツールや、1件ずつの変換サイトとの違いを、事実に沿って説明します。',
                                  'h1': '一括ダウンローダーと、1件ずつのツール',
                                  'lead': '多くの保存サイトは、1つのネットワーク向けで、1本のリンクを扱います。ここは12サイトを同じリストに混ぜ、無料では最大33件を1つのZIPにします。速さで他のすべてのサイトに勝つ、とは言いません。違いは、一括と複数サイトです。下の同じツールで試せます。',
                                  'crumb': '比較',
                                  'tool': True,
                                  'sections': [['一括と複数サイト',
                                                '1件ずつのツールでは、保存するたびに次のリンクを貼ります。ここではリストが1つの作業です。成功したファイルは1つのZIPに入り、失敗はfailures.txtに書かれ、残りは続きます。YouTubeとTikTokとInstagramを同じ書庫に入れられます。TikTokだけに特化したサイトでは、この混ぜ方はできません。'],
                                               ['ログインしない範囲',
                                                'このサイトはアカウントに入りません。そのため非公開、Stories、ハイライト、パスワード付きは対象外です。それは欠点でもあり、あなたがパスワードを渡さなくてよい、という意味でもあります。公開されているものだけを保存します。'],
                                               ['画質、料金、広告についての事実',
                                                '無料は720pと約10分と33件、Premiumは28 $ 毎月、または 120 $ '
                                                '毎年で、1080pと約60分と100件、暦月500件です。Dailymotionの公開ファイルが288pなら、それ以上は作りません。広告は現在オフです。他社より必ず速い、という数字は出しません。'],
                                               ['ZIPの作り方と保存期間',
                                                'ZIPはブラウザで作ります。準備ができた約1時間後に、サーバー上のコピーは削除されます。権利があるものだけ保存してください。公開されていることは、利用許諾そのものではありません。']],
                                  'faq': [('他のすべてのサイトより速いですか？', 'そのようには主張しません。違いは、複数サイトを1つのリストと1つのZIPにまとめられることです。'),
                                          ('TikTok専用サイトとの違いは？', 'ここはTikTokに加え、他の11サイトも同じ作業に入れられます。'),
                                          ('Storiesは他のツールより多く取れますか？', 'いいえ。ここはログインしないため、Storiesとハイライトは対象外です。'),
                                          ('広告はありますか？', '現在オフです。')]}},
 'ko': {'/troubleshooting/': {'title': '잘 안 될 때: 실패한 행을 고치는 방법',
                              'desc': '실패한 링크의 이유를 읽고, 다시 시도할 범위를 줄이는 방법. 비공개, 길이, 화질, Facebook 거절, 텍스트만 있는 게시물 등 '
                                      '흔한 원인을 설명합니다.',
                              'h1': '실패한 행을 고치기',
                              'lead': '한 건이 실패해도 목록 전체가 멈추지 않습니다. 이유는 화면의 그 행과 ZIP 안의 failures.txt에 나옵니다. 성공한 파일은 '
                                      '보관 파일에 남습니다. 아래 같은 도구로 실패한 링크만 다시 붙여넣을 수 있습니다.',
                              'crumb': '문제 해결',
                              'tool': True,
                              'sections': [['먼저 이유를 읽으세요',
                                            '행에는 비공개, 삭제됨, 로그인 필요, 길이 한도 초과, 지원하지 않는 종류, 파일을 가져올 수 없음 등이 나올 수 '
                                            '있습니다. 텍스트만 있는 Reddit이나, 사진만 있는 행에 오디오(MP3)를 고른 경우에는 저장할 파일이 없습니다. 성공한 '
                                            '파일을 ZIP에서 꺼내고, 실패한 주소만 새 목록에 붙여넣으세요.'],
                                           ['비공개, 로그인, 스토리',
                                            '이 사이트는 어떤 네트워크에도 들어가지 않습니다. 비공개, 친구만, 비밀번호, 보호된 계정, Google 로그인이 필요한 '
                                            '연령 제한 YouTube, 스토리, 하이라이트는 다시 시도해도 열리지 않습니다. 브라우저의 시크릿 창에서 계정 없이 열리는지 '
                                            '확인하세요.'],
                                           ['길이, 화질, 건수',
                                            '무료는 약 10분과 720p, 한 번에 33개, 한 주소에서 시간당 약 120개입니다. 이를 넘으면 그 행이, 또는 잠시 '
                                            '동안 거절됩니다. Premium은 약 60분, 1080p(원본이 있으면), 한 번에 100개까지 올라가지만, 원본에 없는 '
                                            '화질은 만들지 않습니다. Dailymotion은 로그인 없이 288p만인 경우가 많습니다.'],
                                           ['특정 사이트에서 자주 멈출 때',
                                            'Facebook은 데이터 센터 주소를 거절하는 일이 많습니다. Instagram이나 TikTok도 짧은 시간 요청을 제한할 '
                                            '수 있습니다. 몇 분 기다렸다가 실패한 링크만 다시 실행하면 통과되는 경우가 있습니다. 비밀번호를 넣어도 여기 한도는 풀리지 '
                                            '않습니다.'],
                                           ['ZIP과 브라우저',
                                            'ZIP은 브라우저에서 만듭니다. 페이지를 닫으면 만드는 중인 보관 파일이 끊길 수 있습니다. 준비가 된 뒤 약 1시간이 '
                                            '지나면 서버의 복사본은 삭제됩니다. 쓰이지 않거나 중간에 멈추면 같은 목록으로 다시 시도하세요.']],
                              'faq': [('한 건의 실패로 전부 멈추나요?', '아니요. 실패한 행은 failures.txt에 들어가고, 나머지는 끝까지 진행됩니다.'),
                                      ('비밀번호를 넣을 수 있나요?', '아니요. 입력란은 없습니다. 공개된 것만입니다.'),
                                      ('왜 Facebook만 실패하기 쉬운가요?', '데이터 센터 주소를 거절하는 경우가 많습니다. 이유는 행에 나옵니다.'),
                                      ('ZIP이 중간에 멈췄습니다.', '페이지를 연 채로 두고 다시 시도하세요. 서버의 복사본은 준비 후 약 1시간 뒤에 삭제됩니다.')]},
        '/limits/': {'title': '한도: 무료와 Premium에서 다른 점',
                     'desc': '무료는 33개, 720p, 약 10분, 시간당 약 120개. Premium은 28 $ 매월 또는 120 $ 매년이며, 100개, 1080p, 약 '
                             '60분, 역월 500개입니다.',
                     'h1': '이 사이트의 한도',
                     'lead': '무료와 Premium의 차이는 한 번의 건수, 화질, 길이, 처리 순서, 월간 건수입니다. 둘 다 로그인하지 않으며, 비공개 게시물이나 스토리는 열리지 '
                             '않습니다. 아래 표가 이 사이트의 한도입니다. 같은 도구는 위에 있습니다.',
                     'crumb': '한도',
                     'tool': True,
                     'sections': [['무료 페이지',
                                   '한 번에 링크 33개, 동영상은 최대 720p(세로 Short나 Reel은 짧은 변이 한도이며 720×1280), 길이는 약 10분, 한 '
                                   '주소에서 시간당 약 120개입니다. 계정은 필요 없습니다. 광고는 현재 꺼져 있습니다. 월간 무료 건수에 별도의 한도는 없지만, 한 번의 '
                                   '건수와 시간당 한도는 적용됩니다.'],
                                  ['Premium',
                                   '요금은 28 $ 매월 또는 120 $ 매년입니다. 한 번에 100개, 1080p(원본 파일에 있으면), 약 60분, 무료 작업보다 먼저 '
                                   '처리됩니다. 로그인한 계정은 역월(UTC)마다 500개, 이후에는 달이 바뀔 때까지 무료 한도입니다. 연 결제는 매월 10 $에 해당하며, '
                                   '28 $를 12번 내는 336 $보다 64% 적은 금액입니다.'],
                                  ['Premium에서도 바뀌지 않는 것',
                                   '비공개, 스토리, 하이라이트, 비밀번호, Google 로그인이 필요한 연령 제한은 어느 쪽에서도 열리지 않습니다. Dailymotion에서 '
                                   '원본이 288p만이면 Premium도 1080p를 만들지 않습니다. 재생목록, 보드, 프로필은 어느 쪽에서도 전체를 따라가지 않습니다.'],
                                  ['ZIP과 보관 기간',
                                   'ZIP은 브라우저에서 만듭니다. 실패한 행은 failures.txt에 들어갑니다. 준비가 된 뒤 약 1시간이 지나면 서버의 복사본은 '
                                   '삭제됩니다.']],
                     'faq': [('무료만으로도 쓸 수 있나요?', '네. 33개, 720p, 약 10분, 계정 없이 쓸 수 있습니다.'),
                             ('500개를 넘으면요?', '그 역월(UTC)이 끝날 때까지 무료 한도가 됩니다.'),
                             ('광고가 있나요?', '현재 꺼져 있습니다.'),
                             ('Premium이면 비공유도 열리나요?', '아니요. 둘 다 로그인하지 않습니다.')]},
        '/faq/': {'title': '자주 묻는 질문: 일괄 다운로더에 대해',
                  'desc': '건수, 화질, MP3, 스토리, 재생목록, ZIP, 무료와 Premium 등 Bulk Media Downloader에 대한 자주 묻는 질문에 답합니다.',
                  'h1': '자주 묻는 질문',
                  'lead': '공개 링크를 모아서 저장할 때 자주 나오는 질문입니다. 아래 도구로 지금 목록을 시험해 볼 수 있습니다. 요금의 자세한 내용은 요금 페이지에, 실패한 행을 '
                          '고치는 방법은 문제 해결에 있습니다.',
                  'crumb': '자주 묻는 질문',
                  'tool': True,
                  'sections': [['계정과 건수',
                                '무료 페이지에는 계정이 필요 없습니다. 한 번에 33개, 한 주소에서 시간당 약 120개입니다. Premium(28 $ 매월 또는 120 $ '
                                '매년)은 한 번에 100개, 로그인하면 역월(UTC) 500개입니다.'],
                               ['화질, 길이, MP3',
                                '무료는 720p와 약 10분, Premium은 원본이 있으면 1080p와 약 60분입니다. 오디오(MP3)는 공개 트랙을 192 kbps로 '
                                '가져옵니다. Dailymotion은 로그인 없이 288p만인 경우가 많고, Premium도 그 이상은 만들지 않습니다.'],
                               ['대상이 아닌 것',
                                '비공개, 스토리, 하이라이트, 비밀번호, Google 로그인이 필요한 연령 제한 YouTube는 대상이 아닙니다. 재생목록, 보드, 프로필, '
                                '포토스트림은 전체를 따라가지 않습니다. 예외는 공개 Imgur 앨범입니다. Wikimedia는 현재 파일만입니다.'],
                               ['ZIP을 만드는 방법',
                                'ZIP은 브라우저에서 만듭니다. 실패는 failures.txt에 들어가고 나머지는 이어집니다. 준비 후 약 1시간이 지나면 서버의 복사본은 '
                                '삭제됩니다.']],
                  'faq': [('스토리나 하이라이트는요?', '아니요. 어떤 사이트에서도 로그인하지 않으므로 대상이 아닙니다.'),
                          ('재생목록을 링크 하나로요?', '아니요. 필요한 각 편의 링크를 붙여넣으세요. 공개 Imgur 앨범만 예외입니다.'),
                          ('MP3 음질은요?', '192 kbps입니다.'),
                          ('광고가 있나요?', '현재 꺼져 있습니다.'),
                          ('실패해도 다른 파일은 남나요?', '네. 성공한 것은 ZIP에 남고, 실패한 것은 failures.txt에 적힙니다.')]},
        '/bulk-download-guide/': {'title': '일괄 다운로드 안내: 목록에서 ZIP까지',
                                  'desc': '여러 공개 링크를 하나의 목록으로 모으고, 형식을 고르고, ZIP으로 받는 절차. 33개까지, 12개 사이트를 섞을 수 '
                                          '있습니다. 실패한 행의 처리도 설명합니다.',
                                  'h1': '여러 링크를 하나의 ZIP으로 모으기',
                                  'lead': '일괄의 의미는 한 건씩 저장을 반복하지 않는 것입니다. 공개 링크 목록을 만들고 "다운로드"를 한 번 누른 뒤, 브라우저에서 '
                                          'ZIP을 받습니다. 아래 같은 도구입니다.',
                                  'crumb': '일괄 다운로드 안내',
                                  'tool': True,
                                  'sections': [['목록이 하나의 작업',
                                                '성공한 동영상, 소리, 사진은 하나의 보관 파일에 들어갑니다. 실패한 행은 failures.txt에 적히고 나머지는 '
                                                '끝까지 진행됩니다. 12개 사이트를 같은 목록에 섞을 수 있습니다. 이것이 한 건씩 다루는 도구와의 차이입니다.'],
                                               ['형식 고르는 방법',
                                                '자동(동영상 또는 사진)은 동영상을 MP4로, 사진은 이미지로 둡니다. 캐러셀이나 갤러리, 공개 Imgur 앨범은 '
                                                '공개 슬라이스마다 파일이 됩니다. 오디오(MP3)는 192 kbps의 소리만 가져오며 정지 이미지는 건너뜁니다.'],
                                               ['한도를 넘지 않으려면',
                                                '무료는 720p, 약 10분, 33개, 시간당 약 120개입니다. 긴 영상이나 건수가 많은 목록은 Premium(28 '
                                                '$ 매월 또는 120 $ 매년)의 100개, 1080p, 약 60분이 맞습니다. 원본에 없는 화질은 어떤 요금제에서도 '
                                                '만들지 않습니다.'],
                                               ['끝난 뒤',
                                                'ZIP은 브라우저에서 만듭니다. 준비가 된 뒤 약 1시간이 지나면 서버의 복사본은 삭제됩니다. 실패한 링크만 새 '
                                                '목록에 붙여넣어 다시 시도할 수 있습니다.']],
                                  'faq': [('몇 개 사이트를 섞을 수 있나요?', '같은 목록에 12개 사이트까지 넣을 수 있습니다.'),
                                          ('무료는 몇 개까지인가요?', '한 번에 33개입니다. Premium은 100개입니다.'),
                                          ('실패한 행은요?', 'failures.txt에 들어가고, 성공한 것은 ZIP에 남습니다.'),
                                          ('페이지를 닫아도 되나요?', 'ZIP을 만드는 동안은 열어 두세요.')],
                                  'howto': [('공개 링크를 모으세요', '필요한 각 게시물이나 동영상 주소를 복사합니다. 재생목록이나 보드는 전체를 따라가지 않습니다.'),
                                            ('하나의 목록에 붙여넣으세요', '"+ 링크 추가"를 쓰거나 한 칸에 여러 주소를 붙여넣습니다. 무료는 최대 33개입니다.'),
                                            ('형식을 고르고 ZIP을 저장하세요',
                                             '섞여 있으면 자동, 소리만이면 오디오(MP3). 페이지를 연 채로 "다운로드"를 누릅니다.')]},
        '/supported-sites/': {'title': '지원 사이트: 12개 네트워크와 대상이 아닌 것',
                              'desc': 'YouTube, Instagram, TikTok, Facebook, X, Pinterest, Reddit, Vimeo, '
                                      'Dailymotion, Imgur, Flickr, Wikimedia에서 저장할 수 있는 것과 대상이 아닌 것을 정리합니다.',
                              'h1': '지원하는 사이트',
                              'lead': '이 다운로더는 다음 12개 사이트의 공개 링크를 같은 목록에서 다룹니다. 로그인이 필요한 것, 스토리, 하이라이트는 대상이 아닙니다. '
                                      '아래 도구로 지금 섞어 볼 수 있습니다.',
                              'crumb': '지원 사이트',
                              'tool': True,
                              'sections': [['동영상과 짧은 세로 영상',
                                            'YouTube의 공개 동영상과 Shorts, Instagram의 공개 Reels와 동영상, 공개 TikTok, '
                                            'Facebook, X, Vimeo, Dailymotion, Pinterest의 동영상 핀이 대상입니다. 무료는 '
                                            '720p(세로는 짧은 변이 한도), Premium은 원본이 있으면 1080p입니다. Dailymotion은 로그인 없이 '
                                            '288p만인 경우가 많습니다.'],
                                           ['사진, 캐러셀, 앨범',
                                            'Instagram 사진과 캐러셀, TikTok 슬라이드, Facebook과 X의 공개 사진, Pinterest 핀, '
                                            'Reddit 이미지와 갤러리, Flickr의 개별 사진, Imgur 이미지와 공개 앨범, Wikimedia의 현재 파일이 '
                                            '대상입니다. 공개 Imgur 앨범만 링크 하나로 안의 공개 이미지를 나눕니다.'],
                                           ['대상이 아닌 것',
                                            '비공개, 비밀번호, 보호된 계정, 닫힌 그룹, Google 로그인이 필요한 연령 제한, 스토리, 하이라이트, 텍스트만 있는 '
                                            '게시물, 재생목록이나 보드, 프로필, 포토스트림, Wikimedia의 이전 판이나 분류 전체는 대상이 아닙니다. 이 목록은 '
                                            '앞으로의 지원을 약속하는 것이 아닙니다.']],
                              'faq': [('로그인이 필요한 게시물은요?', '아니요. 공개되어 계정 없이 열리는 것만입니다.'),
                                      ('스토리나 하이라이트는요?', '어떤 사이트에서도 지원하지 않습니다.'),
                                      ('12개 사이트를 같은 ZIP에?', '네. 같은 목록에 붙여넣을 수 있습니다.'),
                                      ('앨범 중 예외는 무엇인가요?', '공개 Imgur 앨범만 안의 공개 이미지를 장마다 저장합니다.')]},
        '/compare-downloaders/': {'title': '이 다운로더가 다른 도구와 다른 점',
                                  'desc': 'Bulk Media Downloader는 12개 사이트의 공개 링크를 하나의 목록으로 모아 ZIP으로 돌려줍니다. TikTok '
                                          '전용 도구나 한 건씩 변환하는 사이트와의 차이를 사실에 따라 설명합니다.',
                                  'h1': '일괄 다운로더와 한 건씩 다루는 도구',
                                  'lead': '많은 저장 사이트는 하나의 네트워크를 대상으로 하며 링크 하나를 다룹니다. 여기는 12개 사이트를 같은 목록에 섞고, 무료에서는 '
                                          '최대 33개를 하나의 ZIP으로 만듭니다. 속도에서 다른 모든 사이트보다 빠르다고는 말하지 않습니다. 차이는 일괄과 여러 '
                                          '사이트입니다. 아래 같은 도구로 시험해 볼 수 있습니다.',
                                  'crumb': '비교',
                                  'tool': True,
                                  'sections': [['일괄과 여러 사이트',
                                                '한 건씩 다루는 도구에서는 저장할 때마다 다음 링크를 붙여넣습니다. 여기서는 목록이 하나의 작업입니다. 성공한 파일은 '
                                                '하나의 ZIP에 들어가고, 실패는 failures.txt에 적히며 나머지는 이어집니다. YouTube와 TikTok과 '
                                                'Instagram을 같은 보관 파일에 넣을 수 있습니다. TikTok만 다루는 사이트에서는 이렇게 섞을 수 '
                                                '없습니다.'],
                                               ['로그인하지 않는 범위',
                                                '이 사이트는 계정에 들어가지 않습니다. 그래서 비공개, 스토리, 하이라이트, 비밀번호가 걸린 것은 대상이 아닙니다. '
                                                '그것은 단점이기도 하고, 비밀번호를 넘기지 않아도 된다는 뜻이기도 합니다. 공개된 것만 저장합니다.'],
                                               ['화질, 요금, 광고에 대한 사실',
                                                '무료는 720p와 약 10분과 33개, Premium은 28 $ 매월 또는 120 $ 매년이며 1080p와 약 '
                                                '60분과 100개, 역월 500개입니다. Dailymotion의 공개 파일이 288p이면 그 이상은 만들지 않습니다. '
                                                '광고는 현재 꺼져 있습니다. 다른 곳보다 반드시 빠르다는 숫자는 내지 않습니다.'],
                                               ['ZIP을 만드는 방법과 보관 기간',
                                                'ZIP은 브라우저에서 만듭니다. 준비가 된 뒤 약 1시간이 지나면 서버의 복사본은 삭제됩니다. 권리가 있는 것만 '
                                                '저장하세요. 공개되어 있다는 것은 이용 허락 그 자체가 아닙니다.']],
                                  'faq': [('다른 모든 사이트보다 빠른가요?',
                                           '그렇게 주장하지 않습니다. 차이는 여러 사이트를 하나의 목록과 하나의 ZIP으로 모을 수 있다는 점입니다.'),
                                          ('TikTok 전용 사이트와의 차이는요?', '여기는 TikTok에 더해 다른 11개 사이트도 같은 작업에 넣을 수 있습니다.'),
                                          ('스토리를 다른 도구보다 더 가져오나요?', '아니요. 여기는 로그인하지 않으므로 스토리와 하이라이트는 대상이 아닙니다.'),
                                          ('광고가 있나요?', '현재 꺼져 있습니다.')]}},
 'pl': {'/troubleshooting/': {'title': 'Gdy coś nie działa: jak poprawić nieudany wiersz',
                              'desc': 'Jak czytać powód nieudanego linku i zawęzić ponowną próbę. Typowe '
                                      'przyczyny: prywatność, długość, jakość, odrzucenie Facebooka, sam tekst.',
                              'h1': 'Jak poprawić nieudany wiersz',
                              'lead': 'Jedna porażka nie zatrzymuje całej listy. Powód widać w wierszu na stronie '
                                      'i w failures.txt w ZIP-ie. Udane pliki zostają w archiwum. Poniżej tym '
                                      'samym narzędziem możesz wkleić tylko nieudane linki.',
                              'crumb': 'Rozwiązywanie problemów',
                              'tool': True,
                              'sections': [['Najpierw przeczytaj powód',
                                            'W wierszu może być: prywatne, usunięte, wymagane logowanie, '
                                            'przekroczona długość, nieobsługiwany typ, brak pliku. Sam tekst na '
                                            'Reddicie albo Dźwięk (MP3) przy samym zdjęciu nie daje pliku. Wyjmij '
                                            'udane pliki z ZIP-a i wklej tylko nieudane adresy do nowej listy.'],
                                           ['Prywatne, logowanie, Stories',
                                            'Strona nie wchodzi do żadnej sieci. Prywatne treści, tylko dla '
                                            'znajomych, hasło, chronione konta, YouTube z ograniczeniem wieku '
                                            'wymagającym logowania Google, Stories i Highlights nie otworzą się '
                                            'też za drugim razem. W oknie incognito sprawdź, czy adres otwiera się '
                                            'bez konta.'],
                                           ['Długość, jakość, liczba',
                                            'Darmowo około 10 minut i 720p, 33 naraz, około 120 linków na godzinę '
                                            'z jednego adresu. Powyżej odrzucany jest ten wiersz albo następuje '
                                            'krótka przerwa. Premium daje około 60 minut, 1080p (gdy jest w '
                                            'źródle) i 100 naraz, ale jakości spoza źródła nie tworzy. Dailymotion '
                                            'bez logowania często ma tylko 288p.'],
                                           ['Gdy jeden serwis często się zatrzymuje',
                                            'Facebook często odrzuca adresy centrów danych. Instagram i TikTok '
                                            'bywają przez chwilę ograniczać żądania. Poczekaj kilka minut i '
                                            'uruchom ponownie tylko nieudane linki. Hasło tego limitu nie '
                                            'zdejmie.'],
                                           ['ZIP i przeglądarka',
                                            'ZIP powstaje w przeglądarce. Zamknięcie strony może przerwać '
                                            'tworzenie archiwum. Około godziny po przygotowaniu kopia na serwerze '
                                            'jest usuwana. Jeśli zapis się nie uda albo stanie w połowie, spróbuj '
                                            'tej samej listy jeszcze raz.']],
                              'faq': [('Czy jedna porażka zatrzymuje wszystko?',
                                       'Nie. Nieudany wiersz trafia do failures.txt, reszta idzie do końca.'),
                                      ('Czy mogę wpisać hasło?',
                                       'Nie. Nie ma takiego pola. Tylko treści publiczne.'),
                                      ('Dlaczego Facebook psuje się częściej?',
                                       'Często odrzuca adresy centrów danych. Powód widać w wierszu.'),
                                      ('ZIP zatrzymał się w połowie.',
                                       'Zostaw stronę otwartą i spróbuj ponownie. Kopia na serwerze znika około '
                                       'godziny po przygotowaniu.')]},
        '/limits/': {'title': 'Limity: czym różni się darmowe od Premium',
                     'desc': 'Darmowo: 33 linki, 720p, ok. 10 min, ok. 120 na godzinę. Premium to 28 $ miesięcznie '
                             'lub 120 $ rocznie: 100 linków, 1080p, ok. 60 min, 500 w miesiącu.',
                     'h1': 'Limity na tej stronie',
                     'lead': 'Różnica między darmowym a Premium to liczba w jednej paczce, jakość, długość, '
                             'kolejka i limit miesięczny. Żaden plan się nie loguje i nie otwiera prywatnych '
                             'postów ani Stories. Poniższa tabela to limity tej strony. To samo narzędzie jest '
                             'powyżej.',
                     'crumb': 'Limity',
                     'tool': True,
                     'sections': [['Darmowa strona',
                                   '33 linki naraz, film do 720p (pionowy Short albo Reel ma limit na krótszym '
                                   'boku, 720×1280), około 10 minut, około 120 linków na godzinę z jednego adresu. '
                                   'Konto nie jest potrzebne. Reklamy są obecnie wyłączone. Nie ma osobnego limitu '
                                   'darmowych linków w miesiącu, ale limity paczki i godzinowe nadal obowiązują.'],
                                  ['Premium',
                                   'Cena to 28 $ miesięcznie lub 120 $ rocznie. 100 linków naraz, 1080p (gdy jest '
                                   'w źródle), około 60 minut, realizacja przed darmowymi paczkami. Zalogowane '
                                   'konto ma 500 linków w miesiącu kalendarzowym (UTC), potem do zmiany miesiąca '
                                   'obowiązują limity darmowe. Plan roczny to 10 $ miesięcznie, o 64% mniej niż '
                                   '336 $ przy 28 $ przez 12 miesięcy.'],
                                  ['Czego Premium nie zmienia',
                                   'Prywatnych treści, Stories, Highlights, haseł i ograniczenia wieku '
                                   'wymagającego logowania Google nie otworzy żaden plan. Jeśli Dailymotion daje '
                                   'tylko 288p, Premium nie zrobi 1080p. Playlist, tablic i profili żaden plan nie '
                                   'przegląda w całości.'],
                                  ['ZIP i czas przechowywania',
                                   'ZIP powstaje w przeglądarce. Nieudane wiersze trafiają do failures.txt. Około '
                                   'godziny po przygotowaniu kopia na serwerze jest usuwana.']],
                     'faq': [('Czy wystarczy wersja darmowa?', 'Tak. 33 linki, 720p, około 10 minut, bez konta.'),
                             ('Co po przekroczeniu 500?',
                              'Do końca tego miesiąca kalendarzowego (UTC) obowiązują limity darmowe.'),
                             ('Czy są reklamy?', 'Obecnie wyłączone.'),
                             ('Czy Premium otworzy prywatne posty?', 'Nie. Żaden plan się nie loguje.')]},
        '/faq/': {'title': 'Najczęstsze pytania o hurtowy downloader',
                  'desc': 'Odpowiedzi o liczbie linków, jakości, MP3, Stories, playlistach, ZIP-ie oraz darmowym i '
                          'Premium w Bulk Media Downloader.',
                  'h1': 'Najczęstsze pytania',
                  'lead': 'Pytania, które pojawiają się przy hurtowym zapisie publicznych linków. Poniższym '
                          'narzędziem możesz od razu wypróbować listę. Szczegóły ceny są w cenniku, poprawianie '
                          'nieudanych wierszy w rozwiązywaniu problemów.',
                  'crumb': 'Najczęstsze pytania',
                  'tool': True,
                  'sections': [['Konto i liczba',
                                'Na darmowej stronie konto nie jest potrzebne. 33 naraz, około 120 linków na '
                                'godzinę z jednego adresu. Premium (28 $ miesięcznie lub 120 $ rocznie) daje 100 '
                                'naraz, a po zalogowaniu 500 w miesiącu kalendarzowym (UTC).'],
                               ['Jakość, długość, MP3',
                                'Darmowo 720p i około 10 minut, Premium 1080p i około 60 minut, gdy jest w źródle. '
                                'Dźwięk (MP3) bierze publiczną ścieżkę w 192 kbps. Dailymotion bez logowania '
                                'często ma tylko 288p i Premium więcej nie stworzy.'],
                               ['Czego strona nie obsługuje',
                                'Prywatne treści, Stories, Highlights, hasła i YouTube z ograniczeniem wieku '
                                'wymagającym logowania Google odpadają. Playlist, tablic, profili i photostreamów '
                                'strona nie przegląda w całości. Wyjątkiem jest publiczny album Imgura. Wikimedia '
                                'to tylko bieżący plik.'],
                               ['Jak powstaje ZIP',
                                'ZIP powstaje w przeglądarce. Porażki trafiają do failures.txt, reszta idzie '
                                'dalej. Około godziny po przygotowaniu kopia na serwerze jest usuwana.']],
                  'faq': [('Stories albo Highlights?', 'Nie. W żadnym serwisie, bo strona się nie loguje.'),
                          ('Playlista jednym linkiem?',
                           'Nie. Wklej każdy potrzebny film. Wyjątkiem jest publiczny album Imgura.'),
                          ('Jakość MP3?', '192 kbps.'),
                          ('Czy są reklamy?', 'Obecnie wyłączone.'),
                          ('Czy po porażce zostają inne pliki?',
                           'Tak. Udane zostają w ZIP-ie, nieudane są w failures.txt.')]},
        '/bulk-download-guide/': {'title': 'Hurtowe pobieranie: od listy do ZIP-a',
                                  'desc': 'Jak złożyć publiczne linki w jedną listę, wybrać format i pobrać ZIP. '
                                          'Do 33 pozycji, 12 serwisów możesz mieszać. Jest też obsługa nieudanych '
                                          'wierszy.',
                                  'h1': 'Wiele linków w jednym ZIP-ie',
                                  'lead': 'Hurt znaczy: nie zapisujesz pliku po pliku. Składasz listę publicznych '
                                          'linków, raz naciskasz „Pobierz” i bierzesz ZIP w przeglądarce. Poniżej '
                                          'jest to samo narzędzie.',
                                  'crumb': 'Poradnik hurtowego pobierania',
                                  'tool': True,
                                  'sections': [['Lista to jedno zadanie',
                                                'Udane filmy, dźwięk i zdjęcia trafiają do jednego archiwum. '
                                                'Nieudany wiersz jest w failures.txt, reszta idzie do końca. 12 '
                                                'serwisów możesz wrzucić na tę samą listę. To różni tę stronę od '
                                                'narzędzia na jeden link.'],
                                               ['Jak wybrać format',
                                                'Auto (film lub zdjęcia) zostawia film jako MP4, a zdjęcie jako '
                                                'obraz. Karuzela, galeria i publiczny album Imgura dają plik na '
                                                'każdy publiczny slajd. Dźwięk (MP3) bierze tylko dźwięk w 192 '
                                                'kbps i pomija nieruchome zdjęcia.'],
                                               ['Jak nie przekroczyć limitu',
                                                'Darmowo 720p, około 10 minut, 33 pozycje, około 120 linków na '
                                                'godzinę. Przy długich filmach albo większej liczbie lepiej pasuje '
                                                'Premium (28 $ miesięcznie lub 120 $ rocznie): 100, 1080p, około '
                                                '60 minut. Jakości, której nie ma w źródle, nie stworzy żaden '
                                                'plan.'],
                                               ['Po zakończeniu',
                                                'ZIP powstaje w przeglądarce. Około godziny po przygotowaniu kopia '
                                                'na serwerze jest usuwana. Nieudane linki możesz wkleić do nowej '
                                                'listy i spróbować ponownie.']],
                                  'faq': [('Ile serwisów mogę mieszać?', 'Do 12 na tej samej liście.'),
                                          ('Ile pozycji darmowo?', '33 naraz. Premium daje 100.'),
                                          ('Nieudany wiersz?',
                                           'Trafia do failures.txt, udane pliki zostają w ZIP-ie.'),
                                          ('Czy mogę zamknąć stronę?', 'Dopóki powstaje ZIP, zostaw ją otwartą.')],
                                  'howto': [('Zbierz publiczne linki',
                                             'Skopiuj adres każdego potrzebnego posta albo filmu. Playlisty i '
                                             'tablice nie otwierają całości.'),
                                            ('Wklej do jednej listy',
                                             'Użyj „+ Dodaj link” albo wklej kilka adresów w jedno pole. Darmowo '
                                             'do 33 pozycji.'),
                                            ('Wybierz format i zapisz ZIP',
                                             'Przy mieszance Auto, przy samym dźwięku Dźwięk (MP3). Zostaw stronę '
                                             'otwartą i naciśnij „Pobierz”.')]},
        '/supported-sites/': {'title': 'Obsługiwane serwisy: 12 sieci i to, co odpada',
                              'desc': 'Co zapiszesz z YouTube, Instagrama, TikToka, Facebooka, X i pozostałych '
                                      'serwisów, a czego ta strona nie obsługuje.',
                              'h1': 'Obsługiwane serwisy',
                              'lead': 'Ten downloader obsługuje publiczne linki z 12 serwisów na jednej liście. '
                                      'Treści wymagające logowania, Stories i Highlights odpadają. Poniższym '
                                      'narzędziem możesz od razu je wymieszać.',
                              'crumb': 'Obsługiwane serwisy',
                              'tool': True,
                              'sections': [['Filmy i krótkie pionowe rolki',
                                            'Publiczne filmy i Shorts YouTube, publiczne Reels i filmy Instagrama, '
                                            'publiczny TikTok, Facebook, X, Vimeo, Dailymotion i piny wideo '
                                            'Pinteresta. Darmowo 720p (pionowe mają limit na krótszym boku), '
                                            'Premium 1080p, gdy jest w źródle. Dailymotion bez logowania często ma '
                                            'tylko 288p.'],
                                           ['Zdjęcia, karuzele, albumy',
                                            'Zdjęcia i karuzele Instagrama, slajdy TikToka, publiczne zdjęcia '
                                            'Facebooka i X, piny Pinteresta, obrazy i galerie Reddita, pojedyncze '
                                            'zdjęcia Flickra, obrazy i publiczne albumy Imgura oraz bieżące pliki '
                                            'Wikimedia. Tylko publiczny album Imgura jednym linkiem rozdziela '
                                            'publiczne zdjęcia.'],
                                           ['Czego nie obsługujemy',
                                            'Prywatne treści, hasła, chronione konta, zamknięte grupy, '
                                            'ograniczenie wieku wymagające logowania Google, Stories, Highlights, '
                                            'sam tekst, całe playlisty, tablice, profile, photostreamy oraz stare '
                                            'wersje i całe kategorie Wikimedia. Ta lista nie jest obietnicą '
                                            'przyszłej obsługi.']],
                              'faq': [('Posty wymagające logowania?', 'Nie. Tylko to, co otwiera się bez konta.'),
                                      ('Stories albo Highlights?', 'W żadnym serwisie nie są obsługiwane.'),
                                      ('12 serwisów w jednym ZIP-ie?', 'Tak. Możesz je wkleić na tę samą listę.'),
                                      ('Który album jest wyjątkiem?',
                                       'Tylko publiczny album Imgura zapisuje publiczne zdjęcia po kolei.')]},
        '/compare-downloaders/': {'title': 'Czym ten downloader różni się od innych narzędzi',
                                  'desc': 'Publiczne linki z 12 serwisów w jednej liście i ZIP. Różnice wobec '
                                          'narzędzi tylko do TikToka i konwerterów na jeden link podajemy zgodnie '
                                          'z faktami.',
                                  'h1': 'Hurtowy downloader i narzędzia na jeden link',
                                  'lead': 'Wiele stron zapisu jest pod jedną sieć i jeden link. Tutaj mieszasz 12 '
                                          'serwisów na jednej liście i darmowo składasz do 33 pozycji w jeden ZIP. '
                                          'Nie twierdzimy, że jesteśmy szybsi od wszystkich innych stron. Różnica '
                                          'to hurt i wiele serwisów. Możesz to sprawdzić poniższym narzędziem.',
                                  'crumb': 'Porównanie',
                                  'tool': True,
                                  'sections': [['Hurt i wiele serwisów',
                                                'Narzędzie na jeden link każe po każdym zapisie wklejać kolejny '
                                                'adres. Tutaj lista to jedno zadanie. Udane pliki trafiają do '
                                                'jednego ZIP-a, porażki do failures.txt, reszta idzie dalej. '
                                                'YouTube, TikTok i Instagram mogą być w jednym archiwum. Strona '
                                                'tylko do TikToka takiego mieszania nie daje.'],
                                               ['Zakres bez logowania',
                                                'Strona nie wchodzi na konta. Dlatego prywatne treści, Stories, '
                                                'Highlights i pliki z hasłem odpadają. To jest ograniczenie, ale '
                                                'też znaczy, że nie przekazujesz hasła. Zapisujemy tylko to, co '
                                                'jest publiczne.'],
                                               ['Fakty o jakości, cenie i reklamach',
                                                'Darmowo 720p, około 10 minut i 33 pozycje. Premium to 28 $ '
                                                'miesięcznie lub 120 $ rocznie: 1080p, około 60 minut, 100 pozycji '
                                                'i 500 w miesiącu. Jeśli publiczny plik Dailymotion ma 288p, '
                                                'więcej nie powstanie. Reklamy są obecnie wyłączone. Nie podajemy '
                                                'liczb, że jesteśmy zawsze szybsi od innych.'],
                                               ['Jak powstaje ZIP i jak długo jest trzymany',
                                                'ZIP powstaje w przeglądarce. Około godziny po przygotowaniu kopia '
                                                'na serwerze jest usuwana. Zapisuj tylko to, do czego masz prawo. '
                                                'Publiczny dostęp to nie zgoda na dowolny użytek.']],
                                  'faq': [('Czy jesteście szybsi od wszystkich?',
                                           'Tego nie twierdzimy. Różnica polega na tym, że wiele serwisów można '
                                           'złożyć w jedną listę i jeden ZIP.'),
                                          ('Różnica wobec strony tylko do TikToka?',
                                           'Tutaj oprócz TikToka możesz dodać do tego samego zadania jeszcze 11 '
                                           'serwisów.'),
                                          ('Czy Stories jest tu więcej niż gdzie indziej?',
                                           'Nie. Strona się nie loguje, więc Stories i Highlights odpadają.'),
                                          ('Czy są reklamy?', 'Obecnie wyłączone.')]}},
 'nl': {'/troubleshooting/': {'title': 'Problemen oplossen bij de bulk-downloader',
                              'desc': 'Wat je doet bij een mislukte rij, een lege ZIP, een leeftijdsbeperking, een '
                                      'wachtwoord of een bron die alleen 288p geeft.',
                              'h1': 'Problemen oplossen',
                              'lead': 'Als een rij mislukt, stopt de rest van de lijst meestal niet. Hier lees je '
                                      'typische oorzaken en wat je opnieuw kunt plakken. Het hulpmiddel staat '
                                      'hierboven, zodat je een korte lijst meteen kunt testen.',
                              'crumb': 'Problemen oplossen',
                              'tool': True,
                              'sections': [['Lees de rij en failures.txt',
                                            'De reden staat bij de mislukte rij en wordt ook in failures.txt in de '
                                            'ZIP gezet. Geslaagde bestanden blijven in het archief. Kopieer alleen '
                                            'de mislukte links naar een nieuwe lijst; plak niet de hele batch '
                                            'opnieuw als het merendeel al is gelukt.'],
                                           ['De site logt niet in',
                                            'Privéposts, content alleen voor vrienden, bestanden met een '
                                            'wachtwoord, Stories, Highlights en YouTube-video’s met een '
                                            'leeftijdsbeperking die een Google-aanmelding vragen, vallen af. Geen '
                                            'plan, ook Premium niet, opent die items. Controleer of de link zonder '
                                            'account in een privévenster opent.'],
                                           ['Collectielinks en uitzonderingen',
                                            'Een afspeellijst, kanaal, bord, profiel of fotostream loopt de site '
                                            'niet af. Plak elke itemlink. De enige collectie-uitzondering is een '
                                            'openbaar Imgur-album: één bestand per openbare afbeelding. Wikimedia '
                                            'levert alleen het huidige bestand, geen artikel of categorie.'],
                                           ['Kwaliteit die tegenvällt',
                                            'Gratis is de limiet 720p (korte zijde, dus 720×1280 bij een verticale '
                                            'Short). Dailymotion is zonder aanmelding vaak alleen 288p; Premium '
                                            'verzint geen scherpere bron. Als je Audio (MP3) koos, worden '
                                            'stilstaande foto’s bewust overgeslagen: zet Auto aan voor beelden.']],
                              'faq': [('De ZIP mist een paar bestanden.',
                                       'Kijk in failures.txt. Die links kun je, als ze openbaar zijn, in een '
                                       'nieuwe lijst plakken.'),
                                      ('Een YouTube-link faalt meteen.',
                                       'Vaak privé, verwijderd, of een leeftijdsbeperking die Google-aanmelding '
                                       'vraagt. Die slaat de site over.'),
                                      ('Ik plakte een afspeellijst.',
                                       'Die wordt niet als collectie geopend. Plak elke videolink apart.'),
                                      ('Dailymotion is onscherp.',
                                       'Zonder aanmelding is de bron vaak 288p. Premium maakt daar geen 1080p '
                                       'van.'),
                                      ('MP3 en mijn foto’s zijn weg.',
                                       'In de MP3-modus worden stilstaande beelden overgeslagen. Gebruik Auto.')]},
        '/limits/': {'title': 'Limieten van de gratis site en van Premium',
                     'desc': '33 of 100 links, 720p of 1080p, ongeveer 10 of 60 minuten, ongeveer 120 per uur, en '
                             '500 Premium-links per kalendermaand (UTC).',
                     'h1': 'Limieten',
                     'lead': 'Hier staan de grenzen van de gratis site en van Premium, inclusief wat geen enkel '
                             'plan opent. Het hulpmiddel hierboven werkt binnen de gratis limieten tot je bent '
                             'aangemeld.',
                     'crumb': 'Limieten',
                     'tool': True,
                     'sections': [['Gratis limieten',
                                   '33 links per taak, video tot 720p (bij een verticale Short of Reel op de korte '
                                   'zijde, 720×1280), ongeveer 10 minuten, en ongeveer 120 links per uur vanaf één '
                                   'adres. Een account is niet nodig. Advertenties staan momenteel uit. Er is geen '
                                   'apart maandelijks maximum op de gratis site; de batch- en uurlimieten blijven '
                                   'gelden.'],
                                  ['Premium-limieten',
                                   'Premium kost 28 $ per maand of 120 $ per jaar. Je krijgt 100 links per taak, '
                                   '1080p als de bron dat heeft, ongeveer 60 minuten, en voorrang: jouw batch gaat '
                                   'voor op gratis batches. Een aangemeld account heeft 500 links per '
                                   'kalendermaand (UTC). Daarna gelden tot de maandwissel de gratis limieten voor '
                                   'aantal, duur en kwaliteit.'],
                                  ['Wat nooit opengaat',
                                   'Privéberichten, Stories, Highlights, wachtwoordbestanden en leeftijdsbeperkte '
                                   'YouTube-items die een Google-aanmelding vragen, opent geen enkel plan. De site '
                                   'logt niet in. Collectielinks (afspeellijst, bord, profiel, fotostream) worden '
                                   'niet als geheel afgelopen, op een openbaar Imgur-album na.']],
                     'faq': [('Telt een carrousel als één link?',
                              'Ja, de post telt als één link, ook als er meerdere bestanden in de ZIP komen.'),
                             ('Wat gebeurt er na 500 Premium-links?',
                              'Tot het einde van die kalendermaand (UTC) gelden de gratis limieten.'),
                             ('Is de uurlimiet per account?',
                              'De gratis uurlimiet is ongeveer 120 links vanaf één adres. Premium-batches krijgen '
                              'voorrang in de wachtrij.'),
                             ('Geeft Premium altijd 1080p?',
                              'Alleen als de openbare bron dat heeft. Bij Dailymotion is dat zonder aanmelding '
                              'vaak 288p.')]},
        '/faq/': {'title': 'Veelgestelde vragen over de bulk-downloader',
                  'desc': 'Antwoorden over het aantal links, kwaliteit, MP3, Stories, afspeellijsten, de ZIP, en '
                          'over gratis en Premium bij Bulk Media Downloader.',
                  'h1': 'Veelgestelde vragen',
                  'lead': 'Vragen die vaak binnenkomen bij het in bulk opslaan van openbare links. Met het '
                          'hulpmiddel hieronder kun je meteen een lijst proberen. Prijzen staan op de '
                          'prijzenpagina, mislukte rijen bij het oplossen van problemen.',
                  'crumb': 'Veelgestelde vragen',
                  'tool': True,
                  'sections': [['Bulk en meerdere sites',
                                'Je plakt tot 33 openbare links (100 met Premium) uit twaalf ondersteunde '
                                'netwerken in één lijst en downloadt één ZIP in de browser. Dat is het verschil '
                                'met een tool die telkens één link vraagt, of alleen TikTok opent.'],
                               ['Account, prijzen en advertenties',
                                'De gratis site heeft geen account nodig. Aanmelden is er voor de 500 '
                                'Premium-links per kalendermaand. Premium kost 28 $ per maand of 120 $ per jaar. '
                                'Advertenties staan momenteel uit.'],
                               ['Wat we niet doen',
                                'De site logt niet in, dus geen Stories, Highlights of privéposts. Een '
                                'afspeellijst, bord of profiel wordt niet als collectie afgelopen, behalve een '
                                'openbaar Imgur-album. We beweren niet dat we sneller zijn dan alle andere sites.'],
                               ['Bestanden en privacy van de kopie',
                                'De ZIP ontstaat in de browser. Ongeveer een uur nadat die klaar is, wordt de '
                                'kopie op de server verwijderd. Mislukte links staan in failures.txt.']],
                  'faq': [('Heb ik een account nodig?',
                           'Gratis niet. Alleen voor de maandlimiet van 500 Premium-links meld je je aan met het '
                           'e-mailadres van je betaling.'),
                          ('Welke sites kan ik mengen?',
                           'YouTube, Instagram, TikTok, Facebook, X, Pinterest, Reddit, Vimeo, Dailymotion, Imgur, '
                           'Flickr en Wikimedia, in één ZIP.'),
                          ('Stories of Highlights?', 'Nee. De site logt niet in.'),
                          ('Wat is de MP3-kwaliteit?',
                           '192 kbps van het openbare spoor. Stilstaande foto’s worden in die modus overgeslagen.'),
                          ('Blijven mijn bestanden op de server?',
                           'Ongeveer een uur na de ZIP wordt de serverkopie verwijderd.')]},
        '/bulk-download-guide/': {'title': 'Handleiding: meerdere video’s tegelijk opslaan',
                                  'desc': 'Zo maak je een lijst van tot 33 openbare links, kies je Auto, MP4 of '
                                          'MP3, en download je één ZIP uit twaalf sites.',
                                  'h1': 'Meerdere video’s tegelijk opslaan',
                                  'lead': 'Deze handleiding legt het hulpmiddel hierboven uit: een lijst plakken, '
                                          'een formaat kiezen en één ZIP in de browser bewaren. Het is een '
                                          'bulk-downloader voor twaalf sites, geen tool voor één enkele link.',
                                  'crumb': 'Handleiding bulk download',
                                  'tool': True,
                                  'sections': [['Een lijst maken',
                                                'Kopieer adressen die iedereen kan openen. Druk op “+ Link '
                                                'toevoegen” of plak meerdere links in één veld; ze worden over '
                                                'rijen verdeeld, tot 33 op de gratis site. Een afspeellijst, bord '
                                                'of profiel plak je niet als vervanging van de losse items, op een '
                                                'openbaar Imgur-album na.'],
                                               ['Formaat kiezen',
                                                'Auto (video of foto’s) bewaart een video als MP4 en een foto als '
                                                'afbeelding, inclusief dia’s in een carrousel of galerij. Video '
                                                '(MP4) vraagt om video. Audio (MP3) haalt 192 kbps van het '
                                                'openbare spoor en slaat stilstaande beelden over. Bij een '
                                                'gemengde lijst met foto’s laat je Auto aan.'],
                                               ['De ZIP en mislukte rijen',
                                                'Na “Downloaden” blijft de pagina open terwijl de bestanden '
                                                'binnenkomen. De ZIP wordt in de browser gemaakt. Een mislukte rij '
                                                'stopt de rest niet; de reden staat in de rij en in failures.txt. '
                                                'Ongeveer een uur later verdwijnt de serverkopie.'],
                                               ['Limieten in het kort',
                                                'Gratis 720p, ongeveer 10 minuten, ongeveer 120 links per uur '
                                                'vanaf één adres. Premium (28 $ per maand of 120 $ per jaar) '
                                                'verhoogt dat naar 100 links, 1080p als de bron het heeft, '
                                                'ongeveer 60 minuten en voorrang, plus 500 links per kalendermaand '
                                                'na aanmelden.']],
                                  'faq': [('Kan ik sites mengen in één taak?',
                                           'Ja. Dat is juist het punt: één ZIP.'),
                                          ('Moet ik een account maken?', 'Niet voor de gratis site.'),
                                          ('Wat als één link faalt?',
                                           'De rest loopt door. Die ene link kun je later opnieuw plakken.'),
                                          ('Waarom is mijn MP3-lijst zonder foto’s?',
                                           'Omdat Audio (MP3) stilstaande beelden overslaat. Gebruik Auto.')]},
        '/supported-sites/': {'title': 'Ondersteunde sites van de bulk-downloader',
                              'desc': 'Twaalf netwerken in één lijst: YouTube, Instagram, TikTok, Facebook, X, '
                                      'Pinterest, Reddit, Vimeo, Dailymotion, Imgur, Flickr en Wikimedia.',
                              'h1': 'Ondersteunde sites',
                              'lead': 'Bulk Media Downloader opent openbare links van de twaalf sites hieronder en '
                                      'zet geslaagde bestanden in één ZIP. Hetzelfde hulpmiddel staat op elke '
                                      'downloaderpagina, inclusief hierboven.',
                              'crumb': 'Ondersteunde sites',
                              'tool': True,
                              'sections': [['De twaalf netwerken',
                                            'YouTube (video’s en Shorts, geen hele afspeellijst), Instagram '
                                            '(Reels, video’s, foto’s, carrousels; geen Stories of Highlights), '
                                            'TikTok (video’s en dia’s; vaak zonder watermerk als er een '
                                            'afspeelbestand is), Facebook (één best videobestand, HD als het er '
                                            'is), X (x.com en twitter.com), Pinterest (pins, geen heel bord), '
                                            'Reddit (media, geen platte tekst), Vimeo (geen wachtwoord), '
                                            'Dailymotion (zonder aanmelding vaak 288p), Imgur (een openbaar album '
                                            'geeft een bestand per foto), Flickr (losse foto’s, geen fotostream) '
                                            'en Wikimedia (alleen het huidige bestand).'],
                                           ['Wat voor alle sites geldt',
                                            'Alleen wat zonder aanmelding openbaar is. Collecties worden niet '
                                            'afgelopen, op een openbaar Imgur-album na. Gratis 33 links, 720p en '
                                            'ongeveer 10 minuten; Premium verhoogt die limieten maar verzint geen '
                                            'scherpere bron dan het openbare bestand.'],
                                           ['Sites die we niet claimen',
                                            'Deze pagina is geen lijst van elke denkbare dienst. Als een netwerk '
                                            'hier niet staat, behandelt de site die link niet als ondersteund. We '
                                            'voegen geen login-flows toe voor privécontent.']],
                              'faq': [('Kan ik ze in één lijst mengen?', 'Ja. Eén ZIP.'),
                                      ('Waarom staat site X er niet bij?',
                                       'Dan is die niet ondersteund. Plak alleen links van de twaalf hierboven.'),
                                      ('Imgur-albums dan?',
                                       'Een openbaar album is de uitzondering: één bestand per openbare '
                                       'afbeelding.'),
                                      ('Wikimedia-categorieën?', 'Nee. Alleen de huidige bestandspagina.')]},
        '/compare-downloaders/': {'title': 'Bulk-downloader vergeleken met andere sites',
                                  'desc': 'Wat anders is: twaalf netwerken en meerdere links in één ZIP. We '
                                          'beweren niet dat we sneller zijn dan alle andere sites.',
                                  'h1': 'Vergelijking met andere downloaders',
                                  'lead': 'Veel bekende downloaders zijn gemaakt voor één netwerk, vaak alleen '
                                          'TikTok, en voor één link tegelijk. Bulk Media Downloader is een '
                                          'bulk-tool voor twaalf sites. We beweren niet dat we sneller zijn dan '
                                          'alle andere sites.',
                                  'crumb': 'Vergelijking',
                                  'tool': True,
                                  'sections': [['Wat je hier wél in één taak doet',
                                                'Je plakt openbare links van YouTube, Instagram, TikTok, Facebook, '
                                                'X, Pinterest, Reddit, Vimeo, Dailymotion, Imgur, Flickr en '
                                                'Wikimedia in één lijst, tot 33 gratis of 100 met Premium, en je '
                                                'bewaart geslaagde MP4-, MP3- en fotobestanden in één ZIP in de '
                                                'browser. Een mislukte rij gaat naar failures.txt en stopt de rest '
                                                'niet.'],
                                               ['Waar we niet omheen praten',
                                                'De site logt niet in. Stories, Highlights, privéposts en '
                                                'leeftijdsbeperkte YouTube-video’s die een Google-aanmelding '
                                                'vragen, ontbreken hier bewust. Gratis kwaliteit is 720p en '
                                                'ongeveer 10 minuten. Dailymotion is zonder aanmelding vaak 288p, '
                                                'ook met Premium als dat de openbare bron is. Een playlist, bord '
                                                'of profiel wordt niet als collectie afgelopen, op een openbaar '
                                                'Imgur-album na.'],
                                               ['Snelheid en eerlijke vergelijking',
                                                'Wachttijd hangt af van de bron, de lengte van de bestanden, de '
                                                'wachtrij en je verbinding. We publiceren geen verzonnen scores '
                                                'tegen genoemde concurrenten en we zeggen niet dat deze site '
                                                'altijd de snelste is. Het verschil dat we wél hard maken, is de '
                                                'combinatie van meerdere netwerken en één bulk-ZIP.'],
                                               ['Prijs en advertenties',
                                                'De gratis site heeft geen account nodig. Premium is 28 $ per '
                                                'maand of 120 $ per jaar, met 1080p als de bron het heeft, '
                                                'ongeveer 60 minuten, voorrang en 500 links per kalendermaand na '
                                                'aanmelden. Advertenties staan momenteel uit.']],
                                  'faq': [('Zijn jullie sneller dan elke andere site?',
                                           'Dat beweren we niet. Het verschil is bulk plus meerdere netwerken in '
                                           'één ZIP.'),
                                          ('Is dit alleen een TikTok-site?',
                                           'Nee. TikTok is één van twaalf ondersteunde netwerken.'),
                                          ('Krijg ik privécontent als ik betaal?',
                                           'Nee. Geen enkel plan logt in of opent Stories en Highlights.'),
                                          ('Waar staan de limieten?', 'Op de pagina Limieten en bij Prijzen.')]}}}
