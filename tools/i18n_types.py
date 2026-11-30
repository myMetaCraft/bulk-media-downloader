"""Type-page translations for the eight wave-1 locales.

The first five slugs shipped earlier; later batches merge the remaining
type pages (MP3 and photo/video variants) as their packs are ready.
"""

TYPES = {'es': {'/instagram-reels-downloader/': {'title': 'Descargar Reels de Instagram: muchos a la vez',
                                         'desc': 'Descarga Reels públicos de Instagram en lote. Pega hasta 33 '
                                                 'enlaces y guarda cada Reel como MP4 en un ZIP, sin iniciar '
                                                 'sesión.',
                                         'h1': 'Descargador de Reels de Instagram para <span class="m">muchos '
                                               'Reels a la vez</span>',
                                         'lead': 'Guarda Reels públicos de Instagram por docenas. Pega los '
                                                 'enlaces, pulsa Descargar y obtén cada Reel como MP4 en un ZIP.',
                                         'crumb': 'Reels de Instagram',
                                         'howto': [('Copia el enlace del Reel',
                                                    'En Instagram, abre el Reel, toca el avión o los tres puntos y '
                                                    'elige Copiar enlace.'),
                                                   ('Añade hasta 33 enlaces',
                                                    'Puedes mezclar Reels con fotos, carruseles u otras redes. '
                                                    'Deja Auto o Vídeo (MP4).'),
                                                   ('Descarga el ZIP',
                                                    'Cada Reel público se guarda como MP4, hasta 720p en la página '
                                                    'gratuita.')],
                                         'sections': [['Lo que obtienes',
                                                       'Cada Reel se guarda como MP4, con un nombre basado en la '
                                                       'cuenta y la descripción, hasta 720p en la página gratuita. '
                                                       'Premium permite 1080p. Si solo quieres el sonido, elige '
                                                       'Audio (MP3) a 192 kbps.',
                                                       'Los enlaces a publicaciones normales también valen: un '
                                                       'vídeo se guarda como vídeo, una foto como imagen y un '
                                                       'carrusel diapositiva a diapositiva. Para fotos, mira el <a '
                                                       'href="/instagram-photo-downloader/">descargador de '
                                                       'fotos</a>.'],
                                                      ['Lo que esta página no hace',
                                                       'No inicia sesión en Instagram. No descarga Stories ni '
                                                       'Highlights. Si Instagram solo muestra un Reel tras iniciar '
                                                       'sesión, esa fila muestra el motivo y queda en '
                                                       'failures.txt; el resto del lote sigue.',
                                                       'Relacionado: <a href="/instagram-downloader/">descargador '
                                                       'de Instagram</a>, <a href="/instagram-to-mp3/">Instagram a '
                                                       'MP3</a>, <a href="/how-to/instagram/">guía masiva</a>.']],
                                         'faq': [('¿Cuántos Reels puedo descargar a la vez?',
                                                  'Hasta 33 en esta página, en un ZIP.'),
                                                 ('¿Se guardan en máxima calidad?',
                                                  'Hasta 720p como MP4 en la página gratuita. Premium en este '
                                                  'sitio permite hasta 1080p.'),
                                                 ('¿Hace falta una cuenta de Instagram?',
                                                  'No. Solo se descargan Reels públicos, sin iniciar sesión.'),
                                                 ('¿Puedo guardar solo el sonido de un Reel?',
                                                  'Sí. Elige Audio (MP3) como formato.')],
                                         'tool': True},
        '/instagram-photo-downloader/': {'title': 'Descargar fotos de Instagram, también carruseles',
                                         'desc': 'Descarga fotos públicas de Instagram y cada diapositiva de un '
                                                 'carrusel a tamaño completo. Hasta 33 enlaces y un ZIP.',
                                         'h1': 'Descargador de fotos de Instagram, <span class="m">carruseles '
                                               'incluidos</span>',
                                         'lead': 'Guarda las fotos de publicaciones públicas de Instagram a tamaño '
                                                 'completo: una sola imagen o cada diapositiva de un carrusel, de '
                                                 'muchas publicaciones a la vez.',
                                         'crumb': 'Fotos de Instagram',
                                         'howto': [('Copia el enlace de la publicación',
                                                    'En Instagram, abre la publicación, toca el avión o los tres '
                                                    'puntos y elige Copiar enlace.'),
                                                   ('Añade hasta 33 enlaces',
                                                    'Puedes mezclar fotos con Reels u otras redes. Deja Auto; el '
                                                    'modo MP3 omite las fotos.'),
                                                   ('Descarga el ZIP',
                                                    'Cada foto se guarda en el tamaño más grande que Instagram '
                                                    'ofrece. Un carrusel es un archivo por diapositiva.')],
                                         'sections': [['Lo que obtienes',
                                                       'Cada foto se guarda en el tamaño más grande que Instagram '
                                                       'ofrece para esa publicación. Un carrusel con varias '
                                                       'diapositivas da un archivo por diapositiva, numerado en '
                                                       'orden, y las diapositivas de vídeo se guardan como MP4 '
                                                       'junto a las fotos.',
                                                       'Solo se pueden descargar publicaciones públicas. Esta '
                                                       'página no inicia sesión en Instagram. Elige Audio (MP3) '
                                                       'solo si quieres el sonido de un vídeo; en un post de fotos '
                                                       'omite las imágenes.'],
                                                      ['Lo que esta página no hace',
                                                       'No descarga Stories ni Highlights. No convierte un perfil '
                                                       'en una lista de todas las fotos. Si una publicación no '
                                                       'está disponible, esa fila queda en failures.txt y el resto '
                                                       'sigue.',
                                                       'Relacionado: <a '
                                                       'href="/instagram-carousel-downloader/">carruseles</a>, <a '
                                                       'href="/instagram-reels-downloader/">Reels</a>, <a '
                                                       'href="/how-to/instagram/">guía masiva</a>.']],
                                         'faq': [('¿Se descarga cada diapositiva de un carrusel?',
                                                  'Sí. Cada diapositiva se guarda como su propio archivo, numerada '
                                                  'en orden.'),
                                                 ('¿En qué tamaño se guardan las fotos?',
                                                  'En el tamaño más grande que Instagram pone a disposición de esa '
                                                  'publicación.'),
                                                 ('¿Puedo descargar fotos de una cuenta privada?',
                                                  'No. Solo publicaciones que cualquiera puede ver sin iniciar '
                                                  'sesión.'),
                                                 ('¿Debo usar Auto o MP3?', 'Auto. El modo MP3 omite las fotos.')],
                                         'tool': True},
        '/instagram-carousel-downloader/': {'title': 'Descargar carruseles de Instagram: cada diapositiva',
                                            'desc': 'Descarga cada diapositiva de un carrusel público de '
                                                    'Instagram, foto o vídeo, de muchas publicaciones a la vez, en '
                                                    'un ZIP.',
                                            'h1': 'Descargador de carruseles de Instagram para <span '
                                                  'class="m">cada diapositiva</span>',
                                            'lead': 'Pega enlaces de carruseles públicos de Instagram y guarda '
                                                    'cada diapositiva como su propio archivo, numerada en orden, '
                                                    'en un ZIP. Mézclalos con Reels u otras redes.',
                                            'crumb': 'Carruseles de Instagram',
                                            'howto': [('Copia el enlace del carrusel',
                                                       'Abre la publicación pública y copia el enlace. Un perfil o '
                                                       'un hashtag no bastan.'),
                                                      ('Pega la lista',
                                                       'Añade hasta 33 enlaces, o mézclalos con Reels y otras '
                                                       'redes. Deja Auto.'),
                                                      ('Descarga el ZIP',
                                                       'Cada diapositiva se guarda como su propio archivo, en '
                                                       'orden, en un ZIP.')],
                                            'sections': [['Un archivo por diapositiva, en el orden original',
                                                          'Un carrusel público es una publicación con más de una '
                                                          'diapositiva. Esta página guarda todas: una foto se '
                                                          'queda en imagen y una diapositiva de vídeo se guarda '
                                                          'como MP4. Los archivos se numeran en el mismo orden que '
                                                          'en la publicación.',
                                                          'La caja de arriba es la misma herramienta masiva que en '
                                                          'el <a href="/instagram-downloader/">descargador de '
                                                          'Instagram</a>. Auto es la opción correcta, porque Audio '
                                                          '(MP3) omite las fotos y perdería las diapositivas de '
                                                          'imagen.'],
                                                         ['Lo que esta página no hace',
                                                          'No inicia sesión. No descarga Stories ni Highlights. No '
                                                          'convierte un perfil en una lista de todos los '
                                                          'carruseles: pega las publicaciones que quieras. Si un '
                                                          'carrusel no está disponible, esa fila queda en '
                                                          'failures.txt y el resto sigue.',
                                                          'Relacionado: <a '
                                                          'href="/instagram-photo-downloader/">fotos</a>, <a '
                                                          'href="/instagram-reels-downloader/">Reels</a>, <a '
                                                          'href="/instagram-to-mp3/">Instagram a MP3</a>.']],
                                            'faq': [('¿Cada diapositiva es un archivo?',
                                                     'Sí. Las fotos se quedan en imagen y las de vídeo en MP4, '
                                                     'numeradas en el mismo orden.'),
                                                    ('¿Puedo mezclar carruseles con Reels en un ZIP?',
                                                     'Sí. Pégalos en la misma lista, hasta 33 en la página '
                                                     'gratuita, y deja Auto.'),
                                                    ('¿Funcionan las Stories?',
                                                     'No. Este sitio no descarga Stories ni Highlights de '
                                                     'Instagram.'),
                                                    ('¿Hace falta una cuenta?',
                                                     'No. Solo se guardan carruseles públicos que se abren sin '
                                                     'iniciar sesión.')],
                                            'tool': True},
        '/youtube-shorts-downloader/': {'title': 'Descargar YouTube Shorts en lote, en vertical',
                                        'desc': 'Descarga muchos YouTube Shorts a la vez como MP4 verticales, o su '
                                                'sonido como MP3. Hasta 33 enlaces y un ZIP, sin cuenta.',
                                        'h1': 'Descargador de YouTube Shorts para <span class="m">listas enteras '
                                              'de Shorts</span>',
                                        'lead': 'Reúne los Shorts que necesites, pega todos sus enlaces y obtén '
                                                'cada Short como un MP4 vertical en una carpeta, en un ZIP.',
                                        'crumb': 'YouTube Shorts',
                                        'howto': [('Copia el enlace del Short',
                                                   'En YouTube, toca Compartir en el Short y luego Copiar enlace. '
                                                   'Valen los enlaces youtube.com/shorts/…'),
                                                  ('Pega hasta 33 enlaces',
                                                   'Puedes mezclar Shorts con vídeos horizontales u otras redes. '
                                                   'Deja Auto o Vídeo (MP4).'),
                                                  ('Descarga el ZIP',
                                                   'Cada Short público se guarda en vertical, hasta 720×1280 en la '
                                                   'página gratuita.')],
                                        'sections': [['Lo que obtienes',
                                                      'En esta página cada Short es un MP4 hasta 720p en el lado '
                                                      'corto, así que un Short vertical puede ser 720×1280, o solo '
                                                      'el sonido como MP3 a 192 kbps. Para vídeos normales, usa el '
                                                      '<a href="/youtube-downloader/">descargador de YouTube</a> o '
                                                      'la página <a href="/youtube-video-downloader/">YouTube a '
                                                      'MP4</a>.',
                                                      'Los Shorts con restricción de edad necesitan un inicio de '
                                                      'sesión y no se pueden descargar. Si YouTube pide confirmar '
                                                      'que no eres un robot, espera un poco y pulsa Reintentar en '
                                                      'esa fila.'],
                                                     ['Lo que esta página no hace',
                                                      'No inicia sesión en Google. No descarga un canal entero ni '
                                                      'una lista de reproducción completa: un enlace a un Short '
                                                      'dentro de una lista solo guarda ese Short. Las filas '
                                                      'fallidas van a failures.txt.',
                                                      'Relacionado: <a href="/youtube-to-mp3/">YouTube a MP3</a>, '
                                                      '<a href="/how-to/youtube/">guía masiva de YouTube</a>, <a '
                                                      'href="/tiktok-downloader/">TikTok</a>.']],
                                        'faq': [('¿Los Shorts se guardan en vertical?',
                                                 'Sí, en la misma forma 9:16 que en YouTube, hasta 720×1280 en la '
                                                 'página gratuita.'),
                                                ('¿Puedo descargar Shorts como MP3?',
                                                 'Sí. Elige Audio (MP3) como formato, a 192 kbps.'),
                                                ('¿Cuántos Shorts a la vez?', 'Hasta 33 en este sitio, en un ZIP.'),
                                                ('¿Y los Shorts con restricción de edad?',
                                                 'No se pueden descargar. Este sitio no inicia sesión en Google.')],
                                        'tool': True},
        '/youtube-video-downloader/': {'title': 'YouTube a MP4: guardar una lista de vídeos',
                                       'desc': 'YouTube a MP4 para muchos enlaces a la vez. El servidor une imagen '
                                               'y sonido en un MP4, hasta 720p y unos 10 minutos, en un ZIP.',
                                       'h1': 'YouTube a MP4',
                                       'lead': 'Pega una lista de enlaces de YouTube y guarda cada vídeo público '
                                               'como un MP4, o como MP3. La guía principal es el <a '
                                               'href="/youtube-downloader/">descargador de YouTube</a>.',
                                       'crumb': 'YouTube a MP4',
                                       'howto': [('Copia el enlace del vídeo',
                                                  'En YouTube, toca Compartir y luego Copiar enlace. Valen '
                                                  'youtu.be/… y youtube.com/watch?v=…'),
                                                 ('Pega hasta 33 enlaces',
                                                  'Puedes mezclarlos con Shorts u otras redes. Auto o Vídeo (MP4) '
                                                  'guarda la imagen.'),
                                                 ('Descarga el ZIP',
                                                  'El servidor une imagen y sonido en un MP4, hasta 720p en la '
                                                  'página gratuita.')],
                                       'sections': [['Lo que obtienes',
                                                     'YouTube suele guardar la imagen y el sonido por separado; el '
                                                     'servidor los une en un MP4. En este sitio la imagen más alta '
                                                     'es 720p. Los vídeos de más de unos 10 minutos se rechazan en '
                                                     'la página gratuita; Premium permite unos 60 minutos.',
                                                     'Un enlace a un vídeo dentro de una lista de reproducción '
                                                     'descarga solo ese vídeo, no toda la lista. Copia cada vídeo '
                                                     'que quieras, hasta 33 en la página gratuita.'],
                                                    ['Lo que esta página no hace',
                                                     'No inicia sesión en Google. Los vídeos con restricción de '
                                                     'edad, solo para miembros o privados no se pueden guardar. '
                                                     'Esta página no ofrece 4K. Para Shorts, mira el <a '
                                                     'href="/youtube-shorts-downloader/">descargador de '
                                                     'Shorts</a>.',
                                                     'Relacionado: <a href="/youtube-to-mp3/">YouTube a MP3</a>, '
                                                     '<a href="/how-to/youtube/">guía masiva</a>, <a '
                                                     'href="/mp3-downloader/">MP3</a>.']],
                                       'faq': [('¿Puedo descargar YouTube en 4K?',
                                                'No en este sitio. El vídeo se detiene en 720p en la página '
                                                'gratuita y en 1080p con Premium.'),
                                               ('¿Puedo descargar YouTube como MP3?',
                                                'Sí. Elige Audio (MP3); la calidad es 192 kbps.'),
                                               ('¿Un enlace de lista descarga toda la lista?',
                                                'Un enlace a un vídeo dentro de una lista descarga solo ese '
                                                'vídeo.'),
                                               ('¿Y los vídeos con restricción de edad?',
                                                'No se pueden descargar. Este sitio no inicia sesión en Google.')],
                                       'tool': True},
        '/mp3-downloader/': {'title': 'Descargador MP3: el audio de muchos vídeos a la vez',
                             'desc': 'Extraiga MP3 de muchos vídeos públicos a la vez. Mezcle YouTube, TikTok, '
                                     'Instagram y más, hasta 33 enlaces, en un ZIP.',
                             'h1': 'Descargador MP3 para <span class="m">muchos enlaces a la vez</span>',
                             'lead': 'Elija Audio (MP3) y pegue una lista de vídeos públicos. El sonido se guarda '
                                     'como MP3, hasta 33 enlaces a la vez, en un ZIP. Puede mezclar YouTube, '
                                     'TikTok, Instagram, Facebook, X, Vimeo y Dailymotion en la misma lista.',
                             'crumb': 'Descargador MP3',
                             'tool': True,
                             'howto': [('Copie los enlaces de los vídeos',
                                        'Copie direcciones de vídeos públicos de YouTube, TikTok u otra red '
                                        'compatible.'),
                                       ('Elija Audio (MP3)',
                                        'Añada cada enlace o pegue una lista en un campo. Ponga el formato en '
                                        'Audio (MP3).'),
                                       ('Descargue un ZIP',
                                        'Pulse Descargar. El navegador guarda un ZIP con los MP3 que '
                                        'funcionaron.')],
                             'sections': [['Audio en lote, no una conversión cada vez',
                                           'Las páginas de “YouTube a MP3” de un solo enlace le hacen repetir los '
                                           'mismos pasos en cada dirección. Esta es un descargador MP3 masivo: '
                                           'añade muchos enlaces públicos, pulsa Descargar una vez y obtiene un '
                                           'ZIP de archivos MP3. Un enlace sin sonido, privado o más largo que su '
                                           'plan queda en failures.txt; el resto sí termina.',
                                           'El control de formato es el mismo que en la página de inicio. Audio '
                                           '(MP3) indica al servidor que conserve el sonido y descarte la imagen. '
                                           'Funciona con vídeos públicos de las redes anteriores. No desbloquea '
                                           'audio de pago, solo para miembros o privado. No descarga pódcasts ni '
                                           'tiendas de música que exigen iniciar sesión.'],
                                          ['Cuándo usar Auto en su lugar',
                                           'Si la lista mezcla vídeos y publicaciones con fotos, deje Auto. Auto '
                                           'guarda los vídeos como MP4 (o imágenes si son fotos). El modo MP3 '
                                           'omite las imágenes fijas, así que una foto de Flickr o Instagram en un '
                                           'lote MP3 no genera un archivo de imagen.',
                                           'Relacionado: <a href="/youtube-to-mp3/">YouTube a MP3</a>, <a '
                                           'href="/tiktok-to-mp3/">TikTok a MP3</a>, <a '
                                           'href="/limits/">límites</a>, <a href="/">descargador de vídeo '
                                           'masivo</a>.']],
                             'faq': [('¿Qué sitios puedo usar para MP3?',
                                      'Vídeos públicos de YouTube, TikTok, Instagram, Facebook, X, Vimeo, '
                                      'Dailymotion y otras redes que este descargador puede leer. Mézclelos en una '
                                      'sola lista.'),
                                     ('¿Qué calidad tiene el MP3?',
                                      'El servidor extrae el audio como MP3 a 192 kbps.'),
                                     ('¿Puedo convertir 33 enlaces de YouTube a la vez?',
                                      'Sí, en la página gratuita. Premium permite 100 enlaces a la vez, con 500 '
                                      'enlaces al mes de calendario para una cuenta iniciada.'),
                                     ('¿Por qué se omitió una publicación de foto?',
                                      'Audio (MP3) conserva el sonido y omite las imágenes fijas. Use Auto si la '
                                      'lista incluye fotos.')]},
        '/youtube-to-mp3/': {'title': 'YouTube a MP3: convertir muchos vídeos a la vez',
                             'desc': 'Convierta muchos vídeos públicos de YouTube a MP3 a la vez. Pegue hasta 33 '
                                     'enlaces, o mezcle TikTok y otros, y guarde un ZIP.',
                             'h1': 'YouTube a MP3 para <span class="m">una lista entera a la vez</span>',
                             'lead': 'Pegue una lista de enlaces públicos de YouTube o Shorts, elija Audio (MP3) y '
                                     'guarde un ZIP de archivos de sonido. También puede añadir vídeos públicos de '
                                     'TikTok o Instagram en el mismo lote.',
                             'crumb': 'YouTube a MP3',
                             'tool': True,
                             'howto': [('Copie cada enlace público',
                                        'Copie una dirección watch, youtu.be o Shorts de cada vídeo público.'),
                                       ('Elija Audio (MP3)',
                                        'Añada hasta 33 enlaces, o mezcle otras redes, y ponga el formato en Audio '
                                        '(MP3).'),
                                       ('Descargue el ZIP',
                                        'Pulse Descargar. El sonido se guarda como MP3 a 192 kbps en un solo '
                                        'archivo ZIP.')],
                             'sections': [['Una lista de enlaces de YouTube, un ZIP de MP3',
                                           'Copie cada enlace watch o Shorts (youtube.com/watch, youtu.be o '
                                           'youtube.com/shorts). Pulse Añadir enlace, o pegue varias direcciones '
                                           'en un campo y se dividirán en filas. Ponga el formato en Audio (MP3) y '
                                           'pulse Descargar. Se descarta la imagen; el sonido se guarda como MP3 a '
                                           '192 kbps.',
                                           'Los vídeos solo para miembros, los privados y los de edad restringida '
                                           'que exigen iniciar sesión en Google no se pueden convertir aquí. El '
                                           'sitio nunca inicia sesión en YouTube. Un vídeo más largo que su plan '
                                           'se rechaza solo en esa fila.'],
                                          ['No solo YouTube',
                                           'A diferencia de un convertidor solo para YouTube, este descargador '
                                           'puede incluir enlaces de TikTok, Instagram o Vimeo en el mismo lote '
                                           'MP3. Ese es el diseño masivo y multi-red: una lista, un ZIP. Si '
                                           'también quiere las imágenes o los MP4, use el <a '
                                           'href="/youtube-downloader/">descargador de vídeos de YouTube</a> con '
                                           'Auto o Vídeo (MP4).',
                                           'Relacionado: <a href="/mp3-downloader/">descargador MP3</a>, <a '
                                           'href="/how-to/youtube/">guía masiva de YouTube</a>, <a '
                                           'href="/troubleshooting/">errores de descarga</a>.']],
                             'faq': [('¿Qué calidad tiene el MP3?',
                                      '192 kbps, a partir de la pista de sonido pública del vídeo.'),
                                     ('¿Un enlace de lista de reproducción convierte todos los vídeos?',
                                      'No. Si el enlace es un vídeo dentro de una lista, solo se convierte ese '
                                      'vídeo. Copie cada vídeo que quiera, hasta 33 en la página gratuita.'),
                                     ('¿Puedo mezclar TikTok o Instagram en el mismo ZIP de MP3?',
                                      'Sí. Pegue ambos y elija Audio (MP3).'),
                                     ('¿Por qué falló un vídeo?',
                                      'Puede ser privado, solo para miembros, de edad restringida o más largo que '
                                      'su plan. Lea esa fila y failures.txt.')]},
        '/tiktok-to-mp3/': {'title': 'TikTok a MP3: el audio de muchos vídeos a la vez',
                            'desc': 'Guarde el sonido de muchos vídeos públicos de TikTok como MP3 a la vez. Pegue '
                                    'hasta 33 enlaces, o mezcle otras redes, en un ZIP.',
                            'h1': 'TikTok a MP3 para <span class="m">muchos vídeos a la vez</span>',
                            'lead': 'Pegue enlaces de vídeos públicos de TikTok, elija Audio (MP3) y guarde el '
                                    'sonido a 192 kbps en un ZIP. Puede mezclar YouTube u otras redes en el mismo '
                                    'lote. No es una página solo para TikTok.',
                            'crumb': 'TikTok a MP3',
                            'tool': True,
                            'howto': [('Copie cada vídeo público',
                                       'En la app, toque Compartir y luego Copiar enlace. También vale un enlace '
                                       'corto vm.tiktok.com.'),
                                      ('Elija Audio (MP3)',
                                       'Pegue hasta 33 enlaces en el descargador o en la página de inicio y ponga '
                                       'el formato en Audio (MP3).'),
                                      ('Descargue el ZIP',
                                       'Pulse Descargar y deje la pestaña abierta hasta que el navegador guarde el '
                                       'ZIP.')],
                            'sections': [['Muchos enlaces de TikTok, un ZIP de MP3',
                                          'Abra el <a href="/tiktok-to-mp3/">convertidor de TikTok a MP3</a> o la '
                                          '<a href="/">página de inicio</a>, pegue hasta 33 enlaces y elija Audio '
                                          '(MP3). El sonido se guarda a 192 kbps. Las presentaciones de fotos se '
                                          'omiten en este modo; para ellas use Auto en el <a '
                                          'href="/tiktok-photo-downloader/">descargador de fotos de TikTok</a>.',
                                          'Una página solo para TikTok le haría repetir el mismo paso en cada '
                                          'dirección. Aquí la lista es el trabajo, y una fila fallida no detiene '
                                          'el resto. Las Stories de TikTok no se admiten, porque el sitio no '
                                          'inicia sesión.'],
                                         ['Mezclar redes y límites',
                                          'Puede añadir YouTube, Instagram u otras redes al mismo ZIP de MP3. En '
                                          'la página gratuita: 33 enlaces y unos 10 minutos por vídeo. Premium (28 '
                                          '$ al mes o 120 $ al año) permite 100 enlaces, unos 60 minutos y 500 '
                                          'enlaces al mes de calendario con una cuenta iniciada.',
                                          'Relacionado: <a href="/tiktok-downloader/">descargador de vídeos de '
                                          'TikTok</a>, <a href="/mp3-downloader/">descargador MP3</a>, <a '
                                          'href="/how-to/tiktok/">guía masiva de TikTok</a>, <a '
                                          'href="/compare-downloaders/">en qué se diferencia de las herramientas '
                                          'de un solo enlace</a>.']],
                            'faq': [('¿Es una página solo para TikTok?',
                                     'No. TikTok es una de doce redes, y puede mezclarlas en un mismo lote MP3.'),
                                    ('¿Qué calidad tiene el MP3?',
                                     '192 kbps, a partir de la pista pública del vídeo.'),
                                    ('¿Puedo mezclar enlaces de YouTube?',
                                     'Sí. Pegue ambos y elija Audio (MP3); obtendrá un solo ZIP.'),
                                    ('¿Qué ocurre con una presentación de fotos?',
                                     'El modo MP3 omite las imágenes fijas. Use Auto en la página de fotos de '
                                     'TikTok.')]},
        '/vimeo-to-mp3/': {'title': 'Vimeo a MP3: el audio de muchos vídeos a la vez',
                           'desc': 'Convierta vídeos públicos de Vimeo a MP3 a 192 kbps. Pegue hasta 33 enlaces y '
                                   'guarde el sonido en un ZIP.',
                           'h1': 'Vimeo a MP3 para <span class="m">una lista de vídeos públicos</span>',
                           'lead': 'Pegue enlaces públicos de Vimeo, elija Audio (MP3) y guarde el sonido a 192 '
                                   'kbps en un ZIP. Los vídeos privados o con contraseña se omiten, porque el '
                                   'sitio no inicia sesión. YouTube puede ir en la misma lista.',
                           'crumb': 'Vimeo a MP3',
                           'tool': True,
                           'howto': [('Copie cada enlace público de Vimeo',
                                      'Abra el vídeo público y copie la dirección de vimeo.com.'),
                                     ('Elija Audio (MP3)',
                                      'Pegue hasta 33 enlaces y ponga el formato en Audio (MP3). Puede mezclar '
                                      'otras redes.'),
                                     ('Descargue el ZIP',
                                      'Pulse Descargar. Cada vídeo público se convierte en un MP3 a 192 kbps.')],
                           'sections': [['Solo el sonido, de vídeos públicos de Vimeo',
                                         'Esta página extrae la pista de sonido de vídeos públicos de Vimeo y la '
                                         'guarda como MP3 a 192 kbps. No exporta una imagen fija. Auto o Vídeo '
                                         '(MP4) en el <a href="/vimeo-downloader/">descargador de Vimeo</a> '
                                         'conserva la imagen si la necesita.',
                                         'El recuadro es la misma herramienta masiva. Puede mezclar enlaces de '
                                         'Vimeo con YouTube u otras redes en un lote MP3, hasta 33 en la página '
                                         'gratuita. El sitio no inicia sesión en Vimeo, así que los vídeos '
                                         'privados o con contraseña no se pueden guardar.'],
                                        ['Límites y errores',
                                         'Un vídeo más largo que su plan (unos 10 minutos en la página gratuita, '
                                         'unos 60 con Premium) se rechaza solo en esa fila. Si Vimeo pide iniciar '
                                         'sesión o una contraseña, esa fila muestra el motivo y queda en '
                                         'failures.txt; el resto del lote sigue. Conserva el ZIP; las copias del '
                                         'servidor se eliminan al cabo de una hora aproximadamente.',
                                         'Relacionado: <a href="/vimeo-downloader/">vídeos de Vimeo</a>, <a '
                                         'href="/mp3-downloader/">descargador MP3</a>, <a '
                                         'href="/how-to/vimeo/">guía masiva de Vimeo</a>.']],
                           'faq': [('¿Qué calidad tiene el MP3?',
                                    '192 kbps, a partir de la pista pública del vídeo.'),
                                   ('¿Puedo convertir un vídeo privado o con contraseña?',
                                    'No. No hay modo de vídeo privado ni inicio de sesión en Vimeo.'),
                                   ('¿Hay exportación de una imagen fija?',
                                    'No. Esta página guarda solo el sonido como MP3. Use Auto o MP4 si quiere el '
                                    'vídeo.'),
                                   ('¿Puedo mezclar YouTube en el mismo ZIP de MP3?',
                                    'Sí. Pegue ambos y elija Audio (MP3).')]},
        '/instagram-to-mp3/': {'title': 'Instagram a MP3: el audio de Reels y vídeos',
                               'desc': 'Guarde el sonido de Reels y vídeos públicos de Instagram como MP3 a 192 '
                                       'kbps. Pegue hasta 33 enlaces y descargue un ZIP.',
                               'h1': 'Instagram a MP3 para <span class="m">Reels y vídeos públicos</span>',
                               'lead': 'Pegue Reels o publicaciones de vídeo públicos, elija Audio (MP3) y guarde '
                                       'el sonido a 192 kbps en un ZIP. Las fotos se omiten en este modo. El sitio '
                                       'no inicia sesión, así que no convierte Stories ni Highlights.',
                               'crumb': 'Instagram a MP3',
                               'tool': True,
                               'howto': [('Copie cada Reel o vídeo público',
                                          'En la app, toque el avión de papel o los tres puntos y elija Copiar '
                                          'enlace.'),
                                         ('Elija Audio (MP3)',
                                          'Pegue hasta 33 enlaces y ponga el formato en Audio (MP3). Las fotos se '
                                          'omitirán.'),
                                         ('Descargue el ZIP',
                                          'Pulse Descargar. Cada vídeo público se convierte en un MP3 a 192 '
                                          'kbps.')],
                               'sections': [['Sonido de Reels y publicaciones de vídeo públicos',
                                             'Audio (MP3) extrae la pista de un Reel o un vídeo público y la '
                                             'guarda a 192 kbps. Omite las fotos y las diapositivas fijas de un '
                                             'carrusel. Si la lista también incluye fotos, use Auto en el <a '
                                             'href="/instagram-downloader/">descargador de Instagram</a> o en la '
                                             'página de <a href="/instagram-photo-downloader/">fotos</a>.',
                                             'Puede mezclar Reels con vídeos de YouTube o TikTok en el mismo lote '
                                             'MP3, hasta 33 en la página gratuita. El sitio no inicia sesión en '
                                             'Instagram. Stories, Highlights y cuentas privadas no se convierten.'],
                                            ['Límites y errores',
                                             'Si Instagram limita las solicitudes, esa fila muestra el motivo; '
                                             'espere unos minutos y reintente solo los enlaces fallidos. Un vídeo '
                                             'más largo que su plan se rechaza en esa fila. El resto del lote '
                                             'sigue. Conserva el ZIP; las copias del servidor se eliminan al cabo '
                                             'de una hora aproximadamente.',
                                             'Relacionado: <a href="/instagram-reels-downloader/">Reels</a>, <a '
                                             'href="/mp3-downloader/">descargador MP3</a>, <a '
                                             'href="/how-to/instagram/">guía masiva de Instagram</a>.']],
                               'faq': [('¿Qué calidad tiene el MP3?',
                                        '192 kbps, a partir de la pista pública del Reel o del vídeo.'),
                                       ('¿Puedo convertir Stories o Highlights?',
                                        'No. El sitio no inicia sesión en Instagram, así que se omiten.'),
                                       ('¿Qué ocurre con una foto o un carrusel?',
                                        'El modo MP3 omite las imágenes fijas. Use Auto para guardar las '
                                        'diapositivas.'),
                                       ('¿Puedo mezclar YouTube en el mismo ZIP?',
                                        'Sí. Pegue ambos y elija Audio (MP3).')]},
        '/facebook-to-mp3/': {'title': 'Facebook a MP3: el audio de vídeos públicos',
                              'desc': 'Guarde el sonido de vídeos públicos de Facebook como MP3 a 192 kbps. Pegue '
                                      'hasta 33 enlaces y descargue un ZIP. Sin iniciar sesión.',
                              'h1': 'Facebook a MP3 para <span class="m">vídeos públicos</span>',
                              'lead': 'Pegue vídeos públicos de Facebook, elija Audio (MP3) y guarde el sonido a '
                                      '192 kbps en un ZIP. El sitio no inicia sesión, así que los vídeos solo para '
                                      'amigos o de un grupo cerrado se omiten. Puede mezclar YouTube en la misma '
                                      'lista.',
                              'crumb': 'Facebook a MP3',
                              'tool': True,
                              'howto': [('Copie cada vídeo público',
                                         'Use Compartir en un vídeo que cualquiera pueda abrir y luego Copiar '
                                         'enlace (facebook.com o fb.watch).'),
                                        ('Elija Audio (MP3)',
                                         'Pegue hasta 33 enlaces, mezclados con otras redes si quiere, y ponga '
                                         'MP3.'),
                                        ('Descargue el ZIP',
                                         'Cada vídeo público se convierte en un MP3 a 192 kbps en un solo '
                                         'archivo.')],
                              'sections': [['Sonido de vídeos públicos de Facebook',
                                            'Audio (MP3) extrae la pista de un vídeo público de Facebook y la '
                                            'guarda a 192 kbps. Omite las publicaciones de fotos; para ellas use '
                                            'Auto en el <a href="/facebook-photo-downloader/">descargador de fotos '
                                            'de Facebook</a>.',
                                            'El recuadro es la misma herramienta que el <a '
                                            'href="/facebook-downloader/">descargador de Facebook</a>. Puede '
                                            'mezclar enlaces de vídeo de Facebook con YouTube u otras redes en un '
                                            'lote MP3, hasta 33 en la página gratuita. El sitio nunca inicia '
                                            'sesión en Facebook, así que no se pueden guardar vídeos solo para '
                                            'amigos, de grupos privados ni publicaciones que solo aparecen tras '
                                            'iniciar sesión.'],
                                           ['Límites y errores',
                                            'Facebook a menudo rechaza visitas desde una dirección de centro de '
                                            'datos. Cuando ocurre, la fila muestra el motivo, la dirección queda '
                                            'en failures.txt y el resto del lote sigue. La página gratuita limita '
                                            'cada vídeo a unos 10 minutos. Premium permite unos 60 minutos. '
                                            'Conserva el ZIP; las copias del servidor se eliminan al cabo de una '
                                            'hora aproximadamente.',
                                            'Relacionado: <a href="/facebook-downloader/">vídeos de Facebook</a>, '
                                            '<a href="/facebook-photo-downloader/">fotos de Facebook</a>, <a '
                                            'href="/mp3-downloader/">descargador MP3</a>, <a '
                                            'href="/how-to/facebook/">guía masiva de Facebook</a>.']],
                              'faq': [('¿Qué calidad tiene el MP3?',
                                       '192 kbps, a partir de la pista de sonido pública del vídeo.'),
                                      ('¿Puedo convertir un vídeo privado de Facebook?',
                                       'No. No hay modo de vídeo privado ni inicio de sesión en Facebook.'),
                                      ('¿Y las publicaciones de fotos?',
                                       'El modo MP3 omite las imágenes. Use Auto en la página de fotos de '
                                       'Facebook.'),
                                      ('¿Puedo mezclar Facebook y YouTube en un ZIP de MP3?',
                                       'Sí. Pegue ambos y elija Audio (MP3).')]},
        '/facebook-photo-downloader/': {'title': 'Descargar fotos de Facebook, en lote y públicas',
                                        'desc': 'Descargue publicaciones de fotos públicas de Facebook en lote. '
                                                'Pegue hasta 33 enlaces y guarde las imágenes en un ZIP, sin '
                                                'iniciar sesión.',
                                        'h1': 'Descargador de fotos de Facebook para <span class="m">imágenes '
                                              'públicas</span>',
                                        'lead': 'Pegue publicaciones de fotos públicas de Facebook y guarde las '
                                                'imágenes en un ZIP, hasta 33 enlaces. Puede mezclarlas con vídeos '
                                                'u otras redes. El sitio no inicia sesión.',
                                        'crumb': 'Fotos de Facebook',
                                        'tool': True,
                                        'howto': [('Copie cada publicación de foto pública',
                                                   'Abra la foto pública y copie el enlace (Compartir y Copiar '
                                                   'enlace, o la barra: facebook.com).'),
                                                  ('Añada hasta 33 enlaces',
                                                   'Péguelos en el descargador o en la página de inicio. Puede '
                                                   'mezclar otras redes. Deje Auto.'),
                                                  ('Descargue el ZIP',
                                                   'Pulse Descargar. Cada foto pública se guarda como imagen en un '
                                                   'ZIP.')],
                                        'sections': [['Publicaciones de fotos públicas, un ZIP',
                                                      'Esta página guarda las publicaciones de fotos públicas de '
                                                      'Facebook como imágenes. Deje Auto, para que las fotos sigan '
                                                      'siendo fotos. Si un enlace es un vídeo, Auto lo guarda como '
                                                      'MP4; el modo Audio (MP3) omite las imágenes, así que no lo '
                                                      'use en un lote de fotos.',
                                                      'El recuadro es la misma herramienta masiva que el <a '
                                                      'href="/facebook-downloader/">descargador de Facebook</a>. '
                                                      'Puede mezclar fotos de Facebook con Instagram, Flickr u '
                                                      'otras redes, hasta 33 en la página gratuita.'],
                                                     ['Cómo copiar el enlace',
                                                      'Abra la publicación pública y copie la dirección. En la '
                                                      'app, use Compartir y Copiar enlace. Compruebe el enlace en '
                                                      'una ventana privada: si Facebook pide iniciar sesión, este '
                                                      'sitio tampoco puede abrirla. Las publicaciones solo para '
                                                      'amigos o de un grupo cerrado se omiten.'],
                                                     ['Lo que esta página no hace',
                                                      'No inicia sesión en Facebook. No abre álbumes completos ni '
                                                      'un perfil a partir de un solo enlace: copie cada '
                                                      'publicación que quiera. No entrega una copia SD y una HD de '
                                                      'un vídeo; de un vídeo público guarda un solo archivo, el '
                                                      'mejor, en HD si existe.',
                                                      'Relacionado: <a href="/facebook-downloader/">vídeos de '
                                                      'Facebook</a>, <a href="/facebook-to-mp3/">Facebook a '
                                                      'MP3</a>, <a href="/how-to/facebook/">guía masiva de '
                                                      'Facebook</a>.']],
                                        'faq': [('¿Hace falta una cuenta de Facebook?',
                                                 'No. Solo se guardan las fotos que se abren sin iniciar sesión.'),
                                                ('¿Puedo descargar un álbum entero con un enlace?',
                                                 'No. Añada el enlace de cada publicación pública, hasta 33 en la '
                                                 'página gratuita.'),
                                                ('¿Puedo mezclar vídeos o Instagram en el mismo ZIP?',
                                                 'Sí. Deje Auto para que las fotos sigan siendo imágenes y los '
                                                 'vídeos, MP4.'),
                                                ('¿Por qué se omitió una foto?',
                                                 'Puede ser solo para amigos, de un grupo cerrado o exigir inicio '
                                                 'de sesión. Lea esa fila y failures.txt.')]},
        '/reddit-image-downloader/': {'title': 'Descargar imágenes de Reddit y de galerías',
                                      'desc': 'Descargue imágenes públicas de Reddit y diapositivas de galerías en '
                                              'lote. Pegue hasta 33 enlaces de publicaciones y guárdelas en un '
                                              'ZIP.',
                                      'h1': 'Descargador de imágenes de Reddit para <span class="m">publicaciones '
                                            'y galerías</span>',
                                      'lead': 'Guarde imágenes públicas de Reddit y cada elemento de una galería '
                                              'en un ZIP, hasta 33 enlaces, sin iniciar sesión. Las publicaciones '
                                              'solo de texto no tienen archivo. Puede mezclar YouTube o Imgur en '
                                              'la misma lista.',
                                      'crumb': 'Imágenes de Reddit',
                                      'tool': True,
                                      'howto': [('Copie cada publicación pública',
                                                 'Abra la publicación y copie la dirección de reddit.com (o el '
                                                 'enlace corto que muestre Reddit).'),
                                                ('Pegue hasta 33 enlaces',
                                                 'Puede mezclar galerías, fotos sueltas y otras redes. Deje Auto.'),
                                                ('Descargue el ZIP',
                                                 'Cada imagen pública y cada diapositiva de galería se guarda como '
                                                 'archivo propio.')],
                                      'sections': [['Imágenes y galerías, no publicaciones de texto',
                                                    'Esta página guarda las imágenes de publicaciones públicas de '
                                                    'Reddit. Una galería se guarda como un archivo por elemento, '
                                                    'en orden, si deja Auto. Una publicación solo de texto no '
                                                    'produce archivo y esa fila acaba en failures.txt; el resto '
                                                    'del lote sigue.',
                                                    'El recuadro es la misma herramienta que el <a '
                                                    'href="/reddit-downloader/">descargador de Reddit</a>. Puede '
                                                    'mezclar imágenes de Reddit con Imgur, Flickr o vídeos de '
                                                    'YouTube, hasta 33 en la página gratuita. No hace falta una '
                                                    'cuenta de Reddit.'],
                                                   ['Lo que esta página no hace',
                                                    'No inicia sesión en Reddit. No recorre un subreddit entero ni '
                                                    'guarda los comentarios. Si una publicación es privada, se '
                                                    'eliminó o Reddit pide iniciar sesión, esa fila muestra el '
                                                    'motivo.',
                                                    'Relacionado: <a href="/reddit-downloader/">vídeos de '
                                                    'Reddit</a>, <a href="/how-to/reddit/">guía masiva de '
                                                    'Reddit</a>, <a href="/troubleshooting/">errores de '
                                                    'descarga</a>.']],
                                      'faq': [('¿Hace falta una cuenta de Reddit?',
                                               'No. Solo se guardan las publicaciones que se abren sin iniciar '
                                               'sesión.'),
                                              ('¿Qué ocurre con una galería?',
                                               'Cada imagen o vídeo de la galería pública se guarda como archivo '
                                               'propio, en orden.'),
                                              ('¿Y si la publicación es solo texto?',
                                               'No hay archivo que guardar. Esa fila acaba en failures.txt; el '
                                               'resto termina.'),
                                              ('¿Puedo mezclar Imgur o YouTube?',
                                               'Sí. Deje Auto para que cada tipo de archivo se conserve bien, en '
                                               'un ZIP.')]},
        '/pinterest-video-downloader/': {'title': 'Descargar vídeos de Pinterest: pines de vídeo',
                                         'desc': 'Descargue pines de vídeo públicos de Pinterest en lote. Pegue '
                                                 'hasta 33 enlaces de pines y guarde los vídeos como MP4 en un '
                                                 'ZIP.',
                                         'h1': 'Descargador de vídeos de Pinterest para <span class="m">pines de '
                                               'vídeo públicos</span>',
                                         'lead': 'Pegue pines de vídeo públicos de Pinterest y guárdelos como MP4 '
                                                 'en un ZIP, hasta 33 enlaces. Un enlace de tablero o de perfil no '
                                                 'descarga todos los pines. Puede mezclar YouTube u otras redes.',
                                         'crumb': 'Vídeos de Pinterest',
                                         'tool': True,
                                         'howto': [('Copie el enlace de cada pin de vídeo',
                                                    'Abra el pin público y copie su dirección, no la del tablero '
                                                    'ni la del perfil.'),
                                                   ('Añada hasta 33 enlaces',
                                                    'Péguelos en el descargador. Puede mezclar otras redes. Deje '
                                                    'Auto o Vídeo (MP4).'),
                                                   ('Descargue el ZIP',
                                                    'Cada pin de vídeo público se guarda como MP4 en un solo '
                                                    'ZIP.')],
                                         'sections': [['Pines de vídeo, no un tablero entero',
                                                       'Esta página guarda pines de vídeo públicos como MP4. Deje '
                                                       'Auto o elija Vídeo (MP4). Si elige Audio (MP3), se guarda '
                                                       'solo el sonido a 192 kbps. Un tablero, un perfil o una '
                                                       'búsqueda no se recorren: copie cada pin que quiera, hasta '
                                                       '33 en la página gratuita.',
                                                       'El recuadro es la misma herramienta que el <a '
                                                       'href="/pinterest-downloader/">descargador de '
                                                       'Pinterest</a>. Puede mezclar pines de vídeo con pines de '
                                                       'foto, Flickr o YouTube en el mismo ZIP.'],
                                                      ['Lo que esta página no hace',
                                                       'No inicia sesión en Pinterest. Si Pinterest pide iniciar '
                                                       'sesión para ver el pin, este sitio tampoco lo abre. '
                                                       '“Público” no es un permiso para volver a publicar. '
                                                       'Descargue solo lo que tenga derecho a guardar.',
                                                       'Relacionado: <a href="/pinterest-downloader/">descargador '
                                                       'de Pinterest</a>, <a href="/how-to/pinterest/">guía masiva '
                                                       'de Pinterest</a>, <a href="/terms/">términos</a>.']],
                                         'faq': [('¿Puedo descargar un tablero entero con un enlace?',
                                                  'No. Añada el enlace de cada pin público, hasta 33 en la página '
                                                  'gratuita.'),
                                                 ('¿Los pines de foto también valen?',
                                                  'Sí, si deja Auto. Esta página está pensada para pines de vídeo; '
                                                  'las fotos se guardan como imágenes.'),
                                                 ('¿Puedo guardar solo el sonido de un pin de vídeo?',
                                                  'Sí. Elija Audio (MP3); el sonido se guarda a 192 kbps.'),
                                                 ('¿Por qué se omitió un pin?',
                                                  'Puede ser privado, haberse eliminado o ser un enlace de '
                                                  'tablero. Lea esa fila y failures.txt.')]},
        '/twitter-photo-downloader/': {'title': 'Descargar fotos de X (Twitter) de posts públicos',
                                       'desc': 'Descargue imágenes de posts públicos de X (Twitter) en lote. Pegue '
                                               'hasta 33 enlaces y guarde las fotos en un ZIP.',
                                       'h1': 'Descargador de fotos de X para <span class="m">posts públicos</span>',
                                       'lead': 'Guarde las imágenes de posts públicos de X (Twitter) en un ZIP, '
                                               'hasta 33 enlaces. Si un post tiene varias imágenes, cada una se '
                                               'guarda como archivo propio. Valen x.com y twitter.com. El sitio no '
                                               'inicia sesión.',
                                       'crumb': 'Fotos de X',
                                       'tool': True,
                                       'howto': [('Copie cada post público',
                                                  'En la app, toque Compartir y luego Copiar enlace, o copie la '
                                                  'dirección de x.com o twitter.com.'),
                                                 ('Pegue hasta 33 enlaces',
                                                  'Puede mezclar fotos, vídeos y otras redes. Deje Auto.'),
                                                 ('Descargue el ZIP',
                                                  'Cada imagen pública se guarda como archivo propio en un solo '
                                                  'ZIP.')],
                                       'sections': [['Imágenes de posts públicos',
                                                     'Esta página guarda las imágenes de posts públicos de X. Si '
                                                     'un post tiene varias fotos, cada una se convierte en un '
                                                     'archivo, en orden, si deja Auto. Un vídeo del mismo post se '
                                                     'guarda como MP4. El modo Audio (MP3) omite las imágenes '
                                                     'fijas.',
                                                     'El recuadro es la misma herramienta que el <a '
                                                     'href="/twitter-downloader/">descargador de X</a>. Valen las '
                                                     'direcciones de x.com y de twitter.com. Puede mezclar posts '
                                                     'de X con Instagram o Reddit, hasta 33 en la página gratuita. '
                                                     'Un hilo o un perfil no se recorre por completo: copie cada '
                                                     'post que quiera.'],
                                                    ['Lo que esta página no hace',
                                                     'No inicia sesión. No abre cuentas protegidas. No descarga un '
                                                     'perfil ni un hilo entero a partir de un solo enlace. Si un '
                                                     'navegador sin cuenta no abre el post, este descargador '
                                                     'tampoco puede.',
                                                     'Relacionado: <a href="/twitter-downloader/">vídeos de X</a>, '
                                                     '<a href="/how-to/x/">guía masiva de X</a>, <a '
                                                     'href="/troubleshooting/">errores de descarga</a>.']],
                                       'faq': [('¿Valen los enlaces de x.com y de twitter.com?',
                                                'Sí. Ambos apuntan al mismo post público y se aceptan.'),
                                               ('¿Y si un post tiene varias imágenes?',
                                                'Cada imagen pública se guarda como archivo propio en el ZIP.'),
                                               ('¿Puedo descargar una cuenta protegida?',
                                                'No. El sitio no inicia sesión, así que solo se guardan los posts '
                                                'que se abren sin cuenta.'),
                                               ('¿Puedo mezclar Instagram o Reddit?',
                                                'Sí. Deje Auto para que las fotos sigan siendo imágenes, en un '
                                                'ZIP.')]},
        '/tiktok-photo-downloader/': {'title': 'Descargar fotos de TikTok: presentaciones públicas',
                                      'desc': 'Descargue presentaciones de fotos públicas de TikTok en lote. Pegue '
                                              'hasta 33 enlaces y guarde cada imagen en un ZIP.',
                                      'h1': 'Descargador de fotos de TikTok para <span class="m">presentaciones '
                                            'públicas</span>',
                                      'lead': 'Guarde cada imagen de una publicación de fotos pública de TikTok. '
                                              'Pegue hasta 33 enlaces y obtenga las diapositivas en un ZIP, solas '
                                              'o mezcladas con vídeos.',
                                      'crumb': 'Fotos de TikTok',
                                      'tool': True,
                                      'howto': [('Copie cada publicación de fotos',
                                                 'Toque Compartir y luego Copiar enlace. Los enlaces cortos '
                                                 'vm.tiktok.com también valen.'),
                                                ('Pegue hasta 33 enlaces',
                                                 'Las publicaciones de fotos pueden compartir lote con vídeos de '
                                                 'TikTok u otras redes.'),
                                                ('Descargue el ZIP',
                                                 'Deje Auto para que cada diapositiva pública se conserve como '
                                                 'imagen.')],
                                      'sections': [['Publicaciones de fotos, diapositiva a diapositiva',
                                                    'Algunas publicaciones públicas de TikTok son presentaciones '
                                                    'de fotos, no vídeos. Esta página guarda cada imagen como '
                                                    'archivo propio, en el orden de la presentación, cuando TikTok '
                                                    'muestra la publicación sin iniciar sesión. Deje Auto. Audio '
                                                    '(MP3) omite las imágenes fijas, así que no es el formato '
                                                    'adecuado para una publicación de fotos.',
                                                    'El recuadro es la misma herramienta masiva que el <a '
                                                    'href="/tiktok-downloader/">descargador de TikTok</a>. Puede '
                                                    'mezclar publicaciones de fotos con vídeos habituales de '
                                                    'TikTok, o con Instagram y YouTube, hasta 33 en la página '
                                                    'gratuita. Los enlaces cortos vm.tiktok.com funcionan igual '
                                                    'que las direcciones completas.'],
                                                   ['Lo que esta página no hace',
                                                    'No inicia sesión en TikTok. Las publicaciones privadas y las '
                                                    'eliminadas se omiten. No descarga un perfil entero. Si TikTok '
                                                    'oculta una presentación hasta que inicie sesión, esa fila '
                                                    'muestra el motivo y queda en failures.txt; las demás sí '
                                                    'terminan.',
                                                    'Relacionado: <a href="/tiktok-downloader/">vídeos de '
                                                    'TikTok</a>, <a href="/tiktok-to-mp3/">TikTok a MP3</a>, <a '
                                                    'href="/how-to/tiktok/">guía masiva de TikTok</a>.']],
                                      'faq': [('¿Las diapositivas se guardan por separado?',
                                               'Sí. Cada diapositiva pública se convierte en su propio archivo, en '
                                               'orden.'),
                                              ('¿Puedo mezclar publicaciones de fotos con vídeos de TikTok?',
                                               'Sí. Deje Auto para que las imágenes sigan siendo fotos y los '
                                               'vídeos, MP4.'),
                                              ('¿Valen los enlaces cortos vm.tiktok.com?',
                                               'Sí. Se aceptan tanto los enlaces cortos como los completos.'),
                                              ('¿Puedo usar Audio (MP3) en una publicación de fotos?',
                                               'No. El modo MP3 omite las imágenes fijas. Use Auto para las '
                                               'presentaciones de fotos.')]}},
 'pt': {'/instagram-reels-downloader/': {'title': 'Baixar Reels do Instagram: muitos de uma vez',
                                         'desc': 'Baixe Reels públicos do Instagram em lote. Cole até 33 links e '
                                                 'grave cada Reel como MP4 num ZIP, sem iniciar sessão.',
                                         'h1': 'Downloader de Reels do Instagram para <span class="m">muitos Reels '
                                               'de uma vez</span>',
                                         'lead': 'Salve Reels públicos do Instagram às dezenas. Cole os links, '
                                                 'pressione Download e obtenha cada Reel como MP4 num ZIP.',
                                         'crumb': 'Reels do Instagram',
                                         'howto': [('Copie o link do Reel',
                                                    'No Instagram, abra o Reel, toque no avião ou nos três pontos '
                                                    'e escolha Copiar link.'),
                                                   ('Adicione até 33 links',
                                                    'Você pode misturar Reels com fotos, carrosséis ou outras '
                                                    'redes. Deixe Auto ou Vídeo (MP4).'),
                                                   ('Baixe o ZIP',
                                                    'Cada Reel público é gravado como MP4, até 720p na página '
                                                    'gratuita.')],
                                         'sections': [['O que você recebe',
                                                       'Cada Reel é gravado como MP4, com um nome baseado na conta '
                                                       'e na legenda, até 720p na página gratuita. O Premium '
                                                       'permite 1080p. Se quiser só o som, escolha Áudio (MP3) a '
                                                       '192 kbps.',
                                                       'Links de publicações normais também valem: um vídeo é '
                                                       'gravado como vídeo, uma foto como imagem e um carrossel '
                                                       'slide a slide. Para fotos, veja o <a '
                                                       'href="/instagram-photo-downloader/">downloader de '
                                                       'fotos</a>.'],
                                                      ['O que esta página não faz',
                                                       'Não inicia sessão no Instagram. Não baixa Stories nem '
                                                       'Highlights. Se o Instagram só mostra um Reel após o login, '
                                                       'essa linha mostra o motivo e vai para failures.txt; o '
                                                       'resto do lote continua.',
                                                       'Relacionado: <a href="/instagram-downloader/">downloader '
                                                       'do Instagram</a>, <a href="/instagram-to-mp3/">Instagram '
                                                       'para MP3</a>, <a href="/how-to/instagram/">guia em '
                                                       'lote</a>.']],
                                         'faq': [('Quantos Reels posso baixar de uma vez?',
                                                  'Até 33 nesta página, num ZIP.'),
                                                 ('São gravados na qualidade máxima?',
                                                  'Até 720p como MP4 na página gratuita. O Premium neste site '
                                                  'permite até 1080p.'),
                                                 ('Preciso de uma conta no Instagram?',
                                                  'Não. Só Reels públicos são baixados, sem iniciar sessão.'),
                                                 ('Posso gravar só o som de um Reel?',
                                                  'Sim. Escolha Áudio (MP3) como formato.')],
                                         'tool': True},
        '/instagram-photo-downloader/': {'title': 'Baixar fotos do Instagram, incluindo carrosséis',
                                         'desc': 'Baixe fotos públicas do Instagram e cada slide de um carrossel '
                                                 'no tamanho máximo. Até 33 links e um ZIP.',
                                         'h1': 'Downloader de fotos do Instagram, <span class="m">carrosséis '
                                               'incluídos</span>',
                                         'lead': 'Salve as fotos de publicações públicas do Instagram no tamanho '
                                                 'máximo: uma imagem só ou cada slide de um carrossel, de muitas '
                                                 'publicações de uma vez.',
                                         'crumb': 'Fotos do Instagram',
                                         'howto': [('Copie o link da publicação',
                                                    'No Instagram, abra a publicação, toque no avião ou nos três '
                                                    'pontos e escolha Copiar link.'),
                                                   ('Adicione até 33 links',
                                                    'Você pode misturar fotos com Reels ou outras redes. Deixe '
                                                    'Auto; o modo MP3 ignora as fotos.'),
                                                   ('Baixe o ZIP',
                                                    'Cada foto é gravada no maior tamanho que o Instagram oferece. '
                                                    'Um carrossel vira um arquivo por slide.')],
                                         'sections': [['O que você recebe',
                                                       'Cada foto é gravada no maior tamanho que o Instagram '
                                                       'oferece para essa publicação. Um carrossel com vários '
                                                       'slides dá um arquivo por slide, numerado em ordem, e os '
                                                       'slides de vídeo são gravados como MP4 ao lado das fotos.',
                                                       'Só publicações públicas podem ser baixadas. Esta página '
                                                       'não inicia sessão no Instagram. Escolha Áudio (MP3) só se '
                                                       'quiser o som de um vídeo; num post de fotos isso ignora as '
                                                       'imagens.'],
                                                      ['O que esta página não faz',
                                                       'Não baixa Stories nem Highlights. Não transforma um perfil '
                                                       'numa lista de todas as fotos. Se uma publicação estiver '
                                                       'indisponível, essa linha vai para failures.txt e o resto '
                                                       'continua.',
                                                       'Relacionado: <a '
                                                       'href="/instagram-carousel-downloader/">carrosséis</a>, <a '
                                                       'href="/instagram-reels-downloader/">Reels</a>, <a '
                                                       'href="/how-to/instagram/">guia em lote</a>.']],
                                         'faq': [('Cada slide de um carrossel é baixado?',
                                                  'Sim. Cada slide é gravado como o seu próprio arquivo, numerado '
                                                  'em ordem.'),
                                                 ('Em que tamanho as fotos são gravadas?',
                                                  'No maior tamanho que o Instagram disponibiliza para essa '
                                                  'publicação.'),
                                                 ('Posso baixar fotos de uma conta privada?',
                                                  'Não. Só publicações que qualquer pessoa vê sem iniciar sessão.'),
                                                 ('Devo usar Auto ou MP3?', 'Auto. O modo MP3 ignora as fotos.')],
                                         'tool': True},
        '/instagram-carousel-downloader/': {'title': 'Baixar carrosséis do Instagram: cada slide',
                                            'desc': 'Baixe cada slide de um carrossel público do Instagram, foto '
                                                    'ou vídeo, de muitas publicações de uma vez, num ZIP.',
                                            'h1': 'Downloader de carrosséis do Instagram para <span class="m">cada '
                                                  'slide</span>',
                                            'lead': 'Cole links de carrosséis públicos do Instagram e grave cada '
                                                    'slide como o seu próprio arquivo, numerado em ordem, num ZIP. '
                                                    'Misture-os com Reels ou outras redes.',
                                            'crumb': 'Carrosséis do Instagram',
                                            'howto': [('Copie o link do carrossel',
                                                       'Abra a publicação pública e copie o link. Um perfil ou uma '
                                                       'hashtag não bastam.'),
                                                      ('Cole a lista',
                                                       'Adicione até 33 links, ou misture-os com Reels e outras '
                                                       'redes. Deixe Auto.'),
                                                      ('Baixe o ZIP',
                                                       'Cada slide é gravado como o seu próprio arquivo, em ordem, '
                                                       'num ZIP.')],
                                            'sections': [['Um arquivo por slide, na ordem original',
                                                          'Um carrossel público é uma publicação com mais de um '
                                                          'slide. Esta página grava todos: uma foto continua '
                                                          'imagem e um slide de vídeo é gravado como MP4. Os '
                                                          'arquivos são numerados na mesma ordem da publicação.',
                                                          'A caixa acima é a mesma ferramenta em lote do <a '
                                                          'href="/instagram-downloader/">downloader do '
                                                          'Instagram</a>. Auto é a escolha certa, porque Áudio '
                                                          '(MP3) ignora fotos e perderia os slides de imagem.'],
                                                         ['O que esta página não faz',
                                                          'Não inicia sessão. Não baixa Stories nem Highlights. '
                                                          'Não transforma um perfil numa lista de todos os '
                                                          'carrosséis: cole as publicações que quiser. Se um '
                                                          'carrossel estiver indisponível, essa linha vai para '
                                                          'failures.txt e o resto continua.',
                                                          'Relacionado: <a '
                                                          'href="/instagram-photo-downloader/">fotos</a>, <a '
                                                          'href="/instagram-reels-downloader/">Reels</a>, <a '
                                                          'href="/instagram-to-mp3/">Instagram para MP3</a>.']],
                                            'faq': [('Cada slide vira um arquivo?',
                                                     'Sim. Fotos continuam imagens e slides de vídeo viram MP4, '
                                                     'numerados na mesma ordem.'),
                                                    ('Posso misturar carrosséis com Reels num ZIP?',
                                                     'Sim. Cole-os na mesma lista, até 33 na página gratuita, e '
                                                     'deixe Auto.'),
                                                    ('Stories funcionam?',
                                                     'Não. Este site não baixa Stories nem Highlights do '
                                                     'Instagram.'),
                                                    ('Preciso de uma conta?',
                                                     'Não. Só carrosséis públicos que abrem sem iniciar sessão são '
                                                     'gravados.')],
                                            'tool': True},
        '/youtube-shorts-downloader/': {'title': 'Baixar YouTube Shorts em lote, na vertical',
                                        'desc': 'Baixe muitos YouTube Shorts de uma vez como MP4 verticais, ou o '
                                                'som como MP3. Até 33 links e um ZIP, sem conta.',
                                        'h1': 'Downloader de YouTube Shorts para <span class="m">listas inteiras '
                                              'de Shorts</span>',
                                        'lead': 'Junte os Shorts que precisa, cole todos os links e obtenha cada '
                                                'Short como um MP4 vertical numa pasta, num ZIP.',
                                        'crumb': 'YouTube Shorts',
                                        'howto': [('Copie o link do Short',
                                                   'No YouTube, toque em Compartilhar no Short e depois Copiar '
                                                   'link. Links youtube.com/shorts/… funcionam.'),
                                                  ('Cole até 33 links',
                                                   'Você pode misturar Shorts com vídeos horizontais ou outras '
                                                   'redes. Deixe Auto ou Vídeo (MP4).'),
                                                  ('Baixe o ZIP',
                                                   'Cada Short público é gravado na vertical, até 720×1280 na '
                                                   'página gratuita.')],
                                        'sections': [['O que você recebe',
                                                      'Nesta página cada Short é um MP4 até 720p no lado curto, '
                                                      'então um Short vertical pode ter 720×1280, ou só o som como '
                                                      'MP3 a 192 kbps. Para vídeos comuns, use o <a '
                                                      'href="/youtube-downloader/">downloader do YouTube</a> ou a '
                                                      'página <a href="/youtube-video-downloader/">YouTube para '
                                                      'MP4</a>.',
                                                      'Shorts com restrição de idade precisam de login e não podem '
                                                      'ser baixados. Se o YouTube pedir para confirmar que você '
                                                      'não é um robô, espere um pouco e pressione Tentar de novo '
                                                      'nessa linha.'],
                                                     ['O que esta página não faz',
                                                      'Não inicia sessão no Google. Não baixa um canal inteiro nem '
                                                      'uma playlist completa: um link para um Short dentro de uma '
                                                      'playlist grava só esse Short. Linhas com falha vão para '
                                                      'failures.txt.',
                                                      'Relacionado: <a href="/youtube-to-mp3/">YouTube para '
                                                      'MP3</a>, <a href="/how-to/youtube/">guia em lote do '
                                                      'YouTube</a>, <a href="/tiktok-downloader/">TikTok</a>.']],
                                        'faq': [('Os Shorts são gravados na vertical?',
                                                 'Sim, no mesmo formato 9:16 do YouTube, até 720×1280 na página '
                                                 'gratuita.'),
                                                ('Posso baixar Shorts como MP3?',
                                                 'Sim. Escolha Áudio (MP3) como formato, a 192 kbps.'),
                                                ('Quantos Shorts de uma vez?', 'Até 33 neste site, num ZIP.'),
                                                ('E os Shorts com restrição de idade?',
                                                 'Não podem ser baixados. Este site não inicia sessão no Google.')],
                                        'tool': True},
        '/youtube-video-downloader/': {'title': 'YouTube para MP4: gravar uma lista de vídeos',
                                       'desc': 'YouTube para MP4 com muitos links de uma vez. O servidor une '
                                               'imagem e som num MP4, até 720p e cerca de 10 minutos, num ZIP.',
                                       'h1': 'YouTube para MP4',
                                       'lead': 'Cole uma lista de links do YouTube e grave cada vídeo público como '
                                               'um MP4, ou como MP3. O guia principal é o <a '
                                               'href="/youtube-downloader/">downloader do YouTube</a>.',
                                       'crumb': 'YouTube para MP4',
                                       'howto': [('Copie o link do vídeo',
                                                  'No YouTube, toque em Compartilhar e depois Copiar link. '
                                                  'Funcionam youtu.be/… e youtube.com/watch?v=…'),
                                                 ('Cole até 33 links',
                                                  'Você pode misturá-los com Shorts ou outras redes. Auto ou Vídeo '
                                                  '(MP4) grava a imagem.'),
                                                 ('Baixe o ZIP',
                                                  'O servidor une imagem e som num MP4, até 720p na página '
                                                  'gratuita.')],
                                       'sections': [['O que você recebe',
                                                     'O YouTube costuma guardar a imagem e o som em separado; o '
                                                     'servidor os une num MP4. Neste site a imagem mais alta é '
                                                     '720p. Vídeos com mais de cerca de 10 minutos são recusados '
                                                     'na página gratuita; o Premium permite cerca de 60 minutos.',
                                                     'Um link para um vídeo dentro de uma playlist baixa só esse '
                                                     'vídeo, não a playlist inteira. Copie cada vídeo que quiser, '
                                                     'até 33 na página gratuita.'],
                                                    ['O que esta página não faz',
                                                     'Não inicia sessão no Google. Vídeos com restrição de idade, '
                                                     'só para membros ou privados não podem ser gravados. Esta '
                                                     'página não oferece 4K. Para Shorts, veja o <a '
                                                     'href="/youtube-shorts-downloader/">downloader de Shorts</a>.',
                                                     'Relacionado: <a href="/youtube-to-mp3/">YouTube para '
                                                     'MP3</a>, <a href="/how-to/youtube/">guia em lote</a>, <a '
                                                     'href="/mp3-downloader/">MP3</a>.']],
                                       'faq': [('Posso baixar YouTube em 4K?',
                                                'Não neste site. O vídeo para em 720p na página gratuita e em '
                                                '1080p no Premium.'),
                                               ('Posso baixar YouTube como MP3?',
                                                'Sim. Escolha Áudio (MP3); a qualidade é 192 kbps.'),
                                               ('Um link de playlist baixa a playlist inteira?',
                                                'Um link para um vídeo dentro de uma playlist baixa só esse '
                                                'vídeo.'),
                                               ('E os vídeos com restrição de idade?',
                                                'Não podem ser baixados. Este site não inicia sessão no Google.')],
                                       'tool': True},
        '/mp3-downloader/': {'title': 'Downloader de MP3: o áudio de muitos vídeos de uma vez',
                             'desc': 'Extraia MP3 de muitos vídeos públicos de uma vez. Misture YouTube, TikTok, '
                                     'Instagram e mais, até 33 links, em um ZIP.',
                             'h1': 'Downloader de MP3 para <span class="m">muitos links de uma vez</span>',
                             'lead': 'Escolha Áudio (MP3) e cole uma lista de vídeos públicos. O som é salvo como '
                                     'MP3, até 33 links de uma vez, em um ZIP. Você pode misturar YouTube, TikTok, '
                                     'Instagram, Facebook, X, Vimeo e Dailymotion na mesma lista.',
                             'crumb': 'Downloader de MP3',
                             'tool': True,
                             'howto': [('Copie os links dos vídeos',
                                        'Copie endereços de vídeos públicos do YouTube, TikTok ou outra rede '
                                        'compatível.'),
                                       ('Escolha Áudio (MP3)',
                                        'Adicione cada link ou cole uma lista em um campo. Defina o formato como '
                                        'Áudio (MP3).'),
                                       ('Baixe um ZIP',
                                        'Toque em Baixar. O navegador salva um ZIP com os MP3 que funcionaram.')],
                             'sections': [['Áudio em lote, não uma conversão por vez',
                                           'Sites de “YouTube para MP3” de um link só fazem você repetir os mesmos '
                                           'passos em cada endereço. Esta página é um downloader de MP3 em massa: '
                                           'você adiciona muitos links públicos, toca em Baixar uma vez e recebe '
                                           'um ZIP de arquivos MP3. Um link sem som, privado ou mais longo do que '
                                           'o seu plano vai para o failures.txt; o restante termina.',
                                           'O controle de formato é o mesmo da página inicial. Áudio (MP3) pede ao '
                                           'servidor que mantenha o som e descarte a imagem. Funciona em vídeos '
                                           'públicos das redes acima. Não destrava áudio pago, só para membros ou '
                                           'privado. Não baixa podcasts nem lojas de música que exigem login.'],
                                          ['Quando usar Automático',
                                           'Se a lista mistura vídeos e publicações com fotos, deixe Automático. O '
                                           'Automático salva vídeos como MP4 (ou imagens, se forem fotos). O modo '
                                           'MP3 ignora imagens estáticas, então uma foto do Flickr ou do Instagram '
                                           'em um lote MP3 não gera um arquivo de imagem.',
                                           'Relacionado: <a href="/youtube-to-mp3/">YouTube para MP3</a>, <a '
                                           'href="/tiktok-to-mp3/">TikTok para MP3</a>, <a '
                                           'href="/limits/">limites</a>, <a href="/">downloader de vídeo em '
                                           'massa</a>.']],
                             'faq': [('Quais sites posso usar para MP3?',
                                      'Vídeos públicos do YouTube, TikTok, Instagram, Facebook, X, Vimeo, '
                                      'Dailymotion e outras redes que este downloader consegue ler. Misture-os em '
                                      'uma só lista.'),
                                     ('Qual é a qualidade do MP3?',
                                      'O servidor extrai o áudio como MP3 a 192 kbps.'),
                                     ('Posso converter 33 links do YouTube de uma vez?',
                                      'Sim, na página gratuita. O Premium permite 100 links de uma vez, com 500 '
                                      'links por mês civil para uma conta conectada.'),
                                     ('Por que uma publicação de foto foi ignorada?',
                                      'Áudio (MP3) mantém o som e ignora imagens estáticas. Use Automático se a '
                                      'lista incluir fotos.')]},
        '/youtube-to-mp3/': {'title': 'YouTube para MP3: converter muitos vídeos de uma vez',
                             'desc': 'Converta muitos vídeos públicos do YouTube para MP3 de uma vez. Cole até 33 '
                                     'links, ou misture TikTok e outros, e salve um ZIP.',
                             'h1': 'YouTube para MP3 para <span class="m">uma lista inteira de uma vez</span>',
                             'lead': 'Cole uma lista de links públicos do YouTube ou de Shorts, escolha Áudio '
                                     '(MP3) e salve um ZIP de arquivos de som. Você também pode adicionar vídeos '
                                     'públicos do TikTok ou do Instagram no mesmo lote.',
                             'crumb': 'YouTube para MP3',
                             'tool': True,
                             'howto': [('Copie cada link público',
                                        'Copie um endereço watch, youtu.be ou Shorts de cada vídeo público.'),
                                       ('Escolha Áudio (MP3)',
                                        'Adicione até 33 links, ou misture outras redes, e defina o formato como '
                                        'Áudio (MP3).'),
                                       ('Baixe o ZIP',
                                        'Toque em Baixar. O som é salvo como MP3 a 192 kbps em um único ZIP.')],
                             'sections': [['Uma lista de links do YouTube, um ZIP de MP3',
                                           'Copie cada link watch ou Shorts (youtube.com/watch, youtu.be ou '
                                           'youtube.com/shorts). Toque em Adicionar link, ou cole vários endereços '
                                           'em um campo e eles se dividem em linhas. Defina o formato como Áudio '
                                           '(MP3) e toque em Baixar. A imagem é descartada; o som é salvo como MP3 '
                                           'a 192 kbps.',
                                           'Vídeos só para membros, privados e com restrição de idade que pedem '
                                           'login no Google não podem ser convertidos aqui. O site nunca entra no '
                                           'YouTube. Um vídeo mais longo do que o seu plano é recusado só nessa '
                                           'linha.'],
                                          ['Não é só YouTube',
                                           'Diferente de um conversor só para YouTube, este downloader pode '
                                           'incluir links do TikTok, Instagram ou Vimeo no mesmo lote de MP3. Esse '
                                           'é o desenho em massa e com várias redes: uma lista, um ZIP. Se você '
                                           'também quiser as imagens ou os MP4, use o <a '
                                           'href="/youtube-downloader/">downloader de vídeos do YouTube</a> com '
                                           'Automático ou Vídeo (MP4).',
                                           'Relacionado: <a href="/mp3-downloader/">downloader de MP3</a>, <a '
                                           'href="/how-to/youtube/">guia em massa do YouTube</a>, <a '
                                           'href="/troubleshooting/">erros de download</a>.']],
                             'faq': [('Qual é a qualidade do MP3?',
                                      '192 kbps, a partir da faixa de som pública do vídeo.'),
                                     ('Um link de playlist converte todos os vídeos?',
                                      'Não. Se o link é um vídeo dentro de uma playlist, só esse vídeo é '
                                      'convertido. Copie cada vídeo que quiser, até 33 na página gratuita.'),
                                     ('Posso misturar TikTok ou Instagram no mesmo ZIP de MP3?',
                                      'Sim. Cole os dois e escolha Áudio (MP3).'),
                                     ('Por que um vídeo falhou?',
                                      'Pode ser privado, só para membros, com restrição de idade ou mais longo do '
                                      'que o seu plano. Leia essa linha e o failures.txt.')]},
        '/tiktok-to-mp3/': {'title': 'TikTok para MP3: o áudio de muitos vídeos de uma vez',
                            'desc': 'Salve o som de muitos vídeos públicos do TikTok como MP3 de uma vez. Cole até '
                                    '33 links, ou misture outras redes, em um ZIP.',
                            'h1': 'TikTok para MP3 para <span class="m">muitos vídeos de uma vez</span>',
                            'lead': 'Cole links de vídeos públicos do TikTok, escolha Áudio (MP3) e salve o som a '
                                    '192 kbps em um ZIP. Você pode misturar YouTube ou outras redes no mesmo lote. '
                                    'Esta não é uma página só para TikTok.',
                            'crumb': 'TikTok para MP3',
                            'tool': True,
                            'howto': [('Copie cada vídeo público',
                                       'No aplicativo, toque em Compartilhar e depois em Copiar link. Um link '
                                       'curto vm.tiktok.com também vale.'),
                                      ('Escolha Áudio (MP3)',
                                       'Cole até 33 links no downloader ou na página inicial e defina o formato '
                                       'como Áudio (MP3).'),
                                      ('Baixe o ZIP',
                                       'Toque em Baixar e deixe a aba aberta até o navegador salvar o ZIP.')],
                            'sections': [['Muitos links do TikTok, um ZIP de MP3',
                                          'Abra o conversor de TikTok para MP3 ou a <a href="/">página '
                                          'inicial</a>, cole até 33 links e escolha Áudio (MP3). O som é salvo a '
                                          '192 kbps. Apresentações de fotos são ignoradas neste modo; para elas, '
                                          'use Automático no <a href="/tiktok-photo-downloader/">downloader de '
                                          'fotos do TikTok</a>.',
                                          'Uma página só para TikTok faria você repetir o mesmo passo em cada '
                                          'endereço. Aqui o trabalho é a lista, e uma linha que falha não '
                                          'interrompe o restante. Stories do TikTok não são suportadas, porque o '
                                          'site não faz login.'],
                                         ['Misturar redes e limites',
                                          'Você pode adicionar YouTube, Instagram ou outras redes ao mesmo ZIP de '
                                          'MP3. Na página gratuita: 33 links e cerca de 10 minutos por vídeo. O '
                                          'Premium (US$ 28 por mês ou US$ 120 por ano) permite 100 links, cerca de '
                                          '60 minutos e 500 links por mês civil com uma conta conectada.',
                                          'Relacionado: <a href="/tiktok-downloader/">downloader de vídeos do '
                                          'TikTok</a>, <a href="/mp3-downloader/">downloader de MP3</a>, <a '
                                          'href="/how-to/tiktok/">guia em massa do TikTok</a>, <a '
                                          'href="/compare-downloaders/">como isso difere das ferramentas de um '
                                          'link só</a>.']],
                            'faq': [('Esta é uma página só para TikTok?',
                                     'Não. O TikTok é uma de doze redes, e você pode misturá-las no mesmo lote de '
                                     'MP3.'),
                                    ('Qual é a qualidade do MP3?', '192 kbps, a partir da faixa pública do vídeo.'),
                                    ('Posso misturar links do YouTube?',
                                     'Sim. Cole os dois e escolha Áudio (MP3); você recebe um só ZIP.'),
                                    ('E uma apresentação de fotos?',
                                     'O modo MP3 ignora imagens estáticas. Use Automático na página de fotos do '
                                     'TikTok.')]},
        '/vimeo-to-mp3/': {'title': 'Vimeo para MP3: o áudio de muitos vídeos de uma vez',
                           'desc': 'Converta vídeos públicos do Vimeo para MP3 a 192 kbps. Cole até 33 links e '
                                   'salve o som em um ZIP.',
                           'h1': 'Vimeo para MP3 para <span class="m">uma lista de vídeos públicos</span>',
                           'lead': 'Cole links públicos do Vimeo, escolha Áudio (MP3) e salve o som a 192 kbps em '
                                   'um ZIP. Vídeos privados ou com senha são ignorados, porque o site não faz '
                                   'login. O YouTube pode entrar na mesma lista.',
                           'crumb': 'Vimeo para MP3',
                           'tool': True,
                           'howto': [('Copie cada link público do Vimeo',
                                      'Abra o vídeo público e copie o endereço de vimeo.com.'),
                                     ('Escolha Áudio (MP3)',
                                      'Cole até 33 links e defina o formato como Áudio (MP3). Você pode misturar '
                                      'outras redes.'),
                                     ('Baixe o ZIP',
                                      'Toque em Baixar. Cada vídeo público vira um MP3 a 192 kbps.')],
                           'sections': [['Só o som, de vídeos públicos do Vimeo',
                                         'Esta página extrai a faixa de som de vídeos públicos do Vimeo e a salva '
                                         'como MP3 a 192 kbps. Não exporta um quadro fixo. Automático ou Vídeo '
                                         '(MP4) no <a href="/vimeo-downloader/">downloader do Vimeo</a> mantém a '
                                         'imagem se você precisar dela.',
                                         'A caixa é a mesma ferramenta em massa. Você pode misturar links do Vimeo '
                                         'com YouTube ou outras redes em um lote de MP3, até 33 na página '
                                         'gratuita. O site não entra no Vimeo, então vídeos privados ou com senha '
                                         'não podem ser salvos.'],
                                        ['Limites e erros',
                                         'Um vídeo mais longo do que o seu plano (cerca de 10 minutos na página '
                                         'gratuita, cerca de 60 no Premium) é recusado só nessa linha. Se o Vimeo '
                                         'pedir login ou senha, essa linha mostra o motivo e vai para o '
                                         'failures.txt; o restante do lote continua. Guarde o ZIP; as cópias no '
                                         'servidor são apagadas depois de cerca de uma hora.',
                                         'Relacionado: <a href="/vimeo-downloader/">vídeos do Vimeo</a>, <a '
                                         'href="/mp3-downloader/">downloader de MP3</a>, <a '
                                         'href="/how-to/vimeo/">guia em massa do Vimeo</a>.']],
                           'faq': [('Qual é a qualidade do MP3?', '192 kbps, a partir da faixa pública do vídeo.'),
                                   ('Posso converter um vídeo privado ou com senha?',
                                    'Não. Não há modo de vídeo privado nem login no Vimeo.'),
                                   ('Há exportação de um quadro fixo?',
                                    'Não. Esta página salva só o som como MP3. Use Automático ou MP4 se quiser o '
                                    'vídeo.'),
                                   ('Posso misturar YouTube no mesmo ZIP de MP3?',
                                    'Sim. Cole os dois e escolha Áudio (MP3).')]},
        '/instagram-to-mp3/': {'title': 'Instagram para MP3: o áudio de Reels e vídeos',
                               'desc': 'Salve o som de Reels e vídeos públicos do Instagram como MP3 a 192 kbps. '
                                       'Cole até 33 links e baixe um ZIP.',
                               'h1': 'Instagram para MP3 para <span class="m">Reels e vídeos públicos</span>',
                               'lead': 'Cole Reels ou publicações de vídeo públicas, escolha Áudio (MP3) e salve o '
                                       'som a 192 kbps em um ZIP. As fotos são ignoradas neste modo. O site não '
                                       'faz login, então não converte Stories nem Destaques.',
                               'crumb': 'Instagram para MP3',
                               'tool': True,
                               'howto': [('Copie cada Reel ou vídeo público',
                                          'No aplicativo, toque no avião de papel ou nos três pontos e escolha '
                                          'Copiar link.'),
                                         ('Escolha Áudio (MP3)',
                                          'Cole até 33 links e defina o formato como Áudio (MP3). As fotos serão '
                                          'ignoradas.'),
                                         ('Baixe o ZIP',
                                          'Toque em Baixar. Cada vídeo público vira um MP3 a 192 kbps.')],
                               'sections': [['Som de Reels e publicações de vídeo públicas',
                                             'Áudio (MP3) extrai a faixa de um Reel ou de um vídeo público e a '
                                             'salva a 192 kbps. Ignora fotos e slides estáticos de um carrossel. '
                                             'Se a lista também incluir fotos, use Automático no <a '
                                             'href="/instagram-downloader/">downloader do Instagram</a> ou na '
                                             'página de <a href="/instagram-photo-downloader/">fotos</a>.',
                                             'Você pode misturar Reels com vídeos do YouTube ou do TikTok no mesmo '
                                             'lote de MP3, até 33 na página gratuita. O site não entra no '
                                             'Instagram. Stories, Destaques e contas privadas não são '
                                             'convertidos.'],
                                            ['Limites e erros',
                                             'Se o Instagram limitar as solicitações, essa linha mostra o motivo; '
                                             'espere alguns minutos e tente de novo só os links que falharam. Um '
                                             'vídeo mais longo do que o seu plano é recusado nessa linha. O '
                                             'restante do lote continua. Guarde o ZIP; as cópias no servidor são '
                                             'apagadas depois de cerca de uma hora.',
                                             'Relacionado: <a href="/instagram-reels-downloader/">Reels</a>, <a '
                                             'href="/mp3-downloader/">downloader de MP3</a>, <a '
                                             'href="/how-to/instagram/">guia em massa do Instagram</a>.']],
                               'faq': [('Qual é a qualidade do MP3?',
                                        '192 kbps, a partir da faixa pública do Reel ou do vídeo.'),
                                       ('Posso converter Stories ou Destaques?',
                                        'Não. O site não entra no Instagram, então eles são ignorados.'),
                                       ('E uma foto ou um carrossel?',
                                        'O modo MP3 ignora imagens estáticas. Use Automático para salvar os '
                                        'slides.'),
                                       ('Posso misturar YouTube no mesmo ZIP?',
                                        'Sim. Cole os dois e escolha Áudio (MP3).')]},
        '/facebook-to-mp3/': {'title': 'Facebook para MP3: o áudio de vídeos públicos',
                              'desc': 'Salve o som de vídeos públicos do Facebook como MP3 a 192 kbps. Cole até 33 '
                                      'links e baixe um ZIP. Sem login.',
                              'h1': 'Facebook para MP3 para <span class="m">vídeos públicos</span>',
                              'lead': 'Cole vídeos públicos do Facebook, escolha Áudio (MP3) e salve o som a 192 '
                                      'kbps em um ZIP. O site não faz login, então vídeos só para amigos ou de um '
                                      'grupo fechado são ignorados. Você pode misturar YouTube na mesma lista.',
                              'crumb': 'Facebook para MP3',
                              'tool': True,
                              'howto': [('Copie cada vídeo público',
                                         'Use Compartilhar em um vídeo que qualquer pessoa possa abrir e depois '
                                         'Copiar link (facebook.com ou fb.watch).'),
                                        ('Escolha Áudio (MP3)',
                                         'Cole até 33 links, misturados com outras redes se quiser, e defina MP3.'),
                                        ('Baixe o ZIP',
                                         'Cada vídeo público vira um MP3 a 192 kbps em um único arquivo.')],
                              'sections': [['Som de vídeos públicos do Facebook',
                                            'Áudio (MP3) extrai a faixa de um vídeo público do Facebook e a salva '
                                            'a 192 kbps. Ignora publicações de fotos; para elas, use Automático no '
                                            '<a href="/facebook-photo-downloader/">downloader de fotos do '
                                            'Facebook</a>.',
                                            'A caixa é a mesma ferramenta do <a '
                                            'href="/facebook-downloader/">downloader do Facebook</a>. Você pode '
                                            'misturar links de vídeo do Facebook com YouTube ou outras redes em um '
                                            'lote de MP3, até 33 na página gratuita. O site nunca entra no '
                                            'Facebook, então não é possível salvar vídeos só para amigos, de '
                                            'grupos privados ou publicações que só aparecem depois do login.'],
                                           ['Limites e erros',
                                            'O Facebook muitas vezes recusa visitas de um endereço de data center. '
                                            'Quando isso acontece, a linha mostra o motivo, o endereço vai para o '
                                            'failures.txt e o restante do lote continua. A página gratuita limita '
                                            'cada vídeo a cerca de 10 minutos. O Premium permite cerca de 60 '
                                            'minutos. Guarde o ZIP; as cópias no servidor são apagadas depois de '
                                            'cerca de uma hora.',
                                            'Relacionado: <a href="/facebook-downloader/">vídeos do Facebook</a>, '
                                            '<a href="/facebook-photo-downloader/">fotos do Facebook</a>, <a '
                                            'href="/mp3-downloader/">downloader de MP3</a>, <a '
                                            'href="/how-to/facebook/">guia em massa do Facebook</a>.']],
                              'faq': [('Qual é a qualidade do MP3?',
                                       '192 kbps, a partir da faixa de som pública do vídeo.'),
                                      ('Posso converter um vídeo privado do Facebook?',
                                       'Não. Não há modo de vídeo privado nem login no Facebook.'),
                                      ('E as publicações de fotos?',
                                       'O modo MP3 ignora imagens. Use Automático na página de fotos do Facebook.'),
                                      ('Posso misturar Facebook e YouTube em um ZIP de MP3?',
                                       'Sim. Cole os dois e escolha Áudio (MP3).')]},
        '/facebook-photo-downloader/': {'title': 'Baixar fotos do Facebook, em lote e públicas',
                                        'desc': 'Baixe publicações de fotos públicas do Facebook em lote. Cole até '
                                                '33 links e salve as imagens em um ZIP, sem login.',
                                        'h1': 'Downloader de fotos do Facebook para <span class="m">imagens '
                                              'públicas</span>',
                                        'lead': 'Cole publicações de fotos públicas do Facebook e salve as imagens '
                                                'em um ZIP, até 33 links. Você pode misturá-las com vídeos ou '
                                                'outras redes. O site não faz login.',
                                        'crumb': 'Fotos do Facebook',
                                        'tool': True,
                                        'howto': [('Copie cada publicação de foto pública',
                                                   'Abra a foto pública e copie o link (Compartilhar e Copiar '
                                                   'link, ou a barra: facebook.com).'),
                                                  ('Adicione até 33 links',
                                                   'Cole no downloader ou na página inicial. Você pode misturar '
                                                   'outras redes. Deixe Automático.'),
                                                  ('Baixe o ZIP',
                                                   'Toque em Baixar. Cada foto pública é salva como imagem em um '
                                                   'ZIP.')],
                                        'sections': [['Publicações de fotos públicas, um ZIP',
                                                      'Esta página salva publicações de fotos públicas do Facebook '
                                                      'como imagens. Deixe Automático, para que as fotos continuem '
                                                      'sendo fotos. Se um link for um vídeo, o Automático o salva '
                                                      'como MP4; o modo Áudio (MP3) ignora imagens, então não o '
                                                      'use em um lote de fotos.',
                                                      'A caixa é a mesma ferramenta em massa do <a '
                                                      'href="/facebook-downloader/">downloader do Facebook</a>. '
                                                      'Você pode misturar fotos do Facebook com Instagram, Flickr '
                                                      'ou outras redes, até 33 na página gratuita.'],
                                                     ['Como copiar o link',
                                                      'Abra a publicação pública e copie o endereço. No '
                                                      'aplicativo, use Compartilhar e Copiar link. Confira o link '
                                                      'em uma janela privada: se o Facebook pedir login, este site '
                                                      'também não consegue abri-la. Publicações só para amigos ou '
                                                      'de um grupo fechado são ignoradas.'],
                                                     ['O que esta página não faz',
                                                      'Não entra no Facebook. Não abre álbuns inteiros nem um '
                                                      'perfil a partir de um só link: copie cada publicação que '
                                                      'quiser. Não entrega uma cópia SD e uma HD de um vídeo; de '
                                                      'um vídeo público ela salva um só arquivo, o melhor, em HD '
                                                      'se existir.',
                                                      'Relacionado: <a href="/facebook-downloader/">vídeos do '
                                                      'Facebook</a>, <a href="/facebook-to-mp3/">Facebook para '
                                                      'MP3</a>, <a href="/how-to/facebook/">guia em massa do '
                                                      'Facebook</a>.']],
                                        'faq': [('Preciso de uma conta do Facebook?',
                                                 'Não. Só são salvas as fotos que abrem sem login.'),
                                                ('Posso baixar um álbum inteiro com um link?',
                                                 'Não. Adicione o link de cada publicação pública, até 33 na '
                                                 'página gratuita.'),
                                                ('Posso misturar vídeos ou Instagram no mesmo ZIP?',
                                                 'Sim. Deixe Automático para que as fotos continuem imagens e os '
                                                 'vídeos, MP4.'),
                                                ('Por que uma foto foi ignorada?',
                                                 'Pode ser só para amigos, de um grupo fechado ou exigir login. '
                                                 'Leia essa linha e o failures.txt.')]},
        '/reddit-image-downloader/': {'title': 'Baixar imagens do Reddit e de galerias',
                                      'desc': 'Baixe imagens públicas do Reddit e slides de galerias em lote. Cole '
                                              'até 33 links de publicações e salve as fotos em um ZIP.',
                                      'h1': 'Downloader de imagens do Reddit para <span class="m">publicações e '
                                            'galerias</span>',
                                      'lead': 'Salve imagens públicas do Reddit e cada item de uma galeria em um '
                                              'ZIP, até 33 links, sem login. Publicações só de texto não têm '
                                              'arquivo. Você pode misturar YouTube ou Imgur na mesma lista.',
                                      'crumb': 'Imagens do Reddit',
                                      'tool': True,
                                      'howto': [('Copie cada publicação pública',
                                                 'Abra a publicação e copie o endereço de reddit.com (ou o link '
                                                 'curto que o Reddit mostrar).'),
                                                ('Cole até 33 links',
                                                 'Você pode misturar galerias, fotos avulsas e outras redes. Deixe '
                                                 'Automático.'),
                                                ('Baixe o ZIP',
                                                 'Cada imagem pública e cada slide de galeria é salvo como um '
                                                 'arquivo próprio.')],
                                      'sections': [['Imagens e galerias, não publicações de texto',
                                                    'Esta página salva as imagens de publicações públicas do '
                                                    'Reddit. Uma galeria é salva como um arquivo por item, em '
                                                    'ordem, se você deixar Automático. Uma publicação só de texto '
                                                    'não gera arquivo e essa linha vai para o failures.txt; o '
                                                    'restante do lote continua.',
                                                    'A caixa é a mesma ferramenta do <a '
                                                    'href="/reddit-downloader/">downloader do Reddit</a>. Você '
                                                    'pode misturar imagens do Reddit com Imgur, Flickr ou vídeos '
                                                    'do YouTube, até 33 na página gratuita. Não é preciso ter uma '
                                                    'conta do Reddit.'],
                                                   ['O que esta página não faz',
                                                    'Não entra no Reddit. Não percorre um subreddit inteiro nem '
                                                    'salva os comentários. Se uma publicação for privada, tiver '
                                                    'sido apagada ou o Reddit pedir login, essa linha mostra o '
                                                    'motivo.',
                                                    'Relacionado: <a href="/reddit-downloader/">vídeos do '
                                                    'Reddit</a>, <a href="/how-to/reddit/">guia em massa do '
                                                    'Reddit</a>, <a href="/troubleshooting/">erros de '
                                                    'download</a>.']],
                                      'faq': [('Preciso de uma conta do Reddit?',
                                               'Não. Só são salvas as publicações que abrem sem login.'),
                                              ('E uma galeria?',
                                               'Cada imagem ou vídeo da galeria pública é salvo como um arquivo '
                                               'próprio, em ordem.'),
                                              ('E se a publicação for só texto?',
                                               'Não há arquivo para salvar. Essa linha vai para o failures.txt; o '
                                               'restante termina.'),
                                              ('Posso misturar Imgur ou YouTube?',
                                               'Sim. Deixe Automático para que cada tipo de arquivo se preserve '
                                               'bem, em um ZIP.')]},
        '/pinterest-video-downloader/': {'title': 'Baixar vídeos do Pinterest: pins de vídeo',
                                         'desc': 'Baixe pins de vídeo públicos do Pinterest em lote. Cole até 33 '
                                                 'links de pins e salve os vídeos como MP4 em um ZIP.',
                                         'h1': 'Downloader de vídeos do Pinterest para <span class="m">pins de '
                                               'vídeo públicos</span>',
                                         'lead': 'Cole pins de vídeo públicos do Pinterest e salve-os como MP4 em '
                                                 'um ZIP, até 33 links. Um link de pasta ou de perfil não baixa '
                                                 'todos os pins. Você pode misturar YouTube ou outras redes.',
                                         'crumb': 'Vídeos do Pinterest',
                                         'tool': True,
                                         'howto': [('Copie o link de cada pin de vídeo',
                                                    'Abra o pin público e copie o endereço dele, não o da pasta '
                                                    'nem o do perfil.'),
                                                   ('Adicione até 33 links',
                                                    'Cole no downloader. Você pode misturar outras redes. Deixe '
                                                    'Automático ou Vídeo (MP4).'),
                                                   ('Baixe o ZIP',
                                                    'Cada pin de vídeo público é salvo como MP4 em um único ZIP.')],
                                         'sections': [['Pins de vídeo, não uma pasta inteira',
                                                       'Esta página salva pins de vídeo públicos como MP4. Deixe '
                                                       'Automático ou escolha Vídeo (MP4). Se escolher Áudio '
                                                       '(MP3), só o som é salvo a 192 kbps. Uma pasta, um perfil '
                                                       'ou uma busca não é percorrida: copie cada pin que quiser, '
                                                       'até 33 na página gratuita.',
                                                       'A caixa é a mesma ferramenta do <a '
                                                       'href="/pinterest-downloader/">downloader do Pinterest</a>. '
                                                       'Você pode misturar pins de vídeo com pins de foto, Flickr '
                                                       'ou YouTube no mesmo ZIP.'],
                                                      ['O que esta página não faz',
                                                       'Não entra no Pinterest. Se o Pinterest pedir login para '
                                                       'ver o pin, este site também não o abre. “Público” não é '
                                                       'permissão para republicar. Baixe só o que você tem o '
                                                       'direito de guardar.',
                                                       'Relacionado: <a href="/pinterest-downloader/">downloader '
                                                       'do Pinterest</a>, <a href="/how-to/pinterest/">guia em '
                                                       'massa do Pinterest</a>, <a href="/terms/">termos</a>.']],
                                         'faq': [('Posso baixar uma pasta inteira com um link?',
                                                  'Não. Adicione o link de cada pin público, até 33 na página '
                                                  'gratuita.'),
                                                 ('Pins de foto também valem?',
                                                  'Sim, se você deixar Automático. Esta página é pensada para pins '
                                                  'de vídeo; as fotos são salvas como imagens.'),
                                                 ('Posso salvar só o som de um pin de vídeo?',
                                                  'Sim. Escolha Áudio (MP3); o som é salvo a 192 kbps.'),
                                                 ('Por que um pin foi ignorado?',
                                                  'Pode ser privado, ter sido apagado ou ser um link de pasta. '
                                                  'Leia essa linha e o failures.txt.')]},
        '/twitter-photo-downloader/': {'title': 'Baixar fotos do X (Twitter) de posts públicos',
                                       'desc': 'Baixe imagens de posts públicos do X (Twitter) em lote. Cole até '
                                               '33 links e salve as fotos em um ZIP.',
                                       'h1': 'Downloader de fotos do X para <span class="m">posts públicos</span>',
                                       'lead': 'Salve as imagens de posts públicos do X (Twitter) em um ZIP, até '
                                               '33 links. Se um post tiver várias imagens, cada uma é salva como '
                                               'um arquivo próprio. Valem x.com e twitter.com. O site não faz '
                                               'login.',
                                       'crumb': 'Fotos do X',
                                       'tool': True,
                                       'howto': [('Copie cada post público',
                                                  'No aplicativo, toque em Compartilhar e depois em Copiar link, '
                                                  'ou copie o endereço de x.com ou twitter.com.'),
                                                 ('Cole até 33 links',
                                                  'Você pode misturar fotos, vídeos e outras redes. Deixe '
                                                  'Automático.'),
                                                 ('Baixe o ZIP',
                                                  'Cada imagem pública é salva como um arquivo próprio em um único '
                                                  'ZIP.')],
                                       'sections': [['Imagens de posts públicos',
                                                     'Esta página salva as imagens de posts públicos do X. Se um '
                                                     'post tiver várias fotos, cada uma vira um arquivo, em ordem, '
                                                     'se você deixar Automático. Um vídeo no mesmo post é salvo '
                                                     'como MP4. O modo Áudio (MP3) ignora imagens estáticas.',
                                                     'A caixa é a mesma ferramenta do <a '
                                                     'href="/twitter-downloader/">downloader do X</a>. Valem '
                                                     'endereços de x.com e de twitter.com. Você pode misturar '
                                                     'posts do X com Instagram ou Reddit, até 33 na página '
                                                     'gratuita. Um fio ou um perfil não é percorrido por completo: '
                                                     'copie cada post que quiser.'],
                                                    ['O que esta página não faz',
                                                     'Não faz login. Não abre contas protegidas. Não baixa um '
                                                     'perfil nem um fio inteiro a partir de um só link. Se um '
                                                     'navegador sem conta não abre o post, este downloader também '
                                                     'não consegue.',
                                                     'Relacionado: <a href="/twitter-downloader/">vídeos do X</a>, '
                                                     '<a href="/how-to/x/">guia em massa do X</a>, <a '
                                                     'href="/troubleshooting/">erros de download</a>.']],
                                       'faq': [('Links de x.com e de twitter.com valem?',
                                                'Sim. Os dois apontam para o mesmo post público e são aceitos.'),
                                               ('E se um post tiver várias imagens?',
                                                'Cada imagem pública é salva como um arquivo próprio no ZIP.'),
                                               ('Posso baixar de uma conta protegida?',
                                                'Não. O site não faz login, então só são salvos os posts que abrem '
                                                'sem conta.'),
                                               ('Posso misturar Instagram ou Reddit?',
                                                'Sim. Deixe Automático para que as fotos continuem imagens, em um '
                                                'ZIP.')]},
        '/tiktok-photo-downloader/': {'title': 'Baixar fotos do TikTok: apresentações públicas',
                                      'desc': 'Baixe apresentações de fotos públicas do TikTok em lote. Cole até '
                                              '33 links e salve cada imagem em um ZIP.',
                                      'h1': 'Downloader de fotos do TikTok para <span class="m">apresentações '
                                            'públicas</span>',
                                      'lead': 'Salve cada imagem de uma publicação de fotos pública do TikTok. '
                                              'Cole até 33 links e receba os slides em um ZIP, sozinhos ou '
                                              'misturados com vídeos.',
                                      'crumb': 'Fotos do TikTok',
                                      'tool': True,
                                      'howto': [('Copie cada publicação de fotos',
                                                 'Toque em Compartilhar e depois em Copiar link. Links curtos '
                                                 'vm.tiktok.com também valem.'),
                                                ('Cole até 33 links',
                                                 'Publicações de fotos podem dividir o lote com vídeos do TikTok '
                                                 'ou outras redes.'),
                                                ('Baixe o ZIP',
                                                 'Deixe Automático para que cada slide público seja mantido como '
                                                 'imagem.')],
                                      'sections': [['Publicações de fotos, slide a slide',
                                                    'Algumas publicações públicas do TikTok são apresentações de '
                                                    'fotos, não vídeos. Esta página salva cada imagem como um '
                                                    'arquivo próprio, na ordem da apresentação, quando o TikTok '
                                                    'mostra a publicação sem login. Deixe Automático. Áudio (MP3) '
                                                    'ignora imagens estáticas, então não é o formato certo para '
                                                    'uma publicação de fotos.',
                                                    'A caixa é a mesma ferramenta em massa do <a '
                                                    'href="/tiktok-downloader/">downloader do TikTok</a>. Você '
                                                    'pode misturar publicações de fotos com vídeos comuns do '
                                                    'TikTok, ou com Instagram e YouTube, até 33 na página '
                                                    'gratuita. Links curtos vm.tiktok.com funcionam como os '
                                                    'endereços completos.'],
                                                   ['O que esta página não faz',
                                                    'Não entra no TikTok. Publicações privadas e apagadas são '
                                                    'ignoradas. Não baixa um perfil inteiro. Se o TikTok esconder '
                                                    'uma apresentação até você entrar, essa linha mostra o motivo '
                                                    'e vai para o failures.txt; as outras terminam.',
                                                    'Relacionado: <a href="/tiktok-downloader/">vídeos do '
                                                    'TikTok</a>, <a href="/tiktok-to-mp3/">TikTok para MP3</a>, <a '
                                                    'href="/how-to/tiktok/">guia em massa do TikTok</a>.']],
                                      'faq': [('Os slides são salvos em separado?',
                                               'Sim. Cada slide público vira o seu próprio arquivo, em ordem.'),
                                              ('Posso misturar publicações de fotos com vídeos do TikTok?',
                                               'Sim. Deixe Automático para que as imagens continuem fotos e os '
                                               'vídeos, MP4.'),
                                              ('Links curtos vm.tiktok.com valem?',
                                               'Sim. São aceitos tanto os links curtos quanto os completos.'),
                                              ('Posso usar Áudio (MP3) em uma publicação de fotos?',
                                               'Não. O modo MP3 ignora imagens estáticas. Use Automático para '
                                               'apresentações de fotos.')]}},
 'fr': {'/instagram-reels-downloader/': {'title': 'Télécharger des Reels Instagram en lot',
                                         'desc': 'Téléchargez des Reels Instagram publics en lot. Collez jusqu’à '
                                                 '33 liens et enregistrez chaque Reel en MP4 dans un ZIP, sans '
                                                 'connexion.',
                                         'h1': 'Téléchargeur de Reels Instagram pour <span class="m">plusieurs '
                                               'Reels à la fois</span>',
                                         'lead': 'Enregistrez des Reels Instagram publics par dizaines. Collez les '
                                                 'liens, appuyez sur Télécharger et obtenez chaque Reel en MP4 '
                                                 'dans un ZIP.',
                                         'crumb': 'Reels Instagram',
                                         'howto': [('Copiez le lien du Reel',
                                                    'Dans Instagram, ouvrez le Reel, touchez l’avion ou les trois '
                                                    'points, puis Copier le lien.'),
                                                   ('Ajoutez jusqu’à 33 liens',
                                                    'Vous pouvez mélanger Reels, photos, carrousels ou d’autres '
                                                    'réseaux. Laissez Auto ou Vidéo (MP4).'),
                                                   ('Téléchargez le ZIP',
                                                    'Chaque Reel public est enregistré en MP4, jusqu’à 720p sur la '
                                                    'page gratuite.')],
                                         'sections': [['Ce que vous obtenez',
                                                       'Chaque Reel est enregistré en MP4, nommé d’après le compte '
                                                       'et la légende, jusqu’à 720p sur la page gratuite. Premium '
                                                       'permet 1080p. Pour le son seulement, choisissez Audio '
                                                       '(MP3) à 192 kbps.',
                                                       'Les liens vers des publications normales fonctionnent '
                                                       'aussi : une vidéo est enregistrée comme vidéo, une photo '
                                                       'comme image, un carrousel diapositive par diapositive. '
                                                       'Pour les photos, voir le <a '
                                                       'href="/instagram-photo-downloader/">téléchargeur de '
                                                       'photos</a>.'],
                                                      ['Ce que cette page ne fait pas',
                                                       'Elle ne se connecte pas à Instagram. Elle ne télécharge '
                                                       'pas les Stories ni les Highlights. Si Instagram n’affiche '
                                                       'un Reel qu’après une connexion, cette ligne indique la '
                                                       'raison et va dans failures.txt ; le reste du lot continue.',
                                                       'Voir aussi : <a href="/instagram-downloader/">téléchargeur '
                                                       'Instagram</a>, <a href="/instagram-to-mp3/">Instagram vers '
                                                       'MP3</a>, <a href="/how-to/instagram/">guide en lot</a>.']],
                                         'faq': [('Combien de Reels puis-je télécharger à la fois ?',
                                                  'Jusqu’à 33 sur cette page, dans un ZIP.'),
                                                 ('Sont-ils enregistrés en pleine qualité ?',
                                                  'Jusqu’à 720p en MP4 sur la page gratuite. Premium sur ce site '
                                                  'permet jusqu’à 1080p.'),
                                                 ('Faut-il un compte Instagram ?',
                                                  'Non. Seuls les Reels publics sont téléchargés, sans connexion.'),
                                                 ('Puis-je n’enregistrer que le son d’un Reel ?',
                                                  'Oui. Choisissez Audio (MP3) comme format.')],
                                         'tool': True},
        '/instagram-photo-downloader/': {'title': 'Télécharger des photos Instagram, carrousels inclus',
                                         'desc': 'Téléchargez des photos Instagram publiques et chaque diapositive '
                                                 'd’un carrousel en pleine taille. Jusqu’à 33 liens et un ZIP.',
                                         'h1': 'Téléchargeur de photos Instagram, <span class="m">carrousels '
                                               'inclus</span>',
                                         'lead': 'Enregistrez les photos des publications Instagram publiques en '
                                                 'pleine taille : une image seule ou chaque diapositive d’un '
                                                 'carrousel, pour plusieurs publications à la fois.',
                                         'crumb': 'Photos Instagram',
                                         'howto': [('Copiez le lien de la publication',
                                                    'Dans Instagram, ouvrez la publication, touchez l’avion ou les '
                                                    'trois points, puis Copier le lien.'),
                                                   ('Ajoutez jusqu’à 33 liens',
                                                    'Vous pouvez mélanger photos, Reels ou d’autres réseaux. '
                                                    'Laissez Auto ; le mode MP3 ignore les photos.'),
                                                   ('Téléchargez le ZIP',
                                                    'Chaque photo est enregistrée dans la plus grande taille '
                                                    'qu’Instagram propose. Un carrousel donne un fichier par '
                                                    'diapositive.')],
                                         'sections': [['Ce que vous obtenez',
                                                       'Chaque photo est enregistrée dans la plus grande taille '
                                                       'qu’Instagram propose pour cette publication. Un carrousel '
                                                       'à plusieurs diapositives donne un fichier par diapositive, '
                                                       'numéroté dans l’ordre, et les diapositives vidéo sont '
                                                       'enregistrées en MP4 à côté des photos.',
                                                       'Seules les publications publiques peuvent être '
                                                       'téléchargées. Cette page ne se connecte pas à Instagram. '
                                                       'Choisissez Audio (MP3) seulement pour le son d’une vidéo ; '
                                                       'sur un post photo, cela ignore les images.'],
                                                      ['Ce que cette page ne fait pas',
                                                       'Elle ne télécharge pas les Stories ni les Highlights. Elle '
                                                       'ne transforme pas un profil en liste de toutes les photos. '
                                                       'Si une publication est indisponible, cette ligne va dans '
                                                       'failures.txt et le reste continue.',
                                                       'Voir aussi : <a '
                                                       'href="/instagram-carousel-downloader/">carrousels</a>, <a '
                                                       'href="/instagram-reels-downloader/">Reels</a>, <a '
                                                       'href="/how-to/instagram/">guide en lot</a>.']],
                                         'faq': [('Chaque diapositive d’un carrousel est-elle téléchargée ?',
                                                  'Oui. Chaque diapositive est enregistrée comme son propre '
                                                  'fichier, numérotée dans l’ordre.'),
                                                 ('Dans quelle taille les photos sont-elles enregistrées ?',
                                                  'Dans la plus grande taille qu’Instagram met à disposition pour '
                                                  'cette publication.'),
                                                 ('Puis-je télécharger des photos d’un compte privé ?',
                                                  'Non. Uniquement les publications que n’importe qui peut voir '
                                                  'sans connexion.'),
                                                 ('Dois-je utiliser Auto ou MP3 ?',
                                                  'Auto. Le mode MP3 ignore les photos.')],
                                         'tool': True},
        '/instagram-carousel-downloader/': {'title': 'Télécharger un carrousel Instagram, chaque slide',
                                            'desc': 'Téléchargez chaque diapositive d’un carrousel Instagram '
                                                    'public, photo ou vidéo, pour plusieurs publications à la '
                                                    'fois, dans un ZIP.',
                                            'h1': 'Téléchargeur de carrousels Instagram pour <span '
                                                  'class="m">chaque diapositive</span>',
                                            'lead': 'Collez des liens de carrousels Instagram publics et '
                                                    'enregistrez chaque diapositive comme son propre fichier, '
                                                    'numérotée dans l’ordre, dans un ZIP. Mélangez-les à des Reels '
                                                    'ou à d’autres réseaux.',
                                            'crumb': 'Carrousels Instagram',
                                            'howto': [('Copiez le lien du carrousel',
                                                       'Ouvrez la publication publique, puis copiez le lien. Un '
                                                       'profil ou un hashtag ne suffisent pas.'),
                                                      ('Collez la liste',
                                                       'Ajoutez jusqu’à 33 liens, ou mélangez-les à des Reels et à '
                                                       'd’autres réseaux. Laissez Auto.'),
                                                      ('Téléchargez le ZIP',
                                                       'Chaque diapositive est enregistrée comme son propre '
                                                       'fichier, dans l’ordre, dans un ZIP.')],
                                            'sections': [['Un fichier par diapositive, dans l’ordre d’origine',
                                                          'Un carrousel public est une publication avec plus d’une '
                                                          'diapositive. Cette page les enregistre toutes : une '
                                                          'photo reste une image, une diapositive vidéo est '
                                                          'enregistrée en MP4. Les fichiers sont numérotés dans le '
                                                          'même ordre que la publication.',
                                                          'La zone du haut est le même outil de lot que le <a '
                                                          'href="/instagram-downloader/">téléchargeur '
                                                          'Instagram</a>. Auto est le bon choix, car Audio (MP3) '
                                                          'ignore les photos et ferait perdre les diapositives '
                                                          'd’image.'],
                                                         ['Ce que cette page ne fait pas',
                                                          'Elle ne se connecte pas. Elle ne télécharge pas les '
                                                          'Stories ni les Highlights. Elle ne transforme pas un '
                                                          'profil en liste de tous les carrousels : collez les '
                                                          'publications voulues. Si un carrousel est indisponible, '
                                                          'cette ligne va dans failures.txt et le reste continue.',
                                                          'Voir aussi : <a '
                                                          'href="/instagram-photo-downloader/">photos</a>, <a '
                                                          'href="/instagram-reels-downloader/">Reels</a>, <a '
                                                          'href="/instagram-to-mp3/">Instagram vers MP3</a>.']],
                                            'faq': [('Chaque diapositive devient-elle un fichier ?',
                                                     'Oui. Les photos restent des images et les diapositives vidéo '
                                                     'deviennent des MP4, numérotées dans le même ordre.'),
                                                    ('Puis-je mélanger carrousels et Reels dans un ZIP ?',
                                                     'Oui. Collez-les dans la même liste, jusqu’à 33 sur la page '
                                                     'gratuite, et laissez Auto.'),
                                                    ('Les Stories fonctionnent-elles ?',
                                                     'Non. Ce site ne télécharge pas les Stories ni les Highlights '
                                                     'Instagram.'),
                                                    ('Faut-il un compte ?',
                                                     'Non. Seuls les carrousels publics qui s’ouvrent sans '
                                                     'connexion sont enregistrés.')],
                                            'tool': True},
        '/youtube-shorts-downloader/': {'title': 'Télécharger des YouTube Shorts en lot, en vertical',
                                        'desc': 'Téléchargez beaucoup de YouTube Shorts à la fois en MP4 vertical, '
                                                'ou leur son en MP3. Jusqu’à 33 liens et un ZIP, sans compte.',
                                        'h1': 'Téléchargeur de YouTube Shorts pour <span class="m">des listes '
                                              'entières de Shorts</span>',
                                        'lead': 'Rassemblez les Shorts dont vous avez besoin, collez tous leurs '
                                                'liens et obtenez chaque Short en MP4 vertical dans un dossier, '
                                                'dans un ZIP.',
                                        'crumb': 'YouTube Shorts',
                                        'howto': [('Copiez le lien du Short',
                                                   'Dans YouTube, touchez Partager sur le Short, puis Copier le '
                                                   'lien. Les liens youtube.com/shorts/… fonctionnent.'),
                                                  ('Collez jusqu’à 33 liens',
                                                   'Vous pouvez mélanger Shorts, vidéos horizontales ou d’autres '
                                                   'réseaux. Laissez Auto ou Vidéo (MP4).'),
                                                  ('Téléchargez le ZIP',
                                                   'Chaque Short public est enregistré à la verticale, jusqu’à '
                                                   '720×1280 sur la page gratuite.')],
                                        'sections': [['Ce que vous obtenez',
                                                      'Sur cette page chaque Short est un MP4 jusqu’à 720p sur le '
                                                      'petit côté, donc un Short vertical peut faire 720×1280, ou '
                                                      'seulement le son en MP3 à 192 kbps. Pour les vidéos '
                                                      'ordinaires, utilisez le <a '
                                                      'href="/youtube-downloader/">téléchargeur YouTube</a> ou la '
                                                      'page <a href="/youtube-video-downloader/">YouTube vers '
                                                      'MP4</a>.',
                                                      'Les Shorts soumis à une restriction d’âge nécessitent une '
                                                      'connexion et ne peuvent pas être téléchargés. Si YouTube '
                                                      'demande de confirmer que vous n’êtes pas un robot, attendez '
                                                      'un peu et réessayez cette ligne.'],
                                                     ['Ce que cette page ne fait pas',
                                                      'Elle ne se connecte pas à Google. Elle ne télécharge pas '
                                                      'toute une chaîne ni toute une playlist : un lien vers un '
                                                      'Short dans une playlist n’enregistre que ce Short. Les '
                                                      'lignes en échec vont dans failures.txt.',
                                                      'Voir aussi : <a href="/youtube-to-mp3/">YouTube vers '
                                                      'MP3</a>, <a href="/how-to/youtube/">guide YouTube en '
                                                      'lot</a>, <a href="/tiktok-downloader/">TikTok</a>.']],
                                        'faq': [('Les Shorts sont-ils enregistrés à la verticale ?',
                                                 'Oui, dans le même format 9:16 que sur YouTube, jusqu’à 720×1280 '
                                                 'sur la page gratuite.'),
                                                ('Puis-je télécharger des Shorts en MP3 ?',
                                                 'Oui. Choisissez Audio (MP3) comme format, à 192 kbps.'),
                                                ('Combien de Shorts à la fois ?',
                                                 'Jusqu’à 33 sur ce site, dans un ZIP.'),
                                                ('Et les Shorts avec restriction d’âge ?',
                                                 'Ils ne peuvent pas être téléchargés. Ce site ne se connecte pas '
                                                 'à Google.')],
                                        'tool': True},
        '/youtube-video-downloader/': {'title': 'YouTube vers MP4 : enregistrer une liste de vidéos',
                                       'desc': 'YouTube vers MP4 pour beaucoup de liens à la fois. Le serveur '
                                               'joint l’image et le son en un MP4, jusqu’à 720p et environ 10 '
                                               'minutes, dans un ZIP.',
                                       'h1': 'YouTube vers MP4',
                                       'lead': 'Collez une liste de liens YouTube et enregistrez chaque vidéo '
                                               'publique en un MP4, ou en MP3. Le guide principal est le <a '
                                               'href="/youtube-downloader/">téléchargeur YouTube</a>.',
                                       'crumb': 'YouTube vers MP4',
                                       'howto': [('Copiez le lien de la vidéo',
                                                  'Dans YouTube, touchez Partager, puis Copier le lien. Les liens '
                                                  'youtu.be/… et youtube.com/watch?v=… fonctionnent.'),
                                                 ('Collez jusqu’à 33 liens',
                                                  'Vous pouvez les mélanger à des Shorts ou à d’autres réseaux. '
                                                  'Auto ou Vidéo (MP4) garde l’image.'),
                                                 ('Téléchargez le ZIP',
                                                  'Le serveur joint l’image et le son en un MP4, jusqu’à 720p sur '
                                                  'la page gratuite.')],
                                       'sections': [['Ce que vous obtenez',
                                                     'YouTube sépare souvent l’image et le son ; le serveur les '
                                                     'joint en un MP4. Sur ce site l’image la plus haute est 720p. '
                                                     'Les vidéos de plus d’environ 10 minutes sont refusées sur la '
                                                     'page gratuite ; Premium permet environ 60 minutes.',
                                                     'Un lien vers une vidéo dans une playlist n’enregistre que '
                                                     'cette vidéo, pas toute la liste. Copiez chaque vidéo voulue, '
                                                     'jusqu’à 33 sur la page gratuite.'],
                                                    ['Ce que cette page ne fait pas',
                                                     'Elle ne se connecte pas à Google. Les vidéos avec '
                                                     'restriction d’âge, réservées aux membres ou privées ne '
                                                     'peuvent pas être enregistrées. Cette page n’offre pas le 4K. '
                                                     'Pour les Shorts, voir le <a '
                                                     'href="/youtube-shorts-downloader/">téléchargeur de '
                                                     'Shorts</a>.',
                                                     'Voir aussi : <a href="/youtube-to-mp3/">YouTube vers '
                                                     'MP3</a>, <a href="/how-to/youtube/">guide en lot</a>, <a '
                                                     'href="/mp3-downloader/">MP3</a>.']],
                                       'faq': [('Puis-je télécharger YouTube en 4K ?',
                                                'Pas sur ce site. La vidéo s’arrête à 720p sur la page gratuite et '
                                                'à 1080p avec Premium.'),
                                               ('Puis-je télécharger YouTube en MP3 ?',
                                                'Oui. Choisissez Audio (MP3) ; le débit est de 192 kbps.'),
                                               ('Un lien de playlist télécharge-t-il toute la playlist ?',
                                                'Un lien vers une vidéo dans une playlist n’enregistre que cette '
                                                'vidéo.'),
                                               ('Et les vidéos avec restriction d’âge ?',
                                                'Elles ne peuvent pas être téléchargées. Ce site ne se connecte '
                                                'pas à Google.')],
                                       'tool': True},
        '/mp3-downloader/': {'title': 'Téléchargeur MP3 : le son de plusieurs vidéos',
                             'desc': 'Extrayez le MP3 de plusieurs vidéos publiques à la fois. Mélangez YouTube, '
                                     'TikTok, Instagram et plus, jusqu’à 33 liens, dans un ZIP.',
                             'h1': 'Téléchargeur MP3 pour <span class="m">plusieurs liens à la fois</span>',
                             'lead': 'Choisissez Audio (MP3) et collez une liste de vidéos publiques. Le son est '
                                     'enregistré en MP3, jusqu’à 33 liens à la fois, dans un ZIP. Vous pouvez '
                                     'mélanger YouTube, TikTok, Instagram, Facebook, X, Vimeo et Dailymotion dans '
                                     'la même liste.',
                             'crumb': 'Téléchargeur MP3',
                             'tool': True,
                             'howto': [('Copiez les liens des vidéos',
                                        'Copiez les adresses de vidéos publiques depuis YouTube, TikTok ou un '
                                        'autre réseau pris en charge.'),
                                       ('Choisissez Audio (MP3)',
                                        'Ajoutez chaque lien ou collez une liste dans un champ. Réglez le format '
                                        'sur Audio (MP3).'),
                                       ('Téléchargez un ZIP',
                                        'Appuyez sur Télécharger. Le navigateur enregistre un ZIP des MP3 qui ont '
                                        'fonctionné.')],
                             'sections': [['Audio en lot, pas une conversion à la fois',
                                           'Les sites « YouTube vers MP3 » à un seul lien vous font répéter les '
                                           'mêmes étapes pour chaque adresse. Cette page est un téléchargeur MP3 '
                                           'en lot : vous ajoutez de nombreux liens publics, appuyez une fois sur '
                                           'Télécharger et obtenez un ZIP de fichiers MP3. Un lien sans son, privé '
                                           'ou plus long que votre offre figure dans failures.txt ; le reste se '
                                           'termine.',
                                           'Le réglage de format est le même que sur la page d’accueil. Audio '
                                           '(MP3) demande au serveur de garder le son et d’écarter l’image. Cela '
                                           'fonctionne sur les vidéos publiques des réseaux ci-dessus. Cela ne '
                                           'débloque pas un audio payant, réservé aux membres ou privé. Cela ne '
                                           'télécharge pas des podcasts ni des boutiques de musique qui exigent '
                                           'une connexion.'],
                                          ['Quand utiliser Auto à la place',
                                           'Si la liste mélange des vidéos et des publications photo, laissez '
                                           'Auto. Auto enregistre les vidéos en MP4 (ou en images s’il s’agit de '
                                           'photos). Le mode MP3 ignore les images fixes, donc une photo Flickr ou '
                                           'Instagram dans un lot MP3 ne produit pas de fichier image.',
                                           'Voir aussi : <a href="/youtube-to-mp3/">YouTube vers MP3</a>, <a '
                                           'href="/tiktok-to-mp3/">TikTok vers MP3</a>, <a '
                                           'href="/limits/">limites</a>, <a href="/">téléchargeur vidéo en '
                                           'lot</a>.']],
                             'faq': [('Quels sites puis-je utiliser pour le MP3 ?',
                                      'Les vidéos publiques de YouTube, TikTok, Instagram, Facebook, X, Vimeo, '
                                      'Dailymotion et d’autres réseaux que ce téléchargeur peut lire. Mélangez-les '
                                      'dans une seule liste.'),
                                     ('Quelle est la qualité du MP3 ?',
                                      'Le serveur extrait l’audio en MP3 à 192 kbps.'),
                                     ('Puis-je convertir 33 liens YouTube à la fois ?',
                                      'Oui, sur la page gratuite. Premium permet 100 liens à la fois, dans la '
                                      'limite de 500 liens par mois civil pour un compte connecté.'),
                                     ('Pourquoi une publication photo a-t-elle été ignorée ?',
                                      'Audio (MP3) conserve le son et ignore les images fixes. Utilisez Auto si la '
                                      'liste contient des photos.')]},
        '/youtube-to-mp3/': {'title': 'YouTube vers MP3 : convertir plusieurs vidéos',
                             'desc': 'Convertissez plusieurs vidéos YouTube publiques en MP3 à la fois. Collez '
                                     'jusqu’à 33 liens, ou mélangez TikTok et d’autres, et enregistrez un ZIP.',
                             'h1': 'YouTube vers MP3 pour <span class="m">toute une liste à la fois</span>',
                             'lead': 'Collez une liste de liens YouTube ou Shorts publics, choisissez Audio (MP3) '
                                     'et enregistrez un ZIP de fichiers son. Vous pouvez aussi ajouter des vidéos '
                                     'TikTok ou Instagram publiques dans le même lot.',
                             'crumb': 'YouTube vers MP3',
                             'tool': True,
                             'howto': [('Copiez chaque lien public',
                                        'Copiez une adresse watch, youtu.be ou Shorts pour chaque vidéo publique.'),
                                       ('Choisissez Audio (MP3)',
                                        'Ajoutez jusqu’à 33 liens, ou mélangez d’autres réseaux, et réglez le '
                                        'format sur Audio (MP3).'),
                                       ('Téléchargez le ZIP',
                                        'Appuyez sur Télécharger. Le son est enregistré en MP3 à 192 kbps dans un '
                                        'seul ZIP.')],
                             'sections': [['Une liste de liens YouTube, un ZIP de MP3',
                                           'Copiez chaque lien watch ou Shorts (youtube.com/watch, youtu.be ou '
                                           'youtube.com/shorts). Appuyez sur Ajouter un lien, ou collez plusieurs '
                                           'adresses dans un champ : elles se séparent en lignes. Réglez le format '
                                           'sur Audio (MP3) et appuyez sur Télécharger. L’image est écartée ; le '
                                           'son est enregistré en MP3 à 192 kbps.',
                                           'Les vidéos réservées aux membres, les vidéos privées et les vidéos '
                                           'avec limite d’âge qui exigent une connexion Google ne peuvent pas être '
                                           'converties ici. Le site ne se connecte jamais à YouTube. Une vidéo '
                                           'plus longue que votre offre est refusée uniquement sur cette ligne.'],
                                          ['Pas seulement YouTube',
                                           'Contrairement à un convertisseur uniquement YouTube, ce téléchargeur '
                                           'peut inclure des liens TikTok, Instagram ou Vimeo dans le même lot '
                                           'MP3. C’est le principe en lot et multi-réseau : une liste, un ZIP. Si '
                                           'vous voulez aussi les images ou les MP4, utilisez le <a '
                                           'href="/youtube-downloader/">téléchargeur de vidéos YouTube</a> avec '
                                           'Auto ou Vidéo (MP4).',
                                           'Voir aussi : <a href="/mp3-downloader/">téléchargeur MP3</a>, <a '
                                           'href="/how-to/youtube/">guide YouTube en lot</a>, <a '
                                           'href="/troubleshooting/">erreurs de téléchargement</a>.']],
                             'faq': [('Quelle est la qualité du MP3 ?',
                                      '192 kbps, à partir de la piste sonore publique de la vidéo.'),
                                     ('Un lien de playlist convertit-il toutes les vidéos ?',
                                      'Non. Si le lien est une vidéo dans une playlist, seule cette vidéo est '
                                      'convertie. Copiez chaque vidéo voulue, jusqu’à 33 sur la page gratuite.'),
                                     ('Puis-je mélanger TikTok ou Instagram dans le même ZIP MP3 ?',
                                      'Oui. Collez les deux et choisissez Audio (MP3).'),
                                     ('Pourquoi une vidéo a-t-elle échoué ?',
                                      'Elle peut être privée, réservée aux membres, avec limite d’âge ou trop '
                                      'longue pour votre offre. Lisez cette ligne et failures.txt.')]},
        '/tiktok-to-mp3/': {'title': 'TikTok vers MP3 : le son de plusieurs vidéos',
                            'desc': 'Enregistrez le son de plusieurs vidéos TikTok publiques en MP3 à la fois. '
                                    'Collez jusqu’à 33 liens, ou mélangez d’autres réseaux, dans un ZIP.',
                            'h1': 'TikTok vers MP3 pour <span class="m">plusieurs vidéos à la fois</span>',
                            'lead': 'Collez des liens de vidéos TikTok publiques, choisissez Audio (MP3) et '
                                    'enregistrez le son à 192 kbps dans un ZIP. Vous pouvez mélanger YouTube ou '
                                    'd’autres réseaux dans le même lot. Ce n’est pas une page uniquement TikTok.',
                            'crumb': 'TikTok vers MP3',
                            'tool': True,
                            'howto': [('Copiez chaque vidéo publique',
                                       'Dans l’application, touchez Partager puis Copier le lien. Un lien court '
                                       'vm.tiktok.com convient aussi.'),
                                      ('Choisissez Audio (MP3)',
                                       'Collez jusqu’à 33 liens dans le téléchargeur ou sur la page d’accueil et '
                                       'réglez le format sur Audio (MP3).'),
                                      ('Téléchargez le ZIP',
                                       'Appuyez sur Télécharger et laissez l’onglet ouvert jusqu’à ce que le '
                                       'navigateur enregistre le ZIP.')],
                            'sections': [['De nombreux liens TikTok, un ZIP de MP3',
                                          'Ouvrez le convertisseur TikTok vers MP3 ou la <a href="/">page '
                                          'd’accueil</a>, collez jusqu’à 33 liens et choisissez Audio (MP3). Le '
                                          'son est enregistré à 192 kbps. Les diaporamas photo sont ignorés dans '
                                          'ce mode ; pour eux, utilisez Auto sur le <a '
                                          'href="/tiktok-photo-downloader/">téléchargeur de photos TikTok</a>.',
                                          'Une page uniquement TikTok vous ferait répéter la même étape pour '
                                          'chaque adresse. Ici, le travail c’est la liste, et une ligne en échec '
                                          'n’arrête pas le reste. Les Stories TikTok ne sont pas prises en charge, '
                                          'car le site ne se connecte pas.'],
                                         ['Mélanger les réseaux et les limites',
                                          'Vous pouvez ajouter YouTube, Instagram ou d’autres réseaux au même ZIP '
                                          'MP3. Sur la page gratuite : 33 liens et environ 10 minutes par vidéo. '
                                          'Premium (28 $ par mois ou 120 $ par an) permet 100 liens, environ 60 '
                                          'minutes et 500 liens par mois civil avec un compte connecté.',
                                          'Voir aussi : <a href="/tiktok-downloader/">téléchargeur de vidéos '
                                          'TikTok</a>, <a href="/mp3-downloader/">téléchargeur MP3</a>, <a '
                                          'href="/how-to/tiktok/">guide TikTok en lot</a>, <a '
                                          'href="/compare-downloaders/">en quoi cela diffère des outils à un seul '
                                          'lien</a>.']],
                            'faq': [('Est-ce une page uniquement TikTok ?',
                                     'Non. TikTok est l’un des douze réseaux, et vous pouvez les mélanger dans un '
                                     'même lot MP3.'),
                                    ('Quelle est la qualité du MP3 ?',
                                     '192 kbps, à partir de la piste publique de la vidéo.'),
                                    ('Puis-je mélanger des liens YouTube ?',
                                     'Oui. Collez les deux et choisissez Audio (MP3) ; vous obtenez un seul ZIP.'),
                                    ('Et un diaporama photo ?',
                                     'Le mode MP3 ignore les images fixes. Utilisez Auto sur la page des photos '
                                     'TikTok.')]},
        '/vimeo-to-mp3/': {'title': 'Vimeo vers MP3 : le son de plusieurs vidéos',
                           'desc': 'Convertissez des vidéos Vimeo publiques en MP3 à 192 kbps. Collez jusqu’à 33 '
                                   'liens et enregistrez le son dans un ZIP.',
                           'h1': 'Vimeo vers MP3 pour <span class="m">une liste de vidéos publiques</span>',
                           'lead': 'Collez des liens Vimeo publics, choisissez Audio (MP3) et enregistrez le son à '
                                   '192 kbps dans un ZIP. Les vidéos privées ou protégées par mot de passe sont '
                                   'ignorées, car le site ne se connecte pas. YouTube peut figurer dans la même '
                                   'liste.',
                           'crumb': 'Vimeo vers MP3',
                           'tool': True,
                           'howto': [('Copiez chaque lien Vimeo public',
                                      'Ouvrez la vidéo publique et copiez l’adresse vimeo.com.'),
                                     ('Choisissez Audio (MP3)',
                                      'Collez jusqu’à 33 liens et réglez le format sur Audio (MP3). Vous pouvez '
                                      'mélanger d’autres réseaux.'),
                                     ('Téléchargez le ZIP',
                                      'Appuyez sur Télécharger. Chaque vidéo publique devient un MP3 à 192 kbps.')],
                           'sections': [['Le son seulement, à partir de vidéos Vimeo publiques',
                                         'Cette page extrait la piste sonore des vidéos Vimeo publiques et '
                                         'l’enregistre en MP3 à 192 kbps. Elle n’exporte pas d’image fixe. Auto ou '
                                         'Vidéo (MP4) sur le <a href="/vimeo-downloader/">téléchargeur Vimeo</a> '
                                         'conserve l’image si vous en avez besoin.',
                                         'La zone est le même outil en lot. Vous pouvez mélanger des liens Vimeo '
                                         'avec YouTube ou d’autres réseaux dans un lot MP3, jusqu’à 33 sur la page '
                                         'gratuite. Le site ne se connecte pas à Vimeo, donc les vidéos privées ou '
                                         'protégées par mot de passe ne peuvent pas être enregistrées.'],
                                        ['Limites et erreurs',
                                         'Une vidéo plus longue que votre offre (environ 10 minutes sur la page '
                                         'gratuite, environ 60 avec Premium) est refusée uniquement sur cette '
                                         'ligne. Si Vimeo demande une connexion ou un mot de passe, cette ligne '
                                         'indique le motif et figure dans failures.txt ; le reste du lot continue. '
                                         'Conservez le ZIP ; les copies sur le serveur sont supprimées au bout '
                                         'd’environ une heure.',
                                         'Voir aussi : <a href="/vimeo-downloader/">vidéos Vimeo</a>, <a '
                                         'href="/mp3-downloader/">téléchargeur MP3</a>, <a '
                                         'href="/how-to/vimeo/">guide Vimeo en lot</a>.']],
                           'faq': [('Quelle est la qualité du MP3 ?',
                                    '192 kbps, à partir de la piste publique de la vidéo.'),
                                   ('Puis-je convertir une vidéo privée ou protégée par mot de passe ?',
                                    'Non. Il n’y a pas de mode vidéo privée ni de connexion à Vimeo.'),
                                   ('Y a-t-il un export d’image fixe ?',
                                    'Non. Cette page enregistre seulement le son en MP3. Utilisez Auto ou MP4 si '
                                    'vous voulez la vidéo.'),
                                   ('Puis-je mélanger YouTube dans le même ZIP MP3 ?',
                                    'Oui. Collez les deux et choisissez Audio (MP3).')]},
        '/instagram-to-mp3/': {'title': 'Instagram vers MP3 : le son des Reels et vidéos',
                               'desc': 'Enregistrez le son des Reels et vidéos Instagram publics en MP3 à 192 '
                                       'kbps. Collez jusqu’à 33 liens et téléchargez un ZIP.',
                               'h1': 'Instagram vers MP3 pour <span class="m">les Reels et vidéos publics</span>',
                               'lead': 'Collez des Reels ou des publications vidéo publics, choisissez Audio (MP3) '
                                       'et enregistrez le son à 192 kbps dans un ZIP. Les photos sont ignorées '
                                       'dans ce mode. Le site ne se connecte pas, donc il ne convertit ni les '
                                       'Stories ni les Stories à la une.',
                               'crumb': 'Instagram vers MP3',
                               'tool': True,
                               'howto': [('Copiez chaque Reel ou vidéo public',
                                          'Dans l’application, touchez l’avion en papier ou les trois points, puis '
                                          'Copier le lien.'),
                                         ('Choisissez Audio (MP3)',
                                          'Collez jusqu’à 33 liens et réglez le format sur Audio (MP3). Les photos '
                                          'seront ignorées.'),
                                         ('Téléchargez le ZIP',
                                          'Appuyez sur Télécharger. Chaque vidéo publique devient un MP3 à 192 '
                                          'kbps.')],
                               'sections': [['Le son des Reels et publications vidéo publics',
                                             'Audio (MP3) extrait la piste d’un Reel ou d’une vidéo publique et '
                                             'l’enregistre à 192 kbps. Il ignore les photos et les diapositives '
                                             'fixes d’un carrousel. Si la liste contient aussi des photos, '
                                             'utilisez Auto sur le <a href="/instagram-downloader/">téléchargeur '
                                             'Instagram</a> ou sur la page des <a '
                                             'href="/instagram-photo-downloader/">photos</a>.',
                                             'Vous pouvez mélanger des Reels avec des vidéos YouTube ou TikTok '
                                             'dans le même lot MP3, jusqu’à 33 sur la page gratuite. Le site ne se '
                                             'connecte pas à Instagram. Les Stories, les Stories à la une et les '
                                             'comptes privés ne sont pas convertis.'],
                                            ['Limites et erreurs',
                                             'Si Instagram limite les demandes, cette ligne indique le motif ; '
                                             'attendez quelques minutes et réessayez seulement les liens en échec. '
                                             'Une vidéo plus longue que votre offre est refusée sur cette ligne. '
                                             'Le reste du lot continue. Conservez le ZIP ; les copies sur le '
                                             'serveur sont supprimées au bout d’environ une heure.',
                                             'Voir aussi : <a href="/instagram-reels-downloader/">Reels</a>, <a '
                                             'href="/mp3-downloader/">téléchargeur MP3</a>, <a '
                                             'href="/how-to/instagram/">guide Instagram en lot</a>.']],
                               'faq': [('Quelle est la qualité du MP3 ?',
                                        '192 kbps, à partir de la piste publique du Reel ou de la vidéo.'),
                                       ('Puis-je convertir des Stories ou des Stories à la une ?',
                                        'Non. Le site ne se connecte pas à Instagram, donc elles sont ignorées.'),
                                       ('Et une photo ou un carrousel ?',
                                        'Le mode MP3 ignore les images fixes. Utilisez Auto pour enregistrer les '
                                        'diapositives.'),
                                       ('Puis-je mélanger YouTube dans le même ZIP ?',
                                        'Oui. Collez les deux et choisissez Audio (MP3).')]},
        '/facebook-to-mp3/': {'title': 'Facebook vers MP3 : le son des vidéos publiques',
                              'desc': 'Enregistrez le son des vidéos Facebook publiques en MP3 à 192 kbps. Collez '
                                      'jusqu’à 33 liens et téléchargez un ZIP. Sans connexion.',
                              'h1': 'Facebook vers MP3 pour <span class="m">les vidéos publiques</span>',
                              'lead': 'Collez des vidéos Facebook publiques, choisissez Audio (MP3) et enregistrez '
                                      'le son à 192 kbps dans un ZIP. Le site ne se connecte pas, donc les vidéos '
                                      'réservées aux amis ou d’un groupe fermé sont ignorées. Vous pouvez mélanger '
                                      'YouTube dans la même liste.',
                              'crumb': 'Facebook vers MP3',
                              'tool': True,
                              'howto': [('Copiez chaque vidéo publique',
                                         'Utilisez Partager sur une vidéo que tout le monde peut ouvrir, puis '
                                         'Copier le lien (facebook.com ou fb.watch).'),
                                        ('Choisissez Audio (MP3)',
                                         'Collez jusqu’à 33 liens, mélangés avec d’autres réseaux si vous voulez, '
                                         'et réglez MP3.'),
                                        ('Téléchargez le ZIP',
                                         'Chaque vidéo publique devient un MP3 à 192 kbps dans une seule '
                                         'archive.')],
                              'sections': [['Le son des vidéos Facebook publiques',
                                            'Audio (MP3) extrait la piste d’une vidéo Facebook publique et '
                                            'l’enregistre à 192 kbps. Il ignore les publications photo ; pour '
                                            'celles-ci, utilisez Auto sur le <a '
                                            'href="/facebook-photo-downloader/">téléchargeur de photos '
                                            'Facebook</a>.',
                                            'La zone est le même outil que le <a '
                                            'href="/facebook-downloader/">téléchargeur Facebook</a>. Vous pouvez '
                                            'mélanger des liens vidéo Facebook avec YouTube ou d’autres réseaux '
                                            'dans un lot MP3, jusqu’à 33 sur la page gratuite. Le site ne se '
                                            'connecte jamais à Facebook, donc les vidéos réservées aux amis, les '
                                            'groupes privés et les publications visibles seulement après connexion '
                                            'ne peuvent pas être enregistrés.'],
                                           ['Limites et erreurs',
                                            'Facebook refuse souvent les visites depuis une adresse de centre de '
                                            'données. Dans ce cas, la ligne indique le motif, l’adresse figure '
                                            'dans failures.txt et le reste du lot continue. La page gratuite '
                                            'limite chaque vidéo à environ 10 minutes. Premium permet environ 60 '
                                            'minutes. Conservez le ZIP ; les copies sur le serveur sont supprimées '
                                            'au bout d’environ une heure.',
                                            'Voir aussi : <a href="/facebook-downloader/">vidéos Facebook</a>, <a '
                                            'href="/facebook-photo-downloader/">photos Facebook</a>, <a '
                                            'href="/mp3-downloader/">téléchargeur MP3</a>, <a '
                                            'href="/how-to/facebook/">guide Facebook en lot</a>.']],
                              'faq': [('Quelle est la qualité du MP3 ?',
                                       '192 kbps, à partir de la piste sonore publique de la vidéo.'),
                                      ('Puis-je convertir une vidéo Facebook privée ?',
                                       'Non. Il n’y a pas de mode vidéo privée ni de connexion à Facebook.'),
                                      ('Et les publications photo ?',
                                       'Le mode MP3 ignore les images. Utilisez Auto sur la page des photos '
                                       'Facebook.'),
                                      ('Puis-je mélanger Facebook et YouTube dans un ZIP MP3 ?',
                                       'Oui. Collez les deux et choisissez Audio (MP3).')]},
        '/facebook-photo-downloader/': {'title': 'Télécharger des photos Facebook publiques en lot',
                                        'desc': 'Téléchargez des publications photo Facebook publiques en lot. '
                                                'Collez jusqu’à 33 liens et enregistrez les images dans un ZIP, '
                                                'sans connexion.',
                                        'h1': 'Téléchargeur de photos Facebook pour <span class="m">les images '
                                              'publiques</span>',
                                        'lead': 'Collez des publications photo Facebook publiques et enregistrez '
                                                'les images dans un ZIP, jusqu’à 33 liens. Vous pouvez les '
                                                'mélanger avec des vidéos ou d’autres réseaux. Le site ne se '
                                                'connecte pas.',
                                        'crumb': 'Photos Facebook',
                                        'tool': True,
                                        'howto': [('Copiez chaque publication photo publique',
                                                   'Ouvrez la photo publique et copiez le lien (Partager et Copier '
                                                   'le lien, ou la barre : facebook.com).'),
                                                  ('Ajoutez jusqu’à 33 liens',
                                                   'Collez-les dans le téléchargeur ou sur la page d’accueil. Vous '
                                                   'pouvez mélanger d’autres réseaux. Laissez Auto.'),
                                                  ('Téléchargez le ZIP',
                                                   'Appuyez sur Télécharger. Chaque photo publique est enregistrée '
                                                   'comme image dans un ZIP.')],
                                        'sections': [['Publications photo publiques, un ZIP',
                                                      'Cette page enregistre les publications photo Facebook '
                                                      'publiques comme images. Laissez Auto, pour que les photos '
                                                      'restent des photos. Si un lien est une vidéo, Auto '
                                                      'l’enregistre en MP4 ; le mode Audio (MP3) ignore les '
                                                      'images, donc ne l’utilisez pas pour un lot de photos.',
                                                      'La zone est le même outil en lot que le <a '
                                                      'href="/facebook-downloader/">téléchargeur Facebook</a>. '
                                                      'Vous pouvez mélanger des photos Facebook avec Instagram, '
                                                      'Flickr ou d’autres réseaux, jusqu’à 33 sur la page '
                                                      'gratuite.'],
                                                     ['Comment copier le lien',
                                                      'Ouvrez la publication publique et copiez l’adresse. Dans '
                                                      'l’application, utilisez Partager et Copier le lien. '
                                                      'Vérifiez le lien dans une fenêtre privée : si Facebook '
                                                      'demande une connexion, ce site ne peut pas l’ouvrir non '
                                                      'plus. Les publications réservées aux amis ou d’un groupe '
                                                      'fermé sont ignorées.'],
                                                     ['Ce que cette page ne fait pas',
                                                      'Elle ne se connecte pas à Facebook. Elle n’ouvre pas un '
                                                      'album entier ni un profil à partir d’un seul lien : copiez '
                                                      'chaque publication voulue. Elle ne fournit pas une copie SD '
                                                      'et une copie HD d’une vidéo ; pour une vidéo publique, elle '
                                                      'enregistre un seul fichier, le meilleur, en HD s’il existe.',
                                                      'Voir aussi : <a href="/facebook-downloader/">vidéos '
                                                      'Facebook</a>, <a href="/facebook-to-mp3/">Facebook vers '
                                                      'MP3</a>, <a href="/how-to/facebook/">guide Facebook en '
                                                      'lot</a>.']],
                                        'faq': [('Faut-il un compte Facebook ?',
                                                 'Non. Seules les photos qui s’ouvrent sans connexion sont '
                                                 'enregistrées.'),
                                                ('Puis-je télécharger un album entier avec un lien ?',
                                                 'Non. Ajoutez le lien de chaque publication publique, jusqu’à 33 '
                                                 'sur la page gratuite.'),
                                                ('Puis-je mélanger des vidéos ou Instagram dans le même ZIP ?',
                                                 'Oui. Laissez Auto pour que les photos restent des images et les '
                                                 'vidéos des MP4.'),
                                                ('Pourquoi une photo a-t-elle été ignorée ?',
                                                 'Elle peut être réservée aux amis, dans un groupe fermé, ou '
                                                 'exiger une connexion. Lisez cette ligne et failures.txt.')]},
        '/reddit-image-downloader/': {'title': 'Télécharger des images Reddit et des galeries',
                                      'desc': 'Téléchargez des images Reddit publiques et des diapositives de '
                                              'galerie en lot. Collez jusqu’à 33 liens et enregistrez les images '
                                              'dans un ZIP.',
                                      'h1': 'Téléchargeur d’images Reddit pour <span class="m">publications et '
                                            'galeries</span>',
                                      'lead': 'Enregistrez des images Reddit publiques et chaque élément d’une '
                                              'galerie dans un ZIP, jusqu’à 33 liens, sans connexion. Les '
                                              'publications uniquement textuelles n’ont pas de fichier. Vous '
                                              'pouvez mélanger YouTube ou Imgur dans la même liste.',
                                      'crumb': 'Images Reddit',
                                      'tool': True,
                                      'howto': [('Copiez chaque publication publique',
                                                 'Ouvrez la publication et copiez l’adresse reddit.com (ou le lien '
                                                 'court affiché par Reddit).'),
                                                ('Collez jusqu’à 33 liens',
                                                 'Vous pouvez mélanger galeries, photos isolées et d’autres '
                                                 'réseaux. Laissez Auto.'),
                                                ('Téléchargez le ZIP',
                                                 'Chaque image publique et chaque diapositive de galerie est '
                                                 'enregistrée comme fichier distinct.')],
                                      'sections': [['Images et galeries, pas les publications textuelles',
                                                    'Cette page enregistre les images des publications Reddit '
                                                    'publiques. Une galerie est enregistrée comme un fichier par '
                                                    'élément, dans l’ordre, si vous laissez Auto. Une publication '
                                                    'uniquement textuelle ne produit pas de fichier et cette ligne '
                                                    'va dans failures.txt ; le reste du lot continue.',
                                                    'La zone est le même outil que le <a '
                                                    'href="/reddit-downloader/">téléchargeur Reddit</a>. Vous '
                                                    'pouvez mélanger des images Reddit avec Imgur, Flickr ou des '
                                                    'vidéos YouTube, jusqu’à 33 sur la page gratuite. Un compte '
                                                    'Reddit n’est pas nécessaire.'],
                                                   ['Ce que cette page ne fait pas',
                                                    'Elle ne se connecte pas à Reddit. Elle ne parcourt pas tout '
                                                    'un subreddit et n’enregistre pas les commentaires. Si une '
                                                    'publication est privée, a été supprimée ou si Reddit demande '
                                                    'une connexion, cette ligne indique le motif.',
                                                    'Voir aussi : <a href="/reddit-downloader/">vidéos Reddit</a>, '
                                                    '<a href="/how-to/reddit/">guide Reddit en lot</a>, <a '
                                                    'href="/troubleshooting/">erreurs de téléchargement</a>.']],
                                      'faq': [('Faut-il un compte Reddit ?',
                                               'Non. Seules les publications qui s’ouvrent sans connexion sont '
                                               'enregistrées.'),
                                              ('Et une galerie ?',
                                               'Chaque image ou vidéo de la galerie publique est enregistrée comme '
                                               'fichier distinct, dans l’ordre.'),
                                              ('Et si la publication est uniquement textuelle ?',
                                               'Il n’y a alors pas de fichier à enregistrer. Cette ligne va dans '
                                               'failures.txt ; le reste se termine.'),
                                              ('Puis-je mélanger Imgur ou YouTube ?',
                                               'Oui. Laissez Auto pour que chaque type de fichier soit conservé '
                                               'correctement, dans un ZIP.')]},
        '/pinterest-video-downloader/': {'title': 'Télécharger des vidéos Pinterest : épingles vidéo',
                                         'desc': 'Téléchargez des épingles vidéo Pinterest publiques en lot. '
                                                 'Collez jusqu’à 33 liens d’épingles et enregistrez les vidéos en '
                                                 'MP4 dans un ZIP.',
                                         'h1': 'Téléchargeur de vidéos Pinterest pour <span class="m">les épingles '
                                               'vidéo publiques</span>',
                                         'lead': 'Collez des épingles vidéo Pinterest publiques et enregistrez-les '
                                                 'en MP4 dans un ZIP, jusqu’à 33 liens. Un lien de tableau ou de '
                                                 'profil ne télécharge pas toutes les épingles. Vous pouvez '
                                                 'mélanger YouTube ou d’autres réseaux.',
                                         'crumb': 'Vidéos Pinterest',
                                         'tool': True,
                                         'howto': [('Copiez le lien de chaque épingle vidéo',
                                                    'Ouvrez l’épingle publique et copiez son adresse, pas celle du '
                                                    'tableau ni du profil.'),
                                                   ('Ajoutez jusqu’à 33 liens',
                                                    'Collez-les dans le téléchargeur. Vous pouvez mélanger '
                                                    'd’autres réseaux. Laissez Auto ou Vidéo (MP4).'),
                                                   ('Téléchargez le ZIP',
                                                    'Chaque épingle vidéo publique est enregistrée en MP4 dans un '
                                                    'seul ZIP.')],
                                         'sections': [['Des épingles vidéo, pas tout un tableau',
                                                       'Cette page enregistre les épingles vidéo publiques en MP4. '
                                                       'Laissez Auto ou choisissez Vidéo (MP4). Si vous choisissez '
                                                       'Audio (MP3), seul le son est enregistré à 192 kbps. Un '
                                                       'tableau, un profil ou une recherche n’est pas parcouru : '
                                                       'copiez chaque épingle voulue, jusqu’à 33 sur la page '
                                                       'gratuite.',
                                                       'La zone est le même outil que le <a '
                                                       'href="/pinterest-downloader/">téléchargeur Pinterest</a>. '
                                                       'Vous pouvez mélanger des épingles vidéo avec des épingles '
                                                       'photo, Flickr ou YouTube dans le même ZIP.'],
                                                      ['Ce que cette page ne fait pas',
                                                       'Elle ne se connecte pas à Pinterest. Si Pinterest demande '
                                                       'une connexion pour voir l’épingle, ce site ne l’ouvre pas '
                                                       'non plus. « Public » n’est pas une autorisation de '
                                                       'republication. Téléchargez seulement ce que vous avez le '
                                                       'droit d’enregistrer.',
                                                       'Voir aussi : <a href="/pinterest-downloader/">téléchargeur '
                                                       'Pinterest</a>, <a href="/how-to/pinterest/">guide '
                                                       'Pinterest en lot</a>, <a href="/terms/">conditions</a>.']],
                                         'faq': [('Puis-je télécharger tout un tableau avec un lien ?',
                                                  'Non. Ajoutez le lien de chaque épingle publique, jusqu’à 33 sur '
                                                  'la page gratuite.'),
                                                 ('Les épingles photo conviennent-elles aussi ?',
                                                  'Oui, si vous laissez Auto. Cette page est conçue pour les '
                                                  'épingles vidéo ; les photos sont enregistrées comme images.'),
                                                 ('Puis-je enregistrer seulement le son d’une épingle vidéo ?',
                                                  'Oui. Choisissez Audio (MP3) ; le son est enregistré à 192 '
                                                  'kbps.'),
                                                 ('Pourquoi une épingle a-t-elle été ignorée ?',
                                                  'Elle peut être privée, avoir été supprimée, ou le lien pointait '
                                                  'vers un tableau. Lisez cette ligne et failures.txt.')]},
        '/twitter-photo-downloader/': {'title': 'Télécharger des photos X (Twitter) de posts publics',
                                       'desc': 'Téléchargez des images de posts X (Twitter) publics en lot. Collez '
                                               'jusqu’à 33 liens et enregistrez les photos dans un ZIP.',
                                       'h1': 'Téléchargeur de photos X pour <span class="m">les posts '
                                             'publics</span>',
                                       'lead': 'Enregistrez les images de posts X (Twitter) publics dans un ZIP, '
                                               'jusqu’à 33 liens. Si un post a plusieurs images, chacune est '
                                               'enregistrée comme fichier distinct. Les adresses x.com et '
                                               'twitter.com conviennent. Le site ne se connecte pas.',
                                       'crumb': 'Photos X',
                                       'tool': True,
                                       'howto': [('Copiez chaque post public',
                                                  'Dans l’application, touchez Partager puis Copier le lien, ou '
                                                  'copiez l’adresse x.com ou twitter.com.'),
                                                 ('Collez jusqu’à 33 liens',
                                                  'Vous pouvez mélanger photos, vidéos et d’autres réseaux. '
                                                  'Laissez Auto.'),
                                                 ('Téléchargez le ZIP',
                                                  'Chaque image publique est enregistrée comme fichier distinct '
                                                  'dans un seul ZIP.')],
                                       'sections': [['Images des posts publics',
                                                     'Cette page enregistre les images des posts X publics. Si un '
                                                     'post a plusieurs photos, chacune devient un fichier, dans '
                                                     'l’ordre, si vous laissez Auto. Une vidéo du même post est '
                                                     'enregistrée en MP4. Le mode Audio (MP3) ignore les images '
                                                     'fixes.',
                                                     'La zone est le même outil que le <a '
                                                     'href="/twitter-downloader/">téléchargeur X</a>. Les adresses '
                                                     'x.com et twitter.com conviennent. Vous pouvez mélanger des '
                                                     'posts X avec Instagram ou Reddit, jusqu’à 33 sur la page '
                                                     'gratuite. Un fil ou un profil n’est pas parcouru en entier : '
                                                     'copiez chaque post voulu.'],
                                                    ['Ce que cette page ne fait pas',
                                                     'Elle ne se connecte pas. Elle n’ouvre pas les comptes '
                                                     'protégés. Elle ne télécharge pas un profil ni tout un fil à '
                                                     'partir d’un seul lien. Si un navigateur sans compte n’ouvre '
                                                     'pas le post, ce téléchargeur ne le peut pas non plus.',
                                                     'Voir aussi : <a href="/twitter-downloader/">vidéos X</a>, <a '
                                                     'href="/how-to/x/">guide X en lot</a>, <a '
                                                     'href="/troubleshooting/">erreurs de téléchargement</a>.']],
                                       'faq': [('Les liens x.com et twitter.com conviennent-ils ?',
                                                'Oui. Les deux pointent vers le même post public et sont '
                                                'acceptés.'),
                                               ('Et si un post a plusieurs images ?',
                                                'Chaque image publique est enregistrée comme fichier distinct dans '
                                                'le ZIP.'),
                                               ('Puis-je télécharger un compte protégé ?',
                                                'Non. Le site ne se connecte pas, donc seuls les posts qui '
                                                's’ouvrent sans compte sont enregistrés.'),
                                               ('Puis-je mélanger Instagram ou Reddit ?',
                                                'Oui. Laissez Auto pour que les photos restent des images, dans un '
                                                'ZIP.')]},
        '/tiktok-photo-downloader/': {'title': 'Télécharger des photos TikTok : diaporamas publics',
                                      'desc': 'Téléchargez des diaporamas photo TikTok publics en lot. Collez '
                                              'jusqu’à 33 liens et enregistrez chaque image dans un ZIP.',
                                      'h1': 'Téléchargeur de photos TikTok pour <span class="m">les diaporamas '
                                            'publics</span>',
                                      'lead': 'Enregistrez chaque image d’une publication photo TikTok publique. '
                                              'Collez jusqu’à 33 liens et obtenez les diapositives dans un ZIP, '
                                              'seules ou mélangées avec des vidéos.',
                                      'crumb': 'Photos TikTok',
                                      'tool': True,
                                      'howto': [('Copiez chaque publication photo',
                                                 'Touchez Partager puis Copier le lien. Les liens courts '
                                                 'vm.tiktok.com conviennent aussi.'),
                                                ('Collez jusqu’à 33 liens',
                                                 'Les publications photo peuvent partager un lot avec des vidéos '
                                                 'TikTok ou d’autres réseaux.'),
                                                ('Téléchargez le ZIP',
                                                 'Laissez Auto pour que chaque diapositive publique soit conservée '
                                                 'comme image.')],
                                      'sections': [['Publications photo, diapositive par diapositive',
                                                    'Certaines publications TikTok publiques sont des diaporamas '
                                                    'photo, pas des vidéos. Cette page enregistre chaque image '
                                                    'comme fichier distinct, dans l’ordre du diaporama, lorsque '
                                                    'TikTok affiche la publication sans connexion. Laissez Auto. '
                                                    'Audio (MP3) ignore les images fixes, ce n’est donc pas le bon '
                                                    'format pour une publication photo.',
                                                    'La zone est le même outil en lot que le <a '
                                                    'href="/tiktok-downloader/">téléchargeur TikTok</a>. Vous '
                                                    'pouvez mélanger des publications photo avec des vidéos TikTok '
                                                    'habituelles, ou avec Instagram et YouTube, jusqu’à 33 sur la '
                                                    'page gratuite. Les liens courts vm.tiktok.com fonctionnent '
                                                    'comme les adresses complètes.'],
                                                   ['Ce que cette page ne fait pas',
                                                    'Elle ne se connecte pas à TikTok. Les publications privées et '
                                                    'supprimées sont ignorées. Elle ne télécharge pas tout un '
                                                    'profil. Si TikTok masque un diaporama jusqu’à une connexion, '
                                                    'cette ligne indique le motif et figure dans failures.txt ; '
                                                    'les autres se terminent.',
                                                    'Voir aussi : <a href="/tiktok-downloader/">vidéos TikTok</a>, '
                                                    '<a href="/tiktok-to-mp3/">TikTok vers MP3</a>, <a '
                                                    'href="/how-to/tiktok/">guide TikTok en lot</a>.']],
                                      'faq': [('Les diapositives sont-elles enregistrées séparément ?',
                                               'Oui. Chaque diapositive publique devient son propre fichier, dans '
                                               'l’ordre.'),
                                              ('Puis-je mélanger des publications photo avec des vidéos TikTok ?',
                                               'Oui. Laissez Auto pour que les images restent des photos et les '
                                               'vidéos des MP4.'),
                                              ('Les liens courts vm.tiktok.com conviennent-ils ?',
                                               'Oui. Les liens courts et les liens complets sont tous les deux '
                                               'acceptés.'),
                                              ('Puis-je utiliser Audio (MP3) sur une publication photo ?',
                                               'Non. Le mode MP3 ignore les images fixes. Utilisez Auto pour les '
                                               'diaporamas photo.')]}},
 'de': {'/instagram-reels-downloader/': {'title': 'Instagram-Reels herunterladen: viele auf einmal',
                                         'desc': 'Laden Sie öffentliche Instagram-Reels gesammelt herunter. Bis zu '
                                                 '33 Links, jedes Reel als MP4 in einer ZIP-Datei, ohne Anmeldung.',
                                         'h1': 'Instagram-Reels-Downloader für <span class="m">viele Reels auf '
                                               'einmal</span>',
                                         'lead': 'Speichern Sie öffentliche Instagram-Reels dutzendweise. Fügen '
                                                 'Sie die Links ein, drücken Sie Download und erhalten Sie jedes '
                                                 'Reel als MP4 in einer ZIP-Datei.',
                                         'crumb': 'Instagram Reels',
                                         'howto': [('Kopieren Sie den Reel-Link',
                                                    'Öffnen Sie in Instagram das Reel, tippen Sie auf das Flugzeug '
                                                    'oder die drei Punkte und wählen Sie Link kopieren.'),
                                                   ('Fügen Sie bis zu 33 Links hinzu',
                                                    'Sie können Reels mit Fotos, Karussells oder anderen Netzen '
                                                    'mischen. Lassen Sie Auto oder Video (MP4) an.'),
                                                   ('Laden Sie die ZIP-Datei herunter',
                                                    'Jedes öffentliche Reel wird als MP4 gespeichert, bis 720p auf '
                                                    'der kostenlosen Seite.')],
                                         'sections': [['Was Sie erhalten',
                                                       'Jedes Reel wird als MP4 gespeichert, benannt nach Konto '
                                                       'und Beschreibung, bis 720p auf der kostenlosen Seite. '
                                                       'Premium erlaubt 1080p. Für nur den Ton wählen Sie Audio '
                                                       '(MP3) mit 192 kbps.',
                                                       'Links zu normalen Beiträgen funktionieren auch: ein Video '
                                                       'wird als Video gespeichert, ein Foto als Bild, ein '
                                                       'Karussell Folie für Folie. Für Fotos siehe den <a '
                                                       'href="/instagram-photo-downloader/">Foto-Downloader</a>.'],
                                                      ['Was diese Seite nicht tut',
                                                       'Sie meldet sich nicht bei Instagram an. Sie lädt keine '
                                                       'Stories und keine Highlights herunter. Wenn Instagram ein '
                                                       'Reel nur nach der Anmeldung zeigt, steht der Grund in '
                                                       'dieser Zeile und in failures.txt; der Rest des Stapels '
                                                       'läuft weiter.',
                                                       'Siehe auch: <a '
                                                       'href="/instagram-downloader/">Instagram-Downloader</a>, <a '
                                                       'href="/instagram-to-mp3/">Instagram zu MP3</a>, <a '
                                                       'href="/how-to/instagram/">Sammelanleitung</a>.']],
                                         'faq': [('Wie viele Reels kann ich auf einmal herunterladen?',
                                                  'Bis zu 33 auf dieser Seite, in einer ZIP-Datei.'),
                                                 ('Werden sie in voller Qualität gespeichert?',
                                                  'Bis 720p als MP4 auf der kostenlosen Seite. Premium auf dieser '
                                                  'Website erlaubt bis 1080p.'),
                                                 ('Brauche ich ein Instagram-Konto?',
                                                  'Nein. Es werden nur öffentliche Reels heruntergeladen, ohne '
                                                  'Anmeldung.'),
                                                 ('Kann ich nur den Ton eines Reels speichern?',
                                                  'Ja. Wählen Sie Audio (MP3) als Format.')],
                                         'tool': True},
        '/instagram-photo-downloader/': {'title': 'Instagram-Fotos laden, inklusive Karussells',
                                         'desc': 'Laden Sie öffentliche Instagram-Fotos und jede Karussell-Folie '
                                                 'in voller Größe herunter. Bis zu 33 Links, eine ZIP-Datei.',
                                         'h1': 'Instagram-Foto-Downloader, <span class="m">inklusive '
                                               'Karussells</span>',
                                         'lead': 'Speichern Sie die Fotos öffentlicher Instagram-Beiträge in '
                                                 'voller Größe: ein einzelnes Bild oder jede Folie eines '
                                                 'Karussells, von vielen Beiträgen auf einmal.',
                                         'crumb': 'Instagram-Fotos',
                                         'howto': [('Kopieren Sie den Beitragslink',
                                                    'Öffnen Sie in Instagram den Beitrag, tippen Sie auf das '
                                                    'Flugzeug oder die drei Punkte und wählen Sie Link kopieren.'),
                                                   ('Fügen Sie bis zu 33 Links hinzu',
                                                    'Sie können Fotos mit Reels oder anderen Netzen mischen. '
                                                    'Lassen Sie Auto an; der MP3-Modus überspringt Fotos.'),
                                                   ('Laden Sie die ZIP-Datei herunter',
                                                    'Jedes Foto wird in der größten Größe gespeichert, die '
                                                    'Instagram anbietet. Ein Karussell ergibt eine Datei pro '
                                                    'Folie.')],
                                         'sections': [['Was Sie erhalten',
                                                       'Jedes Foto wird in der größten Größe gespeichert, die '
                                                       'Instagram für diesen Beitrag anbietet. Ein Karussell mit '
                                                       'mehreren Folien ergibt eine Datei pro Folie, der Reihe '
                                                       'nach nummeriert, und Video-Folien werden als MP4 neben den '
                                                       'Fotos gespeichert.',
                                                       'Nur öffentliche Beiträge können heruntergeladen werden. '
                                                       'Diese Seite meldet sich nicht bei Instagram an. Wählen Sie '
                                                       'Audio (MP3) nur für den Ton eines Videos; bei einem '
                                                       'Foto-Beitrag überspringt das die Bilder.'],
                                                      ['Was diese Seite nicht tut',
                                                       'Sie lädt keine Stories und keine Highlights herunter. Sie '
                                                       'macht aus einem Profil keine Liste aller Fotos. Wenn ein '
                                                       'Beitrag nicht verfügbar ist, steht die Zeile in '
                                                       'failures.txt und der Rest läuft weiter.',
                                                       'Siehe auch: <a '
                                                       'href="/instagram-carousel-downloader/">Karussells</a>, <a '
                                                       'href="/instagram-reels-downloader/">Reels</a>, <a '
                                                       'href="/how-to/instagram/">Sammelanleitung</a>.']],
                                         'faq': [('Wird jede Karussell-Folie heruntergeladen?',
                                                  'Ja. Jede Folie wird als eigene Datei gespeichert, der Reihe '
                                                  'nach nummeriert.'),
                                                 ('In welcher Größe werden die Fotos gespeichert?',
                                                  'In der größten Größe, die Instagram für diesen Beitrag '
                                                  'bereitstellt.'),
                                                 ('Kann ich Fotos eines privaten Kontos herunterladen?',
                                                  'Nein. Nur Beiträge, die ohne Anmeldung zu sehen sind.'),
                                                 ('Soll ich Auto oder MP3 verwenden?',
                                                  'Auto. Der MP3-Modus überspringt Fotos.')],
                                         'tool': True},
        '/instagram-carousel-downloader/': {'title': 'Instagram-Karussells: jede Folie in einer ZIP',
                                            'desc': 'Laden Sie jede Folie eines öffentlichen Instagram-Karussells '
                                                    'herunter, Foto oder Video, von vielen Beiträgen, in einer '
                                                    'ZIP-Datei.',
                                            'h1': 'Instagram-Karussell-Downloader für <span class="m">jede '
                                                  'Folie</span>',
                                            'lead': 'Fügen Sie Links zu öffentlichen Instagram-Karussells ein und '
                                                    'speichern Sie jede Folie als eigene Datei, der Reihe nach '
                                                    'nummeriert, in einer ZIP-Datei. Mischen Sie sie mit Reels '
                                                    'oder anderen Netzen.',
                                            'crumb': 'Instagram-Karussells',
                                            'howto': [('Kopieren Sie den Karussell-Link',
                                                       'Öffnen Sie den öffentlichen Beitrag und kopieren Sie den '
                                                       'Link. Ein Profil oder ein Hashtag reicht nicht.'),
                                                      ('Fügen Sie die Liste ein',
                                                       'Fügen Sie bis zu 33 Links hinzu oder mischen Sie sie mit '
                                                       'Reels und anderen Netzen. Lassen Sie Auto an.'),
                                                      ('Laden Sie die ZIP-Datei herunter',
                                                       'Jede Folie wird als eigene Datei gespeichert, in der '
                                                       'Reihenfolge, in einer ZIP-Datei.')],
                                            'sections': [['Eine Datei pro Folie, in der Originalreihenfolge',
                                                          'Ein öffentliches Karussell ist ein Beitrag mit mehr als '
                                                          'einer Folie. Diese Seite speichert jede: ein Foto '
                                                          'bleibt ein Bild, eine Video-Folie wird als MP4 '
                                                          'gespeichert. Die Dateien werden in derselben '
                                                          'Reihenfolge wie im Beitrag nummeriert.',
                                                          'Das Feld oben ist dasselbe Sammel-Tool wie der <a '
                                                          'href="/instagram-downloader/">Instagram-Downloader</a>. '
                                                          'Auto ist die richtige Wahl, weil Audio (MP3) Fotos '
                                                          'überspringt und Bildfolien verloren gehen würden.'],
                                                         ['Was diese Seite nicht tut',
                                                          'Sie meldet sich nicht an. Sie lädt keine Stories und '
                                                          'keine Highlights herunter. Sie macht aus einem Profil '
                                                          'keine Liste aller Karussells: Fügen Sie die gewünschten '
                                                          'Beiträge ein. Wenn ein Karussell nicht verfügbar ist, '
                                                          'steht die Zeile in failures.txt und der Rest läuft '
                                                          'weiter.',
                                                          'Siehe auch: <a '
                                                          'href="/instagram-photo-downloader/">Fotos</a>, <a '
                                                          'href="/instagram-reels-downloader/">Reels</a>, <a '
                                                          'href="/instagram-to-mp3/">Instagram zu MP3</a>.']],
                                            'faq': [('Wird jede Folie zur eigenen Datei?',
                                                     'Ja. Fotos bleiben Bilder und Video-Folien werden zu MP4, in '
                                                     'derselben Reihenfolge nummeriert.'),
                                                    ('Kann ich Karussells mit Reels in einer ZIP-Datei mischen?',
                                                     'Ja. Fügen Sie beide in dieselbe Liste ein, bis zu 33 auf der '
                                                     'kostenlosen Seite, und lassen Sie Auto an.'),
                                                    ('Funktionieren Stories?',
                                                     'Nein. Diese Website lädt keine Instagram-Stories und keine '
                                                     'Highlights herunter.'),
                                                    ('Brauche ich ein Konto?',
                                                     'Nein. Es werden nur öffentliche Karussells gespeichert, die '
                                                     'ohne Anmeldung zu öffnen sind.')],
                                            'tool': True},
        '/youtube-shorts-downloader/': {'title': 'YouTube Shorts gesammelt laden, im Hochformat',
                                        'desc': 'Laden Sie viele YouTube Shorts auf einmal als vertikale '
                                                'MP4-Dateien oder deren Ton als MP3. Bis zu 33 Links, eine '
                                                'ZIP-Datei, ohne Konto.',
                                        'h1': 'YouTube-Shorts-Downloader für <span class="m">ganze Listen von '
                                              'Shorts</span>',
                                        'lead': 'Sammeln Sie die Shorts, die Sie brauchen, fügen Sie alle Links '
                                                'ein und erhalten Sie jedes Short als vertikale MP4-Datei in einem '
                                                'Ordner, in einer ZIP-Datei.',
                                        'crumb': 'YouTube Shorts',
                                        'howto': [('Kopieren Sie den Short-Link',
                                                   'Tippen Sie in YouTube unter dem Short auf Teilen und dann auf '
                                                   'Link kopieren. Links wie youtube.com/shorts/… funktionieren.'),
                                                  ('Fügen Sie bis zu 33 Links ein',
                                                   'Sie können Shorts mit Querformat-Videos oder anderen Netzen '
                                                   'mischen. Lassen Sie Auto oder Video (MP4) an.'),
                                                  ('Laden Sie die ZIP-Datei herunter',
                                                   'Jedes öffentliche Short wird im Hochformat gespeichert, bis '
                                                   '720×1280 auf der kostenlosen Seite.')],
                                        'sections': [['Was Sie erhalten',
                                                      'Auf dieser Seite ist jedes Short ein MP4 bis 720p auf der '
                                                      'kurzen Seite, also kann ein vertikales Short 720×1280 '
                                                      'haben, oder nur der Ton als MP3 mit 192 kbps. Für '
                                                      'gewöhnliche Videos nutzen Sie den <a '
                                                      'href="/youtube-downloader/">YouTube-Downloader</a> oder die '
                                                      'Seite <a href="/youtube-video-downloader/">YouTube zu '
                                                      'MP4</a>.',
                                                      'Altersbeschränkte Shorts brauchen eine Anmeldung und können '
                                                      'nicht heruntergeladen werden. Wenn YouTube bestätigt haben '
                                                      'möchte, dass Sie kein Roboter sind, warten Sie etwas und '
                                                      'versuchen Sie diese Zeile erneut.'],
                                                     ['Was diese Seite nicht tut',
                                                      'Sie meldet sich nicht bei Google an. Sie lädt nicht einen '
                                                      'ganzen Kanal oder eine ganze Playlist herunter: ein Link zu '
                                                      'einem Short in einer Playlist speichert nur dieses Short. '
                                                      'Fehlgeschlagene Zeilen stehen in failures.txt.',
                                                      'Siehe auch: <a href="/youtube-to-mp3/">YouTube zu MP3</a>, '
                                                      '<a href="/how-to/youtube/">YouTube-Sammelanleitung</a>, <a '
                                                      'href="/tiktok-downloader/">TikTok</a>.']],
                                        'faq': [('Werden Shorts im Hochformat gespeichert?',
                                                 'Ja, im selben 9:16-Format wie auf YouTube, bis 720×1280 auf der '
                                                 'kostenlosen Seite.'),
                                                ('Kann ich Shorts als MP3 herunterladen?',
                                                 'Ja. Wählen Sie Audio (MP3) als Format, mit 192 kbps.'),
                                                ('Wie viele Shorts auf einmal?',
                                                 'Bis zu 33 auf dieser Website, in einer ZIP-Datei.'),
                                                ('Und altersbeschränkte Shorts?',
                                                 'Sie können nicht heruntergeladen werden. Diese Website meldet '
                                                 'sich nicht bei Google an.')],
                                        'tool': True},
        '/youtube-video-downloader/': {'title': 'YouTube zu MP4: eine Liste von Videos speichern',
                                       'desc': 'YouTube zu MP4 für viele Links auf einmal. Der Server fügt Bild '
                                               'und Ton zu einem MP4 zusammen, bis 720p und etwa 10 Minuten, in '
                                               'einer ZIP-Datei.',
                                       'h1': 'YouTube zu MP4',
                                       'lead': 'Fügen Sie eine Liste von YouTube-Links ein und speichern Sie jedes '
                                               'öffentliche Video als ein MP4 oder als MP3. Die Hauptanleitung ist '
                                               'der <a href="/youtube-downloader/">YouTube-Downloader</a>.',
                                       'crumb': 'YouTube zu MP4',
                                       'howto': [('Kopieren Sie den Video-Link',
                                                  'Tippen Sie in YouTube auf Teilen und dann auf Link kopieren. '
                                                  'youtu.be/… und youtube.com/watch?v=… funktionieren.'),
                                                 ('Fügen Sie bis zu 33 Links ein',
                                                  'Sie können sie mit Shorts oder anderen Netzen mischen. Auto '
                                                  'oder Video (MP4) behält das Bild.'),
                                                 ('Laden Sie die ZIP-Datei herunter',
                                                  'Der Server fügt Bild und Ton zu einem MP4 zusammen, bis 720p '
                                                  'auf der kostenlosen Seite.')],
                                       'sections': [['Was Sie erhalten',
                                                     'YouTube hält Bild und Ton oft getrennt; der Server fügt sie '
                                                     'zu einem MP4 zusammen. Auf dieser Website ist das höchste '
                                                     'Bild 720p. Videos länger als etwa 10 Minuten werden auf der '
                                                     'kostenlosen Seite abgelehnt; Premium erlaubt etwa 60 '
                                                     'Minuten.',
                                                     'Ein Link zu einem Video in einer Playlist lädt nur dieses '
                                                     'Video herunter, nicht die ganze Liste. Kopieren Sie jedes '
                                                     'gewünschte Video, bis zu 33 auf der kostenlosen Seite.'],
                                                    ['Was diese Seite nicht tut',
                                                     'Sie meldet sich nicht bei Google an. Altersbeschränkte, '
                                                     'mitglieder-only oder private Videos können nicht gespeichert '
                                                     'werden. Diese Seite bietet kein 4K. Für Shorts siehe den <a '
                                                     'href="/youtube-shorts-downloader/">Shorts-Downloader</a>.',
                                                     'Siehe auch: <a href="/youtube-to-mp3/">YouTube zu MP3</a>, '
                                                     '<a href="/how-to/youtube/">Sammelanleitung</a>, <a '
                                                     'href="/mp3-downloader/">MP3</a>.']],
                                       'faq': [('Kann ich YouTube in 4K herunterladen?',
                                                'Nicht auf dieser Website. Das Video endet bei 720p auf der '
                                                'kostenlosen Seite und bei 1080p mit Premium.'),
                                               ('Kann ich YouTube als MP3 herunterladen?',
                                                'Ja. Wählen Sie Audio (MP3); die Bitrate ist 192 kbps.'),
                                               ('Lädt ein Playlist-Link die ganze Playlist herunter?',
                                                'Ein Link zu einem Video in einer Playlist lädt nur dieses Video '
                                                'herunter.'),
                                               ('Und altersbeschränkte Videos?',
                                                'Sie können nicht heruntergeladen werden. Diese Website meldet '
                                                'sich nicht bei Google an.')],
                                       'tool': True},
        '/mp3-downloader/': {'title': 'MP3-Downloader: Ton aus vielen Videos auf einmal',
                             'desc': 'Extrahieren Sie MP3 aus vielen öffentlichen Videos auf einmal. Mischen Sie '
                                     'YouTube, TikTok, Instagram und mehr, bis zu 33 Links, in einer ZIP.',
                             'h1': 'MP3-Downloader für <span class="m">viele Links auf einmal</span>',
                             'lead': 'Wählen Sie Audio (MP3) und fügen Sie eine Liste öffentlicher Videos ein. Der '
                                     'Ton wird als MP3 gespeichert, bis zu 33 Links auf einmal, in einer ZIP. Sie '
                                     'können YouTube, TikTok, Instagram, Facebook, X, Vimeo und Dailymotion in '
                                     'derselben Liste mischen.',
                             'crumb': 'MP3-Downloader',
                             'tool': True,
                             'howto': [('Kopieren Sie die Video-Links',
                                        'Kopieren Sie öffentliche Videoadressen von YouTube, TikTok oder einem '
                                        'anderen unterstützten Netz.'),
                                       ('Wählen Sie Audio (MP3)',
                                        'Fügen Sie jeden Link hinzu oder fügen Sie eine Liste in ein Feld ein. '
                                        'Stellen Sie das Format auf Audio (MP3).'),
                                       ('Laden Sie eine ZIP herunter',
                                        'Tippen Sie auf Herunterladen. Der Browser speichert eine ZIP mit den '
                                        'MP3-Dateien, die funktioniert haben.')],
                             'sections': [['Audio im Stapel, nicht eine Umwandlung nach der anderen',
                                           'Einzelne „YouTube zu MP3“-Seiten lassen Sie dieselben Schritte für '
                                           'jede Adresse wiederholen. Diese Seite ist ein Sammel-MP3-Downloader: '
                                           'Sie fügen viele öffentliche Links hinzu, tippen einmal auf '
                                           'Herunterladen und erhalten eine ZIP mit MP3-Dateien. Ein Link ohne '
                                           'Ton, ein privater Link oder ein längeres Video als Ihr Tarif erlaubt, '
                                           'steht in failures.txt; der Rest wird fertig.',
                                           'Die Formatwahl ist dieselbe wie auf der Startseite. Audio (MP3) weist '
                                           'den Server an, den Ton zu behalten und das Bild wegzulassen. Das '
                                           'funktioniert bei öffentlichen Videos der genannten Netze. Es entsperrt '
                                           'kein bezahltes, mitgliederbezogenes oder privates Audio. Es lädt keine '
                                           'Podcasts und keine Musikshops herunter, die eine Anmeldung verlangen.'],
                                          ['Wann Sie besser Auto wählen',
                                           'Wenn die Liste Videos und Fotobeiträge mischt, lassen Sie Auto. Auto '
                                           'speichert Videos als MP4 (oder als Bilder, wenn es Fotos sind). Der '
                                           'MP3-Modus überspringt Standbilder, deshalb erzeugt ein Flickr- oder '
                                           'Instagram-Foto in einem MP3-Auftrag keine Bilddatei.',
                                           'Siehe auch: <a href="/youtube-to-mp3/">YouTube zu MP3</a>, <a '
                                           'href="/tiktok-to-mp3/">TikTok zu MP3</a>, <a '
                                           'href="/limits/">Limits</a>, <a href="/">Sammel-Videodownloader</a>.']],
                             'faq': [('Welche Seiten kann ich für MP3 nutzen?',
                                      'Öffentliche Videos von YouTube, TikTok, Instagram, Facebook, X, Vimeo, '
                                      'Dailymotion und anderen Netzen, die dieser Downloader lesen kann. Mischen '
                                      'Sie sie in einer Liste.'),
                                     ('Welche Qualität hat die MP3?',
                                      'Der Server speichert den Ton als MP3 mit 192 kbps.'),
                                     ('Kann ich 33 YouTube-Links auf einmal umwandeln?',
                                      'Ja, auf der kostenlosen Seite. Premium erlaubt 100 Links auf einmal, mit '
                                      '500 Links je Kalendermonat für ein angemeldetes Konto.'),
                                     ('Warum wurde ein Fotobeitrag übersprungen?',
                                      'Audio (MP3) behält den Ton und überspringt Standbilder. Nutzen Sie Auto, '
                                      'wenn die Liste Fotos enthält.')]},
        '/youtube-to-mp3/': {'title': 'YouTube zu MP3: viele Videos auf einmal umwandeln',
                             'desc': 'Wandeln Sie viele öffentliche YouTube-Videos auf einmal in MP3 um. Bis zu 33 '
                                     'Links, auch mit TikTok und anderen, in einer ZIP.',
                             'h1': 'YouTube zu MP3 für <span class="m">eine ganze Liste auf einmal</span>',
                             'lead': 'Fügen Sie eine Liste öffentlicher YouTube- oder Shorts-Links ein, wählen Sie '
                                     'Audio (MP3) und speichern Sie eine ZIP mit Tondateien. Sie können im selben '
                                     'Auftrag auch öffentliche TikTok- oder Instagram-Videos hinzufügen.',
                             'crumb': 'YouTube zu MP3',
                             'tool': True,
                             'howto': [('Kopieren Sie jeden öffentlichen Link',
                                        'Kopieren Sie eine watch-, youtu.be- oder Shorts-Adresse für jedes '
                                        'öffentliche Video.'),
                                       ('Wählen Sie Audio (MP3)',
                                        'Fügen Sie bis zu 33 Links hinzu, oder mischen Sie andere Netze, und '
                                        'stellen Sie das Format auf Audio (MP3).'),
                                       ('Laden Sie die ZIP herunter',
                                        'Tippen Sie auf Herunterladen. Der Ton wird als MP3 mit 192 kbps in einer '
                                        'ZIP gespeichert.')],
                             'sections': [['Eine Liste von YouTube-Links, eine ZIP mit MP3-Dateien',
                                           'Kopieren Sie jeden watch- oder Shorts-Link (youtube.com/watch, '
                                           'youtu.be oder youtube.com/shorts). Tippen Sie auf Link hinzufügen, '
                                           'oder fügen Sie mehrere Adressen in ein Feld ein — sie teilen sich in '
                                           'Zeilen. Stellen Sie das Format auf Audio (MP3) und tippen Sie auf '
                                           'Herunterladen. Das Bild entfällt; der Ton wird als MP3 mit 192 kbps '
                                           'gespeichert.',
                                           'Mitglieder-Videos, private Videos und altersbeschränkte Videos, die '
                                           'eine Google-Anmeldung verlangen, können hier nicht umgewandelt werden. '
                                           'Die Seite meldet sich nie bei YouTube an. Ein Video, das länger als '
                                           'Ihr Tarif ist, wird nur in dieser Zeile abgelehnt.'],
                                          ['Nicht nur YouTube',
                                           'Im Gegensatz zu einem reinen YouTube-Konverter kann dieser Downloader '
                                           'TikTok-, Instagram- oder Vimeo-Links im selben MP3-Auftrag aufnehmen. '
                                           'Das ist das Sammel- und Mehrmetz-Prinzip: eine Liste, eine ZIP. Wenn '
                                           'Sie auch die Bilder oder die MP4-Dateien wollen, nutzen Sie den <a '
                                           'href="/youtube-downloader/">YouTube-Videodownloader</a> mit Auto oder '
                                           'Video (MP4).',
                                           'Siehe auch: <a href="/mp3-downloader/">MP3-Downloader</a>, <a '
                                           'href="/how-to/youtube/">YouTube-Sammelanleitung</a>, <a '
                                           'href="/troubleshooting/">Download-Fehler</a>.']],
                             'faq': [('Welche Qualität hat die MP3?',
                                      '192 kbps, aus der öffentlichen Tonspur des Videos.'),
                                     ('Wandelt ein Playlist-Link jedes Video um?',
                                      'Nein. Ist der Link ein Video in einer Playlist, wird nur dieses Video '
                                      'umgewandelt. Kopieren Sie jedes gewünschte Video, bis zu 33 auf der '
                                      'kostenlosen Seite.'),
                                     ('Kann ich TikTok oder Instagram in derselben MP3-ZIP mischen?',
                                      'Ja. Fügen Sie beides ein und wählen Sie Audio (MP3).'),
                                     ('Warum ist ein Video gescheitert?',
                                      'Es kann privat, nur für Mitglieder, altersbeschränkt oder länger als Ihr '
                                      'Tarif sein. Lesen Sie diese Zeile und failures.txt.')]},
        '/tiktok-to-mp3/': {'title': 'TikTok zu MP3: Ton aus vielen Videos auf einmal',
                            'desc': 'Speichern Sie den Ton vieler öffentlicher TikTok-Videos auf einmal als MP3. '
                                    'Fügen Sie bis zu 33 Links ein, oder mischen Sie andere Netze, in einer ZIP.',
                            'h1': 'TikTok zu MP3 für <span class="m">viele Videos auf einmal</span>',
                            'lead': 'Fügen Sie Links öffentlicher TikTok-Videos ein, wählen Sie Audio (MP3) und '
                                    'speichern Sie den Ton mit 192 kbps in einer ZIP. Sie können YouTube oder '
                                    'andere Netze im selben Auftrag mischen. Das ist keine reine TikTok-Seite.',
                            'crumb': 'TikTok zu MP3',
                            'tool': True,
                            'howto': [('Kopieren Sie jedes öffentliche Video',
                                       'Tippen Sie in der App auf Teilen und dann auf Link kopieren. Ein kurzer '
                                       'vm.tiktok.com-Link gilt ebenfalls.'),
                                      ('Wählen Sie Audio (MP3)',
                                       'Fügen Sie bis zu 33 Links im Downloader oder auf der Startseite ein und '
                                       'stellen Sie das Format auf Audio (MP3).'),
                                      ('Laden Sie die ZIP herunter',
                                       'Tippen Sie auf Herunterladen und lassen Sie den Tab offen, bis der Browser '
                                       'die ZIP speichert.')],
                            'sections': [['Viele TikTok-Links, eine ZIP mit MP3-Dateien',
                                          'Öffnen Sie den TikTok-zu-MP3-Konverter oder die <a '
                                          'href="/">Startseite</a>, fügen Sie bis zu 33 Links ein und wählen Sie '
                                          'Audio (MP3). Der Ton wird mit 192 kbps gespeichert. Foto-Diashows '
                                          'werden in diesem Modus übersprungen; dafür nutzen Sie Auto im <a '
                                          'href="/tiktok-photo-downloader/">TikTok-Fotodownloader</a>.',
                                          'Eine reine TikTok-Seite würde Sie denselben Schritt für jede Adresse '
                                          'wiederholen lassen. Hier ist die Liste die Aufgabe, und eine '
                                          'fehlgeschlagene Zeile bricht den Rest nicht ab. TikTok-Stories werden '
                                          'nicht unterstützt, weil sich die Seite nicht anmeldet.'],
                                         ['Netze mischen und Limits',
                                          'Sie können YouTube, Instagram oder andere Netze in dieselbe MP3-ZIP '
                                          'aufnehmen. Auf der kostenlosen Seite: 33 Links und etwa 10 Minuten je '
                                          'Video. Premium (28 $ im Monat oder 120 $ im Jahr) erlaubt 100 Links, '
                                          'etwa 60 Minuten und 500 Links je Kalendermonat mit einem angemeldeten '
                                          'Konto.',
                                          'Siehe auch: <a href="/tiktok-downloader/">TikTok-Videodownloader</a>, '
                                          '<a href="/mp3-downloader/">MP3-Downloader</a>, <a '
                                          'href="/how-to/tiktok/">TikTok-Sammelanleitung</a>, <a '
                                          'href="/compare-downloaders/">Unterschied zu Einzellink-Tools</a>.']],
                            'faq': [('Ist das eine reine TikTok-Seite?',
                                     'Nein. TikTok ist eines von zwölf Netzen, und Sie können sie in einem '
                                     'MP3-Auftrag mischen.'),
                                    ('Welche Qualität hat die MP3?',
                                     '192 kbps, aus der öffentlichen Spur des Videos.'),
                                    ('Kann ich YouTube-Links mischen?',
                                     'Ja. Fügen Sie beides ein und wählen Sie Audio (MP3); Sie erhalten eine ZIP.'),
                                    ('Was ist mit einer Foto-Diashow?',
                                     'Der MP3-Modus überspringt Standbilder. Nutzen Sie Auto auf der '
                                     'TikTok-Fotoseite.')]},
        '/vimeo-to-mp3/': {'title': 'Vimeo zu MP3: Ton aus vielen Videos auf einmal',
                           'desc': 'Wandeln Sie öffentliche Vimeo-Videos in MP3 mit 192 kbps um. Fügen Sie bis zu '
                                   '33 Links ein und speichern Sie den Ton in einer ZIP.',
                           'h1': 'Vimeo zu MP3 für <span class="m">eine Liste öffentlicher Videos</span>',
                           'lead': 'Fügen Sie öffentliche Vimeo-Links ein, wählen Sie Audio (MP3) und speichern '
                                   'Sie den Ton mit 192 kbps in einer ZIP. Private oder passwortgeschützte Videos '
                                   'werden übersprungen, weil sich die Seite nicht anmeldet. YouTube darf in '
                                   'derselben Liste stehen.',
                           'crumb': 'Vimeo zu MP3',
                           'tool': True,
                           'howto': [('Kopieren Sie jeden öffentlichen Vimeo-Link',
                                      'Öffnen Sie das öffentliche Video und kopieren Sie die vimeo.com-Adresse.'),
                                     ('Wählen Sie Audio (MP3)',
                                      'Fügen Sie bis zu 33 Links ein und stellen Sie das Format auf Audio (MP3). '
                                      'Andere Netze dürfen dabei sein.'),
                                     ('Laden Sie die ZIP herunter',
                                      'Tippen Sie auf Herunterladen. Jedes öffentliche Video wird zu einer MP3 mit '
                                      '192 kbps.')],
                           'sections': [['Nur der Ton, aus öffentlichen Vimeo-Videos',
                                         'Diese Seite extrahiert die Tonspur öffentlicher Vimeo-Videos und '
                                         'speichert sie als MP3 mit 192 kbps. Sie exportiert kein Standbild. Auto '
                                         'oder Video (MP4) im <a href="/vimeo-downloader/">Vimeo-Downloader</a> '
                                         'behält das Bild, wenn Sie es brauchen.',
                                         'Das Feld ist dasselbe Sammel-Tool. Sie können Vimeo-Links mit YouTube '
                                         'oder anderen Netzen in einem MP3-Auftrag mischen, bis zu 33 auf der '
                                         'kostenlosen Seite. Die Seite meldet sich nicht bei Vimeo an, deshalb '
                                         'können private oder passwortgeschützte Videos nicht gespeichert werden.'],
                                        ['Limits und Fehler',
                                         'Ein Video, das länger als Ihr Tarif ist (etwa 10 Minuten auf der '
                                         'kostenlosen Seite, etwa 60 mit Premium), wird nur in dieser Zeile '
                                         'abgelehnt. Wenn Vimeo eine Anmeldung oder ein Passwort verlangt, zeigt '
                                         'diese Zeile den Grund und steht in failures.txt; der Rest des Auftrags '
                                         'läuft weiter. Bewahren Sie die ZIP auf; Serverkopien werden nach etwa '
                                         'einer Stunde gelöscht.',
                                         'Siehe auch: <a href="/vimeo-downloader/">Vimeo-Videos</a>, <a '
                                         'href="/mp3-downloader/">MP3-Downloader</a>, <a '
                                         'href="/how-to/vimeo/">Vimeo-Sammelanleitung</a>.']],
                           'faq': [('Welche Qualität hat die MP3?',
                                    '192 kbps, aus der öffentlichen Spur des Videos.'),
                                   ('Kann ich ein privates oder passwortgeschütztes Video umwandeln?',
                                    'Nein. Es gibt keinen Privatmodus und keine Vimeo-Anmeldung.'),
                                   ('Gibt es einen Standbild-Export?',
                                    'Nein. Diese Seite speichert nur den Ton als MP3. Nutzen Sie Auto oder MP4, '
                                    'wenn Sie das Video wollen.'),
                                   ('Kann ich YouTube in derselben MP3-ZIP mischen?',
                                    'Ja. Fügen Sie beides ein und wählen Sie Audio (MP3).')]},
        '/instagram-to-mp3/': {'title': 'Instagram zu MP3: Ton aus Reels und Videos',
                               'desc': 'Speichern Sie den Ton öffentlicher Instagram-Reels und -Videos als MP3 mit '
                                       '192 kbps. Fügen Sie bis zu 33 Links ein und laden Sie eine ZIP herunter.',
                               'h1': 'Instagram zu MP3 für <span class="m">öffentliche Reels und Videos</span>',
                               'lead': 'Fügen Sie öffentliche Reels oder Videobeiträge ein, wählen Sie Audio (MP3) '
                                       'und speichern Sie den Ton mit 192 kbps in einer ZIP. Fotos werden in '
                                       'diesem Modus übersprungen. Die Seite meldet sich nicht an, deshalb werden '
                                       'weder Stories noch Highlights umgewandelt.',
                               'crumb': 'Instagram zu MP3',
                               'tool': True,
                               'howto': [('Kopieren Sie jedes öffentliche Reel oder Video',
                                          'Tippen Sie in der App auf das Papierflugzeug oder die drei Punkte und '
                                          'wählen Sie Link kopieren.'),
                                         ('Wählen Sie Audio (MP3)',
                                          'Fügen Sie bis zu 33 Links ein und stellen Sie das Format auf Audio '
                                          '(MP3). Fotos werden übersprungen.'),
                                         ('Laden Sie die ZIP herunter',
                                          'Tippen Sie auf Herunterladen. Jedes öffentliche Video wird zu einer MP3 '
                                          'mit 192 kbps.')],
                               'sections': [['Ton aus öffentlichen Reels und Videobeiträgen',
                                             'Audio (MP3) extrahiert die Spur eines öffentlichen Reels oder Videos '
                                             'und speichert sie mit 192 kbps. Fotos und Standbild-Folien eines '
                                             'Karussells werden übersprungen. Enthält die Liste auch Fotos, nutzen '
                                             'Sie Auto im <a '
                                             'href="/instagram-downloader/">Instagram-Downloader</a> oder auf der '
                                             '<a href="/instagram-photo-downloader/">Fotoseite</a>.',
                                             'Sie können Reels mit YouTube- oder TikTok-Videos im selben '
                                             'MP3-Auftrag mischen, bis zu 33 auf der kostenlosen Seite. Die Seite '
                                             'meldet sich nicht bei Instagram an. Stories, Highlights und private '
                                             'Konten werden nicht umgewandelt.'],
                                            ['Limits und Fehler',
                                             'Wenn Instagram Anfragen drosselt, zeigt diese Zeile den Grund; '
                                             'warten Sie ein paar Minuten und versuchen Sie nur die '
                                             'fehlgeschlagenen Links erneut. Ein Video, das länger als Ihr Tarif '
                                             'ist, wird in dieser Zeile abgelehnt. Der Rest des Auftrags läuft '
                                             'weiter. Bewahren Sie die ZIP auf; Serverkopien werden nach etwa '
                                             'einer Stunde gelöscht.',
                                             'Siehe auch: <a href="/instagram-reels-downloader/">Reels</a>, <a '
                                             'href="/mp3-downloader/">MP3-Downloader</a>, <a '
                                             'href="/how-to/instagram/">Instagram-Sammelanleitung</a>.']],
                               'faq': [('Welche Qualität hat die MP3?',
                                        '192 kbps, aus der öffentlichen Spur des Reels oder Videos.'),
                                       ('Kann ich Stories oder Highlights umwandeln?',
                                        'Nein. Die Seite meldet sich nicht bei Instagram an, deshalb werden sie '
                                        'übersprungen.'),
                                       ('Und ein Foto oder ein Karussell?',
                                        'Der MP3-Modus überspringt Standbilder. Nutzen Sie Auto, um die Folien zu '
                                        'speichern.'),
                                       ('Kann ich YouTube in derselben ZIP mischen?',
                                        'Ja. Fügen Sie beides ein und wählen Sie Audio (MP3).')]},
        '/facebook-to-mp3/': {'title': 'Facebook zu MP3: Ton aus öffentlichen Videos',
                              'desc': 'Speichern Sie den Ton öffentlicher Facebook-Videos als MP3 mit 192 kbps. '
                                      'Fügen Sie bis zu 33 Links ein und laden Sie eine ZIP herunter. Ohne '
                                      'Anmeldung.',
                              'h1': 'Facebook zu MP3 für <span class="m">öffentliche Videos</span>',
                              'lead': 'Fügen Sie öffentliche Facebook-Videos ein, wählen Sie Audio (MP3) und '
                                      'speichern Sie den Ton mit 192 kbps in einer ZIP. Die Seite meldet sich '
                                      'nicht an, deshalb werden Videos nur für Freunde oder aus einer '
                                      'geschlossenen Gruppe übersprungen. YouTube darf in derselben Liste stehen.',
                              'crumb': 'Facebook zu MP3',
                              'tool': True,
                              'howto': [('Kopieren Sie jedes öffentliche Video',
                                         'Nutzen Sie Teilen bei einem Video, das jede Person öffnen kann, und dann '
                                         'Link kopieren (facebook.com oder fb.watch).'),
                                        ('Wählen Sie Audio (MP3)',
                                         'Fügen Sie bis zu 33 Links ein, gemischt mit anderen Netzen wenn Sie '
                                         'wollen, und stellen Sie MP3 ein.'),
                                        ('Laden Sie die ZIP herunter',
                                         'Jedes öffentliche Video wird zu einer MP3 mit 192 kbps in einem '
                                         'Archiv.')],
                              'sections': [['Ton aus öffentlichen Facebook-Videos',
                                            'Audio (MP3) extrahiert die Spur eines öffentlichen Facebook-Videos '
                                            'und speichert sie mit 192 kbps. Fotobeiträge werden übersprungen; '
                                            'dafür nutzen Sie Auto im <a '
                                            'href="/facebook-photo-downloader/">Facebook-Fotodownloader</a>.',
                                            'Das Feld ist dasselbe Tool wie der <a '
                                            'href="/facebook-downloader/">Facebook-Downloader</a>. Sie können '
                                            'Facebook-Videolinks mit YouTube oder anderen Netzen in einem '
                                            'MP3-Auftrag mischen, bis zu 33 auf der kostenlosen Seite. Die Seite '
                                            'meldet sich nie bei Facebook an, deshalb können Videos nur für '
                                            'Freunde, aus privaten Gruppen und Beiträge, die erst nach einer '
                                            'Anmeldung erscheinen, nicht gespeichert werden.'],
                                           ['Limits und Fehler',
                                            'Facebook lehnt Besuche von einer Rechenzentrumsadresse oft ab. Dann '
                                            'zeigt die Zeile den Grund, die Adresse steht in failures.txt und der '
                                            'Rest des Auftrags läuft weiter. Die kostenlose Seite begrenzt jedes '
                                            'Video auf etwa 10 Minuten. Premium erlaubt etwa 60 Minuten. Bewahren '
                                            'Sie die ZIP auf; Serverkopien werden nach etwa einer Stunde gelöscht.',
                                            'Siehe auch: <a href="/facebook-downloader/">Facebook-Videos</a>, <a '
                                            'href="/facebook-photo-downloader/">Facebook-Fotos</a>, <a '
                                            'href="/mp3-downloader/">MP3-Downloader</a>, <a '
                                            'href="/how-to/facebook/">Facebook-Sammelanleitung</a>.']],
                              'faq': [('Welche Qualität hat die MP3?',
                                       '192 kbps, aus der öffentlichen Tonspur des Videos.'),
                                      ('Kann ich ein privates Facebook-Video umwandeln?',
                                       'Nein. Es gibt keinen Privatmodus und keine Facebook-Anmeldung.'),
                                      ('Und Fotobeiträge?',
                                       'Der MP3-Modus überspringt Bilder. Nutzen Sie Auto auf der '
                                       'Facebook-Fotoseite.'),
                                      ('Kann ich Facebook und YouTube in einer MP3-ZIP mischen?',
                                       'Ja. Fügen Sie beides ein und wählen Sie Audio (MP3).')]},
        '/facebook-photo-downloader/': {'title': 'Facebook-Fotos herunterladen, öffentlich und gesammelt',
                                        'desc': 'Laden Sie öffentliche Facebook-Fotobeiträge gesammelt herunter. '
                                                'Fügen Sie bis zu 33 Links ein und speichern Sie die Bilder in '
                                                'einer ZIP, ohne Anmeldung.',
                                        'h1': 'Facebook-Fotodownloader für <span class="m">öffentliche '
                                              'Bilder</span>',
                                        'lead': 'Fügen Sie öffentliche Facebook-Fotobeiträge ein und speichern Sie '
                                                'die Bilder in einer ZIP, bis zu 33 Links. Sie können sie mit '
                                                'Videos oder anderen Netzen mischen. Die Seite meldet sich nicht '
                                                'an.',
                                        'crumb': 'Facebook-Fotos',
                                        'tool': True,
                                        'howto': [('Kopieren Sie jeden öffentlichen Fotobeitrag',
                                                   'Öffnen Sie das öffentliche Foto und kopieren Sie den Link '
                                                   '(Teilen und Link kopieren, oder die Leiste: facebook.com).'),
                                                  ('Fügen Sie bis zu 33 Links hinzu',
                                                   'Fügen Sie sie im Downloader oder auf der Startseite ein. '
                                                   'Andere Netze dürfen dabei sein. Lassen Sie Auto.'),
                                                  ('Laden Sie die ZIP herunter',
                                                   'Tippen Sie auf Herunterladen. Jedes öffentliche Foto wird als '
                                                   'Bild in einer ZIP gespeichert.')],
                                        'sections': [['Öffentliche Fotobeiträge, eine ZIP',
                                                      'Diese Seite speichert öffentliche Facebook-Fotobeiträge als '
                                                      'Bilder. Lassen Sie Auto, damit Fotos Bilder bleiben. Ist '
                                                      'ein Link ein Video, speichert Auto es als MP4; der '
                                                      'Audio-(MP3-)Modus überspringt Bilder, nutzen Sie ihn also '
                                                      'nicht für einen Fotoauftrag.',
                                                      'Das Feld ist dasselbe Sammel-Tool wie der <a '
                                                      'href="/facebook-downloader/">Facebook-Downloader</a>. Sie '
                                                      'können Facebook-Fotos mit Instagram, Flickr oder anderen '
                                                      'Netzen mischen, bis zu 33 auf der kostenlosen Seite.'],
                                                     ['Den Link kopieren',
                                                      'Öffnen Sie den öffentlichen Beitrag und kopieren Sie die '
                                                      'Adresse. In der App nutzen Sie Teilen und Link kopieren. '
                                                      'Prüfen Sie den Link in einem privaten Fenster: Wenn '
                                                      'Facebook eine Anmeldung verlangt, kann diese Seite ihn '
                                                      'ebenfalls nicht öffnen. Beiträge nur für Freunde oder in '
                                                      'einer geschlossenen Gruppe werden übersprungen.'],
                                                     ['Was diese Seite nicht tut',
                                                      'Sie meldet sich nicht bei Facebook an. Sie öffnet keine '
                                                      'ganzen Alben und kein Profil aus einem einzelnen Link: '
                                                      'Kopieren Sie jeden gewünschten Beitrag. Sie liefert nicht '
                                                      'eine SD- und eine HD-Kopie eines Videos; von einem '
                                                      'öffentlichen Video wird nur eine Datei gespeichert, die '
                                                      'beste, in HD wenn sie existiert.',
                                                      'Siehe auch: <a '
                                                      'href="/facebook-downloader/">Facebook-Videos</a>, <a '
                                                      'href="/facebook-to-mp3/">Facebook zu MP3</a>, <a '
                                                      'href="/how-to/facebook/">Facebook-Sammelanleitung</a>.']],
                                        'faq': [('Brauche ich ein Facebook-Konto?',
                                                 'Nein. Es werden nur Fotos gespeichert, die ohne Anmeldung '
                                                 'öffnen.'),
                                                ('Kann ich ein ganzes Album mit einem Link laden?',
                                                 'Nein. Fügen Sie den Link jedes öffentlichen Beitrags hinzu, bis '
                                                 'zu 33 auf der kostenlosen Seite.'),
                                                ('Kann ich Videos oder Instagram in derselben ZIP mischen?',
                                                 'Ja. Lassen Sie Auto, damit Fotos Bilder bleiben und Videos MP4.'),
                                                ('Warum wurde ein Foto übersprungen?',
                                                 'Es kann nur für Freunde sein, in einer geschlossenen Gruppe '
                                                 'liegen oder eine Anmeldung verlangen. Lesen Sie diese Zeile und '
                                                 'failures.txt.')]},
        '/reddit-image-downloader/': {'title': 'Reddit-Bilder und Galerien herunterladen',
                                      'desc': 'Laden Sie öffentliche Reddit-Bilder und Galerie-Folien gesammelt '
                                              'herunter. Fügen Sie bis zu 33 Beitragslinks ein und speichern Sie '
                                              'die Bilder in einer ZIP.',
                                      'h1': 'Reddit-Bilddownloader für <span class="m">Beiträge und '
                                            'Galerien</span>',
                                      'lead': 'Speichern Sie öffentliche Reddit-Bilder und jedes Element einer '
                                              'Galerie in einer ZIP, bis zu 33 Links, ohne Anmeldung. Reine '
                                              'Textbeiträge haben keine Datei. YouTube oder Imgur dürfen in '
                                              'derselben Liste stehen.',
                                      'crumb': 'Reddit-Bilder',
                                      'tool': True,
                                      'howto': [('Kopieren Sie jeden öffentlichen Beitrag',
                                                 'Öffnen Sie den Beitrag und kopieren Sie die reddit.com-Adresse '
                                                 '(oder den kurzen Link, den Reddit zeigt).'),
                                                ('Fügen Sie bis zu 33 Links ein',
                                                 'Sie können Galerien, einzelne Fotos und andere Netze mischen. '
                                                 'Lassen Sie Auto.'),
                                                ('Laden Sie die ZIP herunter',
                                                 'Jedes öffentliche Bild und jede Galerie-Folie wird als eigene '
                                                 'Datei gespeichert.')],
                                      'sections': [['Bilder und Galerien, keine Textbeiträge',
                                                    'Diese Seite speichert die Bilder öffentlicher '
                                                    'Reddit-Beiträge. Eine Galerie wird als eine Datei je Element '
                                                    'gespeichert, in der Reihenfolge, wenn Sie Auto lassen. Ein '
                                                    'reiner Textbeitrag erzeugt keine Datei, und diese Zeile '
                                                    'landet in failures.txt; der Rest des Auftrags wird fertig.',
                                                    'Das Feld ist dasselbe Tool wie der <a '
                                                    'href="/reddit-downloader/">Reddit-Downloader</a>. Sie können '
                                                    'Reddit-Bilder mit Imgur, Flickr oder YouTube-Videos mischen, '
                                                    'bis zu 33 auf der kostenlosen Seite. Ein Reddit-Konto ist '
                                                    'nicht nötig.'],
                                                   ['Was diese Seite nicht tut',
                                                    'Sie meldet sich nicht bei Reddit an. Sie durchläuft kein '
                                                    'ganzes Subreddit und speichert keine Kommentare. Ist ein '
                                                    'Beitrag privat, gelöscht oder verlangt Reddit eine Anmeldung, '
                                                    'zeigt diese Zeile den Grund.',
                                                    'Siehe auch: <a href="/reddit-downloader/">Reddit-Videos</a>, '
                                                    '<a href="/how-to/reddit/">Reddit-Sammelanleitung</a>, <a '
                                                    'href="/troubleshooting/">Download-Fehler</a>.']],
                                      'faq': [('Brauche ich ein Reddit-Konto?',
                                               'Nein. Es werden nur Beiträge gespeichert, die ohne Anmeldung '
                                               'öffnen.'),
                                              ('Was ist mit einer Galerie?',
                                               'Jedes Bild oder Video der öffentlichen Galerie wird als eigene '
                                               'Datei gespeichert, in der Reihenfolge.'),
                                              ('Und wenn der Beitrag nur Text ist?',
                                               'Dann gibt es keine Datei zu speichern. Diese Zeile landet in '
                                               'failures.txt; der Rest wird fertig.'),
                                              ('Kann ich Imgur oder YouTube mischen?',
                                               'Ja. Lassen Sie Auto, damit jeder Dateityp richtig erhalten bleibt, '
                                               'in einer ZIP.')]},
        '/pinterest-video-downloader/': {'title': 'Pinterest-Videos herunterladen: öffentliche Videopins',
                                         'desc': 'Laden Sie öffentliche Pinterest-Videopins gesammelt herunter. '
                                                 'Fügen Sie bis zu 33 Pin-Links ein und speichern Sie die Videos '
                                                 'als MP4 in einer ZIP.',
                                         'h1': 'Pinterest-Videodownloader für <span class="m">öffentliche '
                                               'Videopins</span>',
                                         'lead': 'Fügen Sie öffentliche Pinterest-Videopins ein und speichern Sie '
                                                 'sie als MP4 in einer ZIP, bis zu 33 Links. Ein Board- oder '
                                                 'Profil-Link lädt nicht alle Pins herunter. YouTube oder andere '
                                                 'Netze dürfen dabei sein.',
                                         'crumb': 'Pinterest-Videos',
                                         'tool': True,
                                         'howto': [('Kopieren Sie den Link jedes Videopins',
                                                    'Öffnen Sie den öffentlichen Pin und kopieren Sie seine '
                                                    'Adresse, nicht die des Boards oder des Profils.'),
                                                   ('Fügen Sie bis zu 33 Links hinzu',
                                                    'Fügen Sie sie im Downloader ein. Andere Netze dürfen dabei '
                                                    'sein. Lassen Sie Auto oder Video (MP4).'),
                                                   ('Laden Sie die ZIP herunter',
                                                    'Jeder öffentliche Videopin wird als MP4 in einer ZIP '
                                                    'gespeichert.')],
                                         'sections': [['Videopins, kein ganzes Board',
                                                       'Diese Seite speichert öffentliche Videopins als MP4. '
                                                       'Lassen Sie Auto oder wählen Sie Video (MP4). Wenn Sie '
                                                       'Audio (MP3) wählen, wird nur der Ton mit 192 kbps '
                                                       'gespeichert. Ein Board, ein Profil oder eine Suche wird '
                                                       'nicht durchlaufen: Kopieren Sie jeden gewünschten Pin, bis '
                                                       'zu 33 auf der kostenlosen Seite.',
                                                       'Das Feld ist dasselbe Tool wie der <a '
                                                       'href="/pinterest-downloader/">Pinterest-Downloader</a>. '
                                                       'Sie können Videopins mit Fotopins, Flickr oder YouTube in '
                                                       'derselben ZIP mischen.'],
                                                      ['Was diese Seite nicht tut',
                                                       'Sie meldet sich nicht bei Pinterest an. Wenn Pinterest '
                                                       'eine Anmeldung verlangt, um den Pin zu sehen, öffnet diese '
                                                       'Seite ihn ebenfalls nicht. „Öffentlich“ ist keine '
                                                       'Erlaubnis zur Weiterveröffentlichung. Laden Sie nur '
                                                       'herunter, was Sie speichern dürfen.',
                                                       'Siehe auch: <a '
                                                       'href="/pinterest-downloader/">Pinterest-Downloader</a>, <a '
                                                       'href="/how-to/pinterest/">Pinterest-Sammelanleitung</a>, '
                                                       '<a href="/terms/">Nutzungsbedingungen</a>.']],
                                         'faq': [('Kann ich ein ganzes Board mit einem Link laden?',
                                                  'Nein. Fügen Sie den Link jedes öffentlichen Pins hinzu, bis zu '
                                                  '33 auf der kostenlosen Seite.'),
                                                 ('Gelten auch Fotopins?',
                                                  'Ja, wenn Sie Auto lassen. Diese Seite ist für Videopins '
                                                  'gedacht; Fotos werden als Bilder gespeichert.'),
                                                 ('Kann ich nur den Ton eines Videopins speichern?',
                                                  'Ja. Wählen Sie Audio (MP3); der Ton wird mit 192 kbps '
                                                  'gespeichert.'),
                                                 ('Warum wurde ein Pin übersprungen?',
                                                  'Er kann privat oder gelöscht sein, oder der Link führte zu '
                                                  'einem Board. Lesen Sie diese Zeile und failures.txt.')]},
        '/twitter-photo-downloader/': {'title': 'X-Fotos (Twitter) aus öffentlichen Beiträgen laden',
                                       'desc': 'Laden Sie Bilder aus öffentlichen X-Beiträgen (Twitter) gesammelt '
                                               'herunter. Fügen Sie bis zu 33 Links ein und speichern Sie die '
                                               'Fotos in einer ZIP.',
                                       'h1': 'X-Fotodownloader für <span class="m">öffentliche Beiträge</span>',
                                       'lead': 'Speichern Sie die Bilder öffentlicher X-Beiträge (Twitter) in '
                                               'einer ZIP, bis zu 33 Links. Hat ein Beitrag mehrere Bilder, wird '
                                               'jedes als eigene Datei gespeichert. Adressen von x.com und '
                                               'twitter.com gelten. Die Seite meldet sich nicht an.',
                                       'crumb': 'X-Fotos',
                                       'tool': True,
                                       'howto': [('Kopieren Sie jeden öffentlichen Beitrag',
                                                  'Tippen Sie in der App auf Teilen und dann auf Link kopieren, '
                                                  'oder kopieren Sie die Adresse von x.com oder twitter.com.'),
                                                 ('Fügen Sie bis zu 33 Links ein',
                                                  'Sie können Fotos, Videos und andere Netze mischen. Lassen Sie '
                                                  'Auto.'),
                                                 ('Laden Sie die ZIP herunter',
                                                  'Jedes öffentliche Bild wird als eigene Datei in einer ZIP '
                                                  'gespeichert.')],
                                       'sections': [['Bilder aus öffentlichen Beiträgen',
                                                     'Diese Seite speichert die Bilder öffentlicher X-Beiträge. '
                                                     'Hat ein Beitrag mehrere Fotos, wird jedes als Datei '
                                                     'gespeichert, in der Reihenfolge, wenn Sie Auto lassen. Ein '
                                                     'Video im selben Beitrag wird als MP4 gespeichert. Der '
                                                     'Audio-(MP3-)Modus überspringt Standbilder.',
                                                     'Das Feld ist dasselbe Tool wie der <a '
                                                     'href="/twitter-downloader/">X-Downloader</a>. Adressen von '
                                                     'x.com und twitter.com gelten. Sie können X-Beiträge mit '
                                                     'Instagram oder Reddit mischen, bis zu 33 auf der kostenlosen '
                                                     'Seite. Ein Thread oder ein Profil wird nicht vollständig '
                                                     'durchlaufen: Kopieren Sie jeden gewünschten Beitrag.'],
                                                    ['Was diese Seite nicht tut',
                                                     'Sie meldet sich nicht an. Sie öffnet keine geschützten '
                                                     'Konten. Sie lädt kein Profil und keinen ganzen Thread aus '
                                                     'einem einzelnen Link. Wenn ein Browser ohne Konto den '
                                                     'Beitrag nicht öffnet, kann dieser Downloader es ebenfalls '
                                                     'nicht.',
                                                     'Siehe auch: <a href="/twitter-downloader/">X-Videos</a>, <a '
                                                     'href="/how-to/x/">X-Sammelanleitung</a>, <a '
                                                     'href="/troubleshooting/">Download-Fehler</a>.']],
                                       'faq': [('Gelten Links von x.com und twitter.com?',
                                                'Ja. Beide zeigen auf denselben öffentlichen Beitrag und werden '
                                                'akzeptiert.'),
                                               ('Was ist, wenn ein Beitrag mehrere Bilder hat?',
                                                'Jedes öffentliche Bild wird als eigene Datei in der ZIP '
                                                'gespeichert.'),
                                               ('Kann ich ein geschütztes Konto herunterladen?',
                                                'Nein. Die Seite meldet sich nicht an, deshalb werden nur Beiträge '
                                                'gespeichert, die ohne Konto öffnen.'),
                                               ('Kann ich Instagram oder Reddit mischen?',
                                                'Ja. Lassen Sie Auto, damit Fotos Bilder bleiben, in einer ZIP.')]},
        '/tiktok-photo-downloader/': {'title': 'TikTok-Fotos herunterladen: öffentliche Diashows',
                                      'desc': 'Laden Sie öffentliche TikTok-Foto-Diashows gesammelt herunter. '
                                              'Fügen Sie bis zu 33 Links ein und speichern Sie jedes Bild in einer '
                                              'ZIP.',
                                      'h1': 'TikTok-Fotodownloader für <span class="m">öffentliche Diashows</span>',
                                      'lead': 'Speichern Sie jedes Bild eines öffentlichen TikTok-Fotobeitrags. '
                                              'Fügen Sie bis zu 33 Links ein und erhalten Sie die Folien in einer '
                                              'ZIP, allein oder gemischt mit Videos.',
                                      'crumb': 'TikTok-Fotos',
                                      'tool': True,
                                      'howto': [('Kopieren Sie jeden Fotobeitrag',
                                                 'Tippen Sie auf Teilen und dann auf Link kopieren. Kurze '
                                                 'vm.tiktok.com-Links gelten ebenfalls.'),
                                                ('Fügen Sie bis zu 33 Links ein',
                                                 'Fotobeiträge können denselben Auftrag mit TikTok-Videos oder '
                                                 'anderen Netzen teilen.'),
                                                ('Laden Sie die ZIP herunter',
                                                 'Lassen Sie Auto, damit jede öffentliche Folie als Bild erhalten '
                                                 'bleibt.')],
                                      'sections': [['Fotobeiträge, Folie für Folie',
                                                    'Manche öffentlichen TikTok-Beiträge sind Foto-Diashows, keine '
                                                    'Videos. Diese Seite speichert jedes Bild als eigene Datei, in '
                                                    'der Reihenfolge der Diashow, wenn TikTok den Beitrag ohne '
                                                    'Anmeldung zeigt. Lassen Sie Auto. Audio (MP3) überspringt '
                                                    'Standbilder, deshalb ist das das falsche Format für einen '
                                                    'Fotobeitrag.',
                                                    'Das Feld ist dasselbe Sammel-Tool wie der <a '
                                                    'href="/tiktok-downloader/">TikTok-Downloader</a>. Sie können '
                                                    'Fotobeiträge mit gewöhnlichen TikTok-Videos oder mit '
                                                    'Instagram und YouTube mischen, bis zu 33 auf der kostenlosen '
                                                    'Seite. Kurze vm.tiktok.com-Links gelten wie vollständige '
                                                    'Adressen.'],
                                                   ['Was diese Seite nicht tut',
                                                    'Sie meldet sich nicht bei TikTok an. Private und gelöschte '
                                                    'Beiträge werden übersprungen. Sie lädt kein ganzes Profil '
                                                    'herunter. Wenn TikTok eine Diashow erst nach der Anmeldung '
                                                    'zeigt, steht der Grund in dieser Zeile und in failures.txt; '
                                                    'die anderen Zeilen werden fertig.',
                                                    'Siehe auch: <a href="/tiktok-downloader/">TikTok-Videos</a>, '
                                                    '<a href="/tiktok-to-mp3/">TikTok zu MP3</a>, <a '
                                                    'href="/how-to/tiktok/">TikTok-Sammelanleitung</a>.']],
                                      'faq': [('Werden die Folien einzeln gespeichert?',
                                               'Ja. Jede öffentliche Folie wird als eigene Datei gespeichert, in '
                                               'der Reihenfolge.'),
                                              ('Kann ich Fotobeiträge mit TikTok-Videos mischen?',
                                               'Ja. Lassen Sie Auto, damit Bilder Fotos bleiben und Videos MP4.'),
                                              ('Gelten kurze vm.tiktok.com-Links?',
                                               'Ja. Kurze und vollständige Links werden beide akzeptiert.'),
                                              ('Kann ich Audio (MP3) bei einem Fotobeitrag nutzen?',
                                               'Nein. Der MP3-Modus überspringt Standbilder. Nutzen Sie Auto für '
                                               'Foto-Diashows.')]}},
 'it': {'/instagram-reels-downloader/': {'title': 'Scaricare Reels di Instagram: tanti insieme',
                                         'desc': 'Scarica Reels pubblici di Instagram in blocco. Incolla fino a 33 '
                                                 'link e salva ogni Reel come MP4 in uno ZIP, senza accedere.',
                                         'h1': 'Downloader di Reels Instagram per <span class="m">molti Reels alla '
                                               'volta</span>',
                                         'lead': 'Salva Reels pubblici di Instagram a decine. Incolla i link, '
                                                 'premi Download e ottieni ogni Reel come MP4 in uno ZIP.',
                                         'crumb': 'Reels di Instagram',
                                         'howto': [('Copia il link del Reel',
                                                    'In Instagram apri il Reel, tocca l’aereo o i tre puntini e '
                                                    'scegli Copia link.'),
                                                   ('Aggiungi fino a 33 link',
                                                    'Puoi mescolare Reels con foto, caroselli o altre reti. Lascia '
                                                    'Auto o Video (MP4).'),
                                                   ('Scarica lo ZIP',
                                                    'Ogni Reel pubblico viene salvato come MP4, fino a 720p nella '
                                                    'pagina gratuita.')],
                                         'sections': [['Cosa ottieni',
                                                       'Ogni Reel viene salvato come MP4, con un nome basato '
                                                       'sull’account e sulla didascalia, fino a 720p nella pagina '
                                                       'gratuita. Premium consente 1080p. Se vuoi solo l’audio, '
                                                       'scegli Audio (MP3) a 192 kbps.',
                                                       'I link ai post normali funzionano anch’essi: un video si '
                                                       'salva come video, una foto come immagine e un carosello '
                                                       'diapositiva per diapositiva. Per le foto vedi il <a '
                                                       'href="/instagram-photo-downloader/">downloader di '
                                                       'foto</a>.'],
                                                      ['Cosa questa pagina non fa',
                                                       'Non accede a Instagram. Non scarica Stories né Highlights. '
                                                       'Se Instagram mostra un Reel solo dopo l’accesso, quella '
                                                       'riga indica il motivo e va in failures.txt; il resto del '
                                                       'lotto continua.',
                                                       'Vedi anche: <a href="/instagram-downloader/">downloader di '
                                                       'Instagram</a>, <a href="/instagram-to-mp3/">Instagram in '
                                                       'MP3</a>, <a href="/how-to/instagram/">guida '
                                                       'collettiva</a>.']],
                                         'faq': [('Quanti Reels posso scaricare insieme?',
                                                  'Fino a 33 in questa pagina, in uno ZIP.'),
                                                 ('Sono salvati alla massima qualità?',
                                                  'Fino a 720p come MP4 nella pagina gratuita. Premium su questo '
                                                  'sito consente fino a 1080p.'),
                                                 ('Serve un account Instagram?',
                                                  'No. Si scaricano solo Reels pubblici, senza accedere.'),
                                                 ('Posso salvare solo l’audio di un Reel?',
                                                  'Sì. Scegli Audio (MP3) come formato.')],
                                         'tool': True},
        '/instagram-photo-downloader/': {'title': 'Scaricare foto di Instagram, caroselli inclusi',
                                         'desc': 'Scarica foto pubbliche di Instagram e ogni diapositiva di un '
                                                 'carosello a piena dimensione. Fino a 33 link e uno ZIP.',
                                         'h1': 'Downloader di foto Instagram, <span class="m">caroselli '
                                               'inclusi</span>',
                                         'lead': 'Salva le foto dei post pubblici di Instagram a piena dimensione: '
                                                 'una sola immagine o ogni diapositiva di un carosello, da molti '
                                                 'post alla volta.',
                                         'crumb': 'Foto di Instagram',
                                         'howto': [('Copia il link del post',
                                                    'In Instagram apri il post, tocca l’aereo o i tre puntini e '
                                                    'scegli Copia link.'),
                                                   ('Aggiungi fino a 33 link',
                                                    'Puoi mescolare foto con Reels o altre reti. Lascia Auto; la '
                                                    'modalità MP3 salta le foto.'),
                                                   ('Scarica lo ZIP',
                                                    'Ogni foto è salvata nella dimensione più grande che Instagram '
                                                    'offre. Un carosello diventa un file per diapositiva.')],
                                         'sections': [['Cosa ottieni',
                                                       'Ogni foto è salvata nella dimensione più grande che '
                                                       'Instagram offre per quel post. Un carosello con più '
                                                       'diapositive dà un file per diapositiva, numerato in '
                                                       'ordine, e le diapositive video sono salvate come MP4 '
                                                       'accanto alle foto.',
                                                       'Si possono scaricare solo i post pubblici. Questa pagina '
                                                       'non accede a Instagram. Scegli Audio (MP3) solo per il '
                                                       'suono di un video; su un post di foto salta le immagini.'],
                                                      ['Cosa questa pagina non fa',
                                                       'Non scarica Stories né Highlights. Non trasforma un '
                                                       'profilo in un elenco di tutte le foto. Se un post non è '
                                                       'disponibile, quella riga va in failures.txt e il resto '
                                                       'continua.',
                                                       'Vedi anche: <a '
                                                       'href="/instagram-carousel-downloader/">caroselli</a>, <a '
                                                       'href="/instagram-reels-downloader/">Reels</a>, <a '
                                                       'href="/how-to/instagram/">guida collettiva</a>.']],
                                         'faq': [('Ogni diapositiva di un carosello viene scaricata?',
                                                  'Sì. Ogni diapositiva è salvata come file proprio, numerata in '
                                                  'ordine.'),
                                                 ('In che dimensione sono salvate le foto?',
                                                  'Nella dimensione più grande che Instagram rende disponibile per '
                                                  'quel post.'),
                                                 ('Posso scaricare foto da un account privato?',
                                                  'No. Solo i post che chiunque può vedere senza accedere.'),
                                                 ('Devo usare Auto o MP3?',
                                                  'Auto. La modalità MP3 salta le foto.')],
                                         'tool': True},
        '/instagram-carousel-downloader/': {'title': 'Scaricare caroselli Instagram: ogni diapositiva',
                                            'desc': 'Scarica ogni diapositiva di un carosello pubblico di '
                                                    'Instagram, foto o video, da molti post alla volta, in uno '
                                                    'ZIP.',
                                            'h1': 'Downloader di caroselli Instagram per <span class="m">ogni '
                                                  'diapositiva</span>',
                                            'lead': 'Incolla link di caroselli pubblici di Instagram e salva ogni '
                                                    'diapositiva come file proprio, numerata in ordine, in uno '
                                                    'ZIP. Mescolali con Reels o altre reti.',
                                            'crumb': 'Caroselli di Instagram',
                                            'howto': [('Copia il link del carosello',
                                                       'Apri il post pubblico e copia il link. Un profilo o un '
                                                       'hashtag non bastano.'),
                                                      ('Incolla l’elenco',
                                                       'Aggiungi fino a 33 link, o mescolali con Reels e altre '
                                                       'reti. Lascia Auto.'),
                                                      ('Scarica lo ZIP',
                                                       'Ogni diapositiva è salvata come file proprio, in ordine, '
                                                       'in uno ZIP.')],
                                            'sections': [['Un file per diapositiva, nell’ordine originale',
                                                          'Un carosello pubblico è un post con più di una '
                                                          'diapositiva. Questa pagina le salva tutte: una foto '
                                                          'resta un’immagine e una diapositiva video è salvata '
                                                          'come MP4. I file sono numerati nello stesso ordine del '
                                                          'post.',
                                                          'La casella in alto è lo stesso strumento collettivo del '
                                                          '<a href="/instagram-downloader/">downloader di '
                                                          'Instagram</a>. Auto è la scelta giusta, perché Audio '
                                                          '(MP3) salta le foto e perderebbe le diapositive di '
                                                          'immagine.'],
                                                         ['Cosa questa pagina non fa',
                                                          'Non accede. Non scarica Stories né Highlights. Non '
                                                          'trasforma un profilo in un elenco di tutti i caroselli: '
                                                          'incolla i post che vuoi. Se un carosello non è '
                                                          'disponibile, quella riga va in failures.txt e il resto '
                                                          'continua.',
                                                          'Vedi anche: <a '
                                                          'href="/instagram-photo-downloader/">foto</a>, <a '
                                                          'href="/instagram-reels-downloader/">Reels</a>, <a '
                                                          'href="/instagram-to-mp3/">Instagram in MP3</a>.']],
                                            'faq': [('Ogni diapositiva diventa un file?',
                                                     'Sì. Le foto restano immagini e le diapositive video '
                                                     'diventano MP4, numerate nello stesso ordine.'),
                                                    ('Posso mescolare caroselli e Reels in uno ZIP?',
                                                     'Sì. Incollali nella stessa lista, fino a 33 nella pagina '
                                                     'gratuita, e lascia Auto.'),
                                                    ('Le Stories funzionano?',
                                                     'No. Questo sito non scarica Stories né Highlights di '
                                                     'Instagram.'),
                                                    ('Serve un account?',
                                                     'No. Si salvano solo i caroselli pubblici che si aprono senza '
                                                     'accedere.')],
                                            'tool': True},
        '/youtube-shorts-downloader/': {'title': 'Scaricare YouTube Shorts in blocco, in verticale',
                                        'desc': 'Scarica molti YouTube Shorts insieme come MP4 verticali, o il '
                                                'loro audio come MP3. Fino a 33 link e uno ZIP, senza account.',
                                        'h1': 'Downloader di YouTube Shorts per <span class="m">interi elenchi di '
                                              'Shorts</span>',
                                        'lead': 'Raccogli gli Shorts che ti servono, incolla tutti i link e '
                                                'ottieni ogni Short come MP4 verticale in una cartella, in uno '
                                                'ZIP.',
                                        'crumb': 'YouTube Shorts',
                                        'howto': [('Copia il link dello Short',
                                                   'Su YouTube tocca Condividi sullo Short, poi Copia link. I link '
                                                   'youtube.com/shorts/… funzionano.'),
                                                  ('Incolla fino a 33 link',
                                                   'Puoi mescolare Shorts con video orizzontali o altre reti. '
                                                   'Lascia Auto o Video (MP4).'),
                                                  ('Scarica lo ZIP',
                                                   'Ogni Short pubblico è salvato in verticale, fino a 720×1280 '
                                                   'nella pagina gratuita.')],
                                        'sections': [['Cosa ottieni',
                                                      'In questa pagina ogni Short è un MP4 fino a 720p sul lato '
                                                      'corto, quindi uno Short verticale può essere 720×1280, '
                                                      'oppure solo l’audio come MP3 a 192 kbps. Per i video '
                                                      'normali usa il <a href="/youtube-downloader/">downloader di '
                                                      'YouTube</a> o la pagina <a '
                                                      'href="/youtube-video-downloader/">YouTube in MP4</a>.',
                                                      'Gli Shorts con limite di età richiedono un accesso e non si '
                                                      'possono scaricare. Se YouTube chiede di confermare che non '
                                                      'sei un robot, aspetta un po’ e riprova quella riga.'],
                                                     ['Cosa questa pagina non fa',
                                                      'Non accede a Google. Non scarica un intero canale né '
                                                      'un’intera playlist: un link a uno Short in una playlist '
                                                      'salva solo quello Short. Le righe non riuscite vanno in '
                                                      'failures.txt.',
                                                      'Vedi anche: <a href="/youtube-to-mp3/">YouTube in MP3</a>, '
                                                      '<a href="/how-to/youtube/">guida collettiva YouTube</a>, <a '
                                                      'href="/tiktok-downloader/">TikTok</a>.']],
                                        'faq': [('Gli Shorts sono salvati in verticale?',
                                                 'Sì, nella stessa forma 9:16 di YouTube, fino a 720×1280 nella '
                                                 'pagina gratuita.'),
                                                ('Posso scaricare gli Shorts come MP3?',
                                                 'Sì. Scegli Audio (MP3) come formato, a 192 kbps.'),
                                                ('Quanti Shorts alla volta?',
                                                 'Fino a 33 su questo sito, in uno ZIP.'),
                                                ('E gli Shorts con limite di età?',
                                                 'Non si possono scaricare. Questo sito non accede a Google.')],
                                        'tool': True},
        '/youtube-video-downloader/': {'title': 'YouTube in MP4: salvare un elenco di video',
                                       'desc': 'YouTube in MP4 per molti link insieme. Il server unisce immagine e '
                                               'audio in un MP4, fino a 720p e circa 10 minuti, in uno ZIP.',
                                       'h1': 'YouTube in MP4',
                                       'lead': 'Incolla un elenco di link YouTube e salva ogni video pubblico come '
                                               'un MP4, o come MP3. La guida principale è il <a '
                                               'href="/youtube-downloader/">downloader di YouTube</a>.',
                                       'crumb': 'YouTube in MP4',
                                       'howto': [('Copia il link del video',
                                                  'Su YouTube tocca Condividi, poi Copia link. Funzionano '
                                                  'youtu.be/… e youtube.com/watch?v=…'),
                                                 ('Incolla fino a 33 link',
                                                  'Puoi mescolarli con Shorts o altre reti. Auto o Video (MP4) '
                                                  'tiene l’immagine.'),
                                                 ('Scarica lo ZIP',
                                                  'Il server unisce immagine e audio in un MP4, fino a 720p nella '
                                                  'pagina gratuita.')],
                                       'sections': [['Cosa ottieni',
                                                     'YouTube spesso tiene immagine e audio separati; il server li '
                                                     'unisce in un MP4. Su questo sito l’immagine più alta è 720p. '
                                                     'I video più lunghi di circa 10 minuti vengono rifiutati '
                                                     'nella pagina gratuita; Premium consente circa 60 minuti.',
                                                     'Un link a un video in una playlist scarica solo quel video, '
                                                     'non l’intera lista. Copia ogni video che vuoi, fino a 33 '
                                                     'nella pagina gratuita.'],
                                                    ['Cosa questa pagina non fa',
                                                     'Non accede a Google. I video con limite di età, solo per i '
                                                     'membri o privati non si possono salvare. Questa pagina non '
                                                     'offre il 4K. Per gli Shorts vedi il <a '
                                                     'href="/youtube-shorts-downloader/">downloader di Shorts</a>.',
                                                     'Vedi anche: <a href="/youtube-to-mp3/">YouTube in MP3</a>, '
                                                     '<a href="/how-to/youtube/">guida collettiva</a>, <a '
                                                     'href="/mp3-downloader/">MP3</a>.']],
                                       'faq': [('Posso scaricare YouTube in 4K?',
                                                'Non su questo sito. Il video si ferma a 720p nella pagina '
                                                'gratuita e a 1080p con Premium.'),
                                               ('Posso scaricare YouTube come MP3?',
                                                'Sì. Scegli Audio (MP3); il bitrate è 192 kbps.'),
                                               ('Un link di playlist scarica tutta la playlist?',
                                                'Un link a un video in una playlist scarica solo quel video.'),
                                               ('E i video con limite di età?',
                                                'Non si possono scaricare. Questo sito non accede a Google.')],
                                       'tool': True},
        '/mp3-downloader/': {'title': 'Downloader MP3: l’audio di tanti video in una volta',
                             'desc': 'Estrai MP3 da tanti video pubblici in una volta. Mescola YouTube, TikTok, '
                                     'Instagram e altro, fino a 33 link, in un ZIP.',
                             'h1': 'Downloader MP3 per <span class="m">tanti link in una volta</span>',
                             'lead': 'Scegli Audio (MP3) e incolla un elenco di video pubblici. Il suono viene '
                                     'salvato come MP3, fino a 33 link in una volta, in un ZIP. Puoi mescolare '
                                     'YouTube, TikTok, Instagram, Facebook, X, Vimeo e Dailymotion nello stesso '
                                     'elenco.',
                             'crumb': 'Downloader MP3',
                             'tool': True,
                             'howto': [('Copia i link dei video',
                                        'Copia gli indirizzi di video pubblici da YouTube, TikTok o un’altra rete '
                                        'supportata.'),
                                       ('Scegli Audio (MP3)',
                                        'Aggiungi ogni link o incolla un elenco in un campo. Imposta il formato su '
                                        'Audio (MP3).'),
                                       ('Scarica un ZIP',
                                        'Tocca Scarica. Il browser salva uno ZIP con gli MP3 che hanno '
                                        'funzionato.')],
                             'sections': [['Audio in blocco, non una conversione alla volta',
                                           'Le pagine “YouTube in MP3” da un solo link ti fanno ripetere gli '
                                           'stessi passi per ogni indirizzo. Questa è un downloader MP3 in blocco: '
                                           'aggiungi tanti link pubblici, tocca Scarica una volta e ottieni uno '
                                           'ZIP di file MP3. Un link senza suono, privato o più lungo del tuo '
                                           'piano finisce in failures.txt; il resto viene completato.',
                                           'Il controllo del formato è lo stesso della home. Audio (MP3) chiede al '
                                           'server di tenere il suono e scartare l’immagine. Funziona con i video '
                                           'pubblici delle reti sopra. Non sblocca audio a pagamento, solo per i '
                                           'membri o privato. Non scarica podcast né negozi di musica che '
                                           'richiedono l’accesso.'],
                                          ['Quando usare Auto',
                                           'Se l’elenco mescola video e post con foto, lascia Auto. Auto salva i '
                                           'video come MP4 (o come immagini, se sono foto). La modalità MP3 salta '
                                           'le immagini fisse, quindi una foto di Flickr o Instagram in un lotto '
                                           'MP3 non produce un file immagine.',
                                           'Vedi anche: <a href="/youtube-to-mp3/">YouTube in MP3</a>, <a '
                                           'href="/tiktok-to-mp3/">TikTok in MP3</a>, <a '
                                           'href="/limits/">limiti</a>, <a href="/">downloader video in '
                                           'blocco</a>.']],
                             'faq': [('Quali siti posso usare per l’MP3?',
                                      'Video pubblici di YouTube, TikTok, Instagram, Facebook, X, Vimeo, '
                                      'Dailymotion e altre reti che questo downloader può leggere. Mescolali in un '
                                      'solo elenco.'),
                                     ('Che qualità ha l’MP3?', 'Il server estrae l’audio come MP3 a 192 kbps.'),
                                     ('Posso convertire 33 link di YouTube in una volta?',
                                      'Sì, nella versione gratuita. Premium permette 100 link in una volta, con '
                                      '500 link al mese di calendario per un account connesso.'),
                                     ('Perché un post con foto è stato saltato?',
                                      'Audio (MP3) tiene il suono e salta le immagini fisse. Usa Auto se l’elenco '
                                      'include foto.')]},
        '/youtube-to-mp3/': {'title': 'YouTube in MP3: convertire tanti video in una volta',
                             'desc': 'Converti tanti video pubblici di YouTube in MP3 in una volta. Incolla fino a '
                                     '33 link, o mescola TikTok e altri, e salva un ZIP.',
                             'h1': 'YouTube in MP3 per <span class="m">un elenco intero in una volta</span>',
                             'lead': 'Incolla un elenco di link pubblici di YouTube o Shorts, scegli Audio (MP3) e '
                                     'salva uno ZIP di file audio. Puoi anche aggiungere video pubblici di TikTok '
                                     'o Instagram nello stesso lotto.',
                             'crumb': 'YouTube in MP3',
                             'tool': True,
                             'howto': [('Copia ogni link pubblico',
                                        'Copia un indirizzo watch, youtu.be o Shorts per ogni video pubblico.'),
                                       ('Scegli Audio (MP3)',
                                        'Aggiungi fino a 33 link, o mescola altre reti, e imposta il formato su '
                                        'Audio (MP3).'),
                                       ('Scarica lo ZIP',
                                        'Tocca Scarica. Il suono viene salvato come MP3 a 192 kbps in un solo '
                                        'ZIP.')],
                             'sections': [['Un elenco di link YouTube, uno ZIP di MP3',
                                           'Copia ogni link watch o Shorts (youtube.com/watch, youtu.be o '
                                           'youtube.com/shorts). Tocca Aggiungi link, oppure incolla più indirizzi '
                                           'in un campo: si dividono in righe. Imposta il formato su Audio (MP3) e '
                                           'tocca Scarica. L’immagine viene scartata; il suono viene salvato come '
                                           'MP3 a 192 kbps.',
                                           'I video solo per i membri, quelli privati e quelli con limite di età '
                                           'che chiedono l’accesso a Google non si possono convertire qui. Il sito '
                                           'non accede mai a YouTube. Un video più lungo del tuo piano viene '
                                           'rifiutato solo in quella riga.'],
                                          ['Non solo YouTube',
                                           'A differenza di un convertitore solo per YouTube, questo downloader '
                                           'può includere link di TikTok, Instagram o Vimeo nello stesso lotto '
                                           'MP3. È il disegno in blocco e multi-rete: un elenco, uno ZIP. Se vuoi '
                                           'anche le immagini o gli MP4, usa il <a '
                                           'href="/youtube-downloader/">downloader di video di YouTube</a> con '
                                           'Auto o Video (MP4).',
                                           'Vedi anche: <a href="/mp3-downloader/">downloader MP3</a>, <a '
                                           'href="/how-to/youtube/">guida YouTube in blocco</a>, <a '
                                           'href="/troubleshooting/">errori di download</a>.']],
                             'faq': [('Che qualità ha l’MP3?', '192 kbps, dalla traccia audio pubblica del video.'),
                                     ('Un link di playlist converte tutti i video?',
                                      'No. Se il link è un video in una playlist, viene convertito solo quel '
                                      'video. Copia ogni video che vuoi, fino a 33 nella versione gratuita.'),
                                     ('Posso mescolare TikTok o Instagram nello stesso ZIP di MP3?',
                                      'Sì. Incolla entrambi e scegli Audio (MP3).'),
                                     ('Perché un video è fallito?',
                                      'Può essere privato, solo per i membri, con limite di età o più lungo del '
                                      'tuo piano. Leggi quella riga e failures.txt.')]},
        '/tiktok-to-mp3/': {'title': 'TikTok in MP3: l’audio di tanti video in una volta',
                            'desc': 'Salva il suono di tanti video pubblici di TikTok come MP3 in una volta. '
                                    'Incolla fino a 33 link, o mescola altre reti, in un ZIP.',
                            'h1': 'TikTok in MP3 per <span class="m">tanti video in una volta</span>',
                            'lead': 'Incolla link di video pubblici di TikTok, scegli Audio (MP3) e salva il suono '
                                    'a 192 kbps in un ZIP. Puoi mescolare YouTube o altre reti nello stesso lotto. '
                                    'Non è una pagina solo per TikTok.',
                            'crumb': 'TikTok in MP3',
                            'tool': True,
                            'howto': [('Copia ogni video pubblico',
                                       'Nell’app tocca Condividi e poi Copia link. Vale anche un link breve '
                                       'vm.tiktok.com.'),
                                      ('Scegli Audio (MP3)',
                                       'Incolla fino a 33 link nel downloader o nella home e imposta il formato su '
                                       'Audio (MP3).'),
                                      ('Scarica lo ZIP',
                                       'Tocca Scarica e lascia la scheda aperta finché il browser non salva lo '
                                       'ZIP.')],
                            'sections': [['Tanti link TikTok, uno ZIP di MP3',
                                          'Apri il convertitore TikTok in MP3 o la <a href="/">home</a>, incolla '
                                          'fino a 33 link e scegli Audio (MP3). Il suono viene salvato a 192 kbps. '
                                          'Le presentazioni di foto vengono saltate in questa modalità; per quelle '
                                          'usa Auto nel <a href="/tiktok-photo-downloader/">downloader di foto di '
                                          'TikTok</a>.',
                                          'Una pagina solo per TikTok ti farebbe ripetere lo stesso passo per ogni '
                                          'indirizzo. Qui il lavoro è l’elenco, e una riga fallita non interrompe '
                                          'il resto. Le Storie di TikTok non sono supportate, perché il sito non '
                                          'accede.'],
                                         ['Mescolare le reti e i limiti',
                                          'Puoi aggiungere YouTube, Instagram o altre reti nello stesso ZIP di '
                                          'MP3. Nella versione gratuita: 33 link e circa 10 minuti per video. '
                                          'Premium (28 $ al mese o 120 $ all’anno) permette 100 link, circa 60 '
                                          'minuti e 500 link al mese di calendario con un account connesso.',
                                          'Vedi anche: <a href="/tiktok-downloader/">downloader di video '
                                          'TikTok</a>, <a href="/mp3-downloader/">downloader MP3</a>, <a '
                                          'href="/how-to/tiktok/">guida TikTok in blocco</a>, <a '
                                          'href="/compare-downloaders/">come differisce dagli strumenti da un solo '
                                          'link</a>.']],
                            'faq': [('È una pagina solo per TikTok?',
                                     'No. TikTok è una delle dodici reti e puoi mescolarle in un solo lotto MP3.'),
                                    ('Che qualità ha l’MP3?', '192 kbps, dalla traccia pubblica del video.'),
                                    ('Posso mescolare link di YouTube?',
                                     'Sì. Incolla entrambi e scegli Audio (MP3); ottieni un solo ZIP.'),
                                    ('E una presentazione di foto?',
                                     'La modalità MP3 salta le immagini fisse. Usa Auto nella pagina delle foto di '
                                     'TikTok.')]},
        '/vimeo-to-mp3/': {'title': 'Vimeo in MP3: l’audio di tanti video in una volta',
                           'desc': 'Converti video pubblici di Vimeo in MP3 a 192 kbps. Incolla fino a 33 link e '
                                   'salva il suono in un ZIP.',
                           'h1': 'Vimeo in MP3 per <span class="m">un elenco di video pubblici</span>',
                           'lead': 'Incolla link pubblici di Vimeo, scegli Audio (MP3) e salva il suono a 192 kbps '
                                   'in un ZIP. I video privati o protetti da password vengono saltati, perché il '
                                   'sito non accede. YouTube può stare nello stesso elenco.',
                           'crumb': 'Vimeo in MP3',
                           'tool': True,
                           'howto': [('Copia ogni link pubblico di Vimeo',
                                      'Apri il video pubblico e copia l’indirizzo di vimeo.com.'),
                                     ('Scegli Audio (MP3)',
                                      'Incolla fino a 33 link e imposta il formato su Audio (MP3). Puoi mescolare '
                                      'altre reti.'),
                                     ('Scarica lo ZIP',
                                      'Tocca Scarica. Ogni video pubblico diventa un MP3 a 192 kbps.')],
                           'sections': [['Solo il suono, da video pubblici di Vimeo',
                                         'Questa pagina estrae la traccia audio dei video pubblici di Vimeo e la '
                                         'salva come MP3 a 192 kbps. Non esporta un fotogramma fisso. Auto o Video '
                                         '(MP4) nel <a href="/vimeo-downloader/">downloader di Vimeo</a> mantiene '
                                         'l’immagine se ti serve.',
                                         'Il riquadro è lo stesso strumento in blocco. Puoi mescolare link di '
                                         'Vimeo con YouTube o altre reti in un lotto MP3, fino a 33 nella versione '
                                         'gratuita. Il sito non accede a Vimeo, quindi i video privati o protetti '
                                         'da password non si possono salvare.'],
                                        ['Limiti ed errori',
                                         'Un video più lungo del tuo piano (circa 10 minuti nella versione '
                                         'gratuita, circa 60 con Premium) viene rifiutato solo in quella riga. Se '
                                         'Vimeo chiede l’accesso o una password, quella riga indica il motivo e '
                                         'finisce in failures.txt; il resto del lotto continua. Conserva lo ZIP; '
                                         'le copie sul server vengono eliminate dopo circa un’ora.',
                                         'Vedi anche: <a href="/vimeo-downloader/">video di Vimeo</a>, <a '
                                         'href="/mp3-downloader/">downloader MP3</a>, <a '
                                         'href="/how-to/vimeo/">guida Vimeo in blocco</a>.']],
                           'faq': [('Che qualità ha l’MP3?', '192 kbps, dalla traccia pubblica del video.'),
                                   ('Posso convertire un video privato o con password?',
                                    'No. Non c’è una modalità per i video privati né un accesso a Vimeo.'),
                                   ('Si possono esportare fotogrammi fissi?',
                                    'No. Questa pagina salva solo il suono come MP3. Usa Auto o MP4 se vuoi il '
                                    'video.'),
                                   ('Posso mescolare YouTube nello stesso ZIP di MP3?',
                                    'Sì. Incolla entrambi e scegli Audio (MP3).')]},
        '/instagram-to-mp3/': {'title': 'Instagram in MP3: l’audio di Reel e video',
                               'desc': 'Salva il suono di Reel e video pubblici di Instagram come MP3 a 192 kbps. '
                                       'Incolla fino a 33 link e scarica un ZIP.',
                               'h1': 'Instagram in MP3 per <span class="m">Reel e video pubblici</span>',
                               'lead': 'Incolla Reel o post video pubblici, scegli Audio (MP3) e salva il suono a '
                                       '192 kbps in un ZIP. Le foto vengono saltate in questa modalità. Il sito '
                                       'non accede, quindi non converte Storie né Storie in evidenza.',
                               'crumb': 'Instagram in MP3',
                               'tool': True,
                               'howto': [('Copia ogni Reel o video pubblico',
                                          'Nell’app tocca l’aeroplanino o i tre puntini e scegli Copia link.'),
                                         ('Scegli Audio (MP3)',
                                          'Incolla fino a 33 link e imposta il formato su Audio (MP3). Le foto '
                                          'verranno saltate.'),
                                         ('Scarica lo ZIP',
                                          'Tocca Scarica. Ogni video pubblico diventa un MP3 a 192 kbps.')],
                               'sections': [['Suono da Reel e post video pubblici',
                                             'Audio (MP3) estrae la traccia di un Reel o di un video pubblico e la '
                                             'salva a 192 kbps. Salta le foto e le slide fisse di un carosello. Se '
                                             'l’elenco include anche foto, usa Auto nel <a '
                                             'href="/instagram-downloader/">downloader di Instagram</a> o nella '
                                             'pagina delle <a href="/instagram-photo-downloader/">foto</a>.',
                                             'Puoi mescolare Reel con video di YouTube o TikTok nello stesso lotto '
                                             'MP3, fino a 33 nella versione gratuita. Il sito non accede a '
                                             'Instagram. Storie, Storie in evidenza e account privati non vengono '
                                             'convertiti.'],
                                            ['Limiti ed errori',
                                             'Se Instagram limita le richieste, quella riga indica il motivo; '
                                             'aspetta qualche minuto e riprova solo i link falliti. Un video più '
                                             'lungo del tuo piano viene rifiutato in quella riga. Il resto del '
                                             'lotto continua. Conserva lo ZIP; le copie sul server vengono '
                                             'eliminate dopo circa un’ora.',
                                             'Vedi anche: <a href="/instagram-reels-downloader/">Reel</a>, <a '
                                             'href="/mp3-downloader/">downloader MP3</a>, <a '
                                             'href="/how-to/instagram/">guida Instagram in blocco</a>.']],
                               'faq': [('Che qualità ha l’MP3?',
                                        '192 kbps, dalla traccia pubblica del Reel o del video.'),
                                       ('Posso convertire Storie o Storie in evidenza?',
                                        'No. Il sito non accede a Instagram, quindi vengono saltate.'),
                                       ('E una foto o un carosello?',
                                        'La modalità MP3 salta le immagini fisse. Usa Auto per salvare le slide.'),
                                       ('Posso mescolare YouTube nello stesso ZIP?',
                                        'Sì. Incolla entrambi e scegli Audio (MP3).')]},
        '/facebook-to-mp3/': {'title': 'Facebook in MP3: l’audio di video pubblici',
                              'desc': 'Salva il suono dei video pubblici di Facebook come MP3 a 192 kbps. Incolla '
                                      'fino a 33 link e scarica un ZIP. Senza accesso.',
                              'h1': 'Facebook in MP3 per <span class="m">video pubblici</span>',
                              'lead': 'Incolla video pubblici di Facebook, scegli Audio (MP3) e salva il suono a '
                                      '192 kbps in un ZIP. Il sito non accede, quindi i video solo per amici o di '
                                      'un gruppo chiuso vengono saltati. Puoi mescolare YouTube nello stesso '
                                      'elenco.',
                              'crumb': 'Facebook in MP3',
                              'tool': True,
                              'howto': [('Copia ogni video pubblico',
                                         'Usa Condividi su un video che chiunque può aprire, poi Copia link '
                                         '(facebook.com o fb.watch).'),
                                        ('Scegli Audio (MP3)',
                                         'Incolla fino a 33 link, mescolati con altre reti se vuoi, e imposta '
                                         'MP3.'),
                                        ('Scarica lo ZIP',
                                         'Ogni video pubblico diventa un MP3 a 192 kbps in un solo archivio.')],
                              'sections': [['Suono da video pubblici di Facebook',
                                            'Audio (MP3) estrae la traccia di un video pubblico di Facebook e la '
                                            'salva a 192 kbps. Salta i post con foto; per quelli usa Auto nel <a '
                                            'href="/facebook-photo-downloader/">downloader di foto di '
                                            'Facebook</a>.',
                                            'Il riquadro è lo stesso strumento del <a '
                                            'href="/facebook-downloader/">downloader di Facebook</a>. Puoi '
                                            'mescolare link video di Facebook con YouTube o altre reti in un lotto '
                                            'MP3, fino a 33 nella versione gratuita. Il sito non accede mai a '
                                            'Facebook, quindi non si possono salvare video solo per amici, di '
                                            'gruppi privati o post che appaiono solo dopo l’accesso.'],
                                           ['Limiti ed errori',
                                            'Facebook spesso rifiuta le visite da un indirizzo di data center. '
                                            'Quando succede, la riga indica il motivo, l’indirizzo finisce in '
                                            'failures.txt e il resto del lotto continua. La versione gratuita '
                                            'limita ogni video a circa 10 minuti. Premium permette circa 60 '
                                            'minuti. Conserva lo ZIP; le copie sul server vengono eliminate dopo '
                                            'circa un’ora.',
                                            'Vedi anche: <a href="/facebook-downloader/">video di Facebook</a>, <a '
                                            'href="/facebook-photo-downloader/">foto di Facebook</a>, <a '
                                            'href="/mp3-downloader/">downloader MP3</a>, <a '
                                            'href="/how-to/facebook/">guida Facebook in blocco</a>.']],
                              'faq': [('Che qualità ha l’MP3?',
                                       '192 kbps, dalla traccia audio pubblica del video.'),
                                      ('Posso convertire un video privato di Facebook?',
                                       'No. Non c’è una modalità per i video privati né un accesso a Facebook.'),
                                      ('E i post con foto?',
                                       'La modalità MP3 salta le immagini. Usa Auto nella pagina delle foto di '
                                       'Facebook.'),
                                      ('Posso mescolare Facebook e YouTube in uno ZIP di MP3?',
                                       'Sì. Incolla entrambi e scegli Audio (MP3).')]},
        '/facebook-photo-downloader/': {'title': 'Scaricare foto di Facebook, pubbliche e in blocco',
                                        'desc': 'Scarica post con foto pubbliche di Facebook in blocco. Incolla '
                                                'fino a 33 link e salva le immagini in un ZIP, senza accesso.',
                                        'h1': 'Downloader di foto di Facebook per <span class="m">immagini '
                                              'pubbliche</span>',
                                        'lead': 'Incolla post con foto pubbliche di Facebook e salva le immagini '
                                                'in un ZIP, fino a 33 link. Puoi mescolarle con video o altre '
                                                'reti. Il sito non accede.',
                                        'crumb': 'Foto di Facebook',
                                        'tool': True,
                                        'howto': [('Copia ogni post con foto pubblica',
                                                   'Apri la foto pubblica e copia il link (Condividi e Copia link, '
                                                   'oppure la barra: facebook.com).'),
                                                  ('Aggiungi fino a 33 link',
                                                   'Incollali nel downloader o nella home. Puoi mescolare altre '
                                                   'reti. Lascia Auto.'),
                                                  ('Scarica lo ZIP',
                                                   'Tocca Scarica. Ogni foto pubblica viene salvata come immagine '
                                                   'in uno ZIP.')],
                                        'sections': [['Post con foto pubbliche, uno ZIP',
                                                      'Questa pagina salva i post con foto pubbliche di Facebook '
                                                      'come immagini. Lascia Auto, così le foto restano foto. Se '
                                                      'un link è un video, Auto lo salva come MP4; la modalità '
                                                      'Audio (MP3) salta le immagini, quindi non usarla per un '
                                                      'lotto di foto.',
                                                      'Il riquadro è lo stesso strumento in blocco del <a '
                                                      'href="/facebook-downloader/">downloader di Facebook</a>. '
                                                      'Puoi mescolare foto di Facebook con Instagram, Flickr o '
                                                      'altre reti, fino a 33 nella versione gratuita.'],
                                                     ['Come copiare il link',
                                                      'Apri il post pubblico e copia l’indirizzo. Nell’app usa '
                                                      'Condividi e Copia link. Controlla il link in una finestra '
                                                      'privata: se Facebook chiede l’accesso, nemmeno questo sito '
                                                      'può aprirlo. I post solo per amici o in un gruppo chiuso '
                                                      'vengono saltati.'],
                                                     ['Cosa questa pagina non fa',
                                                      'Non accede a Facebook. Non apre interi album né un profilo '
                                                      'da un solo link: copia ogni post che vuoi. Non consegna una '
                                                      'copia SD e una HD di un video; da un video pubblico salva '
                                                      'un solo file, il migliore, in HD se esiste.',
                                                      'Vedi anche: <a href="/facebook-downloader/">video di '
                                                      'Facebook</a>, <a href="/facebook-to-mp3/">Facebook in '
                                                      'MP3</a>, <a href="/how-to/facebook/">guida Facebook in '
                                                      'blocco</a>.']],
                                        'faq': [('Serve un account Facebook?',
                                                 'No. Vengono salvate solo le foto che si aprono senza accesso.'),
                                                ('Posso scaricare un intero album con un link?',
                                                 'No. Aggiungi il link di ogni post pubblico, fino a 33 nella '
                                                 'versione gratuita.'),
                                                ('Posso mescolare video o Instagram nello stesso ZIP?',
                                                 'Sì. Lascia Auto, così le foto restano immagini e i video MP4.'),
                                                ('Perché una foto è stata saltata?',
                                                 'Può essere solo per amici, in un gruppo chiuso o richiedere '
                                                 'l’accesso. Leggi quella riga e failures.txt.')]},
        '/reddit-image-downloader/': {'title': 'Scaricare immagini di Reddit e delle gallerie',
                                      'desc': 'Scarica immagini pubbliche di Reddit e slide delle gallerie in '
                                              'blocco. Incolla fino a 33 link di post e salva le foto in un ZIP.',
                                      'h1': 'Downloader di immagini Reddit per <span class="m">post e '
                                            'gallerie</span>',
                                      'lead': 'Salva immagini pubbliche di Reddit e ogni elemento di una galleria '
                                              'in un ZIP, fino a 33 link, senza accesso. I post di solo testo non '
                                              'hanno un file. Puoi mescolare YouTube o Imgur nello stesso elenco.',
                                      'crumb': 'Immagini di Reddit',
                                      'tool': True,
                                      'howto': [('Copia ogni post pubblico',
                                                 'Apri il post e copia l’indirizzo di reddit.com (o il link breve '
                                                 'che mostra Reddit).'),
                                                ('Incolla fino a 33 link',
                                                 'Puoi mescolare gallerie, foto singole e altre reti. Lascia '
                                                 'Auto.'),
                                                ('Scarica lo ZIP',
                                                 'Ogni immagine pubblica e ogni slide di galleria viene salvata '
                                                 'come file a sé.')],
                                      'sections': [['Immagini e gallerie, non i post di solo testo',
                                                    'Questa pagina salva le immagini dei post pubblici di Reddit. '
                                                    'Una galleria viene salvata come un file per elemento, in '
                                                    'ordine, se lasci Auto. Un post di solo testo non produce file '
                                                    'e quella riga finisce in failures.txt; il resto del lotto '
                                                    'viene completato.',
                                                    'Il riquadro è lo stesso strumento del <a '
                                                    'href="/reddit-downloader/">downloader di Reddit</a>. Puoi '
                                                    'mescolare immagini di Reddit con Imgur, Flickr o video di '
                                                    'YouTube, fino a 33 nella versione gratuita. Non serve un '
                                                    'account Reddit.'],
                                                   ['Cosa questa pagina non fa',
                                                    'Non accede a Reddit. Non esplora un intero subreddit e non '
                                                    'salva i commenti. Se un post è privato, è stato eliminato o '
                                                    'Reddit chiede l’accesso, quella riga indica il motivo.',
                                                    'Vedi anche: <a href="/reddit-downloader/">video di '
                                                    'Reddit</a>, <a href="/how-to/reddit/">guida Reddit in '
                                                    'blocco</a>, <a href="/troubleshooting/">errori di '
                                                    'download</a>.']],
                                      'faq': [('Serve un account Reddit?',
                                               'No. Vengono salvati solo i post che si aprono senza accesso.'),
                                              ('E una galleria?',
                                               'Ogni immagine o video della galleria pubblica viene salvato come '
                                               'file a sé, in ordine.'),
                                              ('E se il post è solo testo?',
                                               'Allora non c’è un file da salvare. Quella riga finisce in '
                                               'failures.txt; il resto viene completato.'),
                                              ('Posso mescolare Imgur o YouTube?',
                                               'Sì. Lascia Auto, così ogni tipo di file resta corretto, in un '
                                               'ZIP.')]},
        '/pinterest-video-downloader/': {'title': 'Scaricare video di Pinterest: Pin video pubblici',
                                         'desc': 'Scarica Pin video pubblici di Pinterest in blocco. Incolla fino '
                                                 'a 33 link di Pin e salva i video come MP4 in un ZIP.',
                                         'h1': 'Downloader di video Pinterest per <span class="m">Pin video '
                                               'pubblici</span>',
                                         'lead': 'Incolla Pin video pubblici di Pinterest e salvali come MP4 in un '
                                                 'ZIP, fino a 33 link. Il link di una bacheca o di un profilo non '
                                                 'scarica tutti i Pin. Puoi mescolare YouTube o altre reti.',
                                         'crumb': 'Video di Pinterest',
                                         'tool': True,
                                         'howto': [('Copia il link di ogni Pin video',
                                                    'Apri il Pin pubblico e copia il suo indirizzo, non quello '
                                                    'della bacheca o del profilo.'),
                                                   ('Aggiungi fino a 33 link',
                                                    'Incollali nel downloader. Puoi mescolare altre reti. Lascia '
                                                    'Auto o Video (MP4).'),
                                                   ('Scarica lo ZIP',
                                                    'Ogni Pin video pubblico viene salvato come MP4 in un solo '
                                                    'ZIP.')],
                                         'sections': [['Pin video, non un’intera bacheca',
                                                       'Questa pagina salva i Pin video pubblici come MP4. Lascia '
                                                       'Auto o scegli Video (MP4). Se scegli Audio (MP3), viene '
                                                       'salvato solo il suono a 192 kbps. Una bacheca, un profilo '
                                                       'o una ricerca non vengono esplorati: copia ogni Pin che '
                                                       'vuoi, fino a 33 nella versione gratuita.',
                                                       'Il riquadro è lo stesso strumento del <a '
                                                       'href="/pinterest-downloader/">downloader di Pinterest</a>. '
                                                       'Puoi mescolare Pin video con Pin foto, Flickr o YouTube '
                                                       'nello stesso ZIP.'],
                                                      ['Cosa questa pagina non fa',
                                                       'Non accede a Pinterest. Se Pinterest chiede l’accesso per '
                                                       'vedere il Pin, nemmeno questo sito lo apre. “Pubblico” non '
                                                       'è un permesso di ripubblicare. Scarica solo ciò che hai il '
                                                       'diritto di salvare.',
                                                       'Vedi anche: <a href="/pinterest-downloader/">downloader di '
                                                       'Pinterest</a>, <a href="/how-to/pinterest/">guida '
                                                       'Pinterest in blocco</a>, <a href="/terms/">termini</a>.']],
                                         'faq': [('Posso scaricare un’intera bacheca con un link?',
                                                  'No. Aggiungi il link di ogni Pin pubblico, fino a 33 nella '
                                                  'versione gratuita.'),
                                                 ('Valgono anche i Pin foto?',
                                                  'Sì, se lasci Auto. Questa pagina è pensata per i Pin video; le '
                                                  'foto vengono salvate come immagini.'),
                                                 ('Posso salvare solo il suono di un Pin video?',
                                                  'Sì. Scegli Audio (MP3); il suono viene salvato a 192 kbps.'),
                                                 ('Perché un Pin è stato saltato?',
                                                  'Può essere privato, essere stato eliminato o il link portava a '
                                                  'una bacheca. Leggi quella riga e failures.txt.')]},
        '/twitter-photo-downloader/': {'title': 'Scaricare foto di X (Twitter) da post pubblici',
                                       'desc': 'Scarica immagini da post pubblici di X (Twitter) in blocco. '
                                               'Incolla fino a 33 link e salva le foto in un ZIP.',
                                       'h1': 'Downloader di foto di X per <span class="m">post pubblici</span>',
                                       'lead': 'Salva le immagini dei post pubblici di X (Twitter) in un ZIP, fino '
                                               'a 33 link. Se un post ha più immagini, ognuna viene salvata come '
                                               'file a sé. Valgono x.com e twitter.com. Il sito non accede.',
                                       'crumb': 'Foto di X',
                                       'tool': True,
                                       'howto': [('Copia ogni post pubblico',
                                                  'Nell’app tocca Condividi e poi Copia link, oppure copia '
                                                  'l’indirizzo di x.com o twitter.com.'),
                                                 ('Incolla fino a 33 link',
                                                  'Puoi mescolare foto, video e altre reti. Lascia Auto.'),
                                                 ('Scarica lo ZIP',
                                                  'Ogni immagine pubblica viene salvata come file a sé in un solo '
                                                  'ZIP.')],
                                       'sections': [['Immagini dai post pubblici',
                                                     'Questa pagina salva le immagini dei post pubblici di X. Se '
                                                     'un post ha più foto, ognuna diventa un file, in ordine, se '
                                                     'lasci Auto. Un video nello stesso post viene salvato come '
                                                     'MP4. La modalità Audio (MP3) salta le immagini fisse.',
                                                     'Il riquadro è lo stesso strumento del <a '
                                                     'href="/twitter-downloader/">downloader di X</a>. Valgono gli '
                                                     'indirizzi di x.com e twitter.com. Puoi mescolare post di X '
                                                     'con Instagram o Reddit, fino a 33 nella versione gratuita. '
                                                     'Un thread o un profilo non viene esplorato per intero: copia '
                                                     'ogni post che vuoi.'],
                                                    ['Cosa questa pagina non fa',
                                                     'Non accede. Non apre account protetti. Non scarica un '
                                                     'profilo o un intero thread da un solo link. Se un browser '
                                                     'senza account non apre il post, nemmeno questo downloader '
                                                     'può farlo.',
                                                     'Vedi anche: <a href="/twitter-downloader/">video di X</a>, '
                                                     '<a href="/how-to/x/">guida X in blocco</a>, <a '
                                                     'href="/troubleshooting/">errori di download</a>.']],
                                       'faq': [('Valgono i link di x.com e twitter.com?',
                                                'Sì. Entrambi puntano allo stesso post pubblico e vengono '
                                                'accettati.'),
                                               ('E se un post ha più immagini?',
                                                'Ogni immagine pubblica viene salvata come file a sé nello ZIP.'),
                                               ('Posso scaricare da un account protetto?',
                                                'No. Il sito non accede, quindi salva solo i post che si aprono '
                                                'senza account.'),
                                               ('Posso mescolare Instagram o Reddit?',
                                                'Sì. Lascia Auto, così le foto restano immagini, in un ZIP.')]},
        '/tiktok-photo-downloader/': {'title': 'Scaricare foto di TikTok: presentazioni pubbliche',
                                      'desc': 'Scarica presentazioni di foto pubbliche di TikTok in blocco. '
                                              'Incolla fino a 33 link e salva ogni immagine in un ZIP.',
                                      'h1': 'Downloader di foto TikTok per <span class="m">presentazioni '
                                            'pubbliche</span>',
                                      'lead': 'Salva ogni immagine di una pubblicazione di foto pubblica di '
                                              'TikTok. Incolla fino a 33 link e ottieni le slide in un ZIP, da '
                                              'sole o mescolate con video.',
                                      'crumb': 'Foto di TikTok',
                                      'tool': True,
                                      'howto': [('Copia ogni pubblicazione di foto',
                                                 'Tocca Condividi e poi Copia link. I link brevi vm.tiktok.com '
                                                 'valgono anche.'),
                                                ('Incolla fino a 33 link',
                                                 'Le pubblicazioni di foto possono condividere il lotto con video '
                                                 'di TikTok o altre reti.'),
                                                ('Scarica lo ZIP',
                                                 'Lascia Auto, così ogni slide pubblica resta un’immagine.')],
                                      'sections': [['Pubblicazioni di foto, slide per slide',
                                                    'Alcune pubblicazioni pubbliche di TikTok sono presentazioni '
                                                    'di foto, non video. Questa pagina salva ogni immagine come '
                                                    'file a sé, nell’ordine della presentazione, quando TikTok '
                                                    'mostra la pubblicazione senza accesso. Lascia Auto. Audio '
                                                    '(MP3) salta le immagini fisse, quindi non è il formato adatto '
                                                    'a una pubblicazione di foto.',
                                                    'Il riquadro è lo stesso strumento in blocco del <a '
                                                    'href="/tiktok-downloader/">downloader di TikTok</a>. Puoi '
                                                    'mescolare pubblicazioni di foto con video TikTok abituali, o '
                                                    'con Instagram e YouTube, fino a 33 nella versione gratuita. I '
                                                    'link brevi vm.tiktok.com funzionano come gli indirizzi '
                                                    'completi.'],
                                                   ['Cosa questa pagina non fa',
                                                    'Non accede a TikTok. Le pubblicazioni private ed eliminate '
                                                    'vengono saltate. Non scarica un intero profilo. Se TikTok '
                                                    'nasconde una presentazione fino all’accesso, quella riga '
                                                    'indica il motivo e finisce in failures.txt; le altre vengono '
                                                    'completate.',
                                                    'Vedi anche: <a href="/tiktok-downloader/">video di '
                                                    'TikTok</a>, <a href="/tiktok-to-mp3/">TikTok in MP3</a>, <a '
                                                    'href="/how-to/tiktok/">guida TikTok in blocco</a>.']],
                                      'faq': [('Le slide vengono salvate separatamente?',
                                               'Sì. Ogni slide pubblica diventa un file a sé, in ordine.'),
                                              ('Posso mescolare pubblicazioni di foto con video TikTok?',
                                               'Sì. Lascia Auto, così le immagini restano foto e i video MP4.'),
                                              ('I link brevi vm.tiktok.com valgono?',
                                               'Sì. Vengono accettati sia i link brevi sia quelli completi.'),
                                              ('Posso usare Audio (MP3) su una pubblicazione di foto?',
                                               'No. La modalità MP3 salta le immagini fisse. Usa Auto per le '
                                               'presentazioni di foto.')]}},
 'id': {'/instagram-reels-downloader/': {'title': 'Unduh Reels Instagram: banyak sekaligus',
                                         'desc': 'Unduh Reels Instagram publik sekaligus. Tempel hingga 33 tautan '
                                                 'dan simpan setiap Reel sebagai MP4 dalam satu ZIP, tanpa masuk '
                                                 'akun.',
                                         'h1': 'Pengunduh Reels Instagram untuk <span class="m">banyak Reels '
                                               'sekaligus</span>',
                                         'lead': 'Simpan Reels Instagram publik berlusin-lusin. Tempel tautannya, '
                                                 'tekan Unduh, dan dapatkan setiap Reel sebagai MP4 dalam satu '
                                                 'ZIP.',
                                         'crumb': 'Reels Instagram',
                                         'howto': [('Salin tautan Reel',
                                                    'Di Instagram, buka Reel, ketuk ikon pesawat atau tiga titik, '
                                                    'lalu Salin tautan.'),
                                                   ('Tambahkan hingga 33 tautan',
                                                    'Anda dapat mencampur Reels dengan foto, karousel, atau '
                                                    'jaringan lain. Biarkan Auto atau Video (MP4).'),
                                                   ('Unduh ZIP',
                                                    'Setiap Reel publik disimpan sebagai MP4, hingga 720p di '
                                                    'halaman gratis.')],
                                         'sections': [['Yang Anda dapatkan',
                                                       'Setiap Reel disimpan sebagai MP4, diberi nama dari akun '
                                                       'dan keterangan, hingga 720p di halaman gratis. Premium '
                                                       'memungkinkan 1080p. Jika hanya ingin suaranya, pilih Audio '
                                                       '(MP3) pada 192 kbps.',
                                                       'Tautan ke pos biasa juga berlaku: video disimpan sebagai '
                                                       'video, foto sebagai gambar, dan karousel slide demi slide. '
                                                       'Untuk foto, lihat <a '
                                                       'href="/instagram-photo-downloader/">pengunduh foto</a>.'],
                                                      ['Yang tidak dilakukan halaman ini',
                                                       'Tidak masuk ke Instagram. Tidak mengunduh Stories atau '
                                                       'Highlights. Jika Instagram hanya menampilkan Reel setelah '
                                                       'masuk, baris itu menampilkan alasan dan masuk ke '
                                                       'failures.txt; sisa batch tetap berjalan.',
                                                       'Lihat juga: <a href="/instagram-downloader/">pengunduh '
                                                       'Instagram</a>, <a href="/instagram-to-mp3/">Instagram ke '
                                                       'MP3</a>, <a href="/how-to/instagram/">panduan '
                                                       'massal</a>.']],
                                         'faq': [('Berapa banyak Reels yang dapat saya unduh sekaligus?',
                                                  'Hingga 33 di halaman ini, dalam satu ZIP.'),
                                                 ('Apakah disimpan dalam kualitas penuh?',
                                                  'Hingga 720p sebagai MP4 di halaman gratis. Premium di situs ini '
                                                  'memungkinkan hingga 1080p.'),
                                                 ('Perlukah akun Instagram?',
                                                  'Tidak. Hanya Reels publik yang diunduh, tanpa masuk.'),
                                                 ('Bisakah saya hanya menyimpan suara Reel?',
                                                  'Ya. Pilih Audio (MP3) sebagai format.')],
                                         'tool': True},
        '/instagram-photo-downloader/': {'title': 'Unduh foto Instagram, termasuk karousel',
                                         'desc': 'Unduh foto Instagram publik dan setiap slide karousel dalam '
                                                 'ukuran penuh. Hingga 33 tautan dan satu ZIP.',
                                         'h1': 'Pengunduh foto Instagram, <span class="m">termasuk karousel</span>',
                                         'lead': 'Simpan foto dari pos Instagram publik dalam ukuran penuh: satu '
                                                 'gambar atau setiap slide karousel, dari banyak pos sekaligus.',
                                         'crumb': 'Foto Instagram',
                                         'howto': [('Salin tautan pos',
                                                    'Di Instagram, buka pos, ketuk ikon pesawat atau tiga titik, '
                                                    'lalu Salin tautan.'),
                                                   ('Tambahkan hingga 33 tautan',
                                                    'Anda dapat mencampur foto dengan Reels atau jaringan lain. '
                                                    'Biarkan Auto; mode MP3 melewati foto.'),
                                                   ('Unduh ZIP',
                                                    'Setiap foto disimpan dalam ukuran terbesar yang ditawarkan '
                                                    'Instagram. Karousel menjadi satu berkas per slide.')],
                                         'sections': [['Yang Anda dapatkan',
                                                       'Setiap foto disimpan dalam ukuran terbesar yang ditawarkan '
                                                       'Instagram untuk pos itu. Karousel dengan beberapa slide '
                                                       'memberi satu berkas per slide, bernomor urut, dan slide '
                                                       'video disimpan sebagai MP4 di samping foto.',
                                                       'Hanya pos publik yang dapat diunduh. Halaman ini tidak '
                                                       'masuk ke Instagram. Pilih Audio (MP3) hanya untuk suara '
                                                       'video; pada pos foto, itu melewati gambar.'],
                                                      ['Yang tidak dilakukan halaman ini',
                                                       'Tidak mengunduh Stories atau Highlights. Tidak mengubah '
                                                       'profil menjadi daftar semua foto. Jika suatu pos tidak '
                                                       'tersedia, baris itu masuk ke failures.txt dan sisanya '
                                                       'tetap berjalan.',
                                                       'Lihat juga: <a '
                                                       'href="/instagram-carousel-downloader/">karousel</a>, <a '
                                                       'href="/instagram-reels-downloader/">Reels</a>, <a '
                                                       'href="/how-to/instagram/">panduan massal</a>.']],
                                         'faq': [('Apakah setiap slide karousel diunduh?',
                                                  'Ya. Setiap slide disimpan sebagai berkas sendiri, bernomor '
                                                  'urut.'),
                                                 ('Dalam ukuran berapa foto disimpan?',
                                                  'Dalam ukuran terbesar yang disediakan Instagram untuk pos itu.'),
                                                 ('Bisakah saya mengunduh foto dari akun pribadi?',
                                                  'Tidak. Hanya pos yang dapat dilihat siapa pun tanpa masuk.'),
                                                 ('Haruskah saya memakai Auto atau MP3?',
                                                  'Auto. Mode MP3 melewati foto.')],
                                         'tool': True},
        '/instagram-carousel-downloader/': {'title': 'Unduh karousel Instagram: setiap slidenya',
                                            'desc': 'Unduh setiap slide karousel Instagram publik, foto atau '
                                                    'video, dari banyak pos sekaligus, dalam satu ZIP.',
                                            'h1': 'Pengunduh karousel Instagram untuk <span class="m">setiap '
                                                  'slide</span>',
                                            'lead': 'Tempel tautan karousel Instagram publik dan simpan setiap '
                                                    'slide sebagai berkas sendiri, bernomor urut, dalam satu ZIP. '
                                                    'Campur dengan Reels atau jaringan lain.',
                                            'crumb': 'Karousel Instagram',
                                            'howto': [('Salin tautan karousel',
                                                       'Buka pos publik lalu salin tautannya. Profil atau hashtag '
                                                       'tidak cukup.'),
                                                      ('Tempel daftar',
                                                       'Tambahkan hingga 33 tautan, atau campur dengan Reels dan '
                                                       'jaringan lain. Biarkan Auto.'),
                                                      ('Unduh ZIP',
                                                       'Setiap slide disimpan sebagai berkas sendiri, berurutan, '
                                                       'dalam satu ZIP.')],
                                            'sections': [['Satu berkas per slide, dalam urutan asli',
                                                          'Karousel publik adalah pos dengan lebih dari satu '
                                                          'slide. Halaman ini menyimpan semuanya: foto tetap '
                                                          'gambar, slide video disimpan sebagai MP4. Berkas diberi '
                                                          'nomor dalam urutan yang sama seperti di pos.',
                                                          'Kotak di atas adalah alat massal yang sama seperti <a '
                                                          'href="/instagram-downloader/">pengunduh Instagram</a>. '
                                                          'Auto adalah pilihan yang tepat, karena Audio (MP3) '
                                                          'melewati foto dan akan menghilangkan slide gambar.'],
                                                         ['Yang tidak dilakukan halaman ini',
                                                          'Tidak masuk akun. Tidak mengunduh Stories atau '
                                                          'Highlights. Tidak mengubah profil menjadi daftar semua '
                                                          'karousel: tempel pos yang Anda inginkan. Jika karousel '
                                                          'tidak tersedia, baris itu masuk ke failures.txt dan '
                                                          'sisanya tetap berjalan.',
                                                          'Lihat juga: <a '
                                                          'href="/instagram-photo-downloader/">foto</a>, <a '
                                                          'href="/instagram-reels-downloader/">Reels</a>, <a '
                                                          'href="/instagram-to-mp3/">Instagram ke MP3</a>.']],
                                            'faq': [('Apakah setiap slide menjadi berkas sendiri?',
                                                     'Ya. Foto tetap gambar dan slide video menjadi MP4, bernomor '
                                                     'dalam urutan yang sama.'),
                                                    ('Bisakah saya mencampur karousel dengan Reels dalam satu ZIP?',
                                                     'Ya. Tempel keduanya dalam daftar yang sama, hingga 33 di '
                                                     'halaman gratis, dan biarkan Auto.'),
                                                    ('Apakah Stories berfungsi?',
                                                     'Tidak. Situs ini tidak mengunduh Stories atau Highlights '
                                                     'Instagram.'),
                                                    ('Perlukah akun?',
                                                     'Tidak. Hanya karousel publik yang terbuka tanpa masuk yang '
                                                     'disimpan.')],
                                            'tool': True},
        '/youtube-shorts-downloader/': {'title': 'Unduh YouTube Shorts sekaligus, vertikal',
                                        'desc': 'Unduh banyak YouTube Shorts sekaligus sebagai MP4 vertikal, atau '
                                                'suaranya sebagai MP3. Hingga 33 tautan dan satu ZIP, tanpa akun.',
                                        'h1': 'Pengunduh YouTube Shorts untuk <span class="m">seluruh daftar '
                                              'Shorts</span>',
                                        'lead': 'Kumpulkan Shorts yang Anda butuhkan, tempel semua tautannya, dan '
                                                'dapatkan setiap Short sebagai MP4 vertikal dalam satu folder, '
                                                'dalam satu ZIP.',
                                        'crumb': 'YouTube Shorts',
                                        'howto': [('Salin tautan Short',
                                                   'Di YouTube, ketuk Bagikan pada Short, lalu Salin tautan. '
                                                   'Tautan youtube.com/shorts/… berfungsi.'),
                                                  ('Tempel hingga 33 tautan',
                                                   'Anda dapat mencampur Shorts dengan video horizontal atau '
                                                   'jaringan lain. Biarkan Auto atau Video (MP4).'),
                                                  ('Unduh ZIP',
                                                   'Setiap Short publik disimpan secara vertikal, hingga 720×1280 '
                                                   'di halaman gratis.')],
                                        'sections': [['Yang Anda dapatkan',
                                                      'Di halaman ini setiap Short adalah MP4 hingga 720p pada '
                                                      'sisi pendek, jadi Short vertikal dapat berukuran 720×1280, '
                                                      'atau hanya suaranya sebagai MP3 192 kbps. Untuk video '
                                                      'biasa, gunakan <a href="/youtube-downloader/">pengunduh '
                                                      'YouTube</a> atau halaman <a '
                                                      'href="/youtube-video-downloader/">YouTube ke MP4</a>.',
                                                      'Shorts dengan batasan usia memerlukan login dan tidak dapat '
                                                      'diunduh. Jika YouTube meminta konfirmasi bahwa Anda bukan '
                                                      'bot, tunggu sebentar dan coba lagi baris itu.'],
                                                     ['Yang tidak dilakukan halaman ini',
                                                      'Tidak masuk ke Google. Tidak mengunduh seluruh saluran atau '
                                                      'seluruh playlist: tautan ke Short di dalam playlist hanya '
                                                      'menyimpan Short itu. Baris yang gagal masuk ke '
                                                      'failures.txt.',
                                                      'Lihat juga: <a href="/youtube-to-mp3/">YouTube ke MP3</a>, '
                                                      '<a href="/how-to/youtube/">panduan massal YouTube</a>, <a '
                                                      'href="/tiktok-downloader/">TikTok</a>.']],
                                        'faq': [('Apakah Shorts disimpan secara vertikal?',
                                                 'Ya, dalam bentuk 9:16 yang sama seperti di YouTube, hingga '
                                                 '720×1280 di halaman gratis.'),
                                                ('Bisakah saya mengunduh Shorts sebagai MP3?',
                                                 'Ya. Pilih Audio (MP3) sebagai format, pada 192 kbps.'),
                                                ('Berapa banyak Shorts sekaligus?',
                                                 'Hingga 33 di situs ini, dalam satu ZIP.'),
                                                ('Bagaimana dengan Shorts berbatas usia?',
                                                 'Tidak dapat diunduh. Situs ini tidak masuk ke Google.')],
                                        'tool': True},
        '/youtube-video-downloader/': {'title': 'YouTube ke MP4: simpan daftar video',
                                       'desc': 'YouTube ke MP4 untuk banyak tautan sekaligus. Server menggabungkan '
                                               'gambar dan suara menjadi satu MP4, hingga 720p dan sekitar 10 '
                                               'menit, dalam satu ZIP.',
                                       'h1': 'YouTube ke MP4',
                                       'lead': 'Tempel daftar tautan YouTube dan simpan setiap video publik '
                                               'sebagai satu MP4, atau sebagai MP3. Panduan utamanya adalah <a '
                                               'href="/youtube-downloader/">pengunduh YouTube</a>.',
                                       'crumb': 'YouTube ke MP4',
                                       'howto': [('Salin tautan video',
                                                  'Di YouTube, ketuk Bagikan lalu Salin tautan. Tautan youtu.be/… '
                                                  'dan youtube.com/watch?v=… berfungsi.'),
                                                 ('Tempel hingga 33 tautan',
                                                  'Anda dapat mencampurnya dengan Shorts atau jaringan lain. Auto '
                                                  'atau Video (MP4) menyimpan gambar.'),
                                                 ('Unduh ZIP',
                                                  'Server menggabungkan gambar dan suara menjadi satu MP4, hingga '
                                                  '720p di halaman gratis.')],
                                       'sections': [['Yang Anda dapatkan',
                                                     'YouTube sering memisahkan gambar dan suara; server '
                                                     'menggabungkannya menjadi satu MP4. Di situs ini gambar '
                                                     'tertinggi adalah 720p. Video lebih dari sekitar 10 menit '
                                                     'ditolak di halaman gratis; Premium mengizinkan sekitar 60 '
                                                     'menit.',
                                                     'Tautan ke video di dalam playlist hanya mengunduh video itu, '
                                                     'bukan seluruh daftar. Salin setiap video yang Anda inginkan, '
                                                     'hingga 33 di halaman gratis.'],
                                                    ['Yang tidak dilakukan halaman ini',
                                                     'Tidak masuk ke Google. Video berbatas usia, khusus anggota, '
                                                     'atau pribadi tidak dapat disimpan. Halaman ini tidak '
                                                     'menawarkan 4K. Untuk Shorts, lihat <a '
                                                     'href="/youtube-shorts-downloader/">pengunduh Shorts</a>.',
                                                     'Lihat juga: <a href="/youtube-to-mp3/">YouTube ke MP3</a>, '
                                                     '<a href="/how-to/youtube/">panduan massal</a>, <a '
                                                     'href="/mp3-downloader/">MP3</a>.']],
                                       'faq': [('Bisakah saya mengunduh YouTube dalam 4K?',
                                                'Tidak di situs ini. Video berhenti di 720p di halaman gratis dan '
                                                'di 1080p dengan Premium.'),
                                               ('Bisakah saya mengunduh YouTube sebagai MP3?',
                                                'Ya. Pilih Audio (MP3); kualitasnya 192 kbps.'),
                                               ('Apakah tautan playlist mengunduh seluruh playlist?',
                                                'Tautan ke satu video dalam playlist hanya mengunduh video itu.'),
                                               ('Bagaimana dengan video berbatas usia?',
                                                'Tidak dapat diunduh. Situs ini tidak masuk ke Google.')],
                                       'tool': True},
        '/mp3-downloader/': {'title': 'Pengunduh MP3: suara dari banyak video sekaligus',
                             'desc': 'Ekstrak MP3 dari banyak video publik sekaligus. Campur YouTube, TikTok, '
                                     'Instagram, dan lainnya, hingga 33 tautan, dalam satu ZIP.',
                             'h1': 'Pengunduh MP3 untuk <span class="m">banyak tautan sekaligus</span>',
                             'lead': 'Pilih Audio (MP3) dan tempel daftar video publik. Suaranya disimpan sebagai '
                                     'MP3, hingga 33 tautan sekaligus, dalam satu ZIP. Anda dapat mencampur '
                                     'YouTube, TikTok, Instagram, Facebook, X, Vimeo, dan Dailymotion dalam daftar '
                                     'yang sama.',
                             'crumb': 'Pengunduh MP3',
                             'tool': True,
                             'howto': [('Salin tautan video',
                                        'Salin alamat video publik dari YouTube, TikTok, atau jaringan lain yang '
                                        'didukung.'),
                                       ('Pilih Audio (MP3)',
                                        'Tambahkan setiap tautan, atau tempel daftar ke satu kolom. Atur format ke '
                                        'Audio (MP3).'),
                                       ('Unduh satu ZIP',
                                        'Ketuk Unduh. Peramban menyimpan ZIP berisi MP3 yang berhasil.')],
                             'sections': [['Audio massal, bukan satu konversi per kali',
                                           'Situs “YouTube ke MP3” satu tautan membuat Anda mengulang langkah yang '
                                           'sama untuk setiap alamat. Halaman ini adalah pengunduh MP3 massal: '
                                           'Anda menambahkan banyak tautan publik, mengetuk Unduh sekali, dan '
                                           'menerima satu ZIP berisi berkas MP3. Tautan tanpa suara, yang bersifat '
                                           'pribadi, atau lebih panjang dari paket Anda masuk ke failures.txt; '
                                           'sisanya selesai.',
                                           'Kontrol formatnya sama seperti di beranda. Audio (MP3) meminta server '
                                           'menyimpan suara dan membuang gambar. Ini berfungsi pada video publik '
                                           'dari jaringan di atas. Ini tidak membuka audio berbayar, khusus '
                                           'anggota, atau pribadi. Ini tidak mengunduh podcast atau toko musik '
                                           'yang meminta masuk.'],
                                          ['Kapan memakai Otomatis',
                                           'Jika daftar mencampur video dan kiriman foto, biarkan Otomatis. '
                                           'Otomatis menyimpan video sebagai MP4 (atau sebagai gambar, jika itu '
                                           'foto). Mode MP3 melewati gambar diam, jadi foto Flickr atau Instagram '
                                           'dalam pekerjaan MP3 tidak menghasilkan berkas gambar.',
                                           'Lihat juga: <a href="/youtube-to-mp3/">YouTube ke MP3</a>, <a '
                                           'href="/tiktok-to-mp3/">TikTok ke MP3</a>, <a '
                                           'href="/limits/">batas</a>, <a href="/">pengunduh video massal</a>.']],
                             'faq': [('Situs mana yang dapat saya gunakan untuk MP3?',
                                      'Video publik dari YouTube, TikTok, Instagram, Facebook, X, Vimeo, '
                                      'Dailymotion, dan jaringan lain yang dapat dibaca pengunduh ini. Campurkan '
                                      'dalam satu daftar.'),
                                     ('Kualitas MP3-nya berapa?', 'Server mengekstrak audio sebagai MP3 192 kbps.'),
                                     ('Bisakah saya mengonversi 33 tautan YouTube sekaligus?',
                                      'Ya, di halaman gratis. Premium memungkinkan 100 tautan sekaligus, dengan '
                                      '500 tautan per bulan kalender untuk akun yang masuk.'),
                                     ('Mengapa kiriman foto dilewati?',
                                      'Audio (MP3) menyimpan suara dan melewati gambar diam. Gunakan Otomatis jika '
                                      'daftar berisi foto.')]},
        '/youtube-to-mp3/': {'title': 'YouTube ke MP3: ubah banyak video sekaligus',
                             'desc': 'Ubah banyak video YouTube publik menjadi MP3 sekaligus. Tempel hingga 33 '
                                     'tautan, atau campur TikTok dan lainnya, lalu simpan satu ZIP.',
                             'h1': 'YouTube ke MP3 untuk <span class="m">seluruh daftar sekaligus</span>',
                             'lead': 'Tempel daftar tautan YouTube atau Shorts publik, pilih Audio (MP3), dan '
                                     'simpan satu ZIP berisi berkas suara. Anda juga dapat menambahkan video '
                                     'TikTok atau Instagram publik dalam pekerjaan yang sama.',
                             'crumb': 'YouTube ke MP3',
                             'tool': True,
                             'howto': [('Salin setiap tautan publik',
                                        'Salin alamat watch, youtu.be, atau Shorts untuk setiap video publik.'),
                                       ('Pilih Audio (MP3)',
                                        'Tambahkan hingga 33 tautan, atau campur jaringan lain, dan atur format ke '
                                        'Audio (MP3).'),
                                       ('Unduh ZIP',
                                        'Ketuk Unduh. Suara disimpan sebagai MP3 192 kbps dalam satu ZIP.')],
                             'sections': [['Daftar tautan YouTube, satu ZIP berisi MP3',
                                           'Salin setiap tautan watch atau Shorts (youtube.com/watch, youtu.be, '
                                           'atau youtube.com/shorts). Ketuk Tambah tautan, atau tempel beberapa '
                                           'alamat ke satu kolom — tautan itu terbagi menjadi baris. Atur format '
                                           'ke Audio (MP3) dan ketuk Unduh. Gambar dibuang; suara disimpan sebagai '
                                           'MP3 192 kbps.',
                                           'Video khusus anggota, video pribadi, dan video batasan usia yang '
                                           'meminta masuk ke Google tidak dapat dikonversi di sini. Situs ini '
                                           'tidak pernah masuk ke YouTube. Video yang lebih panjang dari paket '
                                           'Anda ditolak hanya di baris itu.'],
                                          ['Bukan hanya YouTube',
                                           'Berbeda dari konverter khusus YouTube, pengunduh ini dapat memasukkan '
                                           'tautan TikTok, Instagram, atau Vimeo ke pekerjaan MP3 yang sama. '
                                           'Itulah desain massal dan multi-jaringan: satu daftar, satu ZIP. Jika '
                                           'Anda juga ingin gambar atau berkas MP4, gunakan <a '
                                           'href="/youtube-downloader/">pengunduh video YouTube</a> dengan '
                                           'Otomatis atau Video (MP4).',
                                           'Lihat juga: <a href="/mp3-downloader/">pengunduh MP3</a>, <a '
                                           'href="/how-to/youtube/">panduan massal YouTube</a>, <a '
                                           'href="/troubleshooting/">kesalahan unduhan</a>.']],
                             'faq': [('Kualitas MP3-nya berapa?', '192 kbps, dari jalur suara publik video itu.'),
                                     ('Apakah tautan playlist mengonversi setiap video?',
                                      'Tidak. Jika tautannya adalah video dalam playlist, hanya video itu yang '
                                      'dikonversi. Salin setiap video yang Anda inginkan, hingga 33 di halaman '
                                      'gratis.'),
                                     ('Bisakah saya mencampur TikTok atau Instagram dalam ZIP MP3 yang sama?',
                                      'Ya. Tempel keduanya dan pilih Audio (MP3).'),
                                     ('Mengapa satu video gagal?',
                                      'Video itu mungkin pribadi, khusus anggota, dibatasi usia, atau lebih '
                                      'panjang dari paket Anda. Baca baris itu dan failures.txt.')]},
        '/tiktok-to-mp3/': {'title': 'TikTok ke MP3: suara dari banyak video sekaligus',
                            'desc': 'Simpan suara banyak video TikTok publik sebagai MP3 sekaligus. Tempel hingga '
                                    '33 tautan, atau campur jaringan lain, dalam satu ZIP.',
                            'h1': 'TikTok ke MP3 untuk <span class="m">banyak video sekaligus</span>',
                            'lead': 'Tempel tautan video TikTok publik, pilih Audio (MP3), dan simpan suaranya '
                                    'pada 192 kbps dalam satu ZIP. Anda dapat mencampur YouTube atau jaringan lain '
                                    'dalam pekerjaan yang sama. Ini bukan halaman khusus TikTok.',
                            'crumb': 'TikTok ke MP3',
                            'tool': True,
                            'howto': [('Salin setiap video publik',
                                       'Di aplikasi, ketuk Bagikan lalu Salin tautan. Tautan singkat vm.tiktok.com '
                                       'juga berlaku.'),
                                      ('Pilih Audio (MP3)',
                                       'Tempel hingga 33 tautan di pengunduh atau di beranda dan atur format ke '
                                       'Audio (MP3).'),
                                      ('Unduh ZIP',
                                       'Ketuk Unduh dan biarkan tab terbuka sampai peramban menyimpan ZIP.')],
                            'sections': [['Banyak tautan TikTok, satu ZIP berisi MP3',
                                          'Buka pengonversi TikTok ke MP3 atau <a href="/">beranda</a>, tempel '
                                          'hingga 33 tautan, dan pilih Audio (MP3). Suara disimpan pada 192 kbps. '
                                          'Tayangan slide foto dilewati dalam mode ini; untuk itu, gunakan '
                                          'Otomatis di <a href="/tiktok-photo-downloader/">pengunduh foto '
                                          'TikTok</a>.',
                                          'Halaman khusus TikTok akan membuat Anda mengulang langkah yang sama '
                                          'untuk setiap alamat. Di sini tugasnya adalah daftar, dan baris yang '
                                          'gagal tidak membatalkan sisanya. Stories TikTok tidak didukung, karena '
                                          'situs ini tidak masuk.'],
                                         ['Mencampur jaringan dan batas',
                                          'Anda dapat menambahkan YouTube, Instagram, atau jaringan lain ke ZIP '
                                          'MP3 yang sama. Di halaman gratis: 33 tautan dan sekitar 10 menit per '
                                          'video. Premium (US$28 per bulan atau US$120 per tahun) memungkinkan 100 '
                                          'tautan, sekitar 60 menit, dan 500 tautan per bulan kalender dengan akun '
                                          'yang masuk.',
                                          'Lihat juga: <a href="/tiktok-downloader/">pengunduh video TikTok</a>, '
                                          '<a href="/mp3-downloader/">pengunduh MP3</a>, <a '
                                          'href="/how-to/tiktok/">panduan massal TikTok</a>, <a '
                                          'href="/compare-downloaders/">perbedaan dari alat satu tautan</a>.']],
                            'faq': [('Apakah ini halaman khusus TikTok?',
                                     'Tidak. TikTok adalah salah satu dari dua belas jaringan, dan Anda dapat '
                                     'mencampurnya dalam satu pekerjaan MP3.'),
                                    ('Kualitas MP3-nya berapa?', '192 kbps, dari jalur publik video itu.'),
                                    ('Bisakah saya mencampur tautan YouTube?',
                                     'Ya. Tempel keduanya dan pilih Audio (MP3); Anda menerima satu ZIP.'),
                                    ('Bagaimana dengan tayangan slide foto?',
                                     'Mode MP3 melewati gambar diam. Gunakan Otomatis di halaman foto TikTok.')]},
        '/vimeo-to-mp3/': {'title': 'Vimeo ke MP3: suara dari banyak video sekaligus',
                           'desc': 'Ubah video Vimeo publik menjadi MP3 192 kbps. Tempel hingga 33 tautan dan '
                                   'simpan suaranya dalam satu ZIP.',
                           'h1': 'Vimeo ke MP3 untuk <span class="m">daftar video publik</span>',
                           'lead': 'Tempel tautan Vimeo publik, pilih Audio (MP3), dan simpan suaranya pada 192 '
                                   'kbps dalam satu ZIP. Video pribadi atau dilindungi kata sandi dilewati, karena '
                                   'situs ini tidak masuk. YouTube boleh ada dalam daftar yang sama.',
                           'crumb': 'Vimeo ke MP3',
                           'tool': True,
                           'howto': [('Salin setiap tautan Vimeo publik',
                                      'Buka video publik dan salin alamat vimeo.com.'),
                                     ('Pilih Audio (MP3)',
                                      'Tempel hingga 33 tautan dan atur format ke Audio (MP3). Jaringan lain boleh '
                                      'disertakan.'),
                                     ('Unduh ZIP', 'Ketuk Unduh. Setiap video publik menjadi MP3 192 kbps.')],
                           'sections': [['Hanya suara, dari video Vimeo publik',
                                         'Halaman ini mengekstrak jalur suara video Vimeo publik dan menyimpannya '
                                         'sebagai MP3 192 kbps. Halaman ini tidak mengekspor gambar diam. Otomatis '
                                         'atau Video (MP4) di <a href="/vimeo-downloader/">pengunduh Vimeo</a> '
                                         'mempertahankan gambar jika Anda membutuhkannya.',
                                         'Kotaknya adalah alat massal yang sama. Anda dapat mencampur tautan Vimeo '
                                         'dengan YouTube atau jaringan lain dalam pekerjaan MP3, hingga 33 di '
                                         'halaman gratis. Situs ini tidak masuk ke Vimeo, jadi video pribadi atau '
                                         'dilindungi kata sandi tidak dapat disimpan.'],
                                        ['Batas dan kesalahan',
                                         'Video yang lebih panjang dari paket Anda (sekitar 10 menit di halaman '
                                         'gratis, sekitar 60 dengan Premium) ditolak hanya di baris itu. Jika '
                                         'Vimeo meminta masuk atau kata sandi, baris itu menampilkan alasan dan '
                                         'masuk ke failures.txt; sisa pekerjaan tetap berjalan. Simpan ZIP-nya; '
                                         'salinan di server dihapus setelah sekitar satu jam.',
                                         'Lihat juga: <a href="/vimeo-downloader/">video Vimeo</a>, <a '
                                         'href="/mp3-downloader/">pengunduh MP3</a>, <a '
                                         'href="/how-to/vimeo/">panduan massal Vimeo</a>.']],
                           'faq': [('Kualitas MP3-nya berapa?', '192 kbps, dari jalur publik video itu.'),
                                   ('Bisakah saya mengonversi video pribadi atau berkatasandi?',
                                    'Tidak. Tidak ada mode video pribadi dan tidak ada masuk ke Vimeo.'),
                                   ('Apakah ada ekspor gambar diam?',
                                    'Tidak. Halaman ini hanya menyimpan suara sebagai MP3. Gunakan Otomatis atau '
                                    'MP4 jika Anda ingin videonya.'),
                                   ('Bisakah saya mencampur YouTube dalam ZIP MP3 yang sama?',
                                    'Ya. Tempel keduanya dan pilih Audio (MP3).')]},
        '/instagram-to-mp3/': {'title': 'Instagram ke MP3: suara dari Reel dan video',
                               'desc': 'Simpan suara Reel dan video Instagram publik sebagai MP3 192 kbps. Tempel '
                                       'hingga 33 tautan dan unduh satu ZIP.',
                               'h1': 'Instagram ke MP3 untuk <span class="m">Reel dan video publik</span>',
                               'lead': 'Tempel Reel atau kiriman video publik, pilih Audio (MP3), dan simpan '
                                       'suaranya pada 192 kbps dalam satu ZIP. Foto dilewati dalam mode ini. Situs '
                                       'ini tidak masuk, jadi tidak mengonversi Stories atau Sorotan.',
                               'crumb': 'Instagram ke MP3',
                               'tool': True,
                               'howto': [('Salin setiap Reel atau video publik',
                                          'Di aplikasi, ketuk pesawat kertas atau tiga titik, lalu pilih Salin '
                                          'tautan.'),
                                         ('Pilih Audio (MP3)',
                                          'Tempel hingga 33 tautan dan atur format ke Audio (MP3). Foto akan '
                                          'dilewati.'),
                                         ('Unduh ZIP', 'Ketuk Unduh. Setiap video publik menjadi MP3 192 kbps.')],
                               'sections': [['Suara dari Reel dan kiriman video publik',
                                             'Audio (MP3) mengekstrak jalur Reel atau video publik dan '
                                             'menyimpannya pada 192 kbps. Foto dan slide diam dalam karousel '
                                             'dilewati. Jika daftar juga berisi foto, gunakan Otomatis di <a '
                                             'href="/instagram-downloader/">pengunduh Instagram</a> atau di '
                                             'halaman <a href="/instagram-photo-downloader/">foto</a>.',
                                             'Anda dapat mencampur Reel dengan video YouTube atau TikTok dalam '
                                             'pekerjaan MP3 yang sama, hingga 33 di halaman gratis. Situs ini '
                                             'tidak masuk ke Instagram. Stories, Sorotan, dan akun pribadi tidak '
                                             'dikonversi.'],
                                            ['Batas dan kesalahan',
                                             'Jika Instagram membatasi permintaan, baris itu menampilkan alasan; '
                                             'tunggu beberapa menit dan coba lagi hanya tautan yang gagal. Video '
                                             'yang lebih panjang dari paket Anda ditolak di baris itu. Sisa '
                                             'pekerjaan tetap berjalan. Simpan ZIP-nya; salinan di server dihapus '
                                             'setelah sekitar satu jam.',
                                             'Lihat juga: <a href="/instagram-reels-downloader/">Reel</a>, <a '
                                             'href="/mp3-downloader/">pengunduh MP3</a>, <a '
                                             'href="/how-to/instagram/">panduan massal Instagram</a>.']],
                               'faq': [('Kualitas MP3-nya berapa?',
                                        '192 kbps, dari jalur publik Reel atau video itu.'),
                                       ('Bisakah saya mengonversi Stories atau Sorotan?',
                                        'Tidak. Situs ini tidak masuk ke Instagram, jadi keduanya dilewati.'),
                                       ('Bagaimana dengan foto atau karousel?',
                                        'Mode MP3 melewati gambar diam. Gunakan Otomatis untuk menyimpan '
                                        'slidenya.'),
                                       ('Bisakah saya mencampur YouTube dalam ZIP yang sama?',
                                        'Ya. Tempel keduanya dan pilih Audio (MP3).')]},
        '/facebook-to-mp3/': {'title': 'Facebook ke MP3: suara dari video publik',
                              'desc': 'Simpan suara video Facebook publik sebagai MP3 192 kbps. Tempel hingga 33 '
                                      'tautan dan unduh satu ZIP. Tanpa masuk.',
                              'h1': 'Facebook ke MP3 untuk <span class="m">video publik</span>',
                              'lead': 'Tempel video Facebook publik, pilih Audio (MP3), dan simpan suaranya pada '
                                      '192 kbps dalam satu ZIP. Situs ini tidak masuk, jadi video hanya untuk '
                                      'teman atau dari grup tertutup dilewati. YouTube boleh ada dalam daftar yang '
                                      'sama.',
                              'crumb': 'Facebook ke MP3',
                              'tool': True,
                              'howto': [('Salin setiap video publik',
                                         'Gunakan Bagikan pada video yang dapat dibuka siapa pun, lalu Salin '
                                         'tautan (facebook.com atau fb.watch).'),
                                        ('Pilih Audio (MP3)',
                                         'Tempel hingga 33 tautan, dicampur dengan jaringan lain jika Anda mau, '
                                         'dan atur ke MP3.'),
                                        ('Unduh ZIP',
                                         'Setiap video publik menjadi MP3 192 kbps dalam satu arsip.')],
                              'sections': [['Suara dari video Facebook publik',
                                            'Audio (MP3) mengekstrak jalur video Facebook publik dan menyimpannya '
                                            'pada 192 kbps. Kiriman foto dilewati; untuk itu, gunakan Otomatis di '
                                            '<a href="/facebook-photo-downloader/">pengunduh foto Facebook</a>.',
                                            'Kotaknya adalah alat yang sama dengan <a '
                                            'href="/facebook-downloader/">pengunduh Facebook</a>. Anda dapat '
                                            'mencampur tautan video Facebook dengan YouTube atau jaringan lain '
                                            'dalam pekerjaan MP3, hingga 33 di halaman gratis. Situs ini tidak '
                                            'pernah masuk ke Facebook, jadi video hanya untuk teman, dari grup '
                                            'pribadi, dan kiriman yang hanya muncul setelah masuk tidak dapat '
                                            'disimpan.'],
                                           ['Batas dan kesalahan',
                                            'Facebook sering menolak kunjungan dari alamat pusat data. Ketika itu '
                                            'terjadi, baris menampilkan alasan, alamat masuk ke failures.txt, dan '
                                            'sisa pekerjaan tetap berjalan. Halaman gratis membatasi setiap video '
                                            'sekitar 10 menit. Premium memungkinkan sekitar 60 menit. Simpan '
                                            'ZIP-nya; salinan di server dihapus setelah sekitar satu jam.',
                                            'Lihat juga: <a href="/facebook-downloader/">video Facebook</a>, <a '
                                            'href="/facebook-photo-downloader/">foto Facebook</a>, <a '
                                            'href="/mp3-downloader/">pengunduh MP3</a>, <a '
                                            'href="/how-to/facebook/">panduan massal Facebook</a>.']],
                              'faq': [('Kualitas MP3-nya berapa?', '192 kbps, dari jalur suara publik video itu.'),
                                      ('Bisakah saya mengonversi video Facebook pribadi?',
                                       'Tidak. Tidak ada mode video pribadi dan tidak ada masuk ke Facebook.'),
                                      ('Bagaimana dengan kiriman foto?',
                                       'Mode MP3 melewati gambar. Gunakan Otomatis di halaman foto Facebook.'),
                                      ('Bisakah saya mencampur Facebook dan YouTube dalam ZIP MP3?',
                                       'Ya. Tempel keduanya dan pilih Audio (MP3).')]},
        '/facebook-photo-downloader/': {'title': 'Mengunduh foto Facebook, publik dan massal',
                                        'desc': 'Unduh kiriman foto Facebook publik secara massal. Tempel hingga '
                                                '33 tautan dan simpan gambarnya dalam satu ZIP, tanpa masuk.',
                                        'h1': 'Pengunduh foto Facebook untuk <span class="m">gambar publik</span>',
                                        'lead': 'Tempel kiriman foto Facebook publik dan simpan gambarnya dalam '
                                                'satu ZIP, hingga 33 tautan. Anda dapat mencampurnya dengan video '
                                                'atau jaringan lain. Situs ini tidak masuk.',
                                        'crumb': 'Foto Facebook',
                                        'tool': True,
                                        'howto': [('Salin setiap kiriman foto publik',
                                                   'Buka foto publik dan salin tautannya (Bagikan dan Salin '
                                                   'tautan, atau bilah alamat: facebook.com).'),
                                                  ('Tambahkan hingga 33 tautan',
                                                   'Tempel di pengunduh atau di beranda. Jaringan lain boleh '
                                                   'disertakan. Biarkan Otomatis.'),
                                                  ('Unduh ZIP',
                                                   'Ketuk Unduh. Setiap foto publik disimpan sebagai gambar dalam '
                                                   'satu ZIP.')],
                                        'sections': [['Kiriman foto publik, satu ZIP',
                                                      'Halaman ini menyimpan kiriman foto Facebook publik sebagai '
                                                      'gambar. Biarkan Otomatis agar foto tetap foto. Jika '
                                                      'tautannya adalah video, Otomatis menyimpannya sebagai MP4; '
                                                      'mode Audio (MP3) melewati gambar, jadi jangan gunakan mode '
                                                      'itu untuk pekerjaan foto.',
                                                      'Kotaknya adalah alat massal yang sama dengan <a '
                                                      'href="/facebook-downloader/">pengunduh Facebook</a>. Anda '
                                                      'dapat mencampur foto Facebook dengan Instagram, Flickr, '
                                                      'atau jaringan lain, hingga 33 di halaman gratis.'],
                                                     ['Cara menyalin tautan',
                                                      'Buka kiriman publik dan salin alamatnya. Di aplikasi, '
                                                      'gunakan Bagikan dan Salin tautan. Periksa tautan di jendela '
                                                      'pribadi: jika Facebook meminta masuk, situs ini juga tidak '
                                                      'dapat membukanya. Kiriman hanya untuk teman atau di grup '
                                                      'tertutup dilewati.'],
                                                     ['Yang tidak dilakukan halaman ini',
                                                      'Halaman ini tidak masuk ke Facebook. Halaman ini tidak '
                                                      'membuka seluruh album atau profil dari satu tautan: salin '
                                                      'setiap kiriman yang Anda inginkan. Halaman ini tidak '
                                                      'menyerahkan salinan SD dan HD dari satu video; dari video '
                                                      'publik, hanya satu berkas yang disimpan, yang terbaik, '
                                                      'dalam HD jika ada.',
                                                      'Lihat juga: <a href="/facebook-downloader/">video '
                                                      'Facebook</a>, <a href="/facebook-to-mp3/">Facebook ke '
                                                      'MP3</a>, <a href="/how-to/facebook/">panduan massal '
                                                      'Facebook</a>.']],
                                        'faq': [('Apakah saya perlu akun Facebook?',
                                                 'Tidak. Hanya foto yang terbuka tanpa masuk yang disimpan.'),
                                                ('Bisakah saya mengunduh seluruh album dengan satu tautan?',
                                                 'Tidak. Tambahkan tautan setiap kiriman publik, hingga 33 di '
                                                 'halaman gratis.'),
                                                ('Bisakah saya mencampur video atau Instagram dalam ZIP yang sama?',
                                                 'Ya. Biarkan Otomatis agar foto tetap gambar dan video tetap '
                                                 'MP4.'),
                                                ('Mengapa satu foto dilewati?',
                                                 'Foto itu mungkin hanya untuk teman, ada di grup tertutup, atau '
                                                 'meminta masuk. Baca baris itu dan failures.txt.')]},
        '/reddit-image-downloader/': {'title': 'Mengunduh gambar Reddit dan galeri',
                                      'desc': 'Unduh gambar Reddit publik dan slide galeri secara massal. Tempel '
                                              'hingga 33 tautan kiriman dan simpan gambarnya dalam satu ZIP.',
                                      'h1': 'Pengunduh gambar Reddit untuk <span class="m">kiriman dan '
                                            'galeri</span>',
                                      'lead': 'Simpan gambar Reddit publik dan setiap item galeri dalam satu ZIP, '
                                              'hingga 33 tautan, tanpa masuk. Kiriman hanya teks tidak punya '
                                              'berkas. YouTube atau Imgur boleh ada dalam daftar yang sama.',
                                      'crumb': 'Gambar Reddit',
                                      'tool': True,
                                      'howto': [('Salin setiap kiriman publik',
                                                 'Buka kiriman dan salin alamat reddit.com (atau tautan singkat '
                                                 'yang ditampilkan Reddit).'),
                                                ('Tempel hingga 33 tautan',
                                                 'Anda dapat mencampur galeri, foto satuan, dan jaringan lain. '
                                                 'Biarkan Otomatis.'),
                                                ('Unduh ZIP',
                                                 'Setiap gambar publik dan setiap slide galeri disimpan sebagai '
                                                 'berkas sendiri.')],
                                      'sections': [['Gambar dan galeri, bukan kiriman teks',
                                                    'Halaman ini menyimpan gambar dari kiriman Reddit publik. '
                                                    'Galeri disimpan sebagai satu berkas per item, berurutan, jika '
                                                    'Anda membiarkan Otomatis. Kiriman hanya teks tidak '
                                                    'menghasilkan berkas, dan baris itu masuk ke failures.txt; '
                                                    'sisa pekerjaan selesai.',
                                                    'Kotaknya adalah alat yang sama dengan <a '
                                                    'href="/reddit-downloader/">pengunduh Reddit</a>. Anda dapat '
                                                    'mencampur gambar Reddit dengan Imgur, Flickr, atau video '
                                                    'YouTube, hingga 33 di halaman gratis. Akun Reddit tidak '
                                                    'diperlukan.'],
                                                   ['Yang tidak dilakukan halaman ini',
                                                    'Halaman ini tidak masuk ke Reddit. Halaman ini tidak '
                                                    'menelusuri seluruh subreddit dan tidak menyimpan komentar. '
                                                    'Jika kiriman bersifat pribadi, telah dihapus, atau Reddit '
                                                    'meminta masuk, baris itu menampilkan alasan.',
                                                    'Lihat juga: <a href="/reddit-downloader/">video Reddit</a>, '
                                                    '<a href="/how-to/reddit/">panduan massal Reddit</a>, <a '
                                                    'href="/troubleshooting/">kesalahan unduhan</a>.']],
                                      'faq': [('Apakah saya perlu akun Reddit?',
                                               'Tidak. Hanya kiriman yang terbuka tanpa masuk yang disimpan.'),
                                              ('Bagaimana dengan galeri?',
                                               'Setiap gambar atau video dalam galeri publik disimpan sebagai '
                                               'berkas sendiri, berurutan.'),
                                              ('Bagaimana jika kirimannya hanya teks?',
                                               'Maka tidak ada berkas untuk disimpan. Baris itu masuk ke '
                                               'failures.txt; sisanya selesai.'),
                                              ('Bisakah saya mencampur Imgur atau YouTube?',
                                               'Ya. Biarkan Otomatis agar setiap jenis berkas tetap benar, dalam '
                                               'satu ZIP.')]},
        '/pinterest-video-downloader/': {'title': 'Mengunduh video Pinterest: Pin video publik',
                                         'desc': 'Unduh Pin video Pinterest publik secara massal. Tempel hingga 33 '
                                                 'tautan Pin dan simpan videonya sebagai MP4 dalam satu ZIP.',
                                         'h1': 'Pengunduh video Pinterest untuk <span class="m">Pin video '
                                               'publik</span>',
                                         'lead': 'Tempel Pin video Pinterest publik dan simpan sebagai MP4 dalam '
                                                 'satu ZIP, hingga 33 tautan. Tautan papan atau profil tidak '
                                                 'mengunduh semua Pin. YouTube atau jaringan lain boleh '
                                                 'disertakan.',
                                         'crumb': 'Video Pinterest',
                                         'tool': True,
                                         'howto': [('Salin tautan setiap Pin video',
                                                    'Buka Pin publik dan salin alamatnya, bukan tautan papan atau '
                                                    'profil.'),
                                                   ('Tambahkan hingga 33 tautan',
                                                    'Tempel di pengunduh. Jaringan lain boleh disertakan. Biarkan '
                                                    'Otomatis atau Video (MP4).'),
                                                   ('Unduh ZIP',
                                                    'Setiap Pin video publik disimpan sebagai MP4 dalam satu '
                                                    'ZIP.')],
                                         'sections': [['Pin video, bukan seluruh papan',
                                                       'Halaman ini menyimpan Pin video publik sebagai MP4. '
                                                       'Biarkan Otomatis atau pilih Video (MP4). Jika Anda memilih '
                                                       'Audio (MP3), hanya suaranya yang disimpan pada 192 kbps. '
                                                       'Papan, profil, atau pencarian tidak ditelusuri: salin '
                                                       'setiap Pin yang Anda inginkan, hingga 33 di halaman '
                                                       'gratis.',
                                                       'Kotaknya adalah alat yang sama dengan <a '
                                                       'href="/pinterest-downloader/">pengunduh Pinterest</a>. '
                                                       'Anda dapat mencampur Pin video dengan Pin foto, Flickr, '
                                                       'atau YouTube dalam ZIP yang sama.'],
                                                      ['Yang tidak dilakukan halaman ini',
                                                       'Halaman ini tidak masuk ke Pinterest. Jika Pinterest '
                                                       'meminta masuk untuk melihat Pin, situs ini juga tidak '
                                                       'membukanya. “Publik” bukan izin untuk menerbitkan ulang. '
                                                       'Unduh hanya apa yang boleh Anda simpan.',
                                                       'Lihat juga: <a href="/pinterest-downloader/">pengunduh '
                                                       'Pinterest</a>, <a href="/how-to/pinterest/">panduan massal '
                                                       'Pinterest</a>, <a href="/terms/">ketentuan</a>.']],
                                         'faq': [('Bisakah saya mengunduh seluruh papan dengan satu tautan?',
                                                  'Tidak. Tambahkan tautan setiap Pin publik, hingga 33 di halaman '
                                                  'gratis.'),
                                                 ('Apakah Pin foto juga berlaku?',
                                                  'Ya, jika Anda membiarkan Otomatis. Halaman ini ditujukan untuk '
                                                  'Pin video; foto disimpan sebagai gambar.'),
                                                 ('Bisakah saya hanya menyimpan suara Pin video?',
                                                  'Ya. Pilih Audio (MP3); suara disimpan pada 192 kbps.'),
                                                 ('Mengapa satu Pin dilewati?',
                                                  'Pin itu mungkin pribadi, telah dihapus, atau tautannya mengarah '
                                                  'ke papan. Baca baris itu dan failures.txt.')]},
        '/twitter-photo-downloader/': {'title': 'Mengunduh foto X (Twitter) dari kiriman publik',
                                       'desc': 'Unduh gambar dari kiriman X (Twitter) publik secara massal. Tempel '
                                               'hingga 33 tautan dan simpan fotonya dalam satu ZIP.',
                                       'h1': 'Pengunduh foto X untuk <span class="m">kiriman publik</span>',
                                       'lead': 'Simpan gambar dari kiriman X (Twitter) publik dalam satu ZIP, '
                                               'hingga 33 tautan. Jika satu kiriman punya beberapa gambar, '
                                               'masing-masing disimpan sebagai berkas sendiri. Alamat x.com dan '
                                               'twitter.com berlaku. Situs ini tidak masuk.',
                                       'crumb': 'Foto X',
                                       'tool': True,
                                       'howto': [('Salin setiap kiriman publik',
                                                  'Di aplikasi, ketuk Bagikan lalu Salin tautan, atau salin alamat '
                                                  'x.com atau twitter.com.'),
                                                 ('Tempel hingga 33 tautan',
                                                  'Anda dapat mencampur foto, video, dan jaringan lain. Biarkan '
                                                  'Otomatis.'),
                                                 ('Unduh ZIP',
                                                  'Setiap gambar publik disimpan sebagai berkas sendiri dalam satu '
                                                  'ZIP.')],
                                       'sections': [['Gambar dari kiriman publik',
                                                     'Halaman ini menyimpan gambar dari kiriman X publik. Jika '
                                                     'satu kiriman punya beberapa foto, masing-masing menjadi '
                                                     'berkas, berurutan, jika Anda membiarkan Otomatis. Video '
                                                     'dalam kiriman yang sama disimpan sebagai MP4. Mode Audio '
                                                     '(MP3) melewati gambar diam.',
                                                     'Kotaknya adalah alat yang sama dengan <a '
                                                     'href="/twitter-downloader/">pengunduh X</a>. Alamat x.com '
                                                     'dan twitter.com berlaku. Anda dapat mencampur kiriman X '
                                                     'dengan Instagram atau Reddit, hingga 33 di halaman gratis. '
                                                     'Utas atau profil tidak ditelusuri seluruhnya: salin setiap '
                                                     'kiriman yang Anda inginkan.'],
                                                    ['Yang tidak dilakukan halaman ini',
                                                     'Halaman ini tidak masuk. Halaman ini tidak membuka akun '
                                                     'terlindungi. Halaman ini tidak mengunduh profil atau seluruh '
                                                     'utas dari satu tautan. Jika peramban tanpa akun tidak dapat '
                                                     'membuka kiriman, pengunduh ini juga tidak dapat membukanya.',
                                                     'Lihat juga: <a href="/twitter-downloader/">video X</a>, <a '
                                                     'href="/how-to/x/">panduan massal X</a>, <a '
                                                     'href="/troubleshooting/">kesalahan unduhan</a>.']],
                                       'faq': [('Apakah tautan x.com dan twitter.com berlaku?',
                                                'Ya. Keduanya mengarah ke kiriman publik yang sama dan diterima.'),
                                               ('Bagaimana jika satu kiriman punya beberapa gambar?',
                                                'Setiap gambar publik disimpan sebagai berkas sendiri di dalam '
                                                'ZIP.'),
                                               ('Bisakah saya mengunduh dari akun terlindungi?',
                                                'Tidak. Situs ini tidak masuk, jadi hanya kiriman yang terbuka '
                                                'tanpa akun yang disimpan.'),
                                               ('Bisakah saya mencampur Instagram atau Reddit?',
                                                'Ya. Biarkan Otomatis agar foto tetap gambar, dalam satu ZIP.')]},
        '/tiktok-photo-downloader/': {'title': 'Mengunduh foto TikTok: tayangan slide publik',
                                      'desc': 'Unduh tayangan slide foto TikTok publik secara massal. Tempel '
                                              'hingga 33 tautan dan simpan setiap gambar dalam satu ZIP.',
                                      'h1': 'Pengunduh foto TikTok untuk <span class="m">tayangan slide '
                                            'publik</span>',
                                      'lead': 'Simpan setiap gambar dalam kiriman foto TikTok publik. Tempel '
                                              'hingga 33 tautan dan terima slidenya dalam satu ZIP, sendiri atau '
                                              'dicampur dengan video.',
                                      'crumb': 'Foto TikTok',
                                      'tool': True,
                                      'howto': [('Salin setiap kiriman foto',
                                                 'Ketuk Bagikan lalu Salin tautan. Tautan singkat vm.tiktok.com '
                                                 'juga berlaku.'),
                                                ('Tempel hingga 33 tautan',
                                                 'Kiriman foto dapat berbagi pekerjaan dengan video TikTok atau '
                                                 'jaringan lain.'),
                                                ('Unduh ZIP',
                                                 'Biarkan Otomatis agar setiap slide publik tetap disimpan sebagai '
                                                 'gambar.')],
                                      'sections': [['Kiriman foto, slide demi slide',
                                                    'Beberapa kiriman TikTok publik adalah tayangan slide foto, '
                                                    'bukan video. Halaman ini menyimpan setiap gambar sebagai '
                                                    'berkas sendiri, sesuai urutan tayangan, ketika TikTok '
                                                    'menampilkan kiriman tanpa masuk. Biarkan Otomatis. Audio '
                                                    '(MP3) melewati gambar diam, jadi itu bukan format yang tepat '
                                                    'untuk kiriman foto.',
                                                    'Kotaknya adalah alat massal yang sama dengan <a '
                                                    'href="/tiktok-downloader/">pengunduh TikTok</a>. Anda dapat '
                                                    'mencampur kiriman foto dengan video TikTok biasa, atau dengan '
                                                    'Instagram dan YouTube, hingga 33 di halaman gratis. Tautan '
                                                    'singkat vm.tiktok.com berlaku seperti alamat lengkap.'],
                                                   ['Yang tidak dilakukan halaman ini',
                                                    'Halaman ini tidak masuk ke TikTok. Kiriman pribadi dan yang '
                                                    'dihapus dilewati. Halaman ini tidak mengunduh seluruh profil. '
                                                    'Jika TikTok menyembunyikan tayangan slide sampai Anda masuk, '
                                                    'baris itu menampilkan alasan dan masuk ke failures.txt; baris '
                                                    'lain tetap selesai.',
                                                    'Lihat juga: <a href="/tiktok-downloader/">video TikTok</a>, '
                                                    '<a href="/tiktok-to-mp3/">TikTok ke MP3</a>, <a '
                                                    'href="/how-to/tiktok/">panduan massal TikTok</a>.']],
                                      'faq': [('Apakah slide disimpan secara terpisah?',
                                               'Ya. Setiap slide publik menjadi berkas sendiri, berurutan.'),
                                              ('Bisakah saya mencampur kiriman foto dengan video TikTok?',
                                               'Ya. Biarkan Otomatis agar gambar tetap foto dan video tetap MP4.'),
                                              ('Apakah tautan singkat vm.tiktok.com berlaku?',
                                               'Ya. Tautan singkat dan tautan lengkap keduanya diterima.'),
                                              ('Bisakah saya memakai Audio (MP3) pada kiriman foto?',
                                               'Tidak. Mode MP3 melewati gambar diam. Gunakan Otomatis untuk '
                                               'tayangan slide foto.')]}},
 'tr': {'/instagram-reels-downloader/': {'title': 'Instagram Reels indirme: birden fazla birden',
                                         'desc': 'Herkese açık Instagram Reels videolarını toplu indirin. En fazla '
                                                 '33 bağlantı yapıştırın ve her Reel’i MP4 olarak bir ZIP’te '
                                                 'kaydedin, oturum açmadan.',
                                         'h1': 'Instagram Reels indirici: <span class="m">birden fazla Reel '
                                               'birden</span>',
                                         'lead': 'Herkese açık Instagram Reels videolarını düzine düzine kaydedin. '
                                                 'Bağlantıları yapıştırın, İndir’e basın ve her Reel’i MP4 olarak '
                                                 'bir ZIP’te alın.',
                                         'crumb': 'Instagram Reels',
                                         'howto': [('Reel bağlantısını kopyalayın',
                                                    'Instagram’da Reel’i açın, uçak simgesine veya üç noktaya '
                                                    'dokunup Bağlantıyı kopyala’yı seçin.'),
                                                   ('En fazla 33 bağlantı ekleyin',
                                                    'Reels’i fotoğraflar, karuseller veya başka ağlarla '
                                                    'karıştırabilirsiniz. Auto veya Video (MP4) bırakın.'),
                                                   ('ZIP’i indirin',
                                                    'Herkese açık her Reel MP4 olarak kaydedilir, ücretsiz sayfada '
                                                    '720p’ye kadar.')],
                                         'sections': [['Ne elde edersiniz',
                                                       'Her Reel, hesap ve açıklamaya göre adlandırılmış bir MP4 '
                                                       'olarak kaydedilir, ücretsiz sayfada 720p’ye kadar. Premium '
                                                       '1080p’ye izin verir. Yalnızca sesi istiyorsanız 192 kbps '
                                                       'Audio (MP3) seçin.',
                                                       'Normal gönderi bağlantıları da çalışır: video video '
                                                       'olarak, fotoğraf görsel olarak, karusel slayt slayt '
                                                       'kaydedilir. Fotoğraflar için <a '
                                                       'href="/instagram-photo-downloader/">fotoğraf '
                                                       'indiriciye</a> bakın.'],
                                                      ['Bu sayfanın yapmadıkları',
                                                       'Instagram’da oturum açmaz. Stories veya Highlights '
                                                       'indirmez. Instagram bir Reel’i yalnızca girişten sonra '
                                                       'gösteriyorsa o satır nedeni gösterir ve failures.txt’ye '
                                                       'yazılır; grubun gerisi devam eder.',
                                                       'İlgili: <a href="/instagram-downloader/">Instagram '
                                                       'indirici</a>, <a href="/instagram-to-mp3/">Instagram’dan '
                                                       'MP3</a>, <a href="/how-to/instagram/">toplu rehber</a>.']],
                                         'faq': [('Bir seferde kaç Reel indirebilirim?',
                                                  'Bu sayfada en fazla 33, bir ZIP’te.'),
                                                 ('Tam kalitede mi kaydedilir?',
                                                  'Ücretsiz sayfada MP4 olarak 720p’ye kadar. Bu sitedeki Premium '
                                                  '1080p’ye kadar izin verir.'),
                                                 ('Instagram hesabı gerekir mi?',
                                                  'Hayır. Yalnızca herkese açık Reels, oturum açmadan indirilir.'),
                                                 ('Bir Reel’in yalnızca sesini kaydedebilir miyim?',
                                                  'Evet. Format olarak Audio (MP3) seçin.')],
                                         'tool': True},
        '/instagram-photo-downloader/': {'title': 'Instagram fotoğraf indirme, karuseller dahil',
                                         'desc': 'Herkese açık Instagram fotoğraflarını ve bir karuselın her '
                                                 'slaydını tam boyutta indirin. 33 bağlantıya kadar, tek ZIP.',
                                         'h1': 'Instagram fotoğraf indirici, <span class="m">karuseller '
                                               'dahil</span>',
                                         'lead': 'Herkese açık Instagram gönderilerindeki fotoğrafları tam boyutta '
                                                 'kaydedin: tek bir görsel veya bir karuselın her slaydı, birçok '
                                                 'gönderiden birden.',
                                         'crumb': 'Instagram fotoğrafları',
                                         'howto': [('Gönderi bağlantısını kopyalayın',
                                                    'Instagram’da gönderiyi açın, uçak simgesine veya üç noktaya '
                                                    'dokunup Bağlantıyı kopyala’yı seçin.'),
                                                   ('En fazla 33 bağlantı ekleyin',
                                                    'Fotoğrafları Reels veya başka ağlarla karıştırabilirsiniz. '
                                                    'Auto’yu bırakın; MP3 kipi fotoğrafları atlar.'),
                                                   ('ZIP’i indirin',
                                                    'Her fotoğraf Instagram’ın sunduğu en büyük boyutta '
                                                    'kaydedilir. Bir karusel, slayt başına bir dosya olur.')],
                                         'sections': [['Ne elde edersiniz',
                                                       'Her fotoğraf, Instagram’ın o gönderi için sunduğu en büyük '
                                                       'boyutta kaydedilir. Birden fazla slaytı olan bir karusel, '
                                                       'sırayla numaralanmış slayt başına bir dosya verir; video '
                                                       'slaytları fotoğrafların yanında MP4 olarak kaydedilir.',
                                                       'Yalnızca herkese açık gönderiler indirilebilir. Bu sayfa '
                                                       'Instagram’da oturum açmaz. Audio (MP3) yalnızca bir '
                                                       'videonun sesi için seçin; fotoğraf gönderisinde görselleri '
                                                       'atlar.'],
                                                      ['Bu sayfanın yapmadıkları',
                                                       'Stories veya Highlights indirmez. Bir profili tüm '
                                                       'fotoğrafların listesine çevirmez. Bir gönderi yoksa o '
                                                       'satır failures.txt’ye yazılır ve gerisi devam eder.',
                                                       'İlgili: <a '
                                                       'href="/instagram-carousel-downloader/">karuseller</a>, <a '
                                                       'href="/instagram-reels-downloader/">Reels</a>, <a '
                                                       'href="/how-to/instagram/">toplu rehber</a>.']],
                                         'faq': [('Bir karuselın her slaydı indirilir mi?',
                                                  'Evet. Her slayt kendi dosyası olarak, sırayla numaralanmış '
                                                  'şekilde kaydedilir.'),
                                                 ('Fotoğraflar hangi boyutta kaydedilir?',
                                                  'Instagram’ın o gönderi için sunduğu en büyük boyutta.'),
                                                 ('Özel bir hesaptan fotoğraf indirebilir miyim?',
                                                  'Hayır. Yalnızca oturum açmadan herkesin görebileceği '
                                                  'gönderiler.'),
                                                 ('Auto mu MP3 mü kullanmalıyım?',
                                                  'Auto. MP3 kipi fotoğrafları atlar.')],
                                         'tool': True},
        '/instagram-carousel-downloader/': {'title': 'Instagram karusel indirme: her slayt bir dosya',
                                            'desc': 'Herkese açık bir Instagram karuselının her slaydını, fotoğraf '
                                                    'veya video, birçok gönderiden birden bir ZIP’te indirin.',
                                            'h1': 'Instagram karusel indirici: <span class="m">her slayt</span>',
                                            'lead': 'Herkese açık Instagram karusel bağlantılarını yapıştırın ve '
                                                    'her slaydı kendi dosyası olarak, sırayla numaralanmış '
                                                    'biçimde, bir ZIP’te kaydedin. Reels veya başka ağlarla '
                                                    'karıştırın.',
                                            'crumb': 'Instagram karuselleri',
                                            'howto': [('Karusel bağlantısını kopyalayın',
                                                       'Herkese açık gönderiyi açın ve bağlantıyı kopyalayın. Bir '
                                                       'profil veya hashtag yetmez.'),
                                                      ('Listeyi yapıştırın',
                                                       'En fazla 33 bağlantı ekleyin veya bunları Reels ve başka '
                                                       'ağlarla karıştırın. Auto’yu bırakın.'),
                                                      ('ZIP’i indirin',
                                                       'Her slayt kendi dosyası olarak, sırayla, bir ZIP’te '
                                                       'kaydedilir.')],
                                            'sections': [['Slayt başına bir dosya, özgün sırada',
                                                          'Herkese açık bir karusel, birden fazla slaydı olan bir '
                                                          'gönderidir. Bu sayfa hepsini kaydeder: fotoğraf görsel '
                                                          'kalır, video slaydı MP4 olarak kaydedilir. Dosyalar '
                                                          'gönderideki sırayla numaralanır.',
                                                          'Üstteki kutu, <a '
                                                          'href="/instagram-downloader/">Instagram indiriciyle</a> '
                                                          'aynı toplu araçtır. Auto doğru seçimdir, çünkü Audio '
                                                          '(MP3) fotoğrafları atlar ve görsel slaytları '
                                                          'kaybettirir.'],
                                                         ['Bu sayfanın yapmadıkları',
                                                          'Oturum açmaz. Stories veya Highlights indirmez. Bir '
                                                          'profili tüm karusellerin listesine çevirmez: '
                                                          'istediğiniz gönderileri yapıştırın. Bir karusel yoksa o '
                                                          'satır failures.txt’ye yazılır ve gerisi devam eder.',
                                                          'İlgili: <a '
                                                          'href="/instagram-photo-downloader/">fotoğraflar</a>, <a '
                                                          'href="/instagram-reels-downloader/">Reels</a>, <a '
                                                          'href="/instagram-to-mp3/">Instagram’dan MP3</a>.']],
                                            'faq': [('Her slayt kendi dosyası mı olur?',
                                                     'Evet. Fotoğraflar görsel kalır, video slaytları MP4 olur, '
                                                     'aynı sırayla numaralanır.'),
                                                    ('Karuselleri Reels ile bir ZIP’te karıştırabilir miyim?',
                                                     'Evet. İkisini aynı listeye yapıştırın, ücretsiz sayfada en '
                                                     'fazla 33, Auto’yu bırakın.'),
                                                    ('Stories çalışır mı?',
                                                     'Hayır. Bu site Instagram Stories veya Highlights indirmez.'),
                                                    ('Hesap gerekir mi?',
                                                     'Hayır. Yalnızca oturum açmadan açılan herkese açık '
                                                     'karuseller kaydedilir.')],
                                            'tool': True},
        '/youtube-shorts-downloader/': {'title': 'YouTube Shorts toplu indirme, dikey olarak',
                                        'desc': 'Birçok YouTube Shorts’u birden dikey MP4 olarak, veya sesini MP3 '
                                                'olarak indirin. 33 bağlantıya kadar, tek ZIP, hesapsız.',
                                        'h1': 'YouTube Shorts indirici: <span class="m">tüm Shorts '
                                              'listeleri</span>',
                                        'lead': 'İhtiyacınız olan Shorts’ları toplayın, tüm bağlantılarını '
                                                'yapıştırın ve her Short’u dikey bir MP4 olarak bir klasörde, bir '
                                                'ZIP’te alın.',
                                        'crumb': 'YouTube Shorts',
                                        'howto': [('Short bağlantısını kopyalayın',
                                                   'YouTube’da Short’ta Paylaş’a, sonra Bağlantıyı kopyala’ya '
                                                   'dokunun. youtube.com/shorts/… bağlantıları çalışır.'),
                                                  ('En fazla 33 bağlantı yapıştırın',
                                                   'Shorts’ları yatay videolar veya başka ağlarla '
                                                   'karıştırabilirsiniz. Auto veya Video (MP4) bırakın.'),
                                                  ('ZIP’i indirin',
                                                   'Herkese açık her Short dikey olarak kaydedilir, ücretsiz '
                                                   'sayfada 720×1280’e kadar.')],
                                        'sections': [['Ne elde edersiniz',
                                                      'Bu sayfada her Short, kısa kenarda 720p’ye kadar bir '
                                                      'MP4’tür, yani dikey bir Short 720×1280 olabilir; veya '
                                                      'yalnızca ses 192 kbps MP3 olur. Sıradan videolar için <a '
                                                      'href="/youtube-downloader/">YouTube indiriciyi</a> veya <a '
                                                      'href="/youtube-video-downloader/">YouTube’dan MP4</a> '
                                                      'sayfasını kullanın.',
                                                      'Yaş sınırlı Shorts bir giriş gerektirir ve indirilemez. '
                                                      'YouTube bot olmadığınızı doğrulamanızı isterse biraz '
                                                      'bekleyip o satırı yeniden deneyin.'],
                                                     ['Bu sayfanın yapmadıkları',
                                                      'Google’da oturum açmaz. Tüm bir kanalı veya tüm bir oynatma '
                                                      'listesini indirmez: listedeki bir Short bağlantısı yalnızca '
                                                      'o Short’u kaydeder. Başarısız satırlar failures.txt’dedir.',
                                                      'İlgili: <a href="/youtube-to-mp3/">YouTube’dan MP3</a>, <a '
                                                      'href="/how-to/youtube/">toplu YouTube rehberi</a>, <a '
                                                      'href="/tiktok-downloader/">TikTok</a>.']],
                                        'faq': [('Shorts dikey mi kaydedilir?',
                                                 'Evet, YouTube’daki gibi 9:16 biçimde, ücretsiz sayfada '
                                                 '720×1280’e kadar.'),
                                                ('Shorts’ları MP3 olarak indirebilir miyim?',
                                                 'Evet. Format olarak Audio (MP3) seçin, 192 kbps.'),
                                                ('Bir seferde kaç Short?', 'Bu sitede en fazla 33, bir ZIP’te.'),
                                                ('Yaş sınırlı Shorts ne olur?',
                                                 'İndirilemez. Bu site Google’da oturum açmaz.')],
                                        'tool': True},
        '/youtube-video-downloader/': {'title': 'YouTube’dan MP4: bir video listesi kaydedin',
                                       'desc': 'Birçok bağlantı için YouTube’dan MP4. Sunucu görüntü ve sesi tek '
                                               'MP4’te birleştirir, 720p ve yaklaşık 10 dakikaya kadar, bir '
                                               'ZIP’te.',
                                       'h1': 'YouTube’dan MP4',
                                       'lead': 'Bir YouTube bağlantı listesi yapıştırın ve herkese açık her '
                                               'videoyu bir MP4 veya MP3 olarak kaydedin. Ana rehber <a '
                                               'href="/youtube-downloader/">YouTube indiricidir</a>.',
                                       'crumb': 'YouTube’dan MP4',
                                       'howto': [('Video bağlantısını kopyalayın',
                                                  'YouTube’da Paylaş’a, sonra Bağlantıyı kopyala’ya dokunun. '
                                                  'youtu.be/… ve youtube.com/watch?v=… çalışır.'),
                                                 ('En fazla 33 bağlantı yapıştırın',
                                                  'Bunları Shorts veya başka ağlarla karıştırabilirsiniz. Auto '
                                                  'veya Video (MP4) görüntüyü tutar.'),
                                                 ('ZIP’i indirin',
                                                  'Sunucu görüntü ve sesi tek bir MP4’te birleştirir, ücretsiz '
                                                  'sayfada 720p’ye kadar.')],
                                       'sections': [['Ne elde edersiniz',
                                                     'YouTube çoğu kez görüntü ve sesi ayrı tutar; sunucu bunları '
                                                     'tek bir MP4’te birleştirir. Bu sitede en yüksek görüntü '
                                                     '720p’dir. Yaklaşık 10 dakikadan uzun videolar ücretsiz '
                                                     'sayfada reddedilir; Premium yaklaşık 60 dakikaya izin verir.',
                                                     'Bir oynatma listesindeki video bağlantısı yalnızca o videoyu '
                                                     'indirir, listenin tamamını değil. İstediğiniz her videoyu '
                                                     'kopyalayın, ücretsiz sayfada en fazla 33.'],
                                                    ['Bu sayfanın yapmadıkları',
                                                     'Google’da oturum açmaz. Yaş sınırlı, yalnızca üyelere açık '
                                                     'veya özel videolar kaydedilemez. Bu sayfa 4K sunmaz. Shorts '
                                                     'için <a href="/youtube-shorts-downloader/">Shorts '
                                                     'indiriciye</a> bakın.',
                                                     'İlgili: <a href="/youtube-to-mp3/">YouTube’dan MP3</a>, <a '
                                                     'href="/how-to/youtube/">toplu rehber</a>, <a '
                                                     'href="/mp3-downloader/">MP3</a>.']],
                                       'faq': [('YouTube’u 4K olarak indirebilir miyim?',
                                                'Bu sitede hayır. Video ücretsiz sayfada 720p’de, Premium’da '
                                                '1080p’de durur.'),
                                               ('YouTube’u MP3 olarak indirebilir miyim?',
                                                'Evet. Audio (MP3) seçin; hız 192 kbps’dir.'),
                                               ('Oynatma listesi bağlantısı tüm listeyi indirir mi?',
                                                'Listedeki bir video bağlantısı yalnızca o videoyu indirir.'),
                                               ('Yaş sınırlı videolar ne olur?',
                                                'İndirilemez. Bu site Google’da oturum açmaz.')],
                                       'tool': True},
        '/mp3-downloader/': {'title': 'MP3 indirici: birçok videonun sesi bir kerede',
                             'desc': 'Birçok herkese açık videodan aynı anda MP3 çıkarın. YouTube, TikTok, '
                                     'Instagram ve daha fazlasını, 33 bağlantıya kadar, tek ZIP’te karıştırın.',
                             'h1': 'MP3 indirici, <span class="m">birçok bağlantı için bir kerede</span>',
                             'lead': 'Ses (MP3) seçin ve herkese açık video listesini yapıştırın. Ses MP3 olarak '
                                     'kaydedilir, 33 bağlantıya kadar, tek ZIP’te. Aynı listede YouTube, TikTok, '
                                     'Instagram, Facebook, X, Vimeo ve Dailymotion karıştırabilirsiniz.',
                             'crumb': 'MP3 indirici',
                             'tool': True,
                             'howto': [('Video bağlantılarını kopyalayın',
                                        'YouTube, TikTok veya başka desteklenen bir ağdaki herkese açık video '
                                        'adreslerini kopyalayın.'),
                                       ('Ses (MP3) seçin',
                                        'Her bağlantıyı ekleyin veya bir listeyi tek alana yapıştırın. Biçimi Ses '
                                        '(MP3) olarak ayarlayın.'),
                                       ('Bir ZIP indirin',
                                        'İndir’e dokunun. Tarayıcı çalışan MP3’lerin olduğu bir ZIP kaydeder.')],
                             'sections': [['Toplu ses, tek tek dönüştürme değil',
                                           'Tek bağlantılık “YouTube’dan MP3’e” siteleri her adres için aynı '
                                           'adımları tekrarlatır. Bu sayfa toplu bir MP3 indiricisidir: birçok '
                                           'herkese açık bağlantı ekler, bir kez İndir’e dokunur ve bir ZIP dolusu '
                                           'MP3 alırsınız. Sesi olmayan, gizli veya planınızdan uzun bir bağlantı '
                                           'failures.txt’ye yazılır; geri kalanı tamamlanır.',
                                           'Biçim denetimi ana sayfadakiyle aynıdır. Ses (MP3), sunucuya sesi '
                                           'tutmasını ve görüntüyü bırakmasını söyler. Yukarıdaki ağların herkese '
                                           'açık videolarında çalışır. Ücretli, üyelere özel veya gizli sesi '
                                           'açmaz. Oturum açılması gereken podcast’leri veya müzik mağazalarını '
                                           'indirmez.'],
                                          ['Ne zaman Otomatik kullanmalısınız',
                                           'Liste videoları ve fotoğraf gönderilerini karıştırıyorsa Otomatik’te '
                                           'bırakın. Otomatik videoları MP4 (fotoğrafları görsel) olarak kaydeder. '
                                           'MP3 kipi durağan görselleri atlar, bu yüzden MP3 işindeki bir Flickr '
                                           'veya Instagram fotoğrafı görsel dosyası üretmez.',
                                           'Ayrıca bakın: <a href="/youtube-to-mp3/">YouTube’dan MP3’e</a>, <a '
                                           'href="/tiktok-to-mp3/">TikTok’tan MP3’e</a>, <a '
                                           'href="/limits/">sınırlar</a>, <a href="/">toplu video indirici</a>.']],
                             'faq': [('MP3 için hangi siteleri kullanabilirim?',
                                      'YouTube, TikTok, Instagram, Facebook, X, Vimeo, Dailymotion ve bu '
                                      'indiricinin okuyabildiği diğer ağlardaki herkese açık videolar. Bunları tek '
                                      'listede karıştırın.'),
                                     ('MP3 kalitesi nedir?', 'Sunucu sesi 192 kbps MP3 olarak çıkarır.'),
                                     ('33 YouTube bağlantısını bir kerede dönüştürebilir miyim?',
                                      'Evet, ücretsiz sayfada. Premium bir kerede 100 bağlantıya izin verir; giriş '
                                      'yapmış hesap için takvim ayı başına 500 bağlantı vardır.'),
                                     ('Bir fotoğraf gönderisi neden atlandı?',
                                      'Ses (MP3) sesi tutar ve durağan görselleri atlar. Listede fotoğraf varsa '
                                      'Otomatik’i kullanın.')]},
        '/youtube-to-mp3/': {'title': 'YouTube’dan MP3’e: birçok videoyu bir kerede dönüştürme',
                             'desc': 'Birçok herkese açık YouTube videosunu aynı anda MP3’e dönüştürün. 33 '
                                     'bağlantıya kadar yapıştırın veya TikTok ve diğerlerini karıştırıp tek ZIP '
                                     'kaydedin.',
                             'h1': 'YouTube’dan MP3’e, <span class="m">tüm liste için bir kerede</span>',
                             'lead': 'Herkese açık YouTube veya Shorts bağlantılarından oluşan bir liste '
                                     'yapıştırın, Ses (MP3) seçin ve ses dosyalarından oluşan bir ZIP kaydedin. '
                                     'Aynı işe herkese açık TikTok veya Instagram videoları da ekleyebilirsiniz.',
                             'crumb': 'YouTube’dan MP3’e',
                             'tool': True,
                             'howto': [('Her herkese açık bağlantıyı kopyalayın',
                                        'Her herkese açık video için bir watch, youtu.be veya Shorts adresi '
                                        'kopyalayın.'),
                                       ('Ses (MP3) seçin',
                                        '33 bağlantıya kadar ekleyin veya diğer ağları karıştırın ve biçimi Ses '
                                        '(MP3) yapın.'),
                                       ('ZIP’i indirin',
                                        'İndir’e dokunun. Ses 192 kbps MP3 olarak tek ZIP’te kaydedilir.')],
                             'sections': [['YouTube bağlantı listesi, MP3’lerden oluşan bir ZIP',
                                           'Her watch veya Shorts bağlantısını kopyalayın (youtube.com/watch, '
                                           'youtu.be veya youtube.com/shorts). Bağlantı ekle’ye dokunun veya '
                                           'birkaç adresi tek alana yapıştırın; satırlara ayrılırlar. Biçimi Ses '
                                           '(MP3) yapıp İndir’e dokunun. Görüntü atılır; ses 192 kbps MP3 olarak '
                                           'kaydedilir.',
                                           'Üyelere özel videolar, gizli videolar ve Google oturumu isteyen yaş '
                                           'sınırlı videolar burada dönüştürülemez. Site YouTube’a asla oturum '
                                           'açmaz. Planınızdan uzun bir video yalnızca o satırda reddedilir.'],
                                          ['Yalnızca YouTube değil',
                                           'Yalnızca YouTube dönüştürücüsünden farklı olarak bu indirici aynı MP3 '
                                           'işine TikTok, Instagram veya Vimeo bağlantıları ekleyebilir. Toplu ve '
                                           'çok ağlı tasarım budur: bir liste, bir ZIP. Görselleri veya MP4 '
                                           'dosyalarını da istiyorsanız <a href="/youtube-downloader/">YouTube '
                                           'video indiricisini</a> Otomatik veya Video (MP4) ile kullanın.',
                                           'Ayrıca bakın: <a href="/mp3-downloader/">MP3 indirici</a>, <a '
                                           'href="/how-to/youtube/">YouTube toplu rehberi</a>, <a '
                                           'href="/troubleshooting/">indirme hataları</a>.']],
                             'faq': [('MP3 kalitesi nedir?', '192 kbps, videonun herkese açık ses izinden.'),
                                     ('Oynatma listesi bağlantısı her videoyu dönüştürür mü?',
                                      'Hayır. Bağlantı listedeki bir videoysa yalnızca o video dönüştürülür. '
                                      'İstediğiniz her videoyu kopyalayın; ücretsiz sayfada 33’e kadar.'),
                                     ('Aynı MP3 ZIP’inde TikTok veya Instagram karıştırabilir miyim?',
                                      'Evet. İkisini yapıştırın ve Ses (MP3) seçin.'),
                                     ('Bir video neden başarısız oldu?',
                                      'Gizli, üyelere özel, yaş sınırlı veya planınızdan uzun olabilir. O satırı '
                                      've failures.txt’yi okuyun.')]},
        '/tiktok-to-mp3/': {'title': 'TikTok’tan MP3’e: birçok videonun sesi bir kerede',
                            'desc': 'Birçok herkese açık TikTok videosunun sesini aynı anda MP3 olarak kaydedin. '
                                    '33 bağlantıya kadar yapıştırın veya diğer ağları tek ZIP’te karıştırın.',
                            'h1': 'TikTok’tan MP3’e, <span class="m">birçok video için bir kerede</span>',
                            'lead': 'Herkese açık TikTok video bağlantılarını yapıştırın, Ses (MP3) seçin ve sesi '
                                    '192 kbps ile bir ZIP’e kaydedin. Aynı işte YouTube veya diğer ağları '
                                    'karıştırabilirsiniz. Bu yalnızca TikTok sayfası değildir.',
                            'crumb': 'TikTok’tan MP3’e',
                            'tool': True,
                            'howto': [('Her herkese açık videoyu kopyalayın',
                                       'Uygulamada Paylaş’a, ardından Bağlantıyı kopyala’ya dokunun. Kısa '
                                       'vm.tiktok.com bağlantısı da geçerlidir.'),
                                      ('Ses (MP3) seçin',
                                       'İndiriciye veya ana sayfaya 33 bağlantıya kadar yapıştırın ve biçimi Ses '
                                       '(MP3) yapın.'),
                                      ('ZIP’i indirin',
                                       'İndir’e dokunun ve tarayıcı ZIP’i kaydedene kadar sekmeyi açık tutun.')],
                            'sections': [['Çok sayıda TikTok bağlantısı, MP3’lerden oluşan bir ZIP',
                                          'TikTok’tan MP3’e dönüştürücüyü veya <a href="/">ana sayfayı</a> açın, '
                                          '33 bağlantıya kadar yapıştırın ve Ses (MP3) seçin. Ses 192 kbps ile '
                                          'kaydedilir. Fotoğraf slayt gösterileri bu kipte atlanır; bunlar için <a '
                                          'href="/tiktok-photo-downloader/">TikTok fotoğraf indiricisinde</a> '
                                          'Otomatik’i kullanın.',
                                          'Yalnızca TikTok sayfası her adres için aynı adımı tekrarlatır. Burada '
                                          'iş listedir ve başarısız bir satır geri kalanı durdurmaz. TikTok '
                                          'Hikâyeleri desteklenmez, çünkü site oturum açmaz.'],
                                         ['Ağları karıştırma ve sınırlar',
                                          'Aynı MP3 ZIP’ine YouTube, Instagram veya diğer ağları ekleyebilirsiniz. '
                                          'Ücretsiz sayfada: 33 bağlantı ve video başına yaklaşık 10 dakika. '
                                          'Premium (ayda 28 $ veya yılda 120 $) 100 bağlantı, yaklaşık 60 dakika '
                                          've giriş yapmış hesap için takvim ayı başına 500 bağlantıya izin verir.',
                                          'Ayrıca bakın: <a href="/tiktok-downloader/">TikTok video indirici</a>, '
                                          '<a href="/mp3-downloader/">MP3 indirici</a>, <a '
                                          'href="/how-to/tiktok/">TikTok toplu rehberi</a>, <a '
                                          'href="/compare-downloaders/">tek bağlantılık araçlardan farkı</a>.']],
                            'faq': [('Bu yalnızca TikTok sayfası mı?',
                                     'Hayır. TikTok on iki ağdan biridir ve bunları tek bir MP3 işinde '
                                     'karıştırabilirsiniz.'),
                                    ('MP3 kalitesi nedir?', '192 kbps, videonun herkese açık izinden.'),
                                    ('YouTube bağlantılarını karıştırabilir miyim?',
                                     'Evet. İkisini yapıştırın ve Ses (MP3) seçin; tek bir ZIP alırsınız.'),
                                    ('Fotoğraf slayt gösterisi ne olur?',
                                     'MP3 kipi durağan görselleri atlar. TikTok fotoğraf sayfasında Otomatik’i '
                                     'kullanın.')]},
        '/vimeo-to-mp3/': {'title': 'Vimeo’dan MP3’e: birçok videonun sesi bir kerede',
                           'desc': 'Herkese açık Vimeo videolarını 192 kbps MP3’e dönüştürün. 33 bağlantıya kadar '
                                   'yapıştırın ve sesi tek ZIP’te kaydedin.',
                           'h1': 'Vimeo’dan MP3’e, <span class="m">herkese açık video listesi için</span>',
                           'lead': 'Herkese açık Vimeo bağlantılarını yapıştırın, Ses (MP3) seçin ve sesi 192 kbps '
                                   'ile bir ZIP’e kaydedin. Gizli veya parola korumalı videolar atlanır, çünkü '
                                   'site oturum açmaz. YouTube aynı listede olabilir.',
                           'crumb': 'Vimeo’dan MP3’e',
                           'tool': True,
                           'howto': [('Her herkese açık Vimeo bağlantısını kopyalayın',
                                      'Herkese açık videoyu açın ve vimeo.com adresini kopyalayın.'),
                                     ('Ses (MP3) seçin',
                                      '33 bağlantıya kadar yapıştırın ve biçimi Ses (MP3) yapın. Diğer ağlar da '
                                      'olabilir.'),
                                     ('ZIP’i indirin',
                                      'İndir’e dokunun. Her herkese açık video 192 kbps’lik bir MP3 olur.')],
                           'sections': [['Yalnızca ses, herkese açık Vimeo videolarından',
                                         'Bu sayfa herkese açık Vimeo videolarının ses izini çıkarır ve 192 kbps '
                                         'MP3 olarak kaydeder. Durağan kare dışa aktarmaz. <a '
                                         'href="/vimeo-downloader/">Vimeo indiricisinde</a> Otomatik veya Video '
                                         '(MP4) görüntüyü korur, ihtiyacınız varsa.',
                                         'Kutu aynı toplu araçtır. Vimeo bağlantılarını YouTube veya diğer ağlarla '
                                         'bir MP3 işinde karıştırabilirsiniz; ücretsiz sayfada 33’e kadar. Site '
                                         'Vimeo’ya oturum açmaz, bu yüzden gizli veya parola korumalı videolar '
                                         'kaydedilemez.'],
                                        ['Sınırlar ve hatalar',
                                         'Planınızdan uzun bir video (ücretsiz sayfada yaklaşık 10 dakika, Premium '
                                         'ile yaklaşık 60) yalnızca o satırda reddedilir. Vimeo oturum veya parola '
                                         'isterse o satır nedeni gösterir ve failures.txt’ye yazılır; işin geri '
                                         'kalanı devam eder. ZIP’i saklayın; sunucu kopyaları yaklaşık bir saat '
                                         'sonra silinir.',
                                         'Ayrıca bakın: <a href="/vimeo-downloader/">Vimeo videoları</a>, <a '
                                         'href="/mp3-downloader/">MP3 indirici</a>, <a href="/how-to/vimeo/">Vimeo '
                                         'toplu rehberi</a>.']],
                           'faq': [('MP3 kalitesi nedir?', '192 kbps, videonun herkese açık izinden.'),
                                   ('Gizli veya parolalı bir videoyu dönüştürebilir miyim?',
                                    'Hayır. Özel video kipi ve Vimeo oturumu yoktur.'),
                                   ('Durağan kare dışa aktarımı var mı?',
                                    'Hayır. Bu sayfa yalnızca sesi MP3 olarak kaydeder. Videoyu istiyorsanız '
                                    'Otomatik veya MP4 kullanın.'),
                                   ('Aynı MP3 ZIP’inde YouTube karıştırabilir miyim?',
                                    'Evet. İkisini yapıştırın ve Ses (MP3) seçin.')]},
        '/instagram-to-mp3/': {'title': 'Instagram’dan MP3’e: Reels ve videoların sesi',
                               'desc': 'Herkese açık Instagram Reels ve videolarının sesini 192 kbps MP3 olarak '
                                       'kaydedin. 33 bağlantıya kadar yapıştırın ve bir ZIP indirin.',
                               'h1': 'Instagram’dan MP3’e, <span class="m">herkese açık Reels ve videolar '
                                     'için</span>',
                               'lead': 'Herkese açık Reels veya video gönderilerini yapıştırın, Ses (MP3) seçin ve '
                                       'sesi 192 kbps ile bir ZIP’e kaydedin. Bu kipte fotoğraflar atlanır. Site '
                                       'oturum açmaz, bu yüzden Hikâyeleri veya Öne Çıkanları dönüştürmez.',
                               'crumb': 'Instagram’dan MP3’e',
                               'tool': True,
                               'howto': [('Her herkese açık Reel veya videoyu kopyalayın',
                                          'Uygulamada kâğıt uçağa veya üç noktaya dokunup Bağlantıyı kopyala’yı '
                                          'seçin.'),
                                         ('Ses (MP3) seçin',
                                          '33 bağlantıya kadar yapıştırın ve biçimi Ses (MP3) yapın. Fotoğraflar '
                                          'atlanır.'),
                                         ('ZIP’i indirin',
                                          'İndir’e dokunun. Her herkese açık video 192 kbps’lik bir MP3 olur.')],
                               'sections': [['Herkese açık Reels ve video gönderilerinden ses',
                                             'Ses (MP3), herkese açık bir Reel veya videonun izini çıkarır ve 192 '
                                             'kbps ile kaydeder. Fotoğrafları ve bir karuselin durağan slaytlarını '
                                             'atlar. Listede fotoğraf da varsa <a '
                                             'href="/instagram-downloader/">Instagram indiricisinde</a> veya <a '
                                             'href="/instagram-photo-downloader/">fotoğraf sayfasında</a> '
                                             'Otomatik’i kullanın.',
                                             'Reels’i YouTube veya TikTok videolarıyla aynı MP3 işinde '
                                             'karıştırabilirsiniz; ücretsiz sayfada 33’e kadar. Site Instagram’a '
                                             'oturum açmaz. Hikâyeler, Öne Çıkanlar ve gizli hesaplar '
                                             'dönüştürülmez.'],
                                            ['Sınırlar ve hatalar',
                                             'Instagram istekleri sınırlarsa o satır nedeni gösterir; birkaç '
                                             'dakika bekleyin ve yalnızca başarısız bağlantıları yeniden deneyin. '
                                             'Planınızdan uzun bir video o satırda reddedilir. İşin geri kalanı '
                                             'devam eder. ZIP’i saklayın; sunucu kopyaları yaklaşık bir saat sonra '
                                             'silinir.',
                                             'Ayrıca bakın: <a href="/instagram-reels-downloader/">Reels</a>, <a '
                                             'href="/mp3-downloader/">MP3 indirici</a>, <a '
                                             'href="/how-to/instagram/">Instagram toplu rehberi</a>.']],
                               'faq': [('MP3 kalitesi nedir?',
                                        '192 kbps, Reel’in veya videonun herkese açık izinden.'),
                                       ('Hikâyeleri veya Öne Çıkanları dönüştürebilir miyim?',
                                        'Hayır. Site Instagram’a oturum açmaz, bu yüzden atlanırlar.'),
                                       ('Fotoğraf veya karusel ne olur?',
                                        'MP3 kipi durağan görselleri atlar. Slaytları kaydetmek için Otomatik’i '
                                        'kullanın.'),
                                       ('Aynı ZIP’te YouTube karıştırabilir miyim?',
                                        'Evet. İkisini yapıştırın ve Ses (MP3) seçin.')]},
        '/facebook-to-mp3/': {'title': 'Facebook’tan MP3’e: herkese açık videoların sesi',
                              'desc': 'Herkese açık Facebook videolarının sesini 192 kbps MP3 olarak kaydedin. 33 '
                                      'bağlantıya kadar yapıştırın ve bir ZIP indirin. Oturum yok.',
                              'h1': 'Facebook’tan MP3’e, <span class="m">herkese açık videolar için</span>',
                              'lead': 'Herkese açık Facebook videolarını yapıştırın, Ses (MP3) seçin ve sesi 192 '
                                      'kbps ile bir ZIP’e kaydedin. Site oturum açmaz, bu yüzden yalnızca '
                                      'arkadaşlara açık veya kapalı gruptaki videolar atlanır. YouTube aynı '
                                      'listede olabilir.',
                              'crumb': 'Facebook’tan MP3’e',
                              'tool': True,
                              'howto': [('Her herkese açık videoyu kopyalayın',
                                         'Herkesin açabileceği bir videoda Paylaş’ı, ardından Bağlantıyı '
                                         'kopyala’yı kullanın (facebook.com veya fb.watch).'),
                                        ('Ses (MP3) seçin',
                                         'İsterseniz diğer ağlarla karıştırarak 33 bağlantıya kadar yapıştırın ve '
                                         'MP3’ü ayarlayın.'),
                                        ('ZIP’i indirin',
                                         'Her herkese açık video, tek arşivde 192 kbps’lik bir MP3 olur.')],
                              'sections': [['Herkese açık Facebook videolarından ses',
                                            'Ses (MP3), herkese açık bir Facebook videosunun izini çıkarır ve 192 '
                                            'kbps ile kaydeder. Fotoğraf gönderilerini atlar; bunlar için <a '
                                            'href="/facebook-photo-downloader/">Facebook fotoğraf '
                                            'indiricisinde</a> Otomatik’i kullanın.',
                                            'Kutu, <a href="/facebook-downloader/">Facebook indiricisiyle</a> aynı '
                                            'araçtır. Facebook video bağlantılarını YouTube veya diğer ağlarla bir '
                                            'MP3 işinde karıştırabilirsiniz; ücretsiz sayfada 33’e kadar. Site '
                                            'Facebook’a asla oturum açmaz, bu yüzden yalnızca arkadaşlara açık '
                                            'videolar, özel gruplar ve yalnızca oturumdan sonra görünen gönderiler '
                                            'kaydedilemez.'],
                                           ['Sınırlar ve hatalar',
                                            'Facebook veri merkezi adreslerinden gelen ziyaretleri sık sık '
                                            'reddeder. Bu olduğunda satır nedeni gösterir, adres failures.txt’ye '
                                            'yazılır ve işin geri kalanı devam eder. Ücretsiz sayfa her videoyu '
                                            'yaklaşık 10 dakika ile sınırlar. Premium yaklaşık 60 dakikaya izin '
                                            'verir. ZIP’i saklayın; sunucu kopyaları yaklaşık bir saat sonra '
                                            'silinir.',
                                            'Ayrıca bakın: <a href="/facebook-downloader/">Facebook videoları</a>, '
                                            '<a href="/facebook-photo-downloader/">Facebook fotoğrafları</a>, <a '
                                            'href="/mp3-downloader/">MP3 indirici</a>, <a '
                                            'href="/how-to/facebook/">Facebook toplu rehberi</a>.']],
                              'faq': [('MP3 kalitesi nedir?', '192 kbps, videonun herkese açık ses izinden.'),
                                      ('Gizli bir Facebook videosunu dönüştürebilir miyim?',
                                       'Hayır. Özel video kipi ve Facebook oturumu yoktur.'),
                                      ('Fotoğraf gönderileri ne olur?',
                                       'MP3 kipi görselleri atlar. Facebook fotoğraf sayfasında Otomatik’i '
                                       'kullanın.'),
                                      ('Bir MP3 ZIP’inde Facebook ve YouTube karıştırabilir miyim?',
                                       'Evet. İkisini yapıştırın ve Ses (MP3) seçin.')]},
        '/facebook-photo-downloader/': {'title': 'Facebook fotoğraflarını toplu ve herkese açık indirme',
                                        'desc': 'Herkese açık Facebook fotoğraf gönderilerini toplu indirin. 33 '
                                                'bağlantıya kadar yapıştırın ve görselleri bir ZIP’te, oturum '
                                                'açmadan kaydedin.',
                                        'h1': 'Facebook fotoğraf indirici, <span class="m">herkese açık görseller '
                                              'için</span>',
                                        'lead': 'Herkese açık Facebook fotoğraf gönderilerini yapıştırın ve '
                                                'görselleri bir ZIP’te kaydedin, 33 bağlantıya kadar. Videolar '
                                                'veya diğer ağlarla karıştırabilirsiniz. Site oturum açmaz.',
                                        'crumb': 'Facebook fotoğrafları',
                                        'tool': True,
                                        'howto': [('Her herkese açık fotoğraf gönderisini kopyalayın',
                                                   'Herkese açık fotoğrafı açın ve bağlantıyı kopyalayın (Paylaş '
                                                   've Bağlantıyı kopyala, veya çubuk: facebook.com).'),
                                                  ('33 bağlantıya kadar ekleyin',
                                                   'İndiriciye veya ana sayfaya yapıştırın. Diğer ağlar da '
                                                   'olabilir. Otomatik’te bırakın.'),
                                                  ('ZIP’i indirin',
                                                   'İndir’e dokunun. Her herkese açık fotoğraf bir ZIP içinde '
                                                   'görsel olarak kaydedilir.')],
                                        'sections': [['Herkese açık fotoğraf gönderileri, bir ZIP',
                                                      'Bu sayfa herkese açık Facebook fotoğraf gönderilerini '
                                                      'görsel olarak kaydeder. Fotoğrafların görsel kalması için '
                                                      'Otomatik’te bırakın. Bağlantı bir videoyu gösteriyorsa '
                                                      'Otomatik onu MP4 olarak kaydeder; Ses (MP3) kipi görselleri '
                                                      'atlar, bu yüzden bir fotoğraf işinde kullanmayın.',
                                                      'Kutu, <a href="/facebook-downloader/">Facebook '
                                                      'indiricisiyle</a> aynı toplu araçtır. Facebook '
                                                      'fotoğraflarını Instagram, Flickr veya diğer ağlarla '
                                                      'karıştırabilirsiniz; ücretsiz sayfada 33’e kadar.'],
                                                     ['Bağlantı nasıl kopyalanır',
                                                      'Herkese açık gönderiyi açın ve adresi kopyalayın. '
                                                      'Uygulamada Paylaş ve Bağlantıyı kopyala’yı kullanın. '
                                                      'Bağlantıyı gizli pencerede kontrol edin: Facebook oturum '
                                                      'isterse bu site de açamaz. Yalnızca arkadaşlara açık veya '
                                                      'kapalı gruptaki gönderiler atlanır.'],
                                                     ['Bu sayfanın yapmadıkları',
                                                      'Facebook’a oturum açmaz. Tek bağlantıdan bütün bir albümü '
                                                      'veya profili açmaz: istediğiniz her gönderiyi kopyalayın. '
                                                      'Bir videonun SD ve HD kopyasını vermez; herkese açık bir '
                                                      'videodan yalnızca bir dosya kaydedilir, en iyisi, varsa HD.',
                                                      'Ayrıca bakın: <a href="/facebook-downloader/">Facebook '
                                                      'videoları</a>, <a href="/facebook-to-mp3/">Facebook’tan '
                                                      'MP3’e</a>, <a href="/how-to/facebook/">Facebook toplu '
                                                      'rehberi</a>.']],
                                        'faq': [('Facebook hesabı gerekir mi?',
                                                 'Hayır. Yalnızca oturum açmadan açılan fotoğraflar kaydedilir.'),
                                                ('Tek bağlantıyla bütün bir albümü indirebilir miyim?',
                                                 'Hayır. Her herkese açık gönderinin bağlantısını ekleyin; '
                                                 'ücretsiz sayfada 33’e kadar.'),
                                                ('Aynı ZIP’te video veya Instagram karıştırabilir miyim?',
                                                 'Evet. Fotoğrafların görsel, videoların MP4 kalması için '
                                                 'Otomatik’te bırakın.'),
                                                ('Bir fotoğraf neden atlandı?',
                                                 'Yalnızca arkadaşlara açık olabilir, kapalı bir grupta olabilir '
                                                 'veya oturum isteyebilir. O satırı ve failures.txt’yi okuyun.')]},
        '/reddit-image-downloader/': {'title': 'Reddit görsellerini ve galerilerini indirme',
                                      'desc': 'Herkese açık Reddit görsellerini ve galeri slaytlarını toplu '
                                              'indirin. 33 gönderi bağlantısına kadar yapıştırın ve resimleri bir '
                                              'ZIP’te kaydedin.',
                                      'h1': 'Reddit görsel indirici, <span class="m">gönderiler ve galeriler '
                                            'için</span>',
                                      'lead': 'Herkese açık Reddit görsellerini ve bir galerinin her öğesini bir '
                                              'ZIP’te kaydedin, 33 bağlantıya kadar, oturum açmadan. Yalnızca '
                                              'metin gönderilerinin dosyası yoktur. YouTube veya Imgur aynı '
                                              'listede olabilir.',
                                      'crumb': 'Reddit görselleri',
                                      'tool': True,
                                      'howto': [('Her herkese açık gönderiyi kopyalayın',
                                                 'Gönderiyi açın ve reddit.com adresini (veya Reddit’in gösterdiği '
                                                 'kısa bağlantıyı) kopyalayın.'),
                                                ('33 bağlantıya kadar yapıştırın',
                                                 'Galerileri, tek fotoğrafları ve diğer ağları '
                                                 'karıştırabilirsiniz. Otomatik’te bırakın.'),
                                                ('ZIP’i indirin',
                                                 'Her herkese açık görsel ve her galeri slaytı kendi dosyası '
                                                 'olarak kaydedilir.')],
                                      'sections': [['Görseller ve galeriler, metin gönderileri değil',
                                                    'Bu sayfa herkese açık Reddit gönderilerindeki görselleri '
                                                    'kaydeder. Otomatik’te bırakırsanız bir galeri öğe başına bir '
                                                    'dosya olarak, sırayla kaydedilir. Yalnızca metin gönderisi '
                                                    'dosya üretmez ve o satır failures.txt’ye düşer; işin geri '
                                                    'kalanı tamamlanır.',
                                                    'Kutu, <a href="/reddit-downloader/">Reddit indiricisiyle</a> '
                                                    'aynı araçtır. Reddit görsellerini Imgur, Flickr veya YouTube '
                                                    'videolarıyla karıştırabilirsiniz; ücretsiz sayfada 33’e '
                                                    'kadar. Reddit hesabı gerekmez.'],
                                                   ['Bu sayfanın yapmadıkları',
                                                    'Reddit’e oturum açmaz. Bütün bir subreddit’i taramaz ve '
                                                    'yorumları kaydetmez. Gönderi gizliyse, silindiyse veya Reddit '
                                                    'oturum istiyorsa o satır nedeni gösterir.',
                                                    'Ayrıca bakın: <a href="/reddit-downloader/">Reddit '
                                                    'videoları</a>, <a href="/how-to/reddit/">Reddit toplu '
                                                    'rehberi</a>, <a href="/troubleshooting/">indirme '
                                                    'hataları</a>.']],
                                      'faq': [('Reddit hesabı gerekir mi?',
                                               'Hayır. Yalnızca oturum açmadan açılan gönderiler kaydedilir.'),
                                              ('Galeri ne olur?',
                                               'Herkese açık galerideki her görsel veya video, sırayla, kendi '
                                               'dosyası olarak kaydedilir.'),
                                              ('Gönderi yalnızca metinse?',
                                               'O zaman kaydedilecek dosya yoktur. O satır failures.txt’ye düşer; '
                                               'geri kalanı tamamlanır.'),
                                              ('Imgur veya YouTube karıştırabilir miyim?',
                                               'Evet. Her dosya türünün doğru kalması için Otomatik’te bırakın, '
                                               'tek ZIP’te.')]},
        '/pinterest-video-downloader/': {'title': 'Pinterest videolarını indirme: herkese açık video Pin’leri',
                                         'desc': 'Herkese açık Pinterest video Pin’lerini toplu indirin. 33 Pin '
                                                 'bağlantısına kadar yapıştırın ve videoları MP4 olarak tek ZIP’te '
                                                 'kaydedin.',
                                         'h1': 'Pinterest video indirici, <span class="m">herkese açık video '
                                               'Pin’leri için</span>',
                                         'lead': 'Herkese açık Pinterest video Pin’lerini yapıştırın ve MP4 olarak '
                                                 'bir ZIP’te kaydedin, 33 bağlantıya kadar. Pano veya profil '
                                                 'bağlantısı tüm Pin’leri indirmez. YouTube veya diğer ağlar da '
                                                 'olabilir.',
                                         'crumb': 'Pinterest videoları',
                                         'tool': True,
                                         'howto': [('Her video Pin’inin bağlantısını kopyalayın',
                                                    'Herkese açık Pin’i açın ve adresini kopyalayın; panonun veya '
                                                    'profilin değil.'),
                                                   ('33 bağlantıya kadar ekleyin',
                                                    'İndiriciye yapıştırın. Diğer ağlar da olabilir. Otomatik veya '
                                                    'Video (MP4) bırakın.'),
                                                   ('ZIP’i indirin',
                                                    'Her herkese açık video Pin’i tek ZIP’te MP4 olarak '
                                                    'kaydedilir.')],
                                         'sections': [['Video Pin’leri, bütün bir pano değil',
                                                       'Bu sayfa herkese açık video Pin’lerini MP4 olarak '
                                                       'kaydeder. Otomatik’te bırakın veya Video (MP4) seçin. Ses '
                                                       '(MP3) seçerseniz yalnızca ses 192 kbps ile kaydedilir. '
                                                       'Pano, profil veya arama taranmaz: istediğiniz her Pin’i '
                                                       'kopyalayın; ücretsiz sayfada 33’e kadar.',
                                                       'Kutu, <a href="/pinterest-downloader/">Pinterest '
                                                       'indiricisiyle</a> aynı araçtır. Video Pin’lerini fotoğraf '
                                                       'Pin’leri, Flickr veya YouTube ile aynı ZIP’te '
                                                       'karıştırabilirsiniz.'],
                                                      ['Bu sayfanın yapmadıkları',
                                                       'Pinterest’e oturum açmaz. Pinterest Pin’i görmek için '
                                                       'oturum isterse bu site de açmaz. “Herkese açık”, yeniden '
                                                       'yayımlama izni değildir. Yalnızca kaydetme hakkınız olanı '
                                                       'indirin.',
                                                       'Ayrıca bakın: <a href="/pinterest-downloader/">Pinterest '
                                                       'indirici</a>, <a href="/how-to/pinterest/">Pinterest toplu '
                                                       'rehberi</a>, <a href="/terms/">koşullar</a>.']],
                                         'faq': [('Tek bağlantıyla bütün bir panoyu indirebilir miyim?',
                                                  'Hayır. Her herkese açık Pin’in bağlantısını ekleyin; ücretsiz '
                                                  'sayfada 33’e kadar.'),
                                                 ('Fotoğraf Pin’leri de geçerli mi?',
                                                  'Evet, Otomatik’te bırakırsanız. Bu sayfa video Pin’leri '
                                                  'içindir; fotoğraflar görsel olarak kaydedilir.'),
                                                 ('Bir video Pin’inin yalnızca sesini kaydedebilir miyim?',
                                                  'Evet. Ses (MP3) seçin; ses 192 kbps ile kaydedilir.'),
                                                 ('Bir Pin neden atlandı?',
                                                  'Gizli veya silinmiş olabilir, ya da bağlantı bir panoya gitmiş '
                                                  'olabilir. O satırı ve failures.txt’yi okuyun.')]},
        '/twitter-photo-downloader/': {'title': 'X (Twitter) fotoğraflarını açık gönderilerden indirme',
                                       'desc': 'Herkese açık X (Twitter) gönderilerindeki görselleri toplu '
                                               'indirin. 33 bağlantıya kadar yapıştırın ve fotoğrafları bir ZIP’te '
                                               'kaydedin.',
                                       'h1': 'X fotoğraf indirici, <span class="m">herkese açık gönderiler '
                                             'için</span>',
                                       'lead': 'Herkese açık X (Twitter) gönderilerindeki görselleri bir ZIP’te '
                                               'kaydedin, 33 bağlantıya kadar. Bir gönderide birden çok görsel '
                                               'varsa her biri kendi dosyası olarak kaydedilir. x.com ve '
                                               'twitter.com adresleri geçerlidir. Site oturum açmaz.',
                                       'crumb': 'X fotoğrafları',
                                       'tool': True,
                                       'howto': [('Her herkese açık gönderiyi kopyalayın',
                                                  'Uygulamada Paylaş’a, ardından Bağlantıyı kopyala’ya dokunun '
                                                  'veya x.com ya da twitter.com adresini kopyalayın.'),
                                                 ('33 bağlantıya kadar yapıştırın',
                                                  'Fotoğrafları, videoları ve diğer ağları karıştırabilirsiniz. '
                                                  'Otomatik’te bırakın.'),
                                                 ('ZIP’i indirin',
                                                  'Her herkese açık görsel, tek ZIP’te kendi dosyası olarak '
                                                  'kaydedilir.')],
                                       'sections': [['Herkese açık gönderilerdeki görseller',
                                                     'Bu sayfa herkese açık X gönderilerindeki görselleri '
                                                     'kaydeder. Bir gönderide birden çok fotoğraf varsa, '
                                                     'Otomatik’te bırakırsanız her biri sırayla bir dosya olur. '
                                                     'Aynı gönderideki bir video MP4 olarak kaydedilir. Ses (MP3) '
                                                     'kipi durağan görselleri atlar.',
                                                     'Kutu, <a href="/twitter-downloader/">X indiricisiyle</a> '
                                                     'aynı araçtır. x.com ve twitter.com adresleri geçerlidir. X '
                                                     'gönderilerini Instagram veya Reddit ile karıştırabilirsiniz; '
                                                     'ücretsiz sayfada 33’e kadar. Bir zincir veya profil baştan '
                                                     'sona taranmaz: istediğiniz her gönderiyi kopyalayın.'],
                                                    ['Bu sayfanın yapmadıkları',
                                                     'Oturum açmaz. Korumalı hesapları açmaz. Tek bağlantıdan bir '
                                                     'profili veya bütün bir zinciri indirmez. Hesapsız bir '
                                                     'tarayıcı gönderiyi açamıyorsa bu indirici de açamaz.',
                                                     'Ayrıca bakın: <a href="/twitter-downloader/">X '
                                                     'videoları</a>, <a href="/how-to/x/">X toplu rehberi</a>, <a '
                                                     'href="/troubleshooting/">indirme hataları</a>.']],
                                       'faq': [('x.com ve twitter.com bağlantıları geçerli mi?',
                                                'Evet. İkisi de aynı herkese açık gönderiyi gösterir ve kabul '
                                                'edilir.'),
                                               ('Bir gönderide birden çok görsel varsa?',
                                                'Her herkese açık görsel ZIP içinde kendi dosyası olarak '
                                                'kaydedilir.'),
                                               ('Korumalı bir hesaptan indirebilir miyim?',
                                                'Hayır. Site oturum açmaz, bu yüzden yalnızca hesapsız açılan '
                                                'gönderiler kaydedilir.'),
                                               ('Instagram veya Reddit karıştırabilir miyim?',
                                                'Evet. Fotoğrafların görsel kalması için Otomatik’te bırakın, tek '
                                                'ZIP’te.')]},
        '/tiktok-photo-downloader/': {'title': 'TikTok fotoğraflarını indirme: herkese açık slaytlar',
                                      'desc': 'Herkese açık TikTok fotoğraf slayt gösterilerini toplu indirin. 33 '
                                              'bağlantıya kadar yapıştırın ve her görseli bir ZIP’te kaydedin.',
                                      'h1': 'TikTok fotoğraf indirici, <span class="m">herkese açık slayt '
                                            'gösterileri için</span>',
                                      'lead': 'Herkese açık bir TikTok fotoğraf gönderisindeki her görseli '
                                              'kaydedin. 33 bağlantıya kadar yapıştırın ve slaytları bir ZIP’te '
                                              'alın, tek başına veya videolarla karışık.',
                                      'crumb': 'TikTok fotoğrafları',
                                      'tool': True,
                                      'howto': [('Her fotoğraf gönderisini kopyalayın',
                                                 'Paylaş’a, ardından Bağlantıyı kopyala’ya dokunun. Kısa '
                                                 'vm.tiktok.com bağlantıları da geçerlidir.'),
                                                ('33 bağlantıya kadar yapıştırın',
                                                 'Fotoğraf gönderileri aynı işi TikTok videoları veya diğer '
                                                 'ağlarla paylaşabilir.'),
                                                ('ZIP’i indirin',
                                                 'Her herkese açık slaytın görsel olarak kalması için Otomatik’te '
                                                 'bırakın.')],
                                      'sections': [['Fotoğraf gönderileri, slayt slayt',
                                                    'Bazı herkese açık TikTok gönderileri video değil, fotoğraf '
                                                    'slayt gösterisidir. Bu sayfa, TikTok gönderiyi oturum açmadan '
                                                    'gösterdiğinde her görseli slayt sırasıyla kendi dosyası '
                                                    'olarak kaydeder. Otomatik’te bırakın. Ses (MP3) durağan '
                                                    'görselleri atlar, bu yüzden fotoğraf gönderisi için yanlış '
                                                    'biçimdir.',
                                                    'Kutu, <a href="/tiktok-downloader/">TikTok indiricisiyle</a> '
                                                    'aynı toplu araçtır. Fotoğraf gönderilerini olağan TikTok '
                                                    'videolarıyla veya Instagram ve YouTube ile '
                                                    'karıştırabilirsiniz; ücretsiz sayfada 33’e kadar. Kısa '
                                                    'vm.tiktok.com bağlantıları tam adresler gibi geçerlidir.'],
                                                   ['Bu sayfanın yapmadıkları',
                                                    'TikTok’a oturum açmaz. Gizli ve silinmiş gönderiler atlanır. '
                                                    'Bütün bir profili indirmez. TikTok bir slayt gösterisini '
                                                    'oturuma kadar gizlerse o satır nedeni gösterir ve '
                                                    'failures.txt’ye yazılır; diğer satırlar tamamlanır.',
                                                    'Ayrıca bakın: <a href="/tiktok-downloader/">TikTok '
                                                    'videoları</a>, <a href="/tiktok-to-mp3/">TikTok’tan '
                                                    'MP3’e</a>, <a href="/how-to/tiktok/">TikTok toplu '
                                                    'rehberi</a>.']],
                                      'faq': [('Slaytlar ayrı mı kaydedilir?',
                                               'Evet. Her herkese açık slayt, sırayla, kendi dosyası olur.'),
                                              ('Fotoğraf gönderilerini TikTok videolarıyla karıştırabilir miyim?',
                                               'Evet. Görsellerin fotoğraf, videoların MP4 kalması için '
                                               'Otomatik’te bırakın.'),
                                              ('Kısa vm.tiktok.com bağlantıları geçerli mi?',
                                               'Evet. Kısa ve tam bağlantılar kabul edilir.'),
                                              ('Fotoğraf gönderisinde Ses (MP3) kullanabilir miyim?',
                                               'Hayır. MP3 kipi durağan görselleri atlar. Fotoğraf slayt '
                                               'gösterileri için Otomatik’i kullanın.')]}},
 'ru': {'/instagram-reels-downloader/': {'title': 'Скачать Reels Instagram: много сразу',
                                         'desc': 'Скачивайте публичные Reels Instagram пакетом. Вставьте до 33 '
                                                 'ссылок и сохраните каждый Reel как MP4 в одном ZIP, без входа.',
                                         'h1': 'Загрузчик Reels Instagram для <span class="m">многих Reels '
                                               'сразу</span>',
                                         'lead': 'Сохраняйте публичные Reels Instagram десятками. Вставьте ссылки, '
                                                 'нажмите «Скачать» и получите каждый Reel как MP4 в одном ZIP.',
                                         'crumb': 'Reels Instagram',
                                         'howto': [('Скопируйте ссылку на Reel',
                                                    'В Instagram откройте Reel, нажмите на самолётик или три точки '
                                                    'и выберите «Копировать ссылку».'),
                                                   ('Добавьте до 33 ссылок',
                                                    'Reels можно смешать с фото, каруселями или другими сетями. '
                                                    'Оставьте Авто или Видео (MP4).'),
                                                   ('Скачайте ZIP',
                                                    'Каждый публичный Reel сохраняется как MP4, до 720p на '
                                                    'бесплатной странице.')],
                                         'sections': [['Что вы получаете',
                                                       'Каждый Reel сохраняется как MP4, с именем по аккаунту и '
                                                       'подписи, до 720p на бесплатной странице. Premium позволяет '
                                                       '1080p. Если нужен только звук, выберите Аудио (MP3) с '
                                                       'битрейтом 192 кбит/с.',
                                                       'Ссылки на обычные публикации тоже подходят: видео '
                                                       'сохраняется как видео, фото — как изображение, карусель — '
                                                       'слайд за слайдом. Для фото см. <a '
                                                       'href="/instagram-photo-downloader/">загрузчик фото</a>.'],
                                                      ['Чего эта страница не делает',
                                                       'Она не входит в Instagram. Не скачивает Stories и '
                                                       'Highlights. Если Instagram показывает Reel только после '
                                                       'входа, строка указывает причину и попадает в failures.txt; '
                                                       'остальной пакет продолжается.',
                                                       'См. также: <a href="/instagram-downloader/">загрузчик '
                                                       'Instagram</a>, <a href="/instagram-to-mp3/">Instagram в '
                                                       'MP3</a>, <a href="/how-to/instagram/">массовое '
                                                       'руководство</a>.']],
                                         'faq': [('Сколько Reels можно скачать за раз?',
                                                  'До 33 на этой странице, в одном ZIP.'),
                                                 ('Сохраняются ли они в полном качестве?',
                                                  'До 720p как MP4 на бесплатной странице. Premium на этом сайте '
                                                  'позволяет до 1080p.'),
                                                 ('Нужен ли аккаунт Instagram?',
                                                  'Нет. Скачиваются только публичные Reels, без входа.'),
                                                 ('Можно ли сохранить только звук Reel?',
                                                  'Да. Выберите формат Аудио (MP3).')],
                                         'tool': True},
        '/instagram-photo-downloader/': {'title': 'Скачать фото Instagram, включая карусели',
                                         'desc': 'Скачивайте публичные фото Instagram и каждый слайд карусели в '
                                                 'полном размере. До 33 ссылок и один ZIP.',
                                         'h1': 'Загрузчик фото Instagram, <span class="m">включая карусели</span>',
                                         'lead': 'Сохраняйте фото публичных публикаций Instagram в полном размере: '
                                                 'одно изображение или каждый слайд карусели, из многих публикаций '
                                                 'сразу.',
                                         'crumb': 'Фото Instagram',
                                         'howto': [('Скопируйте ссылку на публикацию',
                                                    'В Instagram откройте публикацию, нажмите на самолётик или три '
                                                    'точки и выберите «Копировать ссылку».'),
                                                   ('Добавьте до 33 ссылок',
                                                    'Фото можно смешать с Reels или другими сетями. Оставьте Авто; '
                                                    'режим MP3 пропускает фото.'),
                                                   ('Скачайте ZIP',
                                                    'Каждое фото сохраняется в самом большом размере, который '
                                                    'предлагает Instagram. Карусель даёт по файлу на слайд.')],
                                         'sections': [['Что вы получаете',
                                                       'Каждое фото сохраняется в самом большом размере, который '
                                                       'Instagram отдаёт для этой публикации. Карусель с '
                                                       'несколькими слайдами даёт по файлу на слайд, '
                                                       'пронумерованным по порядку, а видеослайды сохраняются как '
                                                       'MP4 рядом с фото.',
                                                       'Скачивать можно только публичные публикации. Эта страница '
                                                       'не входит в Instagram. Выбирайте Аудио (MP3) только для '
                                                       'звука видео; в фотопосте это пропускает изображения.'],
                                                      ['Чего эта страница не делает',
                                                       'Она не скачивает Stories и Highlights. Не превращает '
                                                       'профиль в список всех фото. Если публикация недоступна, '
                                                       'строка попадает в failures.txt, остальные продолжаются.',
                                                       'См. также: <a '
                                                       'href="/instagram-carousel-downloader/">карусели</a>, <a '
                                                       'href="/instagram-reels-downloader/">Reels</a>, <a '
                                                       'href="/how-to/instagram/">массовое руководство</a>.']],
                                         'faq': [('Скачивается ли каждый слайд карусели?',
                                                  'Да. Каждый слайд сохраняется как отдельный файл, '
                                                  'пронумерованный по порядку.'),
                                                 ('В каком размере сохраняются фото?',
                                                  'В самом большом размере, который Instagram отдаёт для этой '
                                                  'публикации.'),
                                                 ('Можно ли скачать фото с закрытого аккаунта?',
                                                  'Нет. Только публикации, которые можно увидеть без входа.'),
                                                 ('Что выбрать: Авто или MP3?',
                                                  'Авто. Режим MP3 пропускает фото.')],
                                         'tool': True},
        '/instagram-carousel-downloader/': {'title': 'Скачать карусель Instagram: каждый слайд',
                                            'desc': 'Скачивайте каждый слайд публичной карусели Instagram, фото '
                                                    'или видео, из многих публикаций сразу, в одном ZIP.',
                                            'h1': 'Загрузчик каруселей Instagram для <span class="m">каждого '
                                                  'слайда</span>',
                                            'lead': 'Вставьте ссылки на публичные карусели Instagram и сохраните '
                                                    'каждый слайд как отдельный файл, пронумерованный по порядку, '
                                                    'в одном ZIP. Их можно смешать с Reels или другими сетями.',
                                            'crumb': 'Карусели Instagram',
                                            'howto': [('Скопируйте ссылку на карусель',
                                                       'Откройте публичную публикацию и скопируйте ссылку. Профиля '
                                                       'или хештега недостаточно.'),
                                                      ('Вставьте список',
                                                       'Добавьте до 33 ссылок или смешайте их с Reels и другими '
                                                       'сетями. Оставьте Авто.'),
                                                      ('Скачайте ZIP',
                                                       'Каждый слайд сохраняется как отдельный файл, по порядку, в '
                                                       'одном ZIP.')],
                                            'sections': [['По файлу на слайд, в исходном порядке',
                                                          'Публичная карусель — это публикация с несколькими '
                                                          'слайдами. Эта страница сохраняет все: фото остаётся '
                                                          'изображением, видеослайд сохраняется как MP4. Файлы '
                                                          'нумеруются в том же порядке, что и в публикации.',
                                                          'Поле сверху — тот же пакетный инструмент, что и <a '
                                                          'href="/instagram-downloader/">загрузчик Instagram</a>. '
                                                          'Авто — правильный выбор, потому что Аудио (MP3) '
                                                          'пропускает фото и потеряет слайды-изображения.'],
                                                         ['Чего эта страница не делает',
                                                          'Она не входит в аккаунт. Не скачивает Stories и '
                                                          'Highlights. Не превращает профиль в список всех '
                                                          'каруселей: вставьте нужные публикации. Если карусель '
                                                          'недоступна, строка попадает в failures.txt, остальные '
                                                          'продолжаются.',
                                                          'См. также: <a '
                                                          'href="/instagram-photo-downloader/">фото</a>, <a '
                                                          'href="/instagram-reels-downloader/">Reels</a>, <a '
                                                          'href="/instagram-to-mp3/">Instagram в MP3</a>.']],
                                            'faq': [('Каждый слайд становится отдельным файлом?',
                                                     'Да. Фото остаются изображениями, видеослайды — MP4, '
                                                     'пронумерованные в том же порядке.'),
                                                    ('Можно ли смешать карусели с Reels в одном ZIP?',
                                                     'Да. Вставьте оба в один список, до 33 на бесплатной '
                                                     'странице, и оставьте Авто.'),
                                                    ('Работают ли Stories?',
                                                     'Нет. Этот сайт не скачивает Stories и Highlights Instagram.'),
                                                    ('Нужен ли аккаунт?',
                                                     'Нет. Сохраняются только публичные карусели, которые '
                                                     'открываются без входа.')],
                                            'tool': True},
        '/youtube-shorts-downloader/': {'title': 'Скачать YouTube Shorts пакетом, вертикально',
                                        'desc': 'Скачивайте много YouTube Shorts сразу как вертикальные MP4 или их '
                                                'звук как MP3. До 33 ссылок и один ZIP, без аккаунта.',
                                        'h1': 'Загрузчик YouTube Shorts для <span class="m">целых списков '
                                              'Shorts</span>',
                                        'lead': 'Соберите нужные Shorts, вставьте все ссылки и получите каждый '
                                                'Short как вертикальный MP4 в одной папке, в одном ZIP.',
                                        'crumb': 'YouTube Shorts',
                                        'howto': [('Скопируйте ссылку на Short',
                                                   'В YouTube нажмите «Поделиться» на Short, затем «Копировать '
                                                   'ссылку». Ссылки вида youtube.com/shorts/… работают.'),
                                                  ('Вставьте до 33 ссылок',
                                                   'Shorts можно смешать с горизонтальными видео или другими '
                                                   'сетями. Оставьте Авто или Видео (MP4).'),
                                                  ('Скачайте ZIP',
                                                   'Каждый публичный Short сохраняется вертикально, до 720×1280 на '
                                                   'бесплатной странице.')],
                                        'sections': [['Что вы получаете',
                                                      'На этой странице каждый Short — это MP4 до 720p по короткой '
                                                      'стороне, поэтому вертикальный Short может быть 720×1280, '
                                                      'либо только звук как MP3 с битрейтом 192 кбит/с. Для '
                                                      'обычных видео используйте <a '
                                                      'href="/youtube-downloader/">загрузчик YouTube</a> или '
                                                      'страницу <a href="/youtube-video-downloader/">YouTube в '
                                                      'MP4</a>.',
                                                      'Shorts с возрастным ограничением требуют входа и не могут '
                                                      'быть скачаны. Если YouTube просит подтвердить, что вы не '
                                                      'робот, подождите немного и повторите эту строку.'],
                                                     ['Чего эта страница не делает',
                                                      'Она не входит в Google. Не скачивает весь канал и не всю '
                                                      'подборку: ссылка на Short внутри плейлиста сохраняет только '
                                                      'этот Short. Неудачные строки попадают в failures.txt.',
                                                      'См. также: <a href="/youtube-to-mp3/">YouTube в MP3</a>, <a '
                                                      'href="/how-to/youtube/">массовое руководство по '
                                                      'YouTube</a>, <a href="/tiktok-downloader/">TikTok</a>.']],
                                        'faq': [('Сохраняются ли Shorts вертикально?',
                                                 'Да, в том же формате 9:16, что и на YouTube, до 720×1280 на '
                                                 'бесплатной странице.'),
                                                ('Можно ли скачать Shorts как MP3?',
                                                 'Да. Выберите формат Аудио (MP3), битрейт 192 кбит/с.'),
                                                ('Сколько Shorts за раз?', 'До 33 на этом сайте, в одном ZIP.'),
                                                ('А Shorts с возрастным ограничением?',
                                                 'Их нельзя скачать. Этот сайт не входит в Google.')],
                                        'tool': True},
        '/youtube-video-downloader/': {'title': 'YouTube в MP4: сохранить список видео',
                                       'desc': 'YouTube в MP4 для многих ссылок сразу. Сервер объединяет '
                                               'изображение и звук в один MP4, до 720p и около 10 минут, в одном '
                                               'ZIP.',
                                       'h1': 'YouTube в MP4',
                                       'lead': 'Вставьте список ссылок YouTube и сохраните каждое публичное видео '
                                               'как один MP4 или как MP3. Основное руководство — <a '
                                               'href="/youtube-downloader/">загрузчик YouTube</a>.',
                                       'crumb': 'YouTube в MP4',
                                       'howto': [('Скопируйте ссылку на видео',
                                                  'В YouTube нажмите «Поделиться», затем «Копировать ссылку». '
                                                  'Работают youtu.be/… и youtube.com/watch?v=…'),
                                                 ('Вставьте до 33 ссылок',
                                                  'Их можно смешать с Shorts или другими сетями. Авто или Видео '
                                                  '(MP4) сохраняет изображение.'),
                                                 ('Скачайте ZIP',
                                                  'Сервер объединяет изображение и звук в один MP4, до 720p на '
                                                  'бесплатной странице.')],
                                       'sections': [['Что вы получаете',
                                                     'YouTube часто хранит изображение и звук отдельно; сервер '
                                                     'объединяет их в один MP4. На этом сайте самое высокое '
                                                     'изображение — 720p. Видео длиннее примерно 10 минут '
                                                     'отклоняются на бесплатной странице; Premium позволяет около '
                                                     '60 минут.',
                                                     'Ссылка на видео внутри плейлиста скачивает только это видео, '
                                                     'не весь список. Копируйте каждое нужное видео, до 33 на '
                                                     'бесплатной странице.'],
                                                    ['Чего эта страница не делает',
                                                     'Она не входит в Google. Видео с возрастным ограничением, '
                                                     'только для участников или частные сохранить нельзя. Эта '
                                                     'страница не предлагает 4K. Для Shorts см. <a '
                                                     'href="/youtube-shorts-downloader/">загрузчик Shorts</a>.',
                                                     'См. также: <a href="/youtube-to-mp3/">YouTube в MP3</a>, <a '
                                                     'href="/how-to/youtube/">массовое руководство</a>, <a '
                                                     'href="/mp3-downloader/">MP3</a>.']],
                                       'faq': [('Можно ли скачать YouTube в 4K?',
                                                'На этом сайте нет. Видео останавливается на 720p на бесплатной '
                                                'странице и на 1080p с Premium.'),
                                               ('Можно ли скачать YouTube как MP3?',
                                                'Да. Выберите Аудио (MP3); битрейт 192 кбит/с.'),
                                               ('Ссылка на плейлист скачивает весь плейлист?',
                                                'Ссылка на видео внутри плейлиста скачивает только это видео.'),
                                               ('А видео с возрастным ограничением?',
                                                'Их нельзя скачать. Этот сайт не входит в Google.')],
                                       'tool': True},
        '/mp3-downloader/': {'title': 'Загрузчик MP3: звук многих видео сразу',
                             'desc': 'Извлеките MP3 из многих открытых видео сразу. Смешайте YouTube, TikTok, '
                                     'Instagram и другие, до 33 ссылок, в одном ZIP.',
                             'h1': 'Загрузчик MP3 для <span class="m">многих ссылок сразу</span>',
                             'lead': 'Выберите Аудио (MP3) и вставьте список открытых видео. Звук сохраняется как '
                                     'MP3, до 33 ссылок сразу, в одном ZIP. Вы можете смешивать YouTube, TikTok, '
                                     'Instagram, Facebook, X, Vimeo и Dailymotion в одном списке.',
                             'crumb': 'Загрузчик MP3',
                             'tool': True,
                             'howto': [('Скопируйте ссылки на видео',
                                        'Скопируйте адреса открытых видео с YouTube, TikTok или другой '
                                        'поддерживаемой сети.'),
                                       ('Выберите Аудио (MP3)',
                                        'Добавьте каждую ссылку или вставьте список в одно поле. Поставьте формат '
                                        'Аудио (MP3).'),
                                       ('Скачайте один ZIP',
                                        'Нажмите Скачать. Браузер сохранит ZIP с теми MP3, которые получились.')],
                             'sections': [['Пакетный звук, а не по одной конвертации',
                                           'Страницы «YouTube в MP3» с одной ссылкой заставляют повторять одни и '
                                           'те же шаги для каждого адреса. Эта страница — пакетный загрузчик MP3: '
                                           'вы добавляете много открытых ссылок, один раз нажимаете Скачать и '
                                           'получаете ZIP с файлами MP3. Ссылка без звука, закрытая или длиннее '
                                           'вашего тарифа попадает в failures.txt; остальное завершается.',
                                           'Выбор формата тот же, что на главной. Аудио (MP3) указывает серверу '
                                           'сохранить звук и отбросить изображение. Это работает с открытыми видео '
                                           'указанных сетей. Это не открывает платный, только для участников или '
                                           'закрытый звук. Это не скачивает подкасты и музыкальные магазины, где '
                                           'нужен вход.'],
                                          ['Когда лучше выбрать Авто',
                                           'Если в списке есть и видео, и публикации с фото, оставьте Авто. Авто '
                                           'сохраняет видео как MP4 (или как изображения, если это фото). Режим '
                                           'MP3 пропускает статичные изображения, поэтому фото Flickr или '
                                           'Instagram в задании MP3 не даст файл изображения.',
                                           'См. также: <a href="/youtube-to-mp3/">YouTube в MP3</a>, <a '
                                           'href="/tiktok-to-mp3/">TikTok в MP3</a>, <a '
                                           'href="/limits/">лимиты</a>, <a href="/">пакетный загрузчик '
                                           'видео</a>.']],
                             'faq': [('Какие сайты можно использовать для MP3?',
                                      'Открытые видео YouTube, TikTok, Instagram, Facebook, X, Vimeo, Dailymotion '
                                      'и других сетей, которые этот загрузчик может прочитать. Смешайте их в одном '
                                      'списке.'),
                                     ('Какое качество у MP3?', 'Сервер извлекает звук как MP3 с 192 кбит/с.'),
                                     ('Можно ли сразу преобразовать 33 ссылки YouTube?',
                                      'Да, на бесплатной странице. Premium допускает 100 ссылок сразу, с 500 '
                                      'ссылками в календарный месяц для вошедшего аккаунта.'),
                                     ('Почему публикация с фото была пропущена?',
                                      'Аудио (MP3) сохраняет звук и пропускает статичные изображения. Используйте '
                                      'Авто, если в списке есть фото.')]},
        '/youtube-to-mp3/': {'title': 'YouTube в MP3: сразу много видео',
                             'desc': 'Преобразуйте много открытых видео YouTube в MP3 сразу. Вставьте до 33 ссылок '
                                     'или смешайте TikTok и другие и сохраните один ZIP.',
                             'h1': 'YouTube в MP3 для <span class="m">всего списка сразу</span>',
                             'lead': 'Вставьте список открытых ссылок YouTube или Shorts, выберите Аудио (MP3) и '
                                     'сохраните ZIP со звуковыми файлами. В то же задание можно добавить открытые '
                                     'видео TikTok или Instagram.',
                             'crumb': 'YouTube в MP3',
                             'tool': True,
                             'howto': [('Скопируйте каждую открытую ссылку',
                                        'Скопируйте адрес watch, youtu.be или Shorts для каждого открытого видео.'),
                                       ('Выберите Аудио (MP3)',
                                        'Добавьте до 33 ссылок или смешайте другие сети и поставьте формат Аудио '
                                        '(MP3).'),
                                       ('Скачайте ZIP',
                                        'Нажмите Скачать. Звук сохраняется как MP3 с 192 кбит/с в одном ZIP.')],
                             'sections': [['Список ссылок YouTube, один ZIP с MP3',
                                           'Скопируйте каждую ссылку watch или Shorts (youtube.com/watch, youtu.be '
                                           'или youtube.com/shorts). Нажмите Добавить ссылку или вставьте '
                                           'несколько адресов в одно поле — они разделятся на строки. Поставьте '
                                           'формат Аудио (MP3) и нажмите Скачать. Изображение отбрасывается; звук '
                                           'сохраняется как MP3 с 192 кбит/с.',
                                           'Видео только для участников, закрытые видео и видео с возрастным '
                                           'ограничением, где нужен вход в Google, здесь преобразовать нельзя. '
                                           'Сайт никогда не входит в YouTube. Видео длиннее вашего тарифа '
                                           'отклоняется только в этой строке.'],
                                          ['Не только YouTube',
                                           'В отличие от конвертера только для YouTube, этот загрузчик может '
                                           'включить ссылки TikTok, Instagram или Vimeo в то же задание MP3. В '
                                           'этом пакетный и многосетевой подход: один список, один ZIP. Если нужны '
                                           'также изображения или файлы MP4, используйте <a '
                                           'href="/youtube-downloader/">загрузчик видео YouTube</a> с Авто или '
                                           'Видео (MP4).',
                                           'См. также: <a href="/mp3-downloader/">загрузчик MP3</a>, <a '
                                           'href="/how-to/youtube/">пакетное руководство по YouTube</a>, <a '
                                           'href="/troubleshooting/">ошибки загрузки</a>.']],
                             'faq': [('Какое качество у MP3?', '192 кбит/с, из открытой звуковой дорожки видео.'),
                                     ('Ссылка на плейлист преобразует все видео?',
                                      'Нет. Если ссылка — видео в плейлисте, преобразуется только оно. Скопируйте '
                                      'каждое нужное видео, до 33 на бесплатной странице.'),
                                     ('Можно ли смешать TikTok или Instagram в одном ZIP с MP3?',
                                      'Да. Вставьте оба и выберите Аудио (MP3).'),
                                     ('Почему видео не удалось?',
                                      'Оно может быть закрытым, только для участников, с возрастным ограничением '
                                      'или длиннее вашего тарифа. Прочитайте эту строку и failures.txt.')]},
        '/tiktok-to-mp3/': {'title': 'TikTok в MP3: звук многих видео сразу',
                            'desc': 'Сохраните звук многих открытых видео TikTok как MP3 сразу. Вставьте до 33 '
                                    'ссылок или смешайте другие сети в одном ZIP.',
                            'h1': 'TikTok в MP3 для <span class="m">многих видео сразу</span>',
                            'lead': 'Вставьте ссылки на открытые видео TikTok, выберите Аудио (MP3) и сохраните '
                                    'звук с 192 кбит/с в ZIP. В то же задание можно смешать YouTube или другие '
                                    'сети. Это не страница только для TikTok.',
                            'crumb': 'TikTok в MP3',
                            'tool': True,
                            'howto': [('Скопируйте каждое открытое видео',
                                       'В приложении нажмите Поделиться, затем Скопировать ссылку. Короткая ссылка '
                                       'vm.tiktok.com тоже подходит.'),
                                      ('Выберите Аудио (MP3)',
                                       'Вставьте до 33 ссылок в загрузчик или на главную и поставьте формат Аудио '
                                       '(MP3).'),
                                      ('Скачайте ZIP',
                                       'Нажмите Скачать и оставьте вкладку открытой, пока браузер не сохранит '
                                       'ZIP.')],
                            'sections': [['Много ссылок TikTok, один ZIP с MP3',
                                          'Откройте преобразователь TikTok в MP3 или <a href="/">главную</a>, '
                                          'вставьте до 33 ссылок и выберите Аудио (MP3). Звук сохраняется с 192 '
                                          'кбит/с. Фотослайды в этом режиме пропускаются; для них используйте Авто '
                                          'в <a href="/tiktok-photo-downloader/">загрузчике фото TikTok</a>.',
                                          'Страница только для TikTok заставила бы повторять один и тот же шаг для '
                                          'каждого адреса. Здесь работа — это список, и неудачная строка не '
                                          'прерывает остальные. Stories TikTok не поддерживаются, потому что сайт '
                                          'не входит в аккаунт.'],
                                         ['Смешение сетей и лимиты',
                                          'Вы можете добавить YouTube, Instagram или другие сети в тот же ZIP с '
                                          'MP3. На бесплатной странице: 33 ссылки и около 10 минут на видео. '
                                          'Premium (28 $ в месяц или 120 $ в год) допускает 100 ссылок, около 60 '
                                          'минут и 500 ссылок в календарный месяц для вошедшего аккаунта.',
                                          'См. также: <a href="/tiktok-downloader/">загрузчик видео TikTok</a>, <a '
                                          'href="/mp3-downloader/">загрузчик MP3</a>, <a '
                                          'href="/how-to/tiktok/">пакетное руководство по TikTok</a>, <a '
                                          'href="/compare-downloaders/">чем это отличается от инструментов одной '
                                          'ссылки</a>.']],
                            'faq': [('Это страница только для TikTok?',
                                     'Нет. TikTok — одна из двенадцати сетей, и их можно смешивать в одном задании '
                                     'MP3.'),
                                    ('Какое качество у MP3?', '192 кбит/с, из открытой дорожки видео.'),
                                    ('Можно ли смешать ссылки YouTube?',
                                     'Да. Вставьте оба и выберите Аудио (MP3); вы получите один ZIP.'),
                                    ('А фотослайд?',
                                     'Режим MP3 пропускает статичные изображения. Используйте Авто на странице '
                                     'фото TikTok.')]},
        '/vimeo-to-mp3/': {'title': 'Vimeo в MP3: звук многих видео сразу',
                           'desc': 'Преобразуйте открытые видео Vimeo в MP3 с 192 кбит/с. Вставьте до 33 ссылок и '
                                   'сохраните звук в одном ZIP.',
                           'h1': 'Vimeo в MP3 для <span class="m">списка открытых видео</span>',
                           'lead': 'Вставьте открытые ссылки Vimeo, выберите Аудио (MP3) и сохраните звук с 192 '
                                   'кбит/с в ZIP. Закрытые или защищённые паролем видео пропускаются, потому что '
                                   'сайт не входит в аккаунт. YouTube может быть в том же списке.',
                           'crumb': 'Vimeo в MP3',
                           'tool': True,
                           'howto': [('Скопируйте каждую открытую ссылку Vimeo',
                                      'Откройте открытое видео и скопируйте адрес vimeo.com.'),
                                     ('Выберите Аудио (MP3)',
                                      'Вставьте до 33 ссылок и поставьте формат Аудио (MP3). Можно добавить другие '
                                      'сети.'),
                                     ('Скачайте ZIP',
                                      'Нажмите Скачать. Каждое открытое видео становится MP3 с 192 кбит/с.')],
                           'sections': [['Только звук, из открытых видео Vimeo',
                                         'Эта страница извлекает звуковую дорожку открытых видео Vimeo и сохраняет '
                                         'её как MP3 с 192 кбит/с. Она не экспортирует кадр. Авто или Видео (MP4) '
                                         'в <a href="/vimeo-downloader/">загрузчике Vimeo</a> сохраняет '
                                         'изображение, если оно нужно.',
                                         'Поле — тот же пакетный инструмент. Вы можете смешивать ссылки Vimeo с '
                                         'YouTube или другими сетями в задании MP3, до 33 на бесплатной странице. '
                                         'Сайт не входит в Vimeo, поэтому закрытые или защищённые паролем видео '
                                         'сохранить нельзя.'],
                                        ['Лимиты и ошибки',
                                         'Видео длиннее вашего тарифа (около 10 минут на бесплатной странице, '
                                         'около 60 с Premium) отклоняется только в этой строке. Если Vimeo просит '
                                         'вход или пароль, строка показывает причину и попадает в failures.txt; '
                                         'остальное задание продолжается. Сохраните ZIP; копии на сервере '
                                         'удаляются примерно через час.',
                                         'См. также: <a href="/vimeo-downloader/">видео Vimeo</a>, <a '
                                         'href="/mp3-downloader/">загрузчик MP3</a>, <a '
                                         'href="/how-to/vimeo/">пакетное руководство по Vimeo</a>.']],
                           'faq': [('Какое качество у MP3?', '192 кбит/с, из открытой дорожки видео.'),
                                   ('Можно ли преобразовать закрытое или защищённое паролем видео?',
                                    'Нет. Нет режима закрытого видео и входа в Vimeo.'),
                                   ('Есть ли экспорт кадра?',
                                    'Нет. Эта страница сохраняет только звук как MP3. Используйте Авто или MP4, '
                                    'если нужно видео.'),
                                   ('Можно ли смешать YouTube в том же ZIP с MP3?',
                                    'Да. Вставьте оба и выберите Аудио (MP3).')]},
        '/instagram-to-mp3/': {'title': 'Instagram в MP3: звук Reels и видео',
                               'desc': 'Сохраните звук открытых Reels и видео Instagram как MP3 с 192 кбит/с. '
                                       'Вставьте до 33 ссылок и скачайте один ZIP.',
                               'h1': 'Instagram в MP3 для <span class="m">открытых Reels и видео</span>',
                               'lead': 'Вставьте открытые Reels или видеопубликации, выберите Аудио (MP3) и '
                                       'сохраните звук с 192 кбит/с в ZIP. Фото в этом режиме пропускаются. Сайт '
                                       'не входит в аккаунт, поэтому не преобразует Stories и актуальные.',
                               'crumb': 'Instagram в MP3',
                               'tool': True,
                               'howto': [('Скопируйте каждый открытый Reel или видео',
                                          'В приложении нажмите бумажный самолётик или три точки и выберите '
                                          'Скопировать ссылку.'),
                                         ('Выберите Аудио (MP3)',
                                          'Вставьте до 33 ссылок и поставьте формат Аудио (MP3). Фото будут '
                                          'пропущены.'),
                                         ('Скачайте ZIP',
                                          'Нажмите Скачать. Каждое открытое видео становится MP3 с 192 кбит/с.')],
                               'sections': [['Звук открытых Reels и видеопубликаций',
                                             'Аудио (MP3) извлекает дорожку открытого Reel или видео и сохраняет '
                                             'её с 192 кбит/с. Фото и статичные слайды карусели пропускаются. Если '
                                             'в списке также есть фото, используйте Авто в <a '
                                             'href="/instagram-downloader/">загрузчике Instagram</a> или на '
                                             'странице <a href="/instagram-photo-downloader/">фото</a>.',
                                             'Вы можете смешивать Reels с видео YouTube или TikTok в том же '
                                             'задании MP3, до 33 на бесплатной странице. Сайт не входит в '
                                             'Instagram. Stories, актуальные и закрытые аккаунты не '
                                             'преобразуются.'],
                                            ['Лимиты и ошибки',
                                             'Если Instagram ограничивает запросы, строка показывает причину; '
                                             'подождите несколько минут и повторите только неудачные ссылки. Видео '
                                             'длиннее вашего тарифа отклоняется в этой строке. Остальное задание '
                                             'продолжается. Сохраните ZIP; копии на сервере удаляются примерно '
                                             'через час.',
                                             'См. также: <a href="/instagram-reels-downloader/">Reels</a>, <a '
                                             'href="/mp3-downloader/">загрузчик MP3</a>, <a '
                                             'href="/how-to/instagram/">пакетное руководство по Instagram</a>.']],
                               'faq': [('Какое качество у MP3?', '192 кбит/с, из открытой дорожки Reel или видео.'),
                                       ('Можно ли преобразовать Stories или актуальные?',
                                        'Нет. Сайт не входит в Instagram, поэтому они пропускаются.'),
                                       ('А фото или карусель?',
                                        'Режим MP3 пропускает статичные изображения. Используйте Авто, чтобы '
                                        'сохранить слайды.'),
                                       ('Можно ли смешать YouTube в том же ZIP?',
                                        'Да. Вставьте оба и выберите Аудио (MP3).')]},
        '/facebook-to-mp3/': {'title': 'Facebook в MP3: звук открытых видео',
                              'desc': 'Сохраните звук открытых видео Facebook как MP3 с 192 кбит/с. Вставьте до 33 '
                                      'ссылок и скачайте один ZIP. Без входа.',
                              'h1': 'Facebook в MP3 для <span class="m">открытых видео</span>',
                              'lead': 'Вставьте открытые видео Facebook, выберите Аудио (MP3) и сохраните звук с '
                                      '192 кбит/с в ZIP. Сайт не входит в аккаунт, поэтому видео только для друзей '
                                      'или из закрытой группы пропускаются. YouTube может быть в том же списке.',
                              'crumb': 'Facebook в MP3',
                              'tool': True,
                              'howto': [('Скопируйте каждое открытое видео',
                                         'Используйте Поделиться у видео, которое может открыть любой человек, '
                                         'затем Скопировать ссылку (facebook.com или fb.watch).'),
                                        ('Выберите Аудио (MP3)',
                                         'Вставьте до 33 ссылок, при желании смешанных с другими сетями, и '
                                         'поставьте MP3.'),
                                        ('Скачайте ZIP',
                                         'Каждое открытое видео становится MP3 с 192 кбит/с в одном архиве.')],
                              'sections': [['Звук открытых видео Facebook',
                                            'Аудио (MP3) извлекает дорожку открытого видео Facebook и сохраняет её '
                                            'с 192 кбит/с. Публикации с фото пропускаются; для них используйте '
                                            'Авто в <a href="/facebook-photo-downloader/">загрузчике фото '
                                            'Facebook</a>.',
                                            'Поле — тот же инструмент, что и <a '
                                            'href="/facebook-downloader/">загрузчик Facebook</a>. Вы можете '
                                            'смешивать видеоссылки Facebook с YouTube или другими сетями в задании '
                                            'MP3, до 33 на бесплатной странице. Сайт никогда не входит в Facebook, '
                                            'поэтому нельзя сохранить видео только для друзей, из закрытых групп и '
                                            'публикации, которые появляются только после входа.'],
                                           ['Лимиты и ошибки',
                                            'Facebook часто отклоняет посещения с адреса центра обработки данных. '
                                            'Тогда строка показывает причину, адрес попадает в failures.txt, а '
                                            'остальное задание продолжается. Бесплатная страница ограничивает '
                                            'каждое видео примерно 10 минутами. Premium допускает около 60 минут. '
                                            'Сохраните ZIP; копии на сервере удаляются примерно через час.',
                                            'См. также: <a href="/facebook-downloader/">видео Facebook</a>, <a '
                                            'href="/facebook-photo-downloader/">фото Facebook</a>, <a '
                                            'href="/mp3-downloader/">загрузчик MP3</a>, <a '
                                            'href="/how-to/facebook/">пакетное руководство по Facebook</a>.']],
                              'faq': [('Какое качество у MP3?', '192 кбит/с, из открытой звуковой дорожки видео.'),
                                      ('Можно ли преобразовать закрытое видео Facebook?',
                                       'Нет. Нет режима закрытого видео и входа в Facebook.'),
                                      ('А публикации с фото?',
                                       'Режим MP3 пропускает изображения. Используйте Авто на странице фото '
                                       'Facebook.'),
                                      ('Можно ли смешать Facebook и YouTube в одном ZIP с MP3?',
                                       'Да. Вставьте оба и выберите Аудио (MP3).')]},
        '/facebook-photo-downloader/': {'title': 'Скачать фото Facebook: открытые и сразу много',
                                        'desc': 'Скачайте открытые фотопубликации Facebook пакетом. Вставьте до 33 '
                                                'ссылок и сохраните изображения в одном ZIP, без входа.',
                                        'h1': 'Загрузчик фото Facebook для <span class="m">открытых '
                                              'изображений</span>',
                                        'lead': 'Вставьте открытые фотопубликации Facebook и сохраните изображения '
                                                'в ZIP, до 33 ссылок. Их можно смешать с видео или другими сетями. '
                                                'Сайт не входит в аккаунт.',
                                        'crumb': 'Фото Facebook',
                                        'tool': True,
                                        'howto': [('Скопируйте каждую открытую фотопубликацию',
                                                   'Откройте открытое фото и скопируйте ссылку (Поделиться и '
                                                   'Скопировать ссылку или строка: facebook.com).'),
                                                  ('Добавьте до 33 ссылок',
                                                   'Вставьте их в загрузчик или на главную. Можно добавить другие '
                                                   'сети. Оставьте Авто.'),
                                                  ('Скачайте ZIP',
                                                   'Нажмите Скачать. Каждое открытое фото сохраняется как '
                                                   'изображение в ZIP.')],
                                        'sections': [['Открытые фотопубликации, один ZIP',
                                                      'Эта страница сохраняет открытые фотопубликации Facebook как '
                                                      'изображения. Оставьте Авто, чтобы фото оставались фото. '
                                                      'Если ссылка ведёт на видео, Авто сохраняет его как MP4; '
                                                      'режим Аудио (MP3) пропускает изображения, поэтому не '
                                                      'используйте его для задания с фото.',
                                                      'Поле — тот же пакетный инструмент, что и <a '
                                                      'href="/facebook-downloader/">загрузчик Facebook</a>. Вы '
                                                      'можете смешивать фото Facebook с Instagram, Flickr или '
                                                      'другими сетями, до 33 на бесплатной странице.'],
                                                     ['Как скопировать ссылку',
                                                      'Откройте открытую публикацию и скопируйте адрес. В '
                                                      'приложении используйте Поделиться и Скопировать ссылку. '
                                                      'Проверьте ссылку в окне инкогнито: если Facebook просит '
                                                      'войти, этот сайт тоже не сможет её открыть. Публикации '
                                                      'только для друзей или в закрытой группе пропускаются.'],
                                                     ['Чего эта страница не делает',
                                                      'Она не входит в Facebook. Она не открывает целые альбомы и '
                                                      'не собирает профиль по одной ссылке: скопируйте каждую '
                                                      'нужную публикацию. Она не выдаёт копию SD и HD одного '
                                                      'видео; из открытого видео сохраняется только один файл, '
                                                      'лучший, в HD если он есть.',
                                                      'См. также: <a href="/facebook-downloader/">видео '
                                                      'Facebook</a>, <a href="/facebook-to-mp3/">Facebook в '
                                                      'MP3</a>, <a href="/how-to/facebook/">пакетное руководство '
                                                      'по Facebook</a>.']],
                                        'faq': [('Нужен ли аккаунт Facebook?',
                                                 'Нет. Сохраняются только фото, которые открываются без входа.'),
                                                ('Можно ли скачать целый альбом одной ссылкой?',
                                                 'Нет. Добавьте ссылку каждой открытой публикации, до 33 на '
                                                 'бесплатной странице.'),
                                                ('Можно ли смешать видео или Instagram в том же ZIP?',
                                                 'Да. Оставьте Авто, чтобы фото оставались изображениями, а видео '
                                                 '— MP4.'),
                                                ('Почему фото пропущено?',
                                                 'Оно может быть только для друзей, в закрытой группе или '
                                                 'требовать входа. Прочитайте эту строку и failures.txt.')]},
        '/reddit-image-downloader/': {'title': 'Скачать изображения Reddit и галереи',
                                      'desc': 'Скачайте открытые изображения Reddit и слайды галерей пакетом. '
                                              'Вставьте до 33 ссылок на публикации и сохраните картинки в одном '
                                              'ZIP.',
                                      'h1': 'Загрузчик изображений Reddit для <span class="m">публикаций и '
                                            'галерей</span>',
                                      'lead': 'Сохраните открытые изображения Reddit и каждый элемент галереи в '
                                              'одном ZIP, до 33 ссылок, без входа. У текстовых публикаций нет '
                                              'файла. YouTube или Imgur могут быть в том же списке.',
                                      'crumb': 'Изображения Reddit',
                                      'tool': True,
                                      'howto': [('Скопируйте каждую открытую публикацию',
                                                 'Откройте публикацию и скопируйте адрес reddit.com (или короткую '
                                                 'ссылку, которую показывает Reddit).'),
                                                ('Вставьте до 33 ссылок',
                                                 'Можно смешивать галереи, отдельные фото и другие сети. Оставьте '
                                                 'Авто.'),
                                                ('Скачайте ZIP',
                                                 'Каждое открытое изображение и каждый слайд галереи сохраняется '
                                                 'отдельным файлом.')],
                                      'sections': [['Изображения и галереи, не текстовые публикации',
                                                    'Эта страница сохраняет изображения открытых публикаций '
                                                    'Reddit. Галерея сохраняется как один файл на элемент, по '
                                                    'порядку, если вы оставляете Авто. Текстовая публикация не '
                                                    'даёт файла, и эта строка попадает в failures.txt; остальное '
                                                    'задание завершается.',
                                                    'Поле — тот же инструмент, что и <a '
                                                    'href="/reddit-downloader/">загрузчик Reddit</a>. Вы можете '
                                                    'смешивать изображения Reddit с Imgur, Flickr или видео '
                                                    'YouTube, до 33 на бесплатной странице. Аккаунт Reddit не '
                                                    'нужен.'],
                                                   ['Чего эта страница не делает',
                                                    'Она не входит в Reddit. Она не обходит целое сообщество и не '
                                                    'сохраняет комментарии. Если публикация закрытая, удалена или '
                                                    'Reddit просит войти, строка показывает причину.',
                                                    'См. также: <a href="/reddit-downloader/">видео Reddit</a>, <a '
                                                    'href="/how-to/reddit/">пакетное руководство по Reddit</a>, <a '
                                                    'href="/troubleshooting/">ошибки загрузки</a>.']],
                                      'faq': [('Нужен ли аккаунт Reddit?',
                                               'Нет. Сохраняются только публикации, которые открываются без '
                                               'входа.'),
                                              ('А галерея?',
                                               'Каждое изображение или видео открытой галереи сохраняется '
                                               'отдельным файлом, по порядку.'),
                                              ('А если публикация только текст?',
                                               'Тогда сохранять нечего. Эта строка попадает в failures.txt; '
                                               'остальное завершается.'),
                                              ('Можно ли смешать Imgur или YouTube?',
                                               'Да. Оставьте Авто, чтобы каждый тип файла сохранился правильно, в '
                                               'одном ZIP.')]},
        '/pinterest-video-downloader/': {'title': 'Скачать видео Pinterest: открытые видеошины',
                                         'desc': 'Скачайте открытые видеошины Pinterest пакетом. Вставьте до 33 '
                                                 'ссылок на пины и сохраните видео как MP4 в одном ZIP.',
                                         'h1': 'Загрузчик видео Pinterest для <span class="m">открытых '
                                               'видеошинов</span>',
                                         'lead': 'Вставьте открытые видеошины Pinterest и сохраните их как MP4 в '
                                                 'ZIP, до 33 ссылок. Ссылка на доску или профиль не скачивает все '
                                                 'пины. Можно добавить YouTube или другие сети.',
                                         'crumb': 'Видео Pinterest',
                                         'tool': True,
                                         'howto': [('Скопируйте ссылку каждого видеошина',
                                                    'Откройте открытый пин и скопируйте его адрес, а не доски или '
                                                    'профиля.'),
                                                   ('Добавьте до 33 ссылок',
                                                    'Вставьте их в загрузчик. Можно добавить другие сети. Оставьте '
                                                    'Авто или Видео (MP4).'),
                                                   ('Скачайте ZIP',
                                                    'Каждый открытый видеопин сохраняется как MP4 в одном ZIP.')],
                                         'sections': [['Видеошины, не вся доска',
                                                       'Эта страница сохраняет открытые видеошины как MP4. '
                                                       'Оставьте Авто или выберите Видео (MP4). Если выбрать Аудио '
                                                       '(MP3), сохраняется только звук с 192 кбит/с. Доска, '
                                                       'профиль или поиск не обходятся: скопируйте каждый нужный '
                                                       'пин, до 33 на бесплатной странице.',
                                                       'Поле — тот же инструмент, что и <a '
                                                       'href="/pinterest-downloader/">загрузчик Pinterest</a>. Вы '
                                                       'можете смешивать видеошины с фотопинами, Flickr или '
                                                       'YouTube в одном ZIP.'],
                                                      ['Чего эта страница не делает',
                                                       'Она не входит в Pinterest. Если Pinterest просит войти, '
                                                       'чтобы показать пин, этот сайт тоже его не откроет. '
                                                       '«Открытый» — не разрешение заново публиковать. Скачивайте '
                                                       'только то, что вам разрешено сохранять.',
                                                       'См. также: <a href="/pinterest-downloader/">загрузчик '
                                                       'Pinterest</a>, <a href="/how-to/pinterest/">пакетное '
                                                       'руководство по Pinterest</a>, <a '
                                                       'href="/terms/">условия</a>.']],
                                         'faq': [('Можно ли скачать целую доску одной ссылкой?',
                                                  'Нет. Добавьте ссылку каждого открытого пина, до 33 на '
                                                  'бесплатной странице.'),
                                                 ('Подойдут ли и фотопины?',
                                                  'Да, если оставить Авто. Эта страница рассчитана на видеошины; '
                                                  'фото сохраняются как изображения.'),
                                                 ('Можно ли сохранить только звук видеошина?',
                                                  'Да. Выберите Аудио (MP3); звук сохраняется с 192 кбит/с.'),
                                                 ('Почему пин пропущен?',
                                                  'Он может быть закрытым, удалённым, или ссылка вела на доску. '
                                                  'Прочитайте эту строку и failures.txt.')]},
        '/twitter-photo-downloader/': {'title': 'Скачать фото X (Twitter) из открытых записей',
                                       'desc': 'Скачайте изображения из открытых записей X (Twitter) пакетом. '
                                               'Вставьте до 33 ссылок и сохраните фото в одном ZIP.',
                                       'h1': 'Загрузчик фото X для <span class="m">открытых записей</span>',
                                       'lead': 'Сохраните изображения открытых записей X (Twitter) в ZIP, до 33 '
                                               'ссылок. Если в записи несколько изображений, каждое сохраняется '
                                               'отдельным файлом. Подходят адреса x.com и twitter.com. Сайт не '
                                               'входит в аккаунт.',
                                       'crumb': 'Фото X',
                                       'tool': True,
                                       'howto': [('Скопируйте каждую открытую запись',
                                                  'В приложении нажмите Поделиться, затем Скопировать ссылку, либо '
                                                  'скопируйте адрес x.com или twitter.com.'),
                                                 ('Вставьте до 33 ссылок',
                                                  'Можно смешивать фото, видео и другие сети. Оставьте Авто.'),
                                                 ('Скачайте ZIP',
                                                  'Каждое открытое изображение сохраняется отдельным файлом в '
                                                  'одном ZIP.')],
                                       'sections': [['Изображения из открытых записей',
                                                     'Эта страница сохраняет изображения открытых записей X. Если '
                                                     'в записи несколько фото, каждое становится файлом, по '
                                                     'порядку, если вы оставляете Авто. Видео в той же записи '
                                                     'сохраняется как MP4. Режим Аудио (MP3) пропускает статичные '
                                                     'изображения.',
                                                     'Поле — тот же инструмент, что и <a '
                                                     'href="/twitter-downloader/">загрузчик X</a>. Подходят адреса '
                                                     'x.com и twitter.com. Вы можете смешивать записи X с '
                                                     'Instagram или Reddit, до 33 на бесплатной странице. Цепочка '
                                                     'или профиль целиком не обходятся: скопируйте каждую нужную '
                                                     'запись.'],
                                                    ['Чего эта страница не делает',
                                                     'Она не входит в аккаунт. Она не открывает защищённые '
                                                     'профили. Она не скачивает профиль или всю цепочку по одной '
                                                     'ссылке. Если браузер без аккаунта не открывает запись, этот '
                                                     'загрузчик тоже не сможет.',
                                                     'См. также: <a href="/twitter-downloader/">видео X</a>, <a '
                                                     'href="/how-to/x/">пакетное руководство по X</a>, <a '
                                                     'href="/troubleshooting/">ошибки загрузки</a>.']],
                                       'faq': [('Подходят ли ссылки x.com и twitter.com?',
                                                'Да. Обе ведут на одну и ту же открытую запись и принимаются.'),
                                               ('Если в записи несколько изображений?',
                                                'Каждое открытое изображение сохраняется отдельным файлом в ZIP.'),
                                               ('Можно ли скачать из защищённого аккаунта?',
                                                'Нет. Сайт не входит в аккаунт, поэтому сохраняются только записи, '
                                                'которые открываются без него.'),
                                               ('Можно ли смешать Instagram или Reddit?',
                                                'Да. Оставьте Авто, чтобы фото оставались изображениями, в одном '
                                                'ZIP.')]},
        '/tiktok-photo-downloader/': {'title': 'Скачать фото TikTok: открытые слайд-шоу',
                                      'desc': 'Скачайте открытые фотослайды TikTok пакетом. Вставьте до 33 ссылок '
                                              'и сохраните каждое изображение в одном ZIP.',
                                      'h1': 'Загрузчик фото TikTok для <span class="m">открытых слайд-шоу</span>',
                                      'lead': 'Сохраните каждое изображение открытой фотопубликации TikTok. '
                                              'Вставьте до 33 ссылок и получите слайды в ZIP, отдельно или вместе '
                                              'с видео.',
                                      'crumb': 'Фото TikTok',
                                      'tool': True,
                                      'howto': [('Скопируйте каждую фотопубликацию',
                                                 'Нажмите Поделиться, затем Скопировать ссылку. Короткие ссылки '
                                                 'vm.tiktok.com тоже подходят.'),
                                                ('Вставьте до 33 ссылок',
                                                 'Фотопубликации могут быть в одном задании с видео TikTok или '
                                                 'другими сетями.'),
                                                ('Скачайте ZIP',
                                                 'Оставьте Авто, чтобы каждый открытый слайд сохранился как '
                                                 'изображение.')],
                                      'sections': [['Фотопубликации, слайд за слайдом',
                                                    'Некоторые открытые публикации TikTok — это фотослайды, а не '
                                                    'видео. Эта страница сохраняет каждое изображение отдельным '
                                                    'файлом, в порядке слайд-шоу, когда TikTok показывает '
                                                    'публикацию без входа. Оставьте Авто. Аудио (MP3) пропускает '
                                                    'статичные изображения, поэтому это не тот формат для '
                                                    'фотопубликации.',
                                                    'Поле — тот же пакетный инструмент, что и <a '
                                                    'href="/tiktok-downloader/">загрузчик TikTok</a>. Вы можете '
                                                    'смешивать фотопубликации с обычными видео TikTok или с '
                                                    'Instagram и YouTube, до 33 на бесплатной странице. Короткие '
                                                    'ссылки vm.tiktok.com работают как полные адреса.'],
                                                   ['Чего эта страница не делает',
                                                    'Она не входит в TikTok. Закрытые и удалённые публикации '
                                                    'пропускаются. Она не скачивает целый профиль. Если TikTok '
                                                    'скрывает слайд-шоу до входа, строка показывает причину и '
                                                    'попадает в failures.txt; остальные завершаются.',
                                                    'См. также: <a href="/tiktok-downloader/">видео TikTok</a>, <a '
                                                    'href="/tiktok-to-mp3/">TikTok в MP3</a>, <a '
                                                    'href="/how-to/tiktok/">пакетное руководство по TikTok</a>.']],
                                      'faq': [('Слайды сохраняются отдельно?',
                                               'Да. Каждый открытый слайд становится отдельным файлом, по '
                                               'порядку.'),
                                              ('Можно ли смешать фотопубликации с видео TikTok?',
                                               'Да. Оставьте Авто, чтобы изображения оставались фото, а видео — '
                                               'MP4.'),
                                              ('Подходят ли короткие ссылки vm.tiktok.com?',
                                               'Да. Принимаются и короткие, и полные ссылки.'),
                                              ('Можно ли использовать Аудио (MP3) для фотопубликации?',
                                               'Нет. Режим MP3 пропускает статичные изображения. Для фотослайдов '
                                               'используйте Авто.')]}},
 'hi': {'/instagram-reels-downloader/': {'title': 'Instagram Reels डाउनलोडर: कई Reels एक साथ',
                                         'desc': 'सार्वजनिक Instagram Reels बल्क में डाउनलोड करें। 33 लिंक तक '
                                                 'चिपकाएँ और MP4 एक ZIP में सहेजें। Stories या लॉग इन नहीं।',
                                         'h1': 'Instagram Reels डाउनलोडर <span class="m">पूरी सूची के लिए</span>',
                                         'lead': 'सार्वजनिक Reels चिपकाएँ और उन्हें ऊर्ध्वाधर MP4 के रूप में एक '
                                                 'ZIP में सहेजें, 33 लिंक तक। उसी सूची में अन्य नेटवर्क भी आ सकते '
                                                 'हैं। साइट लॉग इन नहीं करती।',
                                         'crumb': 'Instagram Reels',
                                         'tool': True,
                                         'howto': [('हर खुला Reel कॉपी करें',
                                                    'ऐप में पेपर प्लेन या तीन बिंदु दबाएँ, फिर लिंक कॉपी करें।'),
                                                   ('33 लिंक तक चिपकाएँ',
                                                    'केवल Reels या अन्य नेटवर्क के साथ। ऑटो या वीडियो (MP4) रखें।'),
                                                   ('ZIP डाउनलोड करें',
                                                    'डाउनलोड दबाएँ। हर सार्वजनिक Reel मुफ़्त पेज पर 720p तक MP4 '
                                                    'बनता है।')],
                                         'sections': [['Reels, Stories नहीं',
                                                       'Reels छोटे ऊर्ध्वाधर वीडियो हैं और उसी आकार में MP4 बनते '
                                                       'हैं, मुफ़्त पेज पर 720p तक (खड़े फ्रेम पर 720×1280; सीमा '
                                                       'छोटी भुजा पर है)। Stories और हाइलाइट्स समर्थित नहीं हैं, '
                                                       'क्योंकि साइट Instagram में प्रवेश नहीं करती।',
                                                       'फ़ोटो या कैरसेल उसी बैच में हो तो ऑटो रखें। MP3 स्थिर '
                                                       'चित्र छोड़ देगा।'],
                                                      ['कई लिंक, एक ZIP',
                                                       'एक-लिंक वाला Reels टूल हर पते पर दोहराव करता है। यहाँ सूची '
                                                       'एक काम है। आप Reels को YouTube Shorts या TikTok के साथ '
                                                       'मिला सकते हैं, मुफ़्त पेज पर 33 तक।',
                                                       'देखें <a href="/instagram-downloader/">Instagram '
                                                       'डाउनलोडर</a>, <a href="/instagram-to-mp3/">Instagram से '
                                                       'MP3</a>, <a href="/how-to/instagram/">Instagram '
                                                       'गाइड</a>।']],
                                         'faq': [('Stories भी?', 'नहीं। साइट लॉग इन नहीं करती।'),
                                                 ('मुफ़्त गुणवत्ता?',
                                                  '720p तक, खड़े Reel पर 720×1280। प्रीमियम 1080p तक।'),
                                                 ('अन्य नेटवर्क?', 'हाँ। एक ZIP।'),
                                                 ('केवल ध्वनि?', 'ऑडियो (MP3) चुनें, 192 kbps।')]},
        '/instagram-photo-downloader/': {'title': 'Instagram फ़ोटो डाउनलोडर: खुली छवियाँ',
                                         'desc': 'सार्वजनिक Instagram फ़ोटो और कैरसेल स्लाइड बल्क में डाउनलोड '
                                                 'करें। 33 लिंक तक चिपकाएँ और चित्र एक ZIP में सहेजें।',
                                         'h1': 'Instagram फ़ोटो डाउनलोडर <span class="m">खुली छवियों के लिए</span>',
                                         'lead': 'सार्वजनिक फ़ोटो पोस्ट और कैरसेल स्लाइड चिपकाएँ और उन्हें चित्र '
                                                 'के रूप में एक ZIP में सहेजें, 33 लिंक तक। MP3 मोड चित्र छोड़ '
                                                 'देता है, इसलिए ऑटो रखें।',
                                         'crumb': 'Instagram फ़ोटो',
                                         'tool': True,
                                         'howto': [('हर खुली फ़ोटो या कैरसेल कॉपी करें',
                                                    'पोस्ट खोलें और लिंक कॉपी करें।'),
                                                   ('33 लिंक तक चिपकाएँ',
                                                    'ऑटो रखें। अन्य नेटवर्क भी जोड़ सकते हैं।'),
                                                   ('ZIP डाउनलोड करें',
                                                    'हर सार्वजनिक फ़ोटो एक चित्र बनती है; कैरसेल की हर स्लाइड अलग '
                                                    'फ़ाइल, क्रम में।')],
                                         'sections': [['फ़ोटो और स्लाइड, Stories नहीं',
                                                       'यह पेज खुली फ़ोटो पोस्ट को चित्र के रूप में सहेजता है, उसी '
                                                       'आकार में जो बिना लॉग इन दिखता है। ऑटो रखें। ऑडियो (MP3) '
                                                       'स्थिर चित्र छोड़ देता है। Stories और हाइलाइट्स छूटते हैं।',
                                                       'कैरसेल की हर स्लाइड अलग फ़ाइल बनती है। वीडियो स्लाइड MP4 '
                                                       'बनती है।'],
                                                      ['बल्क सूची',
                                                       'आप Instagram फ़ोटो को Flickr या Reddit के साथ मिला सकते '
                                                       'हैं, मुफ़्त पेज पर 33 तक। निजी खाते नहीं खुलते।',
                                                       'देखें <a '
                                                       'href="/instagram-carousel-downloader/">कैरसेल</a>, <a '
                                                       'href="/how-to/instagram/">Instagram गाइड</a>।']],
                                         'faq': [('कैरसेल की स्लाइड अलग-अलग?', 'हाँ, ऑटो पर, क्रम में।'),
                                                 ('MP3 चुनूँ?', 'नहीं, अगर फ़ोटो चाहिए। MP3 चित्र छोड़ देता है।'),
                                                 ('Stories?', 'समर्थित नहीं।'),
                                                 ('अन्य साइटें?', 'हाँ, ऑटो और एक ZIP।')]},
        '/instagram-carousel-downloader/': {'title': 'Instagram कैरसेल डाउनलोडर: हर स्लाइड',
                                            'desc': 'सार्वजनिक Instagram कैरसेल की हर स्लाइड बल्क में डाउनलोड '
                                                    'करें। 33 लिंक तक चिपकाएँ और चित्र या वीडियो एक ZIP में '
                                                    'सहेजें।',
                                            'h1': 'Instagram कैरसेल डाउनलोडर <span class="m">हर स्लाइड के '
                                                  'लिए</span>',
                                            'lead': 'सार्वजनिक कैरसेल चिपकाएँ। ऑटो हर स्लाइड को अलग फ़ाइल बनाता है '
                                                    '— फ़ोटो चित्र, वीडियो MP4 — एक ZIP में, 33 लिंक तक।',
                                            'crumb': 'Instagram कैरसेल',
                                            'tool': True,
                                            'howto': [('हर खुला कैरसेल कॉपी करें',
                                                       'एल्बम जैसी पोस्ट खोलें और लिंक कॉपी करें।'),
                                                      ('सूची चिपकाएँ',
                                                       '33 लिंक तक, चाहे अन्य नेटवर्क के साथ। ऑटो रखें।'),
                                                      ('ZIP डाउनलोड करें',
                                                       'हर सार्वजनिक स्लाइड अलग फ़ाइल बनती है, पोस्ट के क्रम '
                                                       'में।')],
                                            'sections': [['स्लाइड दर स्लाइड',
                                                          'कैरसेल (कभी एल्बम कहा जाता है) फ़ोटो और वीडियो स्लाइड '
                                                          'मिला सकता है। ऑटो हर खुली स्लाइड सहेजता है: चित्र छवि '
                                                          'फ़ाइल, वीडियो MP4। MP3 स्थिर स्लाइड छोड़ देता है, इसलिए '
                                                          'कैरसेल पर ऑटो रखें।',
                                                          'साइट लॉग इन नहीं करती। निजी कैरसेल और Stories छूटते '
                                                          'हैं।'],
                                                         ['कई पोस्ट, एक ZIP',
                                                          'एक-लिंक वाले टूल हर एल्बम पर दोहराव करते हैं। यहाँ कई '
                                                          'कैरसेल एक काम हैं, और आप उन्हें सामान्य फ़ोटो या Reels '
                                                          'के साथ मिला सकते हैं।',
                                                          'देखें <a href="/instagram-photo-downloader/">Instagram '
                                                          'फ़ोटो</a>, <a href="/how-to/instagram/">गाइड</a>।']],
                                            'faq': [('स्लाइड का क्रम रहता है?',
                                                     'हाँ, जितना Instagram बिना लॉग इन दिखाता है।'),
                                                    ('मिश्रित फ़ोटो और वीडियो?',
                                                     'हाँ। ऑटो दोनों प्रकार सही फ़ाइल में रखता है।'),
                                                    ('MP3?', 'स्थिर स्लाइड छूट जाती हैं। ऑटो इस्तेमाल करें।'),
                                                    ('पूरा प्रोफ़ाइल?', 'नहीं। हर चाहिए पोस्ट की लिंक चिपकाएँ।')]},
        '/youtube-shorts-downloader/': {'title': 'YouTube Shorts डाउनलोडर: कई Shorts',
                                        'desc': 'सार्वजनिक YouTube Shorts बल्क में डाउनलोड करें। 33 लिंक तक '
                                                'चिपकाएँ और ऊर्ध्वाधर MP4 एक ZIP में सहेजें, 720p तक।',
                                        'h1': 'YouTube Shorts डाउनलोडर <span class="m">पूरी सूची के लिए</span>',
                                        'lead': 'सार्वजनिक Shorts चिपकाएँ और उन्हें ऊर्ध्वाधर MP4 के रूप में एक '
                                                'ZIP में सहेजें। मुफ़्त पेज पर 720p तक (720×1280)। सामान्य YouTube '
                                                'वीडियो भी उसी सूची में आ सकते हैं।',
                                        'crumb': 'YouTube Shorts',
                                        'tool': True,
                                        'howto': [('हर Short की लिंक कॉपी करें',
                                                   'youtube.com/shorts पता कॉपी करें, शेयर से।'),
                                                  ('33 लिंक तक चिपकाएँ',
                                                   'सामान्य वीडियो या अन्य नेटवर्क भी जोड़ सकते हैं। ऑटो या MP4 '
                                                   'रखें।'),
                                                  ('ZIP डाउनलोड करें',
                                                   'हर सार्वजनिक Short ऊर्ध्वाधर MP4 बनता है, मुफ़्त सीमाओं के '
                                                   'भीतर।')],
                                        'sections': [['ऊर्ध्वाधर Shorts, 720p तक',
                                                      'Shorts ऊर्ध्वाधर रहते हैं। मुफ़्त सीमा छोटी भुजा पर है: '
                                                      '720p, खड़े फ्रेम पर 720×1280। प्रीमियम 1080p तक जाता है जब '
                                                      'स्रोत में हो। आयु-सीमित Shorts जिनके लिए Google लॉग इन '
                                                      'चाहिए, छूट जाते हैं।',
                                                      'केवल ध्वनि चाहिए तो ऑडियो (MP3) चुनें, 192 kbps।'],
                                                     ['सूची एक काम है',
                                                      'Shorts को लंबे YouTube वीडियो या TikTok के साथ एक ZIP में '
                                                      'मिला सकते हैं, मुफ़्त पेज पर 33 तक। प्लेलिस्ट क्रॉल नहीं '
                                                      'होती।',
                                                      'देखें <a href="/youtube-downloader/">YouTube डाउनलोडर</a>, '
                                                      '<a href="/youtube-to-mp3/">YouTube से MP3</a>, <a '
                                                      'href="/how-to/youtube/">गाइड</a>।']],
                                        'faq': [('आयु-सीमित Shorts?',
                                                 'जो Google लॉग इन माँगते हैं, वे छूट जाते हैं।'),
                                                ('गुणवत्ता?', 'मुफ़्त पर 720×1280 तक। प्रीमियम 1080p तक।'),
                                                ('सामान्य वीडियो साथ में?', 'हाँ। एक सूची, एक ZIP।'),
                                                ('प्लेलिस्ट?',
                                                 'केवल वह वीडियो बनता है जिसकी लिंक आपने चिपकाई, पूरी प्लेलिस्ट '
                                                 'नहीं।')]},
        '/youtube-video-downloader/': {'title': 'YouTube से MP4: कई वीडियो एक साथ',
                                       'desc': 'सार्वजनिक YouTube वीडियो को MP4 में बल्क में सहेजें, मुफ़्त पेज पर '
                                               '720p तक। 33 लिंक तक चिपकाएँ, Shorts सहित, एक ZIP में।',
                                       'h1': 'YouTube से MP4 <span class="m">पूरी सूची के लिए</span>',
                                       'lead': 'सार्वजनिक YouTube वीडियो को जुड़े MP4 के रूप में डाउनलोड करें। 33 '
                                               'लिंक तक चिपकाएँ और एक ZIP सहेजें। चित्र और ध्वनि, जब अलग हों, एक '
                                               'फ़ाइल में जुड़ते हैं।',
                                       'crumb': 'YouTube से MP4',
                                       'tool': True,
                                       'howto': [('हर खुली लिंक कॉपी करें',
                                                  'watch, youtu.be या Shorts का पता कॉपी करें।'),
                                                 ('प्रारूप MP4 रखें', 'वीडियो (MP4) या ऑटो चुनें, 33 लिंक तक।'),
                                                 ('ZIP डाउनलोड करें',
                                                  'हर सार्वजनिक वीडियो एक MP4 बनता है, मुफ़्त पेज पर 720p तक।')],
                                       'sections': [['जुड़ा MP4, दो स्ट्रीम से',
                                                     'YouTube अक्सर चित्र और ध्वनि अलग रखता है। यह डाउनलोडर उन्हें '
                                                     'एक MP4 में जोड़ता है। मुफ़्त पेज 720p पर रुकता है; छोटी '
                                                     'फ़ाइल के लिए 480p या 360p चुन सकते हैं। लगभग 10 मिनट से लंबे '
                                                     'वीडियो यहाँ अस्वीकृत होते हैं।',
                                                     'केवल ध्वनि के लिए <a href="/youtube-to-mp3/">YouTube से '
                                                     'MP3</a> देखें।'],
                                                    ['बल्क और मिश्रण',
                                                     'प्लेलिस्ट क्रॉल नहीं होती। आयु-सीमित वीडियो जिनके लिए लॉग इन '
                                                     'चाहिए, छूटते हैं। अन्य नेटवर्क उसी ZIP में आ सकते हैं।',
                                                     'देखें <a href="/youtube-downloader/">YouTube डाउनलोडर</a>, '
                                                     '<a href="/how-to/youtube/">गाइड</a>।']],
                                       'faq': [('मुफ़्त पर अधिकतम गुणवत्ता?',
                                                '720p। प्रीमियम 1080p तक, जब स्रोत में हो।'),
                                               ('चित्र और ध्वनि अलग क्यों होते थे?',
                                                'YouTube उन्हें अलग स्ट्रीम में रखता है; यह पेज उन्हें एक MP4 में '
                                                'जोड़ता है।'),
                                               ('प्लेलिस्ट?', 'केवल चिपकाया हुआ वीडियो बनता है, पूरी सूची नहीं।'),
                                               ('अन्य साइटें?', 'हाँ। एक ZIP।')]},
        '/mp3-downloader/': {'title': 'MP3 डाउनलोडर: कई वीडियो की ध्वनि',
                             'desc': 'कई खुले वीडियो से एक साथ MP3 निकालें। YouTube, TikTok, Instagram और अन्य '
                                     'मिलाएँ, 33 लिंक तक, एक ZIP में।',
                             'h1': 'MP3 डाउनलोडर <span class="m">कई लिंक एक साथ</span>',
                             'lead': 'ऑडियो (MP3) चुनें और खुले वीडियो की सूची चिपकाएँ। ध्वनि MP3 के रूप में बचती '
                                     'है, 33 लिंक तक, एक ZIP में। YouTube, TikTok, Instagram, Facebook, X, Vimeo '
                                     'और Dailymotion एक सूची में आ सकते हैं।',
                             'crumb': 'MP3 डाउनलोडर',
                             'tool': True,
                             'howto': [('वीडियो लिंक कॉपी करें',
                                        'YouTube, TikTok या अन्य समर्थित नेटवर्क से खुले वीडियो के पते कॉपी करें।'),
                                       ('ऑडियो (MP3) चुनें',
                                        'हर लिंक जोड़ें या एक फ़ील्ड में सूची चिपकाएँ। प्रारूप ऑडियो (MP3) रखें।'),
                                       ('एक ZIP डाउनलोड करें',
                                        'डाउनलोड दबाएँ। ब्राउज़र उन MP3 का ZIP सहेजता है जो बन सके।')],
                             'sections': [['पैकेट ध्वनि, एक-एक कनवर्ज़न नहीं',
                                           'एक-लिंक वाले “YouTube से MP3” पेज हर पते पर वही कदम दोहराते हैं। यह '
                                           'पैकेट MP3 डाउनलोडर है: कई खुली लिंक जोड़ें, एक बार डाउनलोड दबाएँ, और '
                                           'MP3 फ़ाइलों का ZIP पाएँ। बिना ध्वनि, बंद, या आपके प्लान से लंबा लिंक '
                                           'failures.txt में जाता है; बाकी पूरा होता है।',
                                           'ऑडियो (MP3) सर्वर को ध्वनि रखने और चित्र छोड़ने कहता है। यह भुगतान, '
                                           'केवल-सदस्य या बंद ध्वनि नहीं खोलता। यह पॉडकास्ट या संगीत स्टोर नहीं है '
                                           'जहाँ लॉग इन चाहिए।'],
                                          ['कब ऑटो बेहतर है',
                                           'अगर सूची में वीडियो और फ़ोटो दोनों हैं, तो ऑटो रखें। ऑटो वीडियो को MP4 '
                                           '(या फ़ोटो को चित्र) रखता है। MP3 मोड स्थिर छवियाँ छोड़ देता है, इसलिए '
                                           'Flickr या Instagram फ़ोटो वाले MP3 काम में चित्र नहीं मिलेगा।',
                                           'देखें <a href="/youtube-to-mp3/">YouTube से MP3</a>, <a '
                                           'href="/tiktok-to-mp3/">TikTok से MP3</a>, <a '
                                           'href="/limits/">सीमाएँ</a>।']],
                             'faq': [('MP3 के लिए कौन सी साइटें?',
                                      'YouTube, TikTok, Instagram, Facebook, X, Vimeo, Dailymotion और अन्य नेटवर्क '
                                      'के खुले वीडियो, जिन्हें यह डाउनलोडर पढ़ सके। उन्हें एक सूची में मिलाएँ।'),
                                     ('MP3 की गुणवत्ता?', 'सर्वर ध्वनि 192 kbps के MP3 के रूप में निकालता है।'),
                                     ('33 YouTube लिंक एक साथ?',
                                      'हाँ, मुफ़्त पेज पर। प्रीमियम एक साथ 100 लिंक तक, साइन-इन खाते के लिए '
                                      'कैलेंडर माह में 500 लिंक।'),
                                     ('फ़ोटो पोस्ट क्यों छूटी?',
                                      'ऑडियो (MP3) ध्वनि रखता है और स्थिर छवियाँ छोड़ता है। फ़ोटो हो तो ऑटो '
                                      'इस्तेमाल करें।')]},
        '/youtube-to-mp3/': {'title': 'YouTube से MP3: कई वीडियो एक साथ',
                             'desc': 'कई खुले YouTube वीडियो को एक साथ MP3 में बदलें। 33 लिंक तक चिपकाएँ, या '
                                     'TikTok और अन्य मिलाएँ, और एक ZIP सहेजें।',
                             'h1': 'YouTube से MP3 <span class="m">पूरी सूची एक साथ</span>',
                             'lead': 'खुली YouTube या Shorts लिंक की सूची चिपकाएँ, ऑडियो (MP3) चुनें, और ध्वनि '
                                     'फ़ाइलों का ZIP सहेजें। उसी काम में TikTok या Instagram के खुले वीडियो भी '
                                     'जोड़ सकते हैं।',
                             'crumb': 'YouTube से MP3',
                             'tool': True,
                             'howto': [('हर खुली लिंक कॉपी करें',
                                        'हर खुले वीडियो का watch, youtu.be या Shorts पता कॉपी करें।'),
                                       ('ऑडियो (MP3) चुनें',
                                        '33 लिंक तक जोड़ें या अन्य नेटवर्क मिलाएँ और प्रारूप ऑडियो (MP3) रखें।'),
                                       ('ZIP डाउनलोड करें',
                                        'डाउनलोड दबाएँ। ध्वनि 192 kbps के MP3 के रूप में एक ZIP में बचती है।')],
                             'sections': [['YouTube लिंक की सूची, एक MP3 ZIP',
                                           'हर watch या Shorts लिंक कॉपी करें। “लिंक जोड़ें” दबाएँ या कई पते एक '
                                           'फ़ील्ड में चिपकाएँ। ऑडियो (MP3) रखें और डाउनलोड दबाएँ। चित्र छूटता है; '
                                           'ध्वनि 192 kbps पर बचती है।',
                                           'केवल-सदस्य, बंद, और आयु-सीमित वीडियो जिनके लिए Google लॉग इन चाहिए, '
                                           'यहाँ नहीं बदलते। साइट YouTube में कभी प्रवेश नहीं करती। आपके प्लान से '
                                           'लंबा वीडियो केवल उसी पंक्ति में अस्वीकृत होता है।'],
                                          ['केवल YouTube नहीं',
                                           'केवल-YouTube कनवर्टर के विपरीत, यह डाउनलोडर उसी MP3 काम में TikTok, '
                                           'Instagram या Vimeo लिंक जोड़ सकता है। यही पैकेट और बहु-नेटवर्क तरीका '
                                           'है: एक सूची, एक ZIP। अगर छवियाँ या MP4 भी चाहिए, तो <a '
                                           'href="/youtube-downloader/">YouTube वीडियो डाउनलोडर</a> पर ऑटो या '
                                           'वीडियो (MP4) इस्तेमाल करें।',
                                           'देखें <a href="/mp3-downloader/">MP3 डाउनलोडर</a>, <a '
                                           'href="/how-to/youtube/">YouTube गाइड</a>, <a '
                                           'href="/troubleshooting/">त्रुटियाँ</a>।']],
                             'faq': [('MP3 की गुणवत्ता?', '192 kbps, खुली ध्वनि ट्रैक से।'),
                                     ('प्लेलिस्ट की लिंक सब बदल देगी?',
                                      'नहीं। अगर लिंक प्लेलिस्ट का एक वीडियो है, तो केवल वही बनेगा। हर चाहिए '
                                      'वीडियो कॉपी करें, मुफ़्त पेज पर 33 तक।'),
                                     ('TikTok या Instagram उसी MP3 ZIP में?',
                                      'हाँ। दोनों चिपकाएँ और ऑडियो (MP3) चुनें।'),
                                     ('वीडियो क्यों असफल हुआ?',
                                      'वह बंद, केवल-सदस्य, आयु-सीमित, या आपके प्लान से लंबा हो सकता है। वह पंक्ति '
                                      'और failures.txt पढ़ें।')]},
        '/tiktok-to-mp3/': {'title': 'TikTok से MP3: कई वीडियो की ध्वनि',
                            'desc': 'कई खुले TikTok वीडियो की ध्वनि एक साथ MP3 के रूप में सहेजें। 33 लिंक तक '
                                    'चिपकाएँ, या अन्य नेटवर्क मिलाएँ, एक ZIP में।',
                            'h1': 'TikTok से MP3 <span class="m">कई वीडियो एक साथ</span>',
                            'lead': 'खुले TikTok वीडियो की लिंक चिपकाएँ, ऑडियो (MP3) चुनें, और 192 kbps की ध्वनि '
                                    'ZIP में सहेजें। उसी काम में YouTube या अन्य नेटवर्क मिला सकते हैं। यह '
                                    'केवल-TikTok पेज नहीं है।',
                            'crumb': 'TikTok से MP3',
                            'tool': True,
                            'howto': [('हर खुला वीडियो कॉपी करें',
                                       'ऐप में शेयर, फिर लिंक कॉपी करें। vm.tiktok.com भी चलती है।'),
                                      ('ऑडियो (MP3) चुनें',
                                       '33 लिंक तक डाउनलोडर या होम पर चिपकाएँ और प्रारूप ऑडियो (MP3) रखें।'),
                                      ('ZIP डाउनलोड करें',
                                       'डाउनलोड दबाएँ और टैब खुला रखें जब तक ब्राउज़र ZIP न सहेज ले।')],
                            'sections': [['कई TikTok लिंक, एक MP3 ZIP',
                                          'TikTok से MP3 कनवर्टर या <a href="/">होम</a> खोलें, 33 लिंक तक चिपकाएँ, '
                                          'ऑडियो (MP3) चुनें। ध्वनि 192 kbps पर बचती है। इस मोड में फ़ोटो स्लाइडशो '
                                          'छूटते हैं; उनके लिए <a href="/tiktok-photo-downloader/">TikTok फ़ोटो '
                                          'डाउनलोडर</a> पर ऑटो इस्तेमाल करें।',
                                          'केवल-TikTok पेज हर पते पर वही कदम दोहराता। यहाँ काम सूची है, और एक असफल '
                                          'पंक्ति बाकी को नहीं रोकती। TikTok Stories समर्थित नहीं हैं, क्योंकि '
                                          'साइट खाते में प्रवेश नहीं करती।'],
                                         ['नेटवर्क मिलाना और सीमाएँ',
                                          'आप उसी MP3 ZIP में YouTube, Instagram या अन्य नेटवर्क जोड़ सकते हैं। '
                                          'मुफ़्त पेज पर: 33 लिंक और लगभग 10 मिनट प्रति वीडियो। प्रीमियम (28 $ '
                                          'प्रति माह या 120 $ प्रति वर्ष) 100 लिंक, लगभग 60 मिनट, और साइन-इन खाते '
                                          'के लिए कैलेंडर माह में 500 लिंक देता है।',
                                          'देखें <a href="/tiktok-downloader/">TikTok वीडियो</a>, <a '
                                          'href="/mp3-downloader/">MP3 डाउनलोडर</a>, <a '
                                          'href="/how-to/tiktok/">TikTok गाइड</a>।']],
                            'faq': [('क्या यह केवल TikTok का पेज है?',
                                     'नहीं। TikTok बारह नेटवर्क में से एक है, और उन्हें एक MP3 काम में मिलाया जा '
                                     'सकता है।'),
                                    ('MP3 गुणवत्ता?', '192 kbps, खुली वीडियो ट्रैक से।'),
                                    ('YouTube लिंक मिला सकते हैं?',
                                     'हाँ। दोनों चिपकाएँ, ऑडियो (MP3) चुनें; एक ZIP मिलेगा।'),
                                    ('फ़ोटो स्लाइडशो?',
                                     'MP3 मोड स्थिर छवियाँ छोड़ता है। TikTok फ़ोटो पेज पर ऑटो इस्तेमाल करें।')]},
        '/vimeo-to-mp3/': {'title': 'Vimeo से MP3: कई वीडियो की ध्वनि',
                           'desc': 'खुले Vimeo वीडियो को 192 kbps के MP3 में बदलें। 33 लिंक तक चिपकाएँ और ध्वनि एक '
                                   'ZIP में सहेजें।',
                           'h1': 'Vimeo से MP3 <span class="m">खुले वीडियो की सूची</span>',
                           'lead': 'खुली Vimeo लिंक चिपकाएँ, ऑडियो (MP3) चुनें, और 192 kbps की ध्वनि ZIP में '
                                   'सहेजें। बंद या पासवर्ड वाले वीडियो छूटते हैं। उसी सूची में YouTube भी आ सकता '
                                   'है।',
                           'crumb': 'Vimeo से MP3',
                           'tool': True,
                           'howto': [('हर खुली Vimeo लिंक कॉपी करें',
                                      'खुला वीडियो खोलें और vimeo.com पता कॉपी करें।'),
                                     ('ऑडियो (MP3) चुनें',
                                      '33 लिंक तक चिपकाएँ और MP3 रखें। अन्य नेटवर्क जोड़ सकते हैं।'),
                                     ('ZIP डाउनलोड करें',
                                      'डाउनलोड दबाएँ। हर खुला वीडियो 192 kbps का MP3 बनता है।')],
                           'sections': [['केवल ध्वनि, खुले Vimeo से',
                                         'यह पेज खुले Vimeo वीडियो की ध्वनि ट्रैक निकालता है और उसे 192 kbps के '
                                         'MP3 के रूप में सहेजता है। यह फ्रेम निर्यात नहीं करता। चित्र चाहिए तो <a '
                                         'href="/vimeo-downloader/">Vimeo डाउनलोडर</a> पर ऑटो या वीडियो (MP4) '
                                         'इस्तेमाल करें।',
                                         'फ़ील्ड वही पैकेट टूल है। आप Vimeo को YouTube या अन्य नेटवर्क के साथ MP3 '
                                         'काम में मिला सकते हैं, मुफ़्त पेज पर 33 तक। साइट Vimeo में प्रवेश नहीं '
                                         'करती।'],
                                        ['सीमाएँ और त्रुटियाँ',
                                         'आपके प्लान से लंबा वीडियो (मुफ़्त पर लगभग 10 मिनट, प्रीमियम पर लगभग 60) '
                                         'केवल उसी पंक्ति में अस्वीकृत होता है। अगर Vimeo लॉग इन या पासवर्ड माँगे, '
                                         'पंक्ति कारण दिखाती है; बाकी काम चलता है। ZIP सहेजें; सर्वर प्रतियाँ लगभग '
                                         'एक घंटे बाद हटती हैं।',
                                         'देखें <a href="/vimeo-downloader/">Vimeo वीडियो</a>, <a '
                                         'href="/mp3-downloader/">MP3 डाउनलोडर</a>, <a '
                                         'href="/how-to/vimeo/">गाइड</a>।']],
                           'faq': [('MP3 गुणवत्ता?', '192 kbps, खुली ट्रैक से।'),
                                   ('बंद या पासवर्ड वाला वीडियो?',
                                    'नहीं। बंद वीडियो का मोड नहीं, Vimeo लॉग इन भी नहीं।'),
                                   ('फ्रेम निर्यात?',
                                    'नहीं। यह पेज केवल ध्वनि MP3 में रखता है। वीडियो चाहिए तो ऑटो या MP4 इस्तेमाल '
                                    'करें।'),
                                   ('YouTube उसी MP3 ZIP में?', 'हाँ। दोनों चिपकाएँ, ऑडियो (MP3) चुनें।')]},
        '/instagram-to-mp3/': {'title': 'Instagram से MP3: Reels और वीडियो',
                               'desc': 'खुले Instagram Reels और वीडियो की ध्वनि 192 kbps के MP3 के रूप में सहेजें। '
                                       '33 लिंक तक चिपकाएँ और एक ZIP डाउनलोड करें।',
                               'h1': 'Instagram से MP3 <span class="m">खुले Reels और वीडियो</span>',
                               'lead': 'खुले Reels या वीडियो पोस्ट चिपकाएँ, ऑडियो (MP3) चुनें, और 192 kbps की '
                                       'ध्वनि ZIP में सहेजें। इस मोड में फ़ोटो छूटते हैं। साइट लॉग इन नहीं करती, '
                                       'इसलिए Stories और हाइलाइट्स नहीं बदलते।',
                               'crumb': 'Instagram से MP3',
                               'tool': True,
                               'howto': [('हर खुला Reel या वीडियो कॉपी करें',
                                          'ऐप में पेपर प्लेन या तीन बिंदु दबाएँ, लिंक कॉपी करें।'),
                                         ('ऑडियो (MP3) चुनें', '33 लिंक तक चिपकाएँ और MP3 रखें। फ़ोटो छूट जाएँगे।'),
                                         ('ZIP डाउनलोड करें',
                                          'डाउनलोड दबाएँ। हर खुला वीडियो 192 kbps का MP3 बनता है।')],
                               'sections': [['खुले Reels और वीडियो की ध्वनि',
                                             'ऑडियो (MP3) खुले Reel या वीडियो की ट्रैक निकालता है और उसे 192 kbps '
                                             'पर सहेजता है। फ़ोटो और स्थिर कैरसेल स्लाइड छूटती हैं। अगर सूची में '
                                             'फ़ोटो भी हैं, तो <a href="/instagram-downloader/">Instagram '
                                             'डाउनलोडर</a> या <a href="/instagram-photo-downloader/">फ़ोटो</a> पेज '
                                             'पर ऑटो इस्तेमाल करें।',
                                             'आप Reels को YouTube या TikTok के साथ उसी MP3 काम में मिला सकते हैं, '
                                             'मुफ़्त पेज पर 33 तक। Stories, हाइलाइट्स और निजी खाते नहीं बदलते।'],
                                            ['सीमाएँ और त्रुटियाँ',
                                             'अगर Instagram अनुरोध सीमित करे, पंक्ति कारण दिखाती है; कुछ मिनट '
                                             'प्रतीक्षा करें और केवल असफल लिंक दोहराएँ। आपके प्लान से लंबा वीडियो '
                                             'उसी पंक्ति में अस्वीकृत होता है। बाकी काम चलता है। ZIP सहेजें; सर्वर '
                                             'प्रतियाँ लगभग एक घंटे बाद हटती हैं।',
                                             'देखें <a href="/instagram-reels-downloader/">Reels</a>, <a '
                                             'href="/mp3-downloader/">MP3 डाउनलोडर</a>, <a '
                                             'href="/how-to/instagram/">गाइड</a>।']],
                               'faq': [('MP3 गुणवत्ता?', '192 kbps, खुले Reel या वीडियो की ट्रैक से।'),
                                       ('Stories या हाइलाइट्स?', 'नहीं। साइट Instagram में प्रवेश नहीं करती।'),
                                       ('फ़ोटो या कैरसेल?',
                                        'MP3 मोड स्थिर छवियाँ छोड़ता है। स्लाइड सहेजने के लिए ऑटो इस्तेमाल करें।'),
                                       ('YouTube उसी ZIP में?', 'हाँ। दोनों चिपकाएँ, ऑडियो (MP3) चुनें।')]},
        '/facebook-to-mp3/': {'title': 'Facebook से MP3: खुले वीडियो की ध्वनि',
                              'desc': 'खुले Facebook वीडियो की ध्वनि 192 kbps के MP3 के रूप में सहेजें। 33 लिंक तक '
                                      'चिपकाएँ और एक ZIP डाउनलोड करें। लॉग इन नहीं।',
                              'h1': 'Facebook से MP3 <span class="m">खुले वीडियो के लिए</span>',
                              'lead': 'खुले Facebook वीडियो चिपकाएँ, ऑडियो (MP3) चुनें, और 192 kbps की ध्वनि ZIP '
                                      'में सहेजें। साइट लॉग इन नहीं करती, इसलिए केवल-मित्र या बंद समूह के वीडियो '
                                      'छूटते हैं। सूची में YouTube भी आ सकता है।',
                              'crumb': 'Facebook से MP3',
                              'tool': True,
                              'howto': [('हर खुला वीडियो कॉपी करें',
                                         'जो वीडियो कोई भी खोल सके, वहाँ शेयर फिर लिंक कॉपी करें (facebook.com या '
                                         'fb.watch)।'),
                                        ('ऑडियो (MP3) चुनें',
                                         '33 लिंक तक चिपकाएँ, चाहे अन्य नेटवर्क के साथ, और MP3 रखें।'),
                                        ('ZIP डाउनलोड करें',
                                         'हर खुला वीडियो 192 kbps के MP3 के रूप में एक संग्रह में आता है।')],
                              'sections': [['खुले Facebook वीडियो की ध्वनि',
                                            'ऑडियो (MP3) खुले Facebook वीडियो की ट्रैक निकालता है और उसे 192 kbps '
                                            'पर सहेजता है। फ़ोटो पोस्ट छूटती हैं; उनके लिए <a '
                                            'href="/facebook-photo-downloader/">Facebook फ़ोटो डाउनलोडर</a> पर ऑटो '
                                            'इस्तेमाल करें।',
                                            'फ़ील्ड वही टूल है जो <a href="/facebook-downloader/">Facebook '
                                            'डाउनलोडर</a> पर है। आप Facebook वीडियो को YouTube के साथ MP3 काम में '
                                            'मिला सकते हैं, मुफ़्त पेज पर 33 तक। केवल-मित्र, बंद समूह, और लॉग इन '
                                            'के बाद दिखने वाली पोस्ट नहीं बचतीं।'],
                                           ['सीमाएँ और त्रुटियाँ',
                                            'Facebook अक्सर डेटा-सेंटर पते के दौरे अस्वीकृत करता है। तब पंक्ति '
                                            'कारण दिखाती है, पता failures.txt में जाता है, बाकी काम चलता है। '
                                            'मुफ़्त पेज हर वीडियो को लगभग 10 मिनट तक सीमित करता है। प्रीमियम लगभग '
                                            '60 मिनट देता है। ZIP सहेजें; सर्वर प्रतियाँ लगभग एक घंटे बाद हटती '
                                            'हैं।',
                                            'देखें <a href="/facebook-downloader/">Facebook वीडियो</a>, <a '
                                            'href="/mp3-downloader/">MP3 डाउनलोडर</a>, <a '
                                            'href="/how-to/facebook/">गाइड</a>।']],
                              'faq': [('MP3 गुणवत्ता?', '192 kbps, खुली ध्वनि ट्रैक से।'),
                                      ('बंद Facebook वीडियो?',
                                       'नहीं। बंद वीडियो का मोड नहीं, Facebook लॉग इन भी नहीं।'),
                                      ('फ़ोटो पोस्ट?',
                                       'MP3 मोड छवियाँ छोड़ता है। Facebook फ़ोटो पेज पर ऑटो इस्तेमाल करें।'),
                                      ('Facebook और YouTube एक MP3 ZIP में?',
                                       'हाँ। दोनों चिपकाएँ, ऑडियो (MP3) चुनें।')]},
        '/facebook-photo-downloader/': {'title': 'Facebook फ़ोटो डाउनलोडर: खुली छवियाँ',
                                        'desc': 'खुली Facebook फ़ोटो पोस्ट बल्क में डाउनलोड करें। 33 लिंक तक '
                                                'चिपकाएँ और छवियाँ एक ZIP में सहेजें, बिना लॉग इन।',
                                        'h1': 'Facebook फ़ोटो डाउनलोडर <span class="m">खुली छवियों के लिए</span>',
                                        'lead': 'खुली Facebook फ़ोटो पोस्ट चिपकाएँ और छवियाँ ZIP में सहेजें, 33 '
                                                'लिंक तक। उन्हें वीडियो या अन्य नेटवर्क के साथ मिला सकते हैं। साइट '
                                                'खाते में प्रवेश नहीं करती।',
                                        'crumb': 'Facebook फ़ोटो',
                                        'tool': True,
                                        'howto': [('हर खुली फ़ोटो पोस्ट कॉपी करें',
                                                   'खुली फ़ोटो खोलें और लिंक कॉपी करें (शेयर और लिंक कॉपी, या '
                                                   'facebook.com पता)।'),
                                                  ('33 लिंक तक जोड़ें',
                                                   'उन्हें डाउनलोडर या होम पर चिपकाएँ। अन्य नेटवर्क जोड़ सकते हैं। '
                                                   'ऑटो रखें।'),
                                                  ('ZIP डाउनलोड करें',
                                                   'डाउनलोड दबाएँ। हर खुली फ़ोटो ZIP में चित्र बनती है।')],
                                        'sections': [['खुली फ़ोटो पोस्ट, एक ZIP',
                                                      'यह पेज खुली Facebook फ़ोटो पोस्ट को चित्र के रूप में सहेजता '
                                                      'है। फ़ोटो को फ़ोटो रखने के लिए ऑटो रखें। अगर लिंक वीडियो की '
                                                      'है, ऑटो उसे MP4 रखता है; ऑडियो (MP3) छवियाँ छोड़ता है, '
                                                      'इसलिए फ़ोटो काम पर उसे न चुनें।',
                                                      'फ़ील्ड वही पैकेट टूल है जो <a '
                                                      'href="/facebook-downloader/">Facebook डाउनलोडर</a> पर है। '
                                                      'आप Facebook फ़ोटो को Instagram, Flickr या अन्य नेटवर्क के '
                                                      'साथ मिला सकते हैं, मुफ़्त पेज पर 33 तक।'],
                                                     ['लिंक कैसे कॉपी करें',
                                                      'खुली पोस्ट खोलें और पता कॉपी करें। ऐप में शेयर और लिंक कॉपी '
                                                      'करें। लिंक को गुप्त विंडो में जाँचें: अगर Facebook लॉग इन '
                                                      'माँगे, तो यह साइट भी उसे नहीं खोल सकती। केवल-मित्र या बंद '
                                                      'समूह की पोस्ट छूटती हैं।'],
                                                     ['यह पेज क्या नहीं करता',
                                                      'यह Facebook में प्रवेश नहीं करता। यह पूरे एल्बम नहीं खोलता '
                                                      'और प्रोफ़ाइल को एक लिंक से नहीं घूमता: हर चाहिए पोस्ट कॉपी '
                                                      'करें। यह एक वीडियो की SD और HD दोनों प्रतियाँ नहीं देता; '
                                                      'खुले वीडियो से एक सबसे अच्छी फ़ाइल बचती है, HD अगर हो।',
                                                      'देखें <a href="/facebook-downloader/">Facebook वीडियो</a>, '
                                                      '<a href="/facebook-to-mp3/">Facebook से MP3</a>, <a '
                                                      'href="/how-to/facebook/">गाइड</a>।']],
                                        'faq': [('क्या Facebook खाता चाहिए?',
                                                 'नहीं। केवल वे फ़ोटो बचती हैं जो बिना लॉग इन खुलती हैं।'),
                                                ('पूरा एल्बम एक लिंक से?',
                                                 'नहीं। हर खुली पोस्ट की लिंक जोड़ें, मुफ़्त पेज पर 33 तक।'),
                                                ('वीडियो या Instagram उसी ZIP में?',
                                                 'हाँ। ऑटो रखें ताकि फ़ोटो चित्र रहें और वीडियो MP4।'),
                                                ('फ़ोटो क्यों छूटी?',
                                                 'वह केवल-मित्र, बंद समूह में, या लॉग इन माँगती हो सकती है। वह '
                                                 'पंक्ति और failures.txt पढ़ें।')]},
        '/reddit-image-downloader/': {'title': 'Reddit छवि डाउनलोडर और गैलरी',
                                      'desc': 'खुली Reddit छवियाँ और गैलरी स्लाइड बल्क में डाउनलोड करें। 33 पोस्ट '
                                              'लिंक तक चिपकाएँ और चित्र एक ZIP में सहेजें।',
                                      'h1': 'Reddit छवि डाउनलोडर <span class="m">पोस्ट और गैलरी के लिए</span>',
                                      'lead': 'खुली Reddit छवियाँ और गैलरी का हर तत्व एक ZIP में सहेजें, 33 लिंक '
                                              'तक, बिना लॉग इन। टेक्स्ट पोस्ट में फ़ाइल नहीं होती। उसी सूची में '
                                              'YouTube या Imgur आ सकते हैं।',
                                      'crumb': 'Reddit छवियाँ',
                                      'tool': True,
                                      'howto': [('हर खुली पोस्ट कॉपी करें',
                                                 'पोस्ट खोलें और reddit.com पता कॉपी करें।'),
                                                ('33 लिंक तक चिपकाएँ',
                                                 'गैलरी, अकेली फ़ोटो और अन्य नेटवर्क मिला सकते हैं। ऑटो रखें।'),
                                                ('ZIP डाउनलोड करें',
                                                 'हर खुली छवि और गैलरी की हर स्लाइड अलग फ़ाइल बनती है।')],
                                      'sections': [['छवियाँ और गैलरी, टेक्स्ट पोस्ट नहीं',
                                                    'यह पेज खुली Reddit पोस्ट की छवियाँ सहेजता है। गैलरी ऑटो पर हर '
                                                    'तत्व की एक फ़ाइल, क्रम में। टेक्स्ट पोस्ट में फ़ाइल नहीं '
                                                    'होती, वह पंक्ति failures.txt में जाती है; बाकी पूरा होता है।',
                                                    'फ़ील्ड वही टूल है जो <a href="/reddit-downloader/">Reddit '
                                                    'डाउनलोडर</a> पर है। आप Reddit छवियों को Imgur, Flickr या '
                                                    'YouTube के साथ मिला सकते हैं, मुफ़्त पेज पर 33 तक।'],
                                                   ['यह पेज क्या नहीं करता',
                                                    'यह Reddit में प्रवेश नहीं करता। यह पूरे समुदाय को नहीं घूमता '
                                                    'और टिप्पणियाँ नहीं सहेजता। अगर पोस्ट बंद, हटाई हुई हो या '
                                                    'Reddit लॉग इन माँगे, पंक्ति कारण दिखाती है।',
                                                    'देखें <a href="/reddit-downloader/">Reddit वीडियो</a>, <a '
                                                    'href="/how-to/reddit/">गाइड</a>, <a '
                                                    'href="/troubleshooting/">त्रुटियाँ</a>।']],
                                      'faq': [('क्या Reddit खाता चाहिए?',
                                               'नहीं। केवल वे पोस्ट बचती हैं जो बिना लॉग इन खुलती हैं।'),
                                              ('गैलरी?',
                                               'खुली गैलरी की हर छवि या वीडियो अलग फ़ाइल बनती है, क्रम में।'),
                                              ('केवल टेक्स्ट हो तो?',
                                               'सहेजने को कुछ नहीं। वह पंक्ति failures.txt में जाती है; बाकी पूरा '
                                               'होता है।'),
                                              ('Imgur या YouTube?',
                                               'हाँ। ऑटो रखें ताकि हर फ़ाइल सही प्रकार से, एक ZIP में बचे।')]},
        '/pinterest-video-downloader/': {'title': 'Pinterest वीडियो डाउनलोडर: खुले पिन',
                                         'desc': 'खुले Pinterest वीडियो पिन बल्क में डाउनलोड करें। 33 पिन लिंक तक '
                                                 'चिपकाएँ और वीडियो MP4 में एक ZIP में सहेजें।',
                                         'h1': 'Pinterest वीडियो डाउनलोडर <span class="m">खुले वीडियो पिन</span>',
                                         'lead': 'खुले Pinterest वीडियो पिन चिपकाएँ और उन्हें MP4 के रूप में ZIP '
                                                 'में सहेजें, 33 लिंक तक। बोर्ड या प्रोफ़ाइल की लिंक सभी पिन नहीं '
                                                 'लाती। YouTube या अन्य नेटवर्क जोड़ सकते हैं।',
                                         'crumb': 'Pinterest वीडियो',
                                         'tool': True,
                                         'howto': [('हर वीडियो पिन की लिंक कॉपी करें',
                                                    'खुला पिन खोलें और उसका पता कॉपी करें, बोर्ड या प्रोफ़ाइल का '
                                                    'नहीं।'),
                                                   ('33 लिंक तक जोड़ें',
                                                    'उन्हें डाउनलोडर में चिपकाएँ। अन्य नेटवर्क जोड़ सकते हैं। ऑटो '
                                                    'या वीडियो (MP4) रखें।'),
                                                   ('ZIP डाउनलोड करें',
                                                    'हर खुला वीडियो पिन एक ZIP में MP4 बनता है।')],
                                         'sections': [['वीडियो पिन, पूरा बोर्ड नहीं',
                                                       'यह पेज खुले वीडियो पिन को MP4 के रूप में सहेजता है। ऑटो '
                                                       'रखें या वीडियो (MP4) चुनें। अगर ऑडियो (MP3) चुनें, तो केवल '
                                                       '192 kbps की ध्वनि बचती है। बोर्ड, प्रोफ़ाइल या खोज नहीं '
                                                       'घूमते: हर चाहिए पिन कॉपी करें, मुफ़्त पेज पर 33 तक।',
                                                       'फ़ील्ड वही टूल है जो <a '
                                                       'href="/pinterest-downloader/">Pinterest डाउनलोडर</a> पर '
                                                       'है। आप वीडियो पिन को फ़ोटो पिन, Flickr या YouTube के साथ '
                                                       'एक ZIP में मिला सकते हैं।'],
                                                      ['यह पेज क्या नहीं करता',
                                                       'यह Pinterest में प्रवेश नहीं करता। अगर पिन दिखाने के लिए '
                                                       'Pinterest लॉग इन माँगे, तो यह साइट भी उसे नहीं खोलेगी। '
                                                       '“खुला” का अर्थ दोबारा प्रकाशित करने की अनुमति नहीं है। '
                                                       'केवल वही डाउनलोड करें जिसे सहेजने का अधिकार हो।',
                                                       'देखें <a href="/pinterest-downloader/">Pinterest '
                                                       'डाउनलोडर</a>, <a href="/how-to/pinterest/">गाइड</a>, <a '
                                                       'href="/terms/">नियम</a>।']],
                                         'faq': [('पूरा बोर्ड एक लिंक से?',
                                                  'नहीं। हर खुले पिन की लिंक जोड़ें, मुफ़्त पेज पर 33 तक।'),
                                                 ('फ़ोटो पिन भी?',
                                                  'हाँ, अगर ऑटो रखें। यह पेज वीडियो पिन पर केंद्रित है; फ़ोटो '
                                                  'चित्र बनती हैं।'),
                                                 ('केवल ध्वनि?',
                                                  'हाँ। ऑडियो (MP3) चुनें; ध्वनि 192 kbps पर बचती है।'),
                                                 ('पिन क्यों छूटा?',
                                                  'वह बंद, हटाया हुआ हो सकता है, या लिंक बोर्ड की थी। वह पंक्ति और '
                                                  'failures.txt पढ़ें।')]},
        '/twitter-photo-downloader/': {'title': 'X (Twitter) फ़ोटो: खुली पोस्ट से',
                                       'desc': 'X (Twitter) की खुली पोस्ट से छवियाँ बल्क में डाउनलोड करें। 33 लिंक '
                                               'तक चिपकाएँ और फ़ोटो एक ZIP में सहेजें।',
                                       'h1': 'X फ़ोटो डाउनलोडर <span class="m">खुली पोस्ट के लिए</span>',
                                       'lead': 'X (Twitter) की खुली पोस्ट की छवियाँ ZIP में सहेजें, 33 लिंक तक। '
                                               'पोस्ट में कई छवियाँ हों तो हर एक अलग फ़ाइल बनती है। x.com और '
                                               'twitter.com दोनों चलते हैं। साइट खाते में प्रवेश नहीं करती।',
                                       'crumb': 'X फ़ोटो',
                                       'tool': True,
                                       'howto': [('हर खुली पोस्ट कॉपी करें',
                                                  'ऐप में शेयर, फिर लिंक कॉपी करें, या x.com या twitter.com पता '
                                                  'कॉपी करें।'),
                                                 ('33 लिंक तक चिपकाएँ',
                                                  'फ़ोटो, वीडियो और अन्य नेटवर्क मिला सकते हैं। ऑटो रखें।'),
                                                 ('ZIP डाउनलोड करें', 'हर खुली छवि एक ZIP में अलग फ़ाइल बनती है।')],
                                       'sections': [['खुली पोस्ट की छवियाँ',
                                                     'यह पेज खुली X पोस्ट की छवियाँ सहेजता है। पोस्ट में कई फ़ोटो '
                                                     'हों तो ऑटो पर हर एक फ़ाइल बनती है, क्रम में। उसी पोस्ट का '
                                                     'वीडियो MP4 बनता है। ऑडियो (MP3) स्थिर छवियाँ छोड़ देता है।',
                                                     'फ़ील्ड वही टूल है जो <a href="/twitter-downloader/">X '
                                                     'डाउनलोडर</a> पर है। x.com और twitter.com दोनों चलते हैं। आप '
                                                     'X पोस्ट को Instagram या Reddit के साथ मिला सकते हैं, मुफ़्त '
                                                     'पेज पर 33 तक। थ्रेड या पूरा प्रोफ़ाइल नहीं घूमता: हर चाहिए '
                                                     'पोस्ट कॉपी करें।'],
                                                    ['यह पेज क्या नहीं करता',
                                                     'यह खाते में प्रवेश नहीं करता। यह सुरक्षित प्रोफ़ाइल नहीं '
                                                     'खोलता। यह एक लिंक से पूरा प्रोफ़ाइल या पूरी थ्रेड नहीं लाता। '
                                                     'अगर बिना खाते ब्राउज़र पोस्ट न खोले, तो यह डाउनलोडर भी नहीं '
                                                     'खोल सकता।',
                                                     'देखें <a href="/twitter-downloader/">X वीडियो</a>, <a '
                                                     'href="/how-to/x/">गाइड</a>, <a '
                                                     'href="/troubleshooting/">त्रुटियाँ</a>।']],
                                       'faq': [('x.com और twitter.com दोनों?',
                                                'हाँ। दोनों एक ही खुली पोस्ट की ओर जाते हैं और स्वीकार हैं।'),
                                               ('पोस्ट में कई छवियाँ?', 'हर खुली छवि ZIP में अलग फ़ाइल बनती है।'),
                                               ('सुरक्षित खाते से?',
                                                'नहीं। साइट लॉग इन नहीं करती, इसलिए केवल वे पोस्ट बचती हैं जो बिना '
                                                'खाते खुलती हैं।'),
                                               ('Instagram या Reddit?',
                                                'हाँ। ऑटो रखें ताकि फ़ोटो चित्र रहें, एक ZIP में।')]},
        '/tiktok-photo-downloader/': {'title': 'TikTok फ़ोटो डाउनलोडर: खुले स्लाइडशो',
                                      'desc': 'खुले TikTok फ़ोटो स्लाइडशो बल्क में डाउनलोड करें। 33 लिंक तक '
                                              'चिपकाएँ और हर छवि एक ZIP में सहेजें।',
                                      'h1': 'TikTok फ़ोटो डाउनलोडर <span class="m">खुले स्लाइडशो के लिए</span>',
                                      'lead': 'खुली TikTok फ़ोटो पोस्ट की हर छवि सहेजें। 33 लिंक तक चिपकाएँ और '
                                              'स्लाइड ZIP में पाएँ, अकेले या वीडियो के साथ।',
                                      'crumb': 'TikTok फ़ोटो',
                                      'tool': True,
                                      'howto': [('हर फ़ोटो पोस्ट कॉपी करें',
                                                 'शेयर, फिर लिंक कॉपी करें। vm.tiktok.com भी चलती है।'),
                                                ('33 लिंक तक चिपकाएँ',
                                                 'फ़ोटो पोस्ट उसी काम में सामान्य TikTok वीडियो या अन्य नेटवर्क के '
                                                 'साथ आ सकते हैं।'),
                                                ('ZIP डाउनलोड करें', 'ऑटो रखें ताकि हर खुली स्लाइड चित्र बने।')],
                                      'sections': [['फ़ोटो पोस्ट, स्लाइड दर स्लाइड',
                                                    'कुछ खुली TikTok पोस्ट वीडियो नहीं, फ़ोटो स्लाइडशो हैं। यह पेज '
                                                    'हर छवि को अलग फ़ाइल बनाता है, स्लाइडशो के क्रम में, जब TikTok '
                                                    'पोस्ट बिना लॉग इन दिखाता है। ऑटो रखें। ऑडियो (MP3) स्थिर '
                                                    'छवियाँ छोड़ देता है, इसलिए फ़ोटो पोस्ट के लिए वह प्रारूप नहीं '
                                                    'है।',
                                                    'फ़ील्ड वही पैकेट टूल है जो <a '
                                                    'href="/tiktok-downloader/">TikTok डाउनलोडर</a> पर है। आप '
                                                    'फ़ोटो पोस्ट को सामान्य TikTok वीडियो या Instagram और YouTube '
                                                    'के साथ मिला सकते हैं, मुफ़्त पेज पर 33 तक। छोटी लिंक '
                                                    'vm.tiktok.com पूरी तरह चलती हैं।'],
                                                   ['यह पेज क्या नहीं करता',
                                                    'यह TikTok में प्रवेश नहीं करता। बंद और हटाई पोस्ट छूटती हैं। '
                                                    'यह पूरा प्रोफ़ाइल नहीं लाता। अगर TikTok स्लाइडशो लॉग इन के '
                                                    'बाद ही दिखाए, पंक्ति कारण दिखाती है और failures.txt में जाती '
                                                    'है; बाकी पूरे होते हैं।',
                                                    'देखें <a href="/tiktok-downloader/">TikTok वीडियो</a>, <a '
                                                    'href="/tiktok-to-mp3/">TikTok से MP3</a>, <a '
                                                    'href="/how-to/tiktok/">गाइड</a>।']],
                                      'faq': [('स्लाइड अलग-अलग बचती हैं?',
                                               'हाँ। हर खुली स्लाइड क्रम में अलग फ़ाइल बनती है।'),
                                              ('फ़ोटो पोस्ट को TikTok वीडियो के साथ?',
                                               'हाँ। ऑटो रखें ताकि छवियाँ फ़ोटो रहें और वीडियो MP4।'),
                                              ('vm.tiktok.com?', 'हाँ। छोटी और पूरी दोनों लिंक स्वीकार हैं।'),
                                              ('फ़ोटो पोस्ट पर MP3?',
                                               'नहीं। MP3 मोड स्थिर छवियाँ छोड़ता है। फ़ोटो स्लाइडशो के लिए ऑटो '
                                               'इस्तेमाल करें।')]}},
 'vi': {'/instagram-reels-downloader/': {'title': 'Trình tải Instagram Reels: nhiều Reels một lúc',
                                         'desc': 'Tải Reels Instagram công khai theo lô. Dán tối đa 33 liên kết và '
                                                 'lưu MP4 trong một ZIP. Không gồm Stories hay đăng nhập.',
                                         'h1': 'Trình tải Instagram Reels cho <span class="m">cả danh sách</span>',
                                         'lead': 'Dán Reels công khai và lưu chúng thành MP4 dọc trong một ZIP, '
                                                 'tối đa 33 liên kết. Cùng danh sách có thể gồm mạng khác. Trang '
                                                 'không đăng nhập.',
                                         'crumb': 'Instagram Reels',
                                         'tool': True,
                                         'howto': [('Sao chép từng Reel mở',
                                                    'Trong ứng dụng, nhấn máy bay giấy hoặc ba chấm, rồi Sao chép '
                                                    'liên kết.'),
                                                   ('Dán tối đa 33 liên kết',
                                                    'Chỉ Reels hoặc kèm mạng khác. Để Tự động hoặc Video (MP4).'),
                                                   ('Tải ZIP',
                                                    'Nhấn Tải xuống. Mỗi Reel công khai thành MP4 tối đa 720p trên '
                                                    'trang miễn phí.')],
                                         'sections': [['Reels, không phải Stories',
                                                       'Reels là video dọc ngắn và được lưu thành MP4 cùng hình '
                                                       'dạng, tối đa 720p trên trang miễn phí (720×1280 với khung '
                                                       'dọc; giới hạn là cạnh ngắn hơn). Stories và Highlights '
                                                       'không được hỗ trợ vì trang không vào Instagram.',
                                                       'Nếu lô còn ảnh hoặc carousel, hãy để Tự động. MP3 sẽ bỏ '
                                                       'qua hình tĩnh.'],
                                                      ['Nhiều liên kết, một ZIP',
                                                       'Công cụ Reels một liên kết bắt bạn lặp lại từng địa chỉ. Ở '
                                                       'đây danh sách là một việc. Bạn có thể trộn Reels với '
                                                       'YouTube Shorts hoặc TikTok, tối đa 33 trên trang miễn phí.',
                                                       'Xem <a href="/instagram-downloader/">trình tải '
                                                       'Instagram</a>, <a href="/instagram-to-mp3/">Instagram sang '
                                                       'MP3</a>, <a href="/how-to/instagram/">hướng dẫn '
                                                       'Instagram</a>.']],
                                         'faq': [('Còn Stories?', 'Không. Trang không đăng nhập.'),
                                                 ('Chất lượng miễn phí?',
                                                  'Tối đa 720p, 720×1280 với Reel dọc. Premium tối đa 1080p.'),
                                                 ('Mạng khác?', 'Có. Một ZIP.'),
                                                 ('Chỉ lấy tiếng?', 'Chọn Âm thanh (MP3), 192 kbps.')]},
        '/instagram-photo-downloader/': {'title': 'Trình tải ảnh Instagram: hình công khai',
                                         'desc': 'Tải ảnh và slide carousel Instagram công khai theo lô. Dán tối '
                                                 'đa 33 liên kết và lưu hình trong một ZIP.',
                                         'h1': 'Trình tải ảnh Instagram cho <span class="m">hình công khai</span>',
                                         'lead': 'Dán bài ảnh và slide carousel công khai rồi lưu thành hình trong '
                                                 'một ZIP, tối đa 33 liên kết. Chế độ MP3 bỏ qua hình, nên hãy để '
                                                 'Tự động.',
                                         'crumb': 'Ảnh Instagram',
                                         'tool': True,
                                         'howto': [('Sao chép từng ảnh hoặc carousel mở',
                                                    'Mở bài và sao chép liên kết.'),
                                                   ('Dán tối đa 33 liên kết', 'Để Tự động. Có thể thêm mạng khác.'),
                                                   ('Tải ZIP',
                                                    'Mỗi ảnh công khai thành một hình; mỗi slide carousel một tệp, '
                                                    'theo thứ tự.')],
                                         'sections': [['Ảnh và slide, không phải Stories',
                                                       'Trang này lưu bài ảnh mở thành hình, ở kích thước hiện khi '
                                                       'chưa đăng nhập. Hãy để Tự động. Âm thanh (MP3) bỏ qua hình '
                                                       'tĩnh. Stories và Highlights bị bỏ qua.',
                                                       'Mỗi slide carousel thành một tệp riêng. Slide video thành '
                                                       'MP4.'],
                                                      ['Danh sách hàng loạt',
                                                       'Bạn có thể trộn ảnh Instagram với Flickr hoặc Reddit, tối '
                                                       'đa 33 trên trang miễn phí. Tài khoản riêng tư không mở '
                                                       'được.',
                                                       'Xem <a '
                                                       'href="/instagram-carousel-downloader/">carousel</a>, <a '
                                                       'href="/how-to/instagram/">hướng dẫn Instagram</a>.']],
                                         'faq': [('Slide carousel có tách riêng không?',
                                                  'Có, với Tự động, theo thứ tự.'),
                                                 ('Có nên chọn MP3?', 'Không, nếu bạn cần ảnh. MP3 bỏ qua hình.'),
                                                 ('Stories?', 'Không được hỗ trợ.'),
                                                 ('Trang khác?', 'Có, Tự động và một ZIP.')]},
        '/instagram-carousel-downloader/': {'title': 'Trình tải carousel Instagram: từng slide',
                                            'desc': 'Tải từng slide của carousel Instagram công khai theo lô. Dán '
                                                    'tối đa 33 liên kết và lưu hình hoặc video trong một ZIP.',
                                            'h1': 'Trình tải carousel Instagram cho <span class="m">từng '
                                                  'slide</span>',
                                            'lead': 'Dán carousel công khai. Tự động tạo một tệp cho mỗi slide — '
                                                    'ảnh thành hình, video thành MP4 — trong một ZIP, tối đa 33 '
                                                    'liên kết.',
                                            'crumb': 'Carousel Instagram',
                                            'tool': True,
                                            'howto': [('Sao chép từng carousel mở',
                                                       'Mở bài dạng album và sao chép liên kết.'),
                                                      ('Dán danh sách',
                                                       'Tối đa 33 liên kết, có thể kèm mạng khác. Để Tự động.'),
                                                      ('Tải ZIP',
                                                       'Mỗi slide công khai thành một tệp riêng, theo thứ tự '
                                                       'bài.')],
                                            'sections': [['Từng slide một tệp',
                                                          'Carousel (đôi khi gọi là album) có thể xen ảnh và '
                                                          'video. Tự động lưu mọi slide mở: ảnh thành hình, video '
                                                          'thành MP4. MP3 bỏ qua slide tĩnh, nên hãy để Tự động '
                                                          'cho carousel.',
                                                          'Trang không đăng nhập. Carousel riêng tư và Stories bị '
                                                          'bỏ qua.'],
                                                         ['Nhiều bài, một ZIP',
                                                          'Công cụ một liên kết bắt bạn lặp lại từng album. Ở đây '
                                                          'nhiều carousel là một việc, và bạn có thể trộn với ảnh '
                                                          'thường hoặc Reels.',
                                                          'Xem <a href="/instagram-photo-downloader/">ảnh '
                                                          'Instagram</a>, <a href="/how-to/instagram/">hướng '
                                                          'dẫn</a>.']],
                                            'faq': [('Thứ tự slide có được giữ không?',
                                                     'Có, theo những gì Instagram hiện khi chưa đăng nhập.'),
                                                    ('Xen ảnh và video?', 'Có. Tự động lưu mỗi loại đúng tệp.'),
                                                    ('MP3?', 'Slide tĩnh bị bỏ qua. Hãy dùng Tự động.'),
                                                    ('Cả hồ sơ?', 'Không. Dán liên kết từng bài bạn cần.')]},
        '/youtube-shorts-downloader/': {'title': 'Trình tải YouTube Shorts: nhiều Shorts',
                                        'desc': 'Tải YouTube Shorts công khai theo lô. Dán tối đa 33 liên kết và '
                                                'lưu MP4 dọc trong một ZIP, tối đa 720p.',
                                        'h1': 'Trình tải YouTube Shorts cho <span class="m">cả danh sách</span>',
                                        'lead': 'Dán Shorts công khai và lưu chúng thành MP4 dọc trong một ZIP. '
                                                'Trên trang miễn phí tối đa 720p (720×1280). Video YouTube thường '
                                                'cũng có thể chung danh sách.',
                                        'crumb': 'YouTube Shorts',
                                        'tool': True,
                                        'howto': [('Sao chép liên kết từng Short',
                                                   'Sao chép địa chỉ youtube.com/shorts từ Chia sẻ.'),
                                                  ('Dán tối đa 33 liên kết',
                                                   'Có thể thêm video thường hoặc mạng khác. Để Tự động hoặc MP4.'),
                                                  ('Tải ZIP',
                                                   'Mỗi Short công khai thành MP4 dọc, trong giới hạn miễn phí.')],
                                        'sections': [['Shorts dọc, tối đa 720p',
                                                      'Shorts vẫn giữ dạng dọc. Giới hạn miễn phí là cạnh ngắn '
                                                      'hơn: 720p, khung dọc 720×1280. Premium lên 1080p khi nguồn '
                                                      'có. Shorts giới hạn độ tuổi cần đăng nhập Google bị bỏ qua.',
                                                      'Chỉ cần tiếng thì chọn Âm thanh (MP3), 192 kbps.'],
                                                     ['Danh sách là một việc',
                                                      'Bạn có thể trộn Shorts với video YouTube dài hoặc TikTok '
                                                      'trong một ZIP, tối đa 33 trên trang miễn phí. Danh sách '
                                                      'phát không bị quét.',
                                                      'Xem <a href="/youtube-downloader/">trình tải YouTube</a>, '
                                                      '<a href="/youtube-to-mp3/">YouTube sang MP3</a>, <a '
                                                      'href="/how-to/youtube/">hướng dẫn</a>.']],
                                        'faq': [('Shorts giới hạn độ tuổi?',
                                                 'Những Shorts yêu cầu đăng nhập Google bị bỏ qua.'),
                                                ('Chất lượng?',
                                                 'Tối đa 720×1280 khi miễn phí. Premium tối đa 1080p.'),
                                                ('Video thường cùng lúc?', 'Có. Một danh sách, một ZIP.'),
                                                ('Danh sách phát?',
                                                 'Chỉ video có liên kết bạn dán được lưu, không phải cả danh '
                                                 'sách.')]},
        '/youtube-video-downloader/': {'title': 'YouTube sang MP4: nhiều video một lúc',
                                       'desc': 'Lưu video YouTube công khai thành MP4 theo lô, tối đa 720p trên '
                                               'trang miễn phí. Dán tối đa 33 liên kết, gồm Shorts, trong một ZIP.',
                                       'h1': 'YouTube sang MP4 cho <span class="m">cả danh sách</span>',
                                       'lead': 'Tải video YouTube công khai thành MP4 đã ghép. Dán tối đa 33 liên '
                                               'kết và lưu một ZIP. Hình và tiếng, khi tách, được ghép thành một '
                                               'tệp.',
                                       'crumb': 'YouTube sang MP4',
                                       'tool': True,
                                       'howto': [('Sao chép từng liên kết mở',
                                                  'Sao chép địa chỉ watch, youtu.be hoặc Shorts.'),
                                                 ('Để định dạng MP4',
                                                  'Chọn Video (MP4) hoặc Tự động, tối đa 33 liên kết.'),
                                                 ('Tải ZIP',
                                                  'Mỗi video công khai thành một MP4, tối đa 720p trên trang miễn '
                                                  'phí.')],
                                       'sections': [['MP4 đã ghép, từ hai luồng',
                                                     'YouTube thường tách hình và tiếng. Trình tải này ghép chúng '
                                                     'thành một MP4. Trang miễn phí dừng ở 720p; bạn có thể chọn '
                                                     '480p hoặc 360p cho tệp nhỏ hơn. Video dài hơn khoảng 10 phút '
                                                     'bị từ chối tại đây.',
                                                     'Chỉ cần tiếng, xem <a href="/youtube-to-mp3/">YouTube sang '
                                                     'MP3</a>.'],
                                                    ['Hàng loạt và trộn mạng',
                                                     'Danh sách phát không bị quét. Video giới hạn độ tuổi cần '
                                                     'đăng nhập bị bỏ qua. Mạng khác có thể chung ZIP.',
                                                     'Xem <a href="/youtube-downloader/">trình tải YouTube</a>, <a '
                                                     'href="/how-to/youtube/">hướng dẫn</a>.']],
                                       'faq': [('Chất lượng tối đa khi miễn phí?',
                                                '720p. Premium tối đa 1080p khi nguồn có.'),
                                               ('Vì sao hình và tiếng từng tách?',
                                                'YouTube giữ chúng thành hai luồng; trang này ghép thành một MP4.'),
                                               ('Danh sách phát?',
                                                'Chỉ video bạn dán được lưu, không phải cả danh sách.'),
                                               ('Trang khác?', 'Có. Một ZIP.')]},
        '/mp3-downloader/': {'title': 'Trình tải MP3: tiếng từ nhiều video một lúc',
                             'desc': 'Trích MP3 từ nhiều video mở cùng lúc. Trộn YouTube, TikTok, Instagram và '
                                     'mạng khác, tối đa 33 liên kết, trong một ZIP.',
                             'h1': 'Trình tải MP3 cho <span class="m">nhiều liên kết một lúc</span>',
                             'lead': 'Chọn Âm thanh (MP3) và dán danh sách video mở. Tiếng được lưu thành MP3, tối '
                                     'đa 33 liên kết, trong một ZIP. YouTube, TikTok, Instagram, Facebook, X, '
                                     'Vimeo và Dailymotion có thể chung một danh sách.',
                             'crumb': 'Trình tải MP3',
                             'tool': True,
                             'howto': [('Sao chép liên kết video',
                                        'Sao chép địa chỉ video mở từ YouTube, TikTok hoặc mạng được hỗ trợ khác.'),
                                       ('Chọn Âm thanh (MP3)',
                                        'Thêm từng liên kết hoặc dán danh sách vào một ô. Để định dạng Âm thanh '
                                        '(MP3).'),
                                       ('Tải một ZIP', 'Nhấn Tải xuống. Trình duyệt lưu ZIP các MP3 tạo được.')],
                             'sections': [['Tiếng theo lô, không phải từng lần chuyển',
                                           'Các trang “YouTube sang MP3” một liên kết bắt bạn lặp lại cùng bước '
                                           'cho mọi địa chỉ. Đây là trình tải MP3 theo lô: thêm nhiều liên kết mở, '
                                           'nhấn Tải xuống một lần, và nhận ZIP các tệp MP3. Liên kết không có '
                                           'tiếng, riêng tư, hoặc dài hơn gói của bạn vào failures.txt; phần còn '
                                           'lại hoàn tất.',
                                           'Âm thanh (MP3) bảo máy chủ giữ tiếng và bỏ hình. Trang không mở tiếng '
                                           'trả phí, chỉ dành cho thành viên, hay nội dung riêng tư. Đây không '
                                           'phải cửa hàng nhạc hay podcast cần đăng nhập.'],
                                          ['Khi nào nên chọn Tự động',
                                           'Nếu danh sách xen video và bài ảnh, hãy để Tự động. Tự động giữ video '
                                           'thành MP4 (hoặc ảnh thành hình). Chế độ MP3 bỏ qua hình tĩnh, nên ảnh '
                                           'Flickr hoặc Instagram trong công việc MP3 sẽ không cho tệp hình.',
                                           'Xem <a href="/youtube-to-mp3/">YouTube sang MP3</a>, <a '
                                           'href="/tiktok-to-mp3/">TikTok sang MP3</a>, <a href="/limits/">giới '
                                           'hạn</a>.']],
                             'faq': [('Những trang nào dùng được cho MP3?',
                                      'Video mở từ YouTube, TikTok, Instagram, Facebook, X, Vimeo, Dailymotion và '
                                      'các mạng khác mà trình tải đọc được. Hãy trộn chúng trong một danh sách.'),
                                     ('Chất lượng MP3?', 'Máy chủ trích tiếng thành MP3 192 kbps.'),
                                     ('33 liên kết YouTube cùng lúc?',
                                      'Có, trên trang miễn phí. Premium cho 100 liên kết một lúc, 500 liên kết mỗi '
                                      'tháng lịch với tài khoản đã đăng nhập.'),
                                     ('Vì sao bài ảnh bị bỏ qua?',
                                      'Âm thanh (MP3) giữ tiếng và bỏ hình tĩnh. Nếu có ảnh, hãy dùng Tự động.')]},
        '/youtube-to-mp3/': {'title': 'YouTube sang MP3: nhiều video một lúc',
                             'desc': 'Chuyển nhiều video YouTube mở thành MP3 cùng lúc. Dán tối đa 33 liên kết, '
                                     'hoặc trộn TikTok và mạng khác, rồi lưu một ZIP.',
                             'h1': 'YouTube sang MP3 cho <span class="m">cả danh sách một lúc</span>',
                             'lead': 'Dán danh sách liên kết YouTube hoặc Shorts mở, chọn Âm thanh (MP3), và lưu '
                                     'ZIP các tệp tiếng. Cùng công việc có thể thêm video TikTok hoặc Instagram '
                                     'mở.',
                             'crumb': 'YouTube sang MP3',
                             'tool': True,
                             'howto': [('Sao chép từng liên kết mở',
                                        'Sao chép địa chỉ watch, youtu.be hoặc Shorts của mỗi video mở.'),
                                       ('Chọn Âm thanh (MP3)',
                                        'Thêm tối đa 33 liên kết hoặc trộn mạng khác và để định dạng Âm thanh '
                                        '(MP3).'),
                                       ('Tải ZIP',
                                        'Nhấn Tải xuống. Tiếng được lưu thành MP3 192 kbps trong một ZIP.')],
                             'sections': [['Danh sách liên kết YouTube, một ZIP MP3',
                                           'Sao chép từng liên kết watch hoặc Shorts. Nhấn “Thêm liên kết” hoặc '
                                           'dán nhiều địa chỉ vào một ô. Để Âm thanh (MP3) và nhấn Tải xuống. Hình '
                                           'bị bỏ; tiếng được lưu ở 192 kbps.',
                                           'Video chỉ dành cho thành viên, riêng tư, và video giới hạn độ tuổi cần '
                                           'đăng nhập Google không chuyển được tại đây. Trang không bao giờ vào '
                                           'YouTube. Video dài hơn gói của bạn chỉ bị từ chối trên dòng đó.'],
                                          ['Không chỉ YouTube',
                                           'Khác với bộ chuyển chỉ dành cho YouTube, trình tải này có thể thêm '
                                           'liên kết TikTok, Instagram hoặc Vimeo vào cùng công việc MP3. Đó là '
                                           'cách làm hàng loạt và nhiều mạng: một danh sách, một ZIP. Nếu cũng cần '
                                           'hình hoặc tệp MP4, dùng <a href="/youtube-downloader/">trình tải video '
                                           'YouTube</a> với Tự động hoặc Video (MP4).',
                                           'Xem <a href="/mp3-downloader/">trình tải MP3</a>, <a '
                                           'href="/how-to/youtube/">hướng dẫn YouTube</a>, <a '
                                           'href="/troubleshooting/">lỗi</a>.']],
                             'faq': [('Chất lượng MP3?', '192 kbps, từ kênh tiếng mở.'),
                                     ('Liên kết danh sách phát có chuyển hết không?',
                                      'Không. Nếu liên kết là một video trong danh sách, chỉ video đó được chuyển. '
                                      'Sao chép từng video bạn cần, tối đa 33 trên trang miễn phí.'),
                                     ('TikTok hoặc Instagram trong cùng ZIP MP3?',
                                      'Có. Dán cả hai và chọn Âm thanh (MP3).'),
                                     ('Vì sao video thất bại?',
                                      'Video có thể riêng tư, chỉ dành cho thành viên, giới hạn độ tuổi, hoặc dài '
                                      'hơn gói của bạn. Đọc dòng đó và failures.txt.')]},
        '/tiktok-to-mp3/': {'title': 'TikTok sang MP3: tiếng nhiều video một lúc',
                            'desc': 'Lưu tiếng của nhiều video TikTok mở thành MP3 cùng lúc. Dán tối đa 33 liên '
                                    'kết, hoặc trộn mạng khác, trong một ZIP.',
                            'h1': 'TikTok sang MP3 cho <span class="m">nhiều video một lúc</span>',
                            'lead': 'Dán liên kết video TikTok mở, chọn Âm thanh (MP3), và lưu tiếng 192 kbps '
                                    'trong ZIP. Cùng công việc có thể trộn YouTube hoặc mạng khác. Đây không phải '
                                    'trang chỉ dành cho TikTok.',
                            'crumb': 'TikTok sang MP3',
                            'tool': True,
                            'howto': [('Sao chép từng video mở',
                                       'Trong ứng dụng, chọn Chia sẻ, rồi Sao chép liên kết. vm.tiktok.com cũng '
                                       'dùng được.'),
                                      ('Chọn Âm thanh (MP3)',
                                       'Dán tối đa 33 liên kết vào trình tải hoặc trang chủ và để định dạng Âm '
                                       'thanh (MP3).'),
                                      ('Tải ZIP', 'Nhấn Tải xuống và để tab mở cho đến khi trình duyệt lưu ZIP.')],
                            'sections': [['Nhiều liên kết TikTok, một ZIP MP3',
                                          'Mở bộ chuyển TikTok sang MP3 hoặc <a href="/">trang chủ</a>, dán tối đa '
                                          '33 liên kết, chọn Âm thanh (MP3). Tiếng được lưu ở 192 kbps. Trình '
                                          'chiếu ảnh bị bỏ qua ở chế độ này; hãy dùng Tự động trên <a '
                                          'href="/tiktok-photo-downloader/">trình tải ảnh TikTok</a>.',
                                          'Trang chỉ dành cho TikTok bắt bạn lặp lại từng địa chỉ. Ở đây công việc '
                                          'là danh sách, và một dòng thất bại không dừng các dòng khác. Stories '
                                          'TikTok không được hỗ trợ vì trang không vào tài khoản.'],
                                         ['Trộn mạng và giới hạn',
                                          'Bạn có thể thêm YouTube, Instagram hoặc mạng khác vào cùng ZIP MP3. '
                                          'Trên trang miễn phí: 33 liên kết và khoảng 10 phút mỗi video. Premium '
                                          '(28 $ mỗi tháng hoặc 120 $ mỗi năm) cho 100 liên kết, khoảng 60 phút, '
                                          'và 500 liên kết mỗi tháng lịch với tài khoản đã đăng nhập.',
                                          'Xem <a href="/tiktok-downloader/">video TikTok</a>, <a '
                                          'href="/mp3-downloader/">trình tải MP3</a>, <a '
                                          'href="/how-to/tiktok/">hướng dẫn TikTok</a>.']],
                            'faq': [('Đây có phải trang chỉ dành cho TikTok?',
                                     'Không. TikTok là một trong mười hai mạng, và chúng có thể chung một công '
                                     'việc MP3.'),
                                    ('Chất lượng MP3?', '192 kbps, từ kênh video mở.'),
                                    ('Có trộn liên kết YouTube?',
                                     'Có. Dán cả hai, chọn Âm thanh (MP3); bạn nhận một ZIP.'),
                                    ('Trình chiếu ảnh?',
                                     'Chế độ MP3 bỏ qua hình tĩnh. Dùng Tự động trên trang ảnh TikTok.')]},
        '/vimeo-to-mp3/': {'title': 'Vimeo sang MP3: tiếng nhiều video một lúc',
                           'desc': 'Chuyển video Vimeo mở thành MP3 192 kbps. Dán tối đa 33 liên kết và lưu tiếng '
                                   'trong một ZIP.',
                           'h1': 'Vimeo sang MP3 cho <span class="m">danh sách video mở</span>',
                           'lead': 'Dán liên kết Vimeo mở, chọn Âm thanh (MP3), và lưu tiếng 192 kbps trong ZIP. '
                                   'Video riêng tư hoặc có mật khẩu bị bỏ qua. YouTube cũng có thể chung danh '
                                   'sách.',
                           'crumb': 'Vimeo sang MP3',
                           'tool': True,
                           'howto': [('Sao chép từng liên kết Vimeo mở',
                                      'Mở video công khai và sao chép địa chỉ vimeo.com.'),
                                     ('Chọn Âm thanh (MP3)',
                                      'Dán tối đa 33 liên kết và để MP3. Có thể thêm mạng khác.'),
                                     ('Tải ZIP', 'Nhấn Tải xuống. Mỗi video mở thành MP3 192 kbps.')],
                           'sections': [['Chỉ tiếng, từ video Vimeo mở',
                                         'Trang này trích kênh tiếng của video Vimeo mở và lưu thành MP3 192 kbps. '
                                         'Trang không xuất khung hình. Nếu cần hình, dùng Tự động hoặc Video (MP4) '
                                         'trên <a href="/vimeo-downloader/">trình tải Vimeo</a>.',
                                         'Ô này là cùng công cụ hàng loạt. Bạn có thể trộn Vimeo với YouTube hoặc '
                                         'mạng khác trong công việc MP3, tối đa 33 trên trang miễn phí. Trang '
                                         'không vào Vimeo.'],
                                        ['Giới hạn và lỗi',
                                         'Video dài hơn gói của bạn (khoảng 10 phút khi miễn phí, khoảng 60 với '
                                         'Premium) chỉ bị từ chối trên dòng đó. Nếu Vimeo yêu cầu đăng nhập hoặc '
                                         'mật khẩu, dòng hiện lý do; phần còn lại tiếp tục. Hãy lưu ZIP; bản sao '
                                         'trên máy chủ bị xóa khoảng một giờ sau.',
                                         'Xem <a href="/vimeo-downloader/">video Vimeo</a>, <a '
                                         'href="/mp3-downloader/">trình tải MP3</a>, <a '
                                         'href="/how-to/vimeo/">hướng dẫn</a>.']],
                           'faq': [('Chất lượng MP3?', '192 kbps, từ kênh mở.'),
                                   ('Video riêng tư hoặc có mật khẩu?',
                                    'Không. Không có chế độ video riêng tư và cũng không đăng nhập Vimeo.'),
                                   ('Xuất khung hình?',
                                    'Không. Trang này chỉ lưu tiếng thành MP3. Dùng Tự động hoặc MP4 nếu cần '
                                    'video.'),
                                   ('YouTube trong cùng ZIP MP3?', 'Có. Dán cả hai, chọn Âm thanh (MP3).')]},
        '/instagram-to-mp3/': {'title': 'Instagram sang MP3: tiếng Reels và video',
                               'desc': 'Lưu tiếng Reels và video Instagram mở thành MP3 192 kbps. Dán tối đa 33 '
                                       'liên kết và tải một ZIP.',
                               'h1': 'Instagram sang MP3 cho <span class="m">Reels và video mở</span>',
                               'lead': 'Dán Reels hoặc bài video mở, chọn Âm thanh (MP3), và lưu tiếng 192 kbps '
                                       'trong ZIP. Ảnh bị bỏ qua ở chế độ này. Trang không đăng nhập, nên Stories '
                                       'và Highlights không được chuyển.',
                               'crumb': 'Instagram sang MP3',
                               'tool': True,
                               'howto': [('Sao chép từng Reel hoặc video mở',
                                          'Trong ứng dụng, nhấn máy bay giấy hoặc ba chấm, sao chép liên kết.'),
                                         ('Chọn Âm thanh (MP3)',
                                          'Dán tối đa 33 liên kết và để MP3. Ảnh sẽ bị bỏ qua.'),
                                         ('Tải ZIP', 'Nhấn Tải xuống. Mỗi video mở thành MP3 192 kbps.')],
                               'sections': [['Tiếng của Reels và bài video mở',
                                             'Âm thanh (MP3) trích kênh của Reel hoặc video mở và lưu ở 192 kbps. '
                                             'Ảnh và slide carousel tĩnh bị bỏ qua. Nếu danh sách còn ảnh, dùng Tự '
                                             'động trên <a href="/instagram-downloader/">trình tải Instagram</a> '
                                             'hoặc trang <a href="/instagram-photo-downloader/">ảnh</a>.',
                                             'Bạn có thể trộn Reels với YouTube hoặc TikTok trong cùng công việc '
                                             'MP3, tối đa 33 trên trang miễn phí. Stories, Highlights và tài khoản '
                                             'riêng tư không được chuyển.'],
                                            ['Giới hạn và lỗi',
                                             'Nếu Instagram giới hạn yêu cầu, dòng hiện lý do; đợi vài phút rồi '
                                             'chỉ thử lại các liên kết thất bại. Video dài hơn gói của bạn bị từ '
                                             'chối trên dòng đó. Phần còn lại tiếp tục. Hãy lưu ZIP; bản sao trên '
                                             'máy chủ bị xóa khoảng một giờ sau.',
                                             'Xem <a href="/instagram-reels-downloader/">Reels</a>, <a '
                                             'href="/mp3-downloader/">trình tải MP3</a>, <a '
                                             'href="/how-to/instagram/">hướng dẫn</a>.']],
                               'faq': [('Chất lượng MP3?', '192 kbps, từ kênh Reel hoặc video mở.'),
                                       ('Stories hoặc Highlights?', 'Không. Trang không vào Instagram.'),
                                       ('Ảnh hoặc carousel?',
                                        'Chế độ MP3 bỏ qua hình tĩnh. Dùng Tự động để lưu slide.'),
                                       ('YouTube trong cùng ZIP?', 'Có. Dán cả hai, chọn Âm thanh (MP3).')]},
        '/facebook-to-mp3/': {'title': 'Facebook sang MP3: tiếng video công khai',
                              'desc': 'Lưu tiếng video Facebook mở thành MP3 192 kbps. Dán tối đa 33 liên kết và '
                                      'tải một ZIP. Không đăng nhập.',
                              'h1': 'Facebook sang MP3 cho <span class="m">video công khai</span>',
                              'lead': 'Dán video Facebook mở, chọn Âm thanh (MP3), và lưu tiếng 192 kbps trong '
                                      'ZIP. Trang không đăng nhập, nên video chỉ bạn bè hoặc nhóm kín bị bỏ qua. '
                                      'YouTube cũng có thể chung danh sách.',
                              'crumb': 'Facebook sang MP3',
                              'tool': True,
                              'howto': [('Sao chép từng video mở',
                                         'Dùng Chia sẻ trên video mà ai cũng mở được, rồi Sao chép liên kết '
                                         '(facebook.com hoặc fb.watch).'),
                                        ('Chọn Âm thanh (MP3)',
                                         'Dán tối đa 33 liên kết, có thể kèm mạng khác, và để MP3.'),
                                        ('Tải ZIP', 'Mỗi video mở thành MP3 192 kbps trong một kho lưu trữ.')],
                              'sections': [['Tiếng của video Facebook mở',
                                            'Âm thanh (MP3) trích kênh của video Facebook mở và lưu ở 192 kbps. '
                                            'Bài ảnh bị bỏ qua; hãy dùng Tự động trên <a '
                                            'href="/facebook-photo-downloader/">trình tải ảnh Facebook</a>.',
                                            'Ô này là cùng công cụ với <a href="/facebook-downloader/">trình tải '
                                            'Facebook</a>. Bạn có thể trộn video Facebook với YouTube trong công '
                                            'việc MP3, tối đa 33 trên trang miễn phí. Bài chỉ bạn bè, nhóm kín, và '
                                            'nội dung chỉ hiện sau đăng nhập không được lưu.'],
                                           ['Giới hạn và lỗi',
                                            'Facebook thường từ chối địa chỉ trung tâm dữ liệu. Khi đó dòng hiện '
                                            'lý do, địa chỉ vào failures.txt, phần còn lại tiếp tục. Trang miễn '
                                            'phí giới hạn mỗi video khoảng 10 phút. Premium cho khoảng 60 phút. '
                                            'Hãy lưu ZIP; bản sao trên máy chủ bị xóa khoảng một giờ sau.',
                                            'Xem <a href="/facebook-downloader/">video Facebook</a>, <a '
                                            'href="/mp3-downloader/">trình tải MP3</a>, <a '
                                            'href="/how-to/facebook/">hướng dẫn</a>.']],
                              'faq': [('Chất lượng MP3?', '192 kbps, từ kênh tiếng mở.'),
                                      ('Video Facebook riêng tư?',
                                       'Không. Không có chế độ video riêng tư và cũng không đăng nhập Facebook.'),
                                      ('Bài ảnh?', 'Chế độ MP3 bỏ qua hình. Dùng Tự động trên trang ảnh Facebook.'),
                                      ('Facebook và YouTube trong một ZIP MP3?',
                                       'Có. Dán cả hai, chọn Âm thanh (MP3).')]},
        '/facebook-photo-downloader/': {'title': 'Trình tải ảnh Facebook: hình công khai',
                                        'desc': 'Tải bài ảnh Facebook mở theo lô. Dán tối đa 33 liên kết và lưu '
                                                'hình trong một ZIP, không đăng nhập.',
                                        'h1': 'Trình tải ảnh Facebook cho <span class="m">hình công khai</span>',
                                        'lead': 'Dán bài ảnh Facebook mở và lưu hình trong ZIP, tối đa 33 liên '
                                                'kết. Có thể trộn với video hoặc mạng khác. Trang không vào tài '
                                                'khoản.',
                                        'crumb': 'Ảnh Facebook',
                                        'tool': True,
                                        'howto': [('Sao chép từng bài ảnh mở',
                                                   'Mở ảnh công khai và sao chép liên kết (Chia sẻ rồi Sao chép '
                                                   'liên kết, hoặc địa chỉ facebook.com).'),
                                                  ('Thêm tối đa 33 liên kết',
                                                   'Dán vào trình tải hoặc trang chủ. Có thể thêm mạng khác. Để Tự '
                                                   'động.'),
                                                  ('Tải ZIP', 'Nhấn Tải xuống. Mỗi ảnh mở thành hình trong ZIP.')],
                                        'sections': [['Bài ảnh mở, một ZIP',
                                                      'Trang này lưu bài ảnh Facebook mở thành hình. Để Tự động để '
                                                      'ảnh vẫn là ảnh. Nếu liên kết là video, Tự động giữ MP4; Âm '
                                                      'thanh (MP3) bỏ qua hình, nên đừng chọn cho công việc ảnh.',
                                                      'Ô này là cùng công cụ hàng loạt với <a '
                                                      'href="/facebook-downloader/">trình tải Facebook</a>. Bạn có '
                                                      'thể trộn ảnh Facebook với Instagram, Flickr hoặc mạng khác, '
                                                      'tối đa 33 trên trang miễn phí.'],
                                                     ['Cách sao chép liên kết',
                                                      'Mở bài công khai và sao chép địa chỉ. Trong ứng dụng, dùng '
                                                      'Chia sẻ rồi Sao chép liên kết. Kiểm tra liên kết trong cửa '
                                                      'sổ ẩn danh: nếu Facebook yêu cầu đăng nhập, trang này cũng '
                                                      'không mở được. Bài chỉ bạn bè hoặc trong nhóm kín bị bỏ '
                                                      'qua.'],
                                                     ['Trang này không làm gì',
                                                      'Trang không vào Facebook. Trang không mở cả album và không '
                                                      'quét hồ sơ từ một liên kết: hãy sao chép từng bài bạn cần. '
                                                      'Trang không đưa cả bản SD và HD của một video; từ video mở '
                                                      'chỉ lưu một tệp tốt nhất, HD nếu có.',
                                                      'Xem <a href="/facebook-downloader/">video Facebook</a>, <a '
                                                      'href="/facebook-to-mp3/">Facebook sang MP3</a>, <a '
                                                      'href="/how-to/facebook/">hướng dẫn</a>.']],
                                        'faq': [('Tôi có cần tài khoản Facebook không?',
                                                 'Không. Chỉ những ảnh mở được mà không đăng nhập mới được lưu.'),
                                                ('Cả album bằng một liên kết?',
                                                 'Không. Thêm liên kết từng bài mở, tối đa 33 trên trang miễn '
                                                 'phí.'),
                                                ('Video hoặc Instagram trong cùng ZIP?',
                                                 'Có. Để Tự động để ảnh vẫn là hình và video là MP4.'),
                                                ('Vì sao ảnh bị bỏ qua?',
                                                 'Ảnh có thể chỉ bạn bè, trong nhóm kín, hoặc yêu cầu đăng nhập. '
                                                 'Đọc dòng đó và failures.txt.')]},
        '/reddit-image-downloader/': {'title': 'Trình tải hình Reddit và bộ sưu tập',
                                      'desc': 'Tải hình Reddit mở và slide bộ sưu tập theo lô. Dán tối đa 33 liên '
                                              'kết bài và lưu hình trong một ZIP.',
                                      'h1': 'Trình tải hình Reddit cho <span class="m">bài và bộ sưu tập</span>',
                                      'lead': 'Lưu hình Reddit mở và từng phần tử bộ sưu tập trong một ZIP, tối đa '
                                              '33 liên kết, không đăng nhập. Bài chỉ chữ không có tệp. YouTube '
                                              'hoặc Imgur có thể chung danh sách.',
                                      'crumb': 'Hình Reddit',
                                      'tool': True,
                                      'howto': [('Sao chép từng bài mở', 'Mở bài và sao chép địa chỉ reddit.com.'),
                                                ('Dán tối đa 33 liên kết',
                                                 'Có thể trộn bộ sưu tập, ảnh đơn và mạng khác. Để Tự động.'),
                                                ('Tải ZIP',
                                                 'Mỗi hình mở và mỗi slide bộ sưu tập thành một tệp riêng.')],
                                      'sections': [['Hình và bộ sưu tập, không phải bài chữ',
                                                    'Trang này lưu hình của bài Reddit mở. Bộ sưu tập, với Tự '
                                                    'động, thành một tệp mỗi phần tử, theo thứ tự. Bài chỉ chữ '
                                                    'không có tệp; dòng đó vào failures.txt, phần còn lại hoàn '
                                                    'tất.',
                                                    'Ô này là cùng công cụ với <a href="/reddit-downloader/">trình '
                                                    'tải Reddit</a>. Bạn có thể trộn hình Reddit với Imgur, Flickr '
                                                    'hoặc YouTube, tối đa 33 trên trang miễn phí.'],
                                                   ['Trang này không làm gì',
                                                    'Trang không vào Reddit. Trang không đi hết cộng đồng và không '
                                                    'lưu bình luận. Nếu bài riêng tư, đã xóa hoặc Reddit yêu cầu '
                                                    'đăng nhập, dòng hiện lý do.',
                                                    'Xem <a href="/reddit-downloader/">video Reddit</a>, <a '
                                                    'href="/how-to/reddit/">hướng dẫn</a>, <a '
                                                    'href="/troubleshooting/">lỗi</a>.']],
                                      'faq': [('Tôi có cần tài khoản Reddit không?',
                                               'Không. Chỉ những bài mở được mà không đăng nhập mới được lưu.'),
                                              ('Bộ sưu tập?',
                                               'Mỗi hình hoặc video của bộ sưu tập mở thành một tệp riêng, theo '
                                               'thứ tự.'),
                                              ('Nếu bài chỉ có chữ?',
                                               'Không có gì để lưu. Dòng đó vào failures.txt; phần còn lại hoàn '
                                               'tất.'),
                                              ('Imgur hoặc YouTube?',
                                               'Có. Để Tự động để mỗi loại tệp được lưu đúng, trong một ZIP.')]},
        '/pinterest-video-downloader/': {'title': 'Trình tải video Pinterest: ghim mở',
                                         'desc': 'Tải ghim video Pinterest mở theo lô. Dán tối đa 33 liên kết ghim '
                                                 'và lưu video thành MP4 trong một ZIP.',
                                         'h1': 'Trình tải video Pinterest cho <span class="m">ghim video mở</span>',
                                         'lead': 'Dán ghim video Pinterest mở và lưu chúng thành MP4 trong ZIP, '
                                                 'tối đa 33 liên kết. Liên kết bảng hoặc hồ sơ không tải hết các '
                                                 'ghim. Có thể thêm YouTube hoặc mạng khác.',
                                         'crumb': 'Video Pinterest',
                                         'tool': True,
                                         'howto': [('Sao chép liên kết từng ghim video',
                                                    'Mở ghim công khai và sao chép địa chỉ, không phải bảng hay hồ '
                                                    'sơ.'),
                                                   ('Thêm tối đa 33 liên kết',
                                                    'Dán vào trình tải. Có thể thêm mạng khác. Để Tự động hoặc '
                                                    'Video (MP4).'),
                                                   ('Tải ZIP', 'Mỗi ghim video mở thành MP4 trong một ZIP.')],
                                         'sections': [['Ghim video, không phải cả bảng',
                                                       'Trang này lưu ghim video mở thành MP4. Để Tự động hoặc '
                                                       'chọn Video (MP4). Nếu chọn Âm thanh (MP3), chỉ tiếng 192 '
                                                       'kbps được lưu. Bảng, hồ sơ hoặc tìm kiếm không bị quét: '
                                                       'hãy sao chép từng ghim bạn cần, tối đa 33 trên trang miễn '
                                                       'phí.',
                                                       'Ô này là cùng công cụ với <a '
                                                       'href="/pinterest-downloader/">trình tải Pinterest</a>. Bạn '
                                                       'có thể trộn ghim video với ghim ảnh, Flickr hoặc YouTube '
                                                       'trong một ZIP.'],
                                                      ['Trang này không làm gì',
                                                       'Trang không vào Pinterest. Nếu Pinterest yêu cầu đăng nhập '
                                                       'để hiện ghim, trang này cũng không mở được. “Mở” không '
                                                       'phải giấy phép đăng lại. Chỉ tải những gì bạn có quyền '
                                                       'lưu.',
                                                       'Xem <a href="/pinterest-downloader/">trình tải '
                                                       'Pinterest</a>, <a href="/how-to/pinterest/">hướng dẫn</a>, '
                                                       '<a href="/terms/">điều khoản</a>.']],
                                         'faq': [('Cả bảng bằng một liên kết?',
                                                  'Không. Thêm liên kết từng ghim mở, tối đa 33 trên trang miễn '
                                                  'phí.'),
                                                 ('Ghim ảnh nữa?',
                                                  'Có, nếu để Tự động. Trang này tập trung vào ghim video; ảnh '
                                                  'được lưu thành hình.'),
                                                 ('Chỉ lấy tiếng?',
                                                  'Có. Chọn Âm thanh (MP3); tiếng được lưu ở 192 kbps.'),
                                                 ('Vì sao ghim bị bỏ qua?',
                                                  'Ghim có thể riêng tư, đã xóa, hoặc liên kết là của bảng. Đọc '
                                                  'dòng đó và failures.txt.')]},
        '/twitter-photo-downloader/': {'title': 'Ảnh X (Twitter): từ bài công khai',
                                       'desc': 'Tải hình từ bài mở trên X (Twitter) theo lô. Dán tối đa 33 liên '
                                               'kết và lưu ảnh trong một ZIP.',
                                       'h1': 'Trình tải ảnh X cho <span class="m">bài công khai</span>',
                                       'lead': 'Lưu hình từ bài mở trên X (Twitter) trong ZIP, tối đa 33 liên kết. '
                                               'Nếu bài có nhiều hình, mỗi hình thành một tệp riêng. Cả x.com và '
                                               'twitter.com đều dùng được. Trang không vào tài khoản.',
                                       'crumb': 'Ảnh X',
                                       'tool': True,
                                       'howto': [('Sao chép từng bài mở',
                                                  'Trong ứng dụng, chọn Chia sẻ, rồi Sao chép liên kết, hoặc sao '
                                                  'chép địa chỉ x.com hay twitter.com.'),
                                                 ('Dán tối đa 33 liên kết',
                                                  'Có thể trộn ảnh, video và mạng khác. Để Tự động.'),
                                                 ('Tải ZIP', 'Mỗi hình mở thành một tệp riêng trong một ZIP.')],
                                       'sections': [['Hình từ bài mở',
                                                     'Trang này lưu hình của bài X mở. Nếu bài có nhiều ảnh, với '
                                                     'Tự động mỗi ảnh thành một tệp, theo thứ tự. Video trên cùng '
                                                     'bài thành MP4. Âm thanh (MP3) bỏ qua hình tĩnh.',
                                                     'Ô này là cùng công cụ với <a '
                                                     'href="/twitter-downloader/">trình tải X</a>. Cả x.com và '
                                                     'twitter.com đều dùng được. Bạn có thể trộn bài X với '
                                                     'Instagram hoặc Reddit, tối đa 33 trên trang miễn phí. Chuỗi '
                                                     'hoặc cả hồ sơ không bị quét: hãy sao chép từng bài bạn cần.'],
                                                    ['Trang này không làm gì',
                                                     'Trang không vào tài khoản. Trang không mở hồ sơ được bảo vệ. '
                                                     'Trang không tải cả hồ sơ hoặc cả chuỗi từ một liên kết. Nếu '
                                                     'trình duyệt không mở bài khi chưa có tài khoản, trình tải '
                                                     'này cũng không mở được.',
                                                     'Xem <a href="/twitter-downloader/">video X</a>, <a '
                                                     'href="/how-to/x/">hướng dẫn</a>, <a '
                                                     'href="/troubleshooting/">lỗi</a>.']],
                                       'faq': [('Cả x.com và twitter.com?',
                                                'Có. Cả hai đều trỏ tới cùng bài mở và được chấp nhận.'),
                                               ('Nhiều hình trong một bài?',
                                                'Mỗi hình mở thành một tệp riêng trong ZIP.'),
                                               ('Từ tài khoản được bảo vệ?',
                                                'Không. Trang không đăng nhập, nên chỉ những bài mở được mà không '
                                                'cần tài khoản mới được lưu.'),
                                               ('Instagram hoặc Reddit?',
                                                'Có. Để Tự động để ảnh vẫn là hình, trong một ZIP.')]},
        '/tiktok-photo-downloader/': {'title': 'Trình tải ảnh TikTok: trình chiếu mở',
                                      'desc': 'Tải trình chiếu ảnh TikTok mở theo lô. Dán tối đa 33 liên kết và '
                                              'lưu mỗi hình trong một ZIP.',
                                      'h1': 'Trình tải ảnh TikTok cho <span class="m">trình chiếu mở</span>',
                                      'lead': 'Lưu mỗi hình của bài ảnh TikTok mở. Dán tối đa 33 liên kết và nhận '
                                              'các slide trong ZIP, riêng hoặc cùng video.',
                                      'crumb': 'Ảnh TikTok',
                                      'tool': True,
                                      'howto': [('Sao chép từng bài ảnh',
                                                 'Chọn Chia sẻ, rồi Sao chép liên kết. vm.tiktok.com cũng dùng '
                                                 'được.'),
                                                ('Dán tối đa 33 liên kết',
                                                 'Bài ảnh có thể chung công việc với video TikTok thường hoặc mạng '
                                                 'khác.'),
                                                ('Tải ZIP', 'Để Tự động để mỗi slide mở thành hình.')],
                                      'sections': [['Bài ảnh, từng slide một',
                                                    'Một số bài TikTok mở là trình chiếu ảnh chứ không phải video. '
                                                    'Trang này tạo một tệp cho mỗi hình, theo thứ tự trình chiếu, '
                                                    'khi TikTok hiện bài mà không cần đăng nhập. Hãy để Tự động. '
                                                    'Âm thanh (MP3) bỏ qua hình tĩnh, nên đó không phải định dạng '
                                                    'cho bài ảnh.',
                                                    'Ô này là cùng công cụ hàng loạt với <a '
                                                    'href="/tiktok-downloader/">trình tải TikTok</a>. Bạn có thể '
                                                    'trộn bài ảnh với video TikTok thường hoặc với Instagram và '
                                                    'YouTube, tối đa 33 trên trang miễn phí. Liên kết ngắn '
                                                    'vm.tiktok.com dùng được như địa chỉ đầy đủ.'],
                                                   ['Trang này không làm gì',
                                                    'Trang không vào TikTok. Bài riêng tư và đã xóa bị bỏ qua. '
                                                    'Trang không tải cả hồ sơ. Nếu TikTok chỉ hiện trình chiếu sau '
                                                    'khi đăng nhập, dòng hiện lý do và vào failures.txt; các dòng '
                                                    'khác hoàn tất.',
                                                    'Xem <a href="/tiktok-downloader/">video TikTok</a>, <a '
                                                    'href="/tiktok-to-mp3/">TikTok sang MP3</a>, <a '
                                                    'href="/how-to/tiktok/">hướng dẫn</a>.']],
                                      'faq': [('Slide có tách riêng không?',
                                               'Có. Mỗi slide mở thành một tệp riêng, theo thứ tự.'),
                                              ('Trộn bài ảnh với video TikTok?',
                                               'Có. Để Tự động để hình vẫn là ảnh và video là MP4.'),
                                              ('vm.tiktok.com?',
                                               'Có. Cả liên kết ngắn và đầy đủ đều được chấp nhận.'),
                                              ('MP3 cho bài ảnh?',
                                               'Không. Chế độ MP3 bỏ qua hình tĩnh. Hãy dùng Tự động cho trình '
                                               'chiếu ảnh.')]}},
 'ar': {'/instagram-reels-downloader/': {'title': 'منزّل Instagram Reels: عدة Reels دفعة',
                                         'desc': 'نزّل Reels Instagram العامة دفعة. الصق حتى 33 رابطًا واحفظ MP4 '
                                                 'في ZIP. بلا Stories وبلا تسجيل دخول.',
                                         'h1': 'منزّل Instagram Reels لـ<span class="m">القائمة كلها</span>',
                                         'lead': 'الصق Reels عامة واحفظها كملف MP4 عمودي في ZIP، حتى 33 رابطًا. '
                                                 'يمكن أن تضم القائمة شبكات أخرى. الموقع لا يسجّل الدخول.',
                                         'crumb': 'Instagram Reels',
                                         'tool': True,
                                         'howto': [('انسخ كل Reel مفتوح',
                                                    'في التطبيق اضغط أيقونة الطائرة أو النقاط الثلاث ثم انسخ '
                                                    'الرابط.'),
                                                   ('الصق حتى 33 رابطًا',
                                                    'Reels فقط أو مع شبكات أخرى. اترك «تلقائي» أو فيديو (MP4).'),
                                                   ('نزّل ZIP',
                                                    'اضغط تنزيل. يصبح كل Reel عام MP4 حتى 720p في الصفحة '
                                                    'المجانية.')],
                                         'sections': [['Reels لا Stories',
                                                       'Reels فيديوهات عمودية قصيرة وتُحفظ كملف MP4 بالشكل نفسه، '
                                                       'حتى 720p في الصفحة المجانية (720×1280 للإطار العمودي؛ الحد '
                                                       'هو الضلع الأقصر). Stories وHighlights غير مدعومة لأن '
                                                       'الموقع لا يدخل Instagram.',
                                                       'إذا ضمّت الدفعة صورًا أو carousel فاترك «تلقائي». سيتجاوز '
                                                       'MP3 الصور الثابتة.'],
                                                      ['عدة روابط، ZIP واحد',
                                                       'أداة Reels برابط واحد تجبرك على التكرار لكل عنوان. هنا '
                                                       'القائمة مهمة واحدة. يمكنك خلط Reels مع YouTube Shorts أو '
                                                       'TikTok، حتى 33 في الصفحة المجانية.',
                                                       'انظر <a href="/instagram-downloader/">منزّل Instagram</a> '
                                                       'و<a href="/instagram-to-mp3/">Instagram إلى MP3</a> و<a '
                                                       'href="/how-to/instagram/">دليل Instagram</a>.']],
                                         'faq': [('ماذا عن Stories؟', 'لا. الموقع لا يسجّل الدخول.'),
                                                 ('الجودة المجانية؟',
                                                  'حتى 720p، و720×1280 لـ Reel عمودي. Premium حتى 1080p.'),
                                                 ('شبكات أخرى؟', 'نعم. ZIP واحد.'),
                                                 ('الصوت فقط؟', 'اختر صوت (MP3)، 192 kbps.')]},
        '/instagram-photo-downloader/': {'title': 'منزّل صور Instagram: صور عامة',
                                         'desc': 'نزّل صور وشرائح carousel Instagram العامة دفعة. الصق حتى 33 '
                                                 'رابطًا واحفظ الصور في ZIP.',
                                         'h1': 'منزّل صور Instagram لـ<span class="m">الصور العامة</span>',
                                         'lead': 'الصق منشورات صور وشرائح carousel عامة واحفظها كصور في ZIP، حتى '
                                                 '33 رابطًا. وضع MP3 يتجاوز الصور، لذا اترك «تلقائي».',
                                         'crumb': 'صور Instagram',
                                         'tool': True,
                                         'howto': [('انسخ كل صورة أو carousel مفتوح', 'افتح المنشور وانسخ الرابط.'),
                                                   ('الصق حتى 33 رابطًا', 'اترك «تلقائي». يمكن إضافة شبكات أخرى.'),
                                                   ('نزّل ZIP',
                                                    'تصبح كل صورة عامة صورة؛ وكل شريحة carousel ملفًا، بالترتيب.')],
                                         'sections': [['صور وشرائح لا Stories',
                                                       'تحفظ هذه الصفحة منشورات الصور المفتوحة كصور، بالحجم الظاهر '
                                                       'بلا تسجيل دخول. اترك «تلقائي». يتجاوز صوت (MP3) الصور '
                                                       'الثابتة. تُتخطى Stories وHighlights.',
                                                       'تصبح كل شريحة carousel ملفًا منفصلًا. شريحة الفيديو تصبح '
                                                       'MP4.'],
                                                      ['قائمة جماعية',
                                                       'يمكنك خلط صور Instagram مع Flickr أو Reddit، حتى 33 في '
                                                       'الصفحة المجانية. لا تُفتح الحسابات الخاصة.',
                                                       'انظر <a '
                                                       'href="/instagram-carousel-downloader/">carousel</a> و<a '
                                                       'href="/how-to/instagram/">دليل Instagram</a>.']],
                                         'faq': [('هل تنفصل شرائح الـ carousel؟', 'نعم مع «تلقائي»، بالترتيب.'),
                                                 ('هل أختار MP3؟', 'لا إن أردت الصور. يتجاوز MP3 الصور.'),
                                                 ('Stories؟', 'غير مدعومة.'),
                                                 ('مواقع أخرى؟', 'نعم، «تلقائي» وZIP واحد.')]},
        '/instagram-carousel-downloader/': {'title': 'منزّل carousel Instagram: كل شريحة',
                                            'desc': 'نزّل كل شريحة في carousel Instagram العام دفعة. الصق حتى 33 '
                                                    'رابطًا واحفظ الصور أو الفيديو في ZIP.',
                                            'h1': 'منزّل carousel Instagram لـ<span class="m">كل شريحة</span>',
                                            'lead': 'الصق carousel عامًا. ينشئ «تلقائي» ملفًا لكل شريحة — الصور '
                                                    'صورًا والفيديو MP4 — في ZIP، حتى 33 رابطًا.',
                                            'crumb': 'Carousel Instagram',
                                            'tool': True,
                                            'howto': [('انسخ كل carousel مفتوح',
                                                       'افتح المنشور الشبيه بالألبوم وانسخ الرابط.'),
                                                      ('الصق القائمة',
                                                       'حتى 33 رابطًا، ويمكن خلط شبكات أخرى. اترك «تلقائي».'),
                                                      ('نزّل ZIP',
                                                       'تصبح كل شريحة عامة ملفًا منفصلًا حسب ترتيب المنشور.')],
                                            'sections': [['شريحة فشريحة',
                                                          'قد يخلط الـ carousel (أحيانًا يُسمى ألبومًا) صورًا '
                                                          'وفيديو. يحفظ «تلقائي» كل شريحة مفتوحة: الصور صورًا '
                                                          'والفيديو MP4. يتجاوز MP3 الشرائح الثابتة، لذا اترك '
                                                          '«تلقائي» للـ carousel.',
                                                          'الموقع لا يسجّل الدخول. تُتخطى الـ carousel الخاصة '
                                                          'وStories.'],
                                                         ['عدة منشورات، ZIP واحد',
                                                          'أدوات الرابط الواحد تجبرك على التكرار لكل ألبوم. هنا '
                                                          'عدة carousel مهمة واحدة، ويمكن خلطها مع صور عادية أو '
                                                          'Reels.',
                                                          'انظر <a href="/instagram-photo-downloader/">صور '
                                                          'Instagram</a> و<a '
                                                          'href="/how-to/instagram/">الدليل</a>.']],
                                            'faq': [('هل يُحفظ ترتيب الشرائح؟',
                                                     'نعم، بحسب ما يظهره Instagram بلا تسجيل دخول.'),
                                                    ('خلط صور وفيديو؟',
                                                     'نعم. يحفظ «تلقائي» كل نوع في الملف الصحيح.'),
                                                    ('MP3؟', 'تُتخطى الشرائح الثابتة. استخدم «تلقائي».'),
                                                    ('الملف الشخصي كله؟', 'لا. الصق رابط كل منشور تحتاجه.')]},
        '/youtube-shorts-downloader/': {'title': 'منزّل YouTube Shorts: عدة Shorts',
                                        'desc': 'نزّل YouTube Shorts العامة دفعة. الصق حتى 33 رابطًا واحفظ MP4 '
                                                'عمودي في ZIP، حتى 720p.',
                                        'h1': 'منزّل YouTube Shorts لـ<span class="m">القائمة كلها</span>',
                                        'lead': 'الصق Shorts عامة واحفظها كملف MP4 عمودي في ZIP. في الصفحة '
                                                'المجانية حتى 720p (720×1280). يمكن أن تشترك فيديوهات YouTube '
                                                'العادية في القائمة.',
                                        'crumb': 'YouTube Shorts',
                                        'tool': True,
                                        'howto': [('انسخ رابط كل Short',
                                                   'انسخ عنوان youtube.com/shorts من مشاركة.'),
                                                  ('الصق حتى 33 رابطًا',
                                                   'يمكن إضافة فيديوهات عادية أو شبكات أخرى. اترك «تلقائي» أو '
                                                   'MP4.'),
                                                  ('نزّل ZIP',
                                                   'يصبح كل Short عام MP4 عموديًا ضمن الحدود المجانية.')],
                                        'sections': [['Shorts عمودية حتى 720p',
                                                      'تبقى Shorts عمودية. الحد المجاني هو الضلع الأقصر: 720p، '
                                                      'والإطار العمودي 720×1280. تصل Premium إلى 1080p عندما يتوفر '
                                                      'في المصدر. تُتخطى Shorts مقيدة العمر التي تحتاج تسجيل دخول '
                                                      'Google.',
                                                      'للصوت فقط اختر صوت (MP3)، 192 kbps.'],
                                                     ['القائمة مهمة واحدة',
                                                      'يمكنك خلط Shorts مع فيديوهات YouTube الطويلة أو TikTok في '
                                                      'ZIP واحد، حتى 33 في الصفحة المجانية. لا زحف إلى قوائم '
                                                      'التشغيل.',
                                                      'انظر <a href="/youtube-downloader/">منزّل YouTube</a> و<a '
                                                      'href="/youtube-to-mp3/">YouTube إلى MP3</a> و<a '
                                                      'href="/how-to/youtube/">الدليل</a>.']],
                                        'faq': [('Shorts مقيدة العمر؟', 'تُتخطى تلك التي تتطلب تسجيل دخول Google.'),
                                                ('الجودة؟', 'حتى 720×1280 مجانًا. Premium حتى 1080p.'),
                                                ('فيديوهات عادية معها؟', 'نعم. قائمة واحدة وملف ZIP واحد.'),
                                                ('قائمة تشغيل؟',
                                                 'يُحفظ فقط الفيديو الذي لصقت رابطه، لا القائمة كلها.')]},
        '/youtube-video-downloader/': {'title': 'YouTube إلى MP4: عدة فيديوهات دفعة',
                                       'desc': 'احفظ فيديوهات YouTube العامة كملف MP4 دفعة، حتى 720p في الصفحة '
                                               'المجانية. الصق حتى 33 رابطًا بما فيها Shorts في ZIP.',
                                       'h1': 'YouTube إلى MP4 لـ<span class="m">القائمة كلها</span>',
                                       'lead': 'نزّل فيديوهات YouTube العامة كملف MP4 مدمج. الصق حتى 33 رابطًا '
                                               'واحفظ ZIP. تُدمج الصورة والصوت، إن انفصلا، في ملف واحد.',
                                       'crumb': 'YouTube إلى MP4',
                                       'tool': True,
                                       'howto': [('انسخ كل رابط مفتوح', 'انسخ عنوان watch أو youtu.be أو Shorts.'),
                                                 ('اترك التنسيق MP4',
                                                  'اختر فيديو (MP4) أو «تلقائي»، حتى 33 رابطًا.'),
                                                 ('نزّل ZIP',
                                                  'يصبح كل فيديو عام ملف MP4 حتى 720p في الصفحة المجانية.')],
                                       'sections': [['MP4 مدمج من بثّين',
                                                     'كثيرًا ما يفصل YouTube الصورة عن الصوت. تدمجهما هذه الأداة '
                                                     'في ملف MP4 واحد. تتوقف الصفحة المجانية عند 720p؛ يمكنك '
                                                     'اختيار 480p أو 360p لملف أصغر. تُرفض الفيديوهات الأطول من '
                                                     'نحو 10 دقائق هنا.',
                                                     'للصوت فقط انظر <a href="/youtube-to-mp3/">YouTube إلى '
                                                     'MP3</a>.'],
                                                    ['الجمع والخلط',
                                                     'لا زحف إلى قوائم التشغيل. تُتخطى الفيديوهات مقيدة العمر التي '
                                                     'تحتاج تسجيل دخول. يمكن أن تشترك شبكات أخرى في ZIP.',
                                                     'انظر <a href="/youtube-downloader/">منزّل YouTube</a> و<a '
                                                     'href="/how-to/youtube/">الدليل</a>.']],
                                       'faq': [('أقصى جودة مجانية؟',
                                                '720p. Premium حتى 1080p عندما يتوفر في المصدر.'),
                                               ('لماذا انفصلا الصورة والصوت؟',
                                                'يحفظهما YouTube في بثّين؛ تدمجهما هذه الصفحة في MP4 واحد.'),
                                               ('قائمة تشغيل؟', 'يُحفظ الفيديو الذي لصقته فقط، لا القائمة كلها.'),
                                               ('مواقع أخرى؟', 'نعم. ZIP واحد.')]},
        '/mp3-downloader/': {'title': 'منزّل MP3: صوت عدة فيديوهات دفعة',
                             'desc': 'استخرج MP3 من عدة فيديوهات مفتوحة دفعة واحدة. اخلط YouTube وTikTok '
                                     'وInstagram وغيرها، حتى 33 رابطًا، في ZIP واحد.',
                             'h1': 'منزّل MP3 لـ<span class="m">عدة روابط دفعة واحدة</span>',
                             'lead': 'اختر صوت (MP3) والصق قائمة فيديوهات مفتوحة. يُحفظ الصوت كملف MP3، حتى 33 '
                                     'رابطًا، في ZIP واحد. يمكن أن تشترك YouTube وTikTok وInstagram وFacebook وX '
                                     'وVimeo وDailymotion في قائمة واحدة.',
                             'crumb': 'منزّل MP3',
                             'tool': True,
                             'howto': [('انسخ روابط الفيديو',
                                        'انسخ عناوين فيديوهات مفتوحة من YouTube أو TikTok أو شبكة مدعومة أخرى.'),
                                       ('اختر صوت (MP3)',
                                        'أضف كل رابط أو الصق القائمة في حقل واحد. اترك التنسيق صوت (MP3).'),
                                       ('نزّل ZIP واحدًا', 'اضغط تنزيل. يحفظ المتصفح ZIP بملفات MP3 التي أُنشئت.')],
                             'sections': [['صوت دفعة، لا تحويلًا واحدًا تلو الآخر',
                                           'صفحات «YouTube إلى MP3» برابط واحد تجبرك على تكرار الخطوة لكل عنوان. '
                                           'هذا منزّل MP3 جماعي: أضف عدة روابط مفتوحة، اضغط تنزيل مرة، واحصل على '
                                           'ZIP بملفات MP3. يدخل الرابط بلا صوت أو الخاص أو الأطول من خطتك إلى '
                                           'failures.txt؛ وتكتمل البقية.',
                                           'يطلب صوت (MP3) من الخادم الإبقاء على الصوت وتجاوز الصورة. لا يفتح '
                                           'الموقع صوتًا مدفوعًا أو مخصصًا للأعضاء أو خاصًا. هذا ليس متجر موسيقى '
                                           'أو بودكاست يحتاج تسجيل دخول.'],
                                          ['متى يكون «تلقائي» أفضل',
                                           'إذا خلطت القائمة فيديوهات وصورًا فاترك «تلقائي». يبقي «تلقائي» الفيديو '
                                           'كملف MP4 (أو الصور كصور). يتجاوز وضع MP3 الصور الثابتة، لذلك لن تعطي '
                                           'صورة Flickr أو Instagram في مهمة MP3 ملف صورة.',
                                           'انظر <a href="/youtube-to-mp3/">YouTube إلى MP3</a> و<a '
                                           'href="/tiktok-to-mp3/">TikTok إلى MP3</a> و<a '
                                           'href="/limits/">الحدود</a>.']],
                             'faq': [('أي مواقع تصلح لـ MP3؟',
                                      'فيديوهات مفتوحة من YouTube وTikTok وInstagram وFacebook وX وVimeo '
                                      'وDailymotion وشبكات أخرى تستطيع الأداة قراءتها. اخلطها في قائمة واحدة.'),
                                     ('جودة MP3؟', 'يستخرج الخادم الصوت كملف MP3 بمعدل 192 kbps.'),
                                     ('33 رابط YouTube دفعة واحدة؟',
                                      'نعم في الصفحة المجانية. تسمح Premium بـ 100 رابط دفعة، و500 رابط في الشهر '
                                      'الميلادي للحساب المسجّل الدخول.'),
                                     ('لماذا تُخطّي منشور الصور؟',
                                      'يبقي صوت (MP3) الصوت ويتجاوز الصور الثابتة. إن وُجدت صور فاستخدم '
                                      '«تلقائي».')]},
        '/youtube-to-mp3/': {'title': 'YouTube إلى MP3: عدة فيديوهات دفعة',
                             'desc': 'حوّل عدة فيديوهات YouTube مفتوحة إلى MP3 دفعة واحدة. الصق حتى 33 رابطًا، أو '
                                     'اخلط TikTok وغيرها، واحفظ ZIP.',
                             'h1': 'YouTube إلى MP3 لـ<span class="m">القائمة كلها دفعة واحدة</span>',
                             'lead': 'الصق قائمة روابط YouTube أو Shorts مفتوحة، اختر صوت (MP3)، واحفظ ZIP بملفات '
                                     'الصوت. يمكن إضافة فيديوهات TikTok أو Instagram المفتوحة إلى المهمة نفسها.',
                             'crumb': 'YouTube إلى MP3',
                             'tool': True,
                             'howto': [('انسخ كل رابط مفتوح',
                                        'انسخ عنوان watch أو youtu.be أو Shorts لكل فيديو مفتوح.'),
                                       ('اختر صوت (MP3)',
                                        'أضف حتى 33 رابطًا أو اخلط شبكات أخرى واترك التنسيق صوت (MP3).'),
                                       ('نزّل ZIP',
                                        'اضغط تنزيل. يُحفظ الصوت كملف MP3 بمعدل 192 kbps في ZIP واحد.')],
                             'sections': [['قائمة روابط YouTube، ZIP واحد من MP3',
                                           'انسخ كل رابط watch أو Shorts. اضغط «إضافة رابط» أو الصق عدة عناوين في '
                                           'حقل واحد. اترك صوت (MP3) واضغط تنزيل. تُتجاوز الصورة؛ ويُحفظ الصوت '
                                           'بمعدل 192 kbps.',
                                           'لا تُحوَّل هنا فيديوهات الأعضاء فقط أو الخاصة أو مقيدة العمر التي '
                                           'تحتاج تسجيل دخول Google. الموقع لا يدخل YouTube أبدًا. يُرفض الفيديو '
                                           'الأطول من خطتك في ذلك الصف فقط.'],
                                          ['ليس YouTube فقط',
                                           'بخلاف محوّل YouTube فقط، يمكن لهذه الأداة إضافة روابط TikTok أو '
                                           'Instagram أو Vimeo إلى مهمة MP3 نفسها. هذا هو الأسلوب الجماعي ومتعدد '
                                           'الشبكات: قائمة واحدة وملف ZIP واحد. إن احتجت صورًا أو ملفات MP4 أيضًا '
                                           'فاستخدم <a href="/youtube-downloader/">منزّل فيديو YouTube</a> مع '
                                           '«تلقائي» أو فيديو (MP4).',
                                           'انظر <a href="/mp3-downloader/">منزّل MP3</a> و<a '
                                           'href="/how-to/youtube/">دليل YouTube</a> و<a '
                                           'href="/troubleshooting/">الأخطاء</a>.']],
                             'faq': [('جودة MP3؟', '192 kbps من المسار الصوتي المفتوح.'),
                                     ('هل يحوّل رابط قائمة التشغيل الكل؟',
                                      'لا. إذا كان الرابط فيديوًا في قائمة تشغيل يُحوَّل ذلك الفيديو فقط. انسخ كل '
                                      'فيديو تحتاجه، حتى 33 في الصفحة المجانية.'),
                                     ('TikTok أو Instagram في ZIP MP3 نفسه؟', 'نعم. الصق الاثنين واختر صوت (MP3).'),
                                     ('لماذا فشل الفيديو؟',
                                      'قد يكون خاصًا أو للأعضاء فقط أو مقيد العمر أو أطول من خطتك. اقرأ ذلك الصف '
                                      'وfailures.txt.')]},
        '/tiktok-to-mp3/': {'title': 'TikTok إلى MP3: صوت عدة فيديوهات دفعة',
                            'desc': 'احفظ صوت عدة فيديوهات TikTok مفتوحة كملف MP3 دفعة واحدة. الصق حتى 33 رابطًا، '
                                    'أو اخلط شبكات أخرى، في ZIP.',
                            'h1': 'TikTok إلى MP3 لـ<span class="m">عدة فيديوهات دفعة واحدة</span>',
                            'lead': 'الصق روابط فيديوهات TikTok مفتوحة، اختر صوت (MP3)، واحفظ الصوت بمعدل 192 kbps '
                                    'في ZIP. يمكن خلط YouTube أو شبكات أخرى في المهمة نفسها. هذه ليست صفحة لـ '
                                    'TikTok فقط.',
                            'crumb': 'TikTok إلى MP3',
                            'tool': True,
                            'howto': [('انسخ كل فيديو مفتوح',
                                       'في التطبيق اختر مشاركة ثم انسخ الرابط. يعمل أيضًا vm.tiktok.com.'),
                                      ('اختر صوت (MP3)',
                                       'الصق حتى 33 رابطًا في الأداة أو الصفحة الرئيسية واترك التنسيق صوت (MP3).'),
                                      ('نزّل ZIP', 'اضغط تنزيل واترك التبويب مفتوحًا حتى يحفظ المتصفح ZIP.')],
                            'sections': [['عدة روابط TikTok، ZIP واحد من MP3',
                                          'افتح محوّل TikTok إلى MP3 أو <a href="/">الصفحة الرئيسية</a>، الصق حتى '
                                          '33 رابطًا، واختر صوت (MP3). يُحفظ الصوت بمعدل 192 kbps. تُتخطى عروض '
                                          'الصور في هذا الوضع؛ استخدم «تلقائي» في <a '
                                          'href="/tiktok-photo-downloader/">منزّل صور TikTok</a>.',
                                          'صفحة TikTok فقط تجبرك على تكرار كل عنوان. هنا المهمة قائمة، وصف فاشل لا '
                                          'يوقف البقية. Stories على TikTok غير مدعومة لأن الموقع لا يدخل الحساب.'],
                                         ['خلط الشبكات والحدود',
                                          'يمكنك إضافة YouTube أو Instagram أو شبكات أخرى إلى ZIP MP3 نفسه. في '
                                          'الصفحة المجانية: 33 رابطًا ونحو 10 دقائق لكل فيديو. تعطي Premium (28 $ '
                                          'شهريًا أو 120 $ سنويًا) 100 رابط ونحو 60 دقيقة و500 رابط في الشهر '
                                          'الميلادي للحساب المسجّل الدخول.',
                                          'انظر <a href="/tiktok-downloader/">فيديو TikTok</a> و<a '
                                          'href="/mp3-downloader/">منزّل MP3</a> و<a href="/how-to/tiktok/">دليل '
                                          'TikTok</a>.']],
                            'faq': [('هل هذه صفحة لـ TikTok فقط؟',
                                     'لا. TikTok واحدة من اثنتي عشرة شبكة، ويمكن خلطها في مهمة MP3 واحدة.'),
                                    ('جودة MP3؟', '192 kbps من مسار الفيديو المفتوح.'),
                                    ('هل يمكن خلط روابط YouTube؟',
                                     'نعم. الصق الاثنين واختر صوت (MP3)؛ تحصل على ZIP واحد.'),
                                    ('عرض الصور؟',
                                     'وضع MP3 يتجاوز الصور الثابتة. استخدم «تلقائي» في صفحة صور TikTok.')]},
        '/vimeo-to-mp3/': {'title': 'Vimeo إلى MP3: صوت عدة فيديوهات دفعة',
                           'desc': 'حوّل فيديوهات Vimeo المفتوحة إلى MP3 بمعدل 192 kbps. الصق حتى 33 رابطًا واحفظ '
                                   'الصوت في ZIP.',
                           'h1': 'Vimeo إلى MP3 لـ<span class="m">قائمة الفيديوهات المفتوحة</span>',
                           'lead': 'الصق روابط Vimeo مفتوحة، اختر صوت (MP3)، واحفظ الصوت بمعدل 192 kbps في ZIP. '
                                   'تُتخطى الفيديوهات الخاصة أو المحمية بكلمة مرور. يمكن أن يشترك YouTube في '
                                   'القائمة.',
                           'crumb': 'Vimeo إلى MP3',
                           'tool': True,
                           'howto': [('انسخ كل رابط Vimeo مفتوح', 'افتح الفيديو العام وانسخ عنوان vimeo.com.'),
                                     ('اختر صوت (MP3)', 'الصق حتى 33 رابطًا واترك MP3. يمكن إضافة شبكات أخرى.'),
                                     ('نزّل ZIP', 'اضغط تنزيل. يصبح كل فيديو مفتوح ملف MP3 بمعدل 192 kbps.')],
                           'sections': [['الصوت فقط من فيديوهات Vimeo المفتوحة',
                                         'تستخرج هذه الصفحة المسار الصوتي لفيديوهات Vimeo المفتوحة وتحفظه كملف MP3 '
                                         'بمعدل 192 kbps. لا تصدّر إطارًا. إن احتجت الصورة فاستخدم «تلقائي» أو '
                                         'فيديو (MP4) في <a href="/vimeo-downloader/">منزّل Vimeo</a>.',
                                         'هذا الحقل هو الأداة الجماعية نفسها. يمكنك خلط Vimeo مع YouTube أو شبكات '
                                         'أخرى في مهمة MP3، حتى 33 في الصفحة المجانية. الموقع لا يدخل Vimeo.'],
                                        ['الحدود والأخطاء',
                                         'الفيديو الأطول من خطتك (نحو 10 دقائق مجانًا، ونحو 60 مع Premium) يُرفض '
                                         'في ذلك الصف فقط. إذا طلب Vimeo تسجيل دخول أو كلمة مرور يظهر السبب في '
                                         'الصف؛ وتستمر بقية المهمة. احفظ ZIP؛ تُحذف نسخ الخادم بعد نحو ساعة.',
                                         'انظر <a href="/vimeo-downloader/">فيديو Vimeo</a> و<a '
                                         'href="/mp3-downloader/">منزّل MP3</a> و<a '
                                         'href="/how-to/vimeo/">الدليل</a>.']],
                           'faq': [('جودة MP3؟', '192 kbps من المسار المفتوح.'),
                                   ('فيديو خاص أو بكلمة مرور؟',
                                    'لا. لا يوجد وضع للفيديو الخاص ولا تسجيل دخول إلى Vimeo.'),
                                   ('تصدير إطار؟',
                                    'لا. تحفظ هذه الصفحة الصوت فقط كملف MP3. استخدم «تلقائي» أو MP4 إن احتجت '
                                    'الفيديو.'),
                                   ('YouTube في ZIP MP3 نفسه؟', 'نعم. الصق الاثنين واختر صوت (MP3).')]},
        '/instagram-to-mp3/': {'title': 'Instagram إلى MP3: صوت Reels والفيديو',
                               'desc': 'احفظ صوت Reels وفيديوهات Instagram المفتوحة كملف MP3 بمعدل 192 kbps. الصق '
                                       'حتى 33 رابطًا ونزّل ZIP.',
                               'h1': 'Instagram إلى MP3 لـ<span class="m">Reels والفيديو المفتوح</span>',
                               'lead': 'الصق Reels أو منشورات فيديو مفتوحة، اختر صوت (MP3)، واحفظ الصوت بمعدل 192 '
                                       'kbps في ZIP. تُتخطى الصور في هذا الوضع. الموقع لا يسجّل الدخول، لذلك لا '
                                       'تُحوَّل Stories وHighlights.',
                               'crumb': 'Instagram إلى MP3',
                               'tool': True,
                               'howto': [('انسخ كل Reel أو فيديو مفتوح',
                                          'في التطبيق اضغط أيقونة الطائرة أو النقاط الثلاث ثم انسخ الرابط.'),
                                         ('اختر صوت (MP3)', 'الصق حتى 33 رابطًا واترك MP3. ستُتخطى الصور.'),
                                         ('نزّل ZIP', 'اضغط تنزيل. يصبح كل فيديو مفتوح ملف MP3 بمعدل 192 kbps.')],
                               'sections': [['صوت Reels ومنشورات الفيديو المفتوحة',
                                             'يستخرج صوت (MP3) مسار Reel أو الفيديو المفتوح ويحفظه بمعدل 192 kbps. '
                                             'تُتخطى الصور وشرائح الـ carousel الثابتة. إذا ضمّت القائمة صورًا '
                                             'فاستخدم «تلقائي» في <a href="/instagram-downloader/">منزّل '
                                             'Instagram</a> أو صفحة <a '
                                             'href="/instagram-photo-downloader/">الصور</a>.',
                                             'يمكنك خلط Reels مع YouTube أو TikTok في مهمة MP3 نفسها، حتى 33 في '
                                             'الصفحة المجانية. لا تُحوَّل Stories وHighlights والحسابات الخاصة.'],
                                            ['الحدود والأخطاء',
                                             'إذا حدّ Instagram الطلبات يظهر السبب في الصف؛ انتظر دقائق ثم أعد فقط '
                                             'الروابط الفاشلة. يُرفض الفيديو الأطول من خطتك في ذلك الصف. وتستمر '
                                             'بقية المهمة. احفظ ZIP؛ تُحذف نسخ الخادم بعد نحو ساعة.',
                                             'انظر <a href="/instagram-reels-downloader/">Reels</a> و<a '
                                             'href="/mp3-downloader/">منزّل MP3</a> و<a '
                                             'href="/how-to/instagram/">الدليل</a>.']],
                               'faq': [('جودة MP3؟', '192 kbps من مسار Reel أو الفيديو المفتوح.'),
                                       ('Stories أو Highlights؟', 'لا. الموقع لا يدخل Instagram.'),
                                       ('صور أو carousel؟',
                                        'وضع MP3 يتجاوز الصور الثابتة. استخدم «تلقائي» لحفظ الشرائح.'),
                                       ('YouTube في ZIP نفسه؟', 'نعم. الصق الاثنين واختر صوت (MP3).')]},
        '/facebook-to-mp3/': {'title': 'Facebook إلى MP3: صوت فيديوهات عامة',
                              'desc': 'احفظ صوت فيديوهات Facebook المفتوحة كملف MP3 بمعدل 192 kbps. الصق حتى 33 '
                                      'رابطًا ونزّل ZIP. بلا تسجيل دخول.',
                              'h1': 'Facebook إلى MP3 لـ<span class="m">الفيديوهات العامة</span>',
                              'lead': 'الصق فيديوهات Facebook مفتوحة، اختر صوت (MP3)، واحفظ الصوت بمعدل 192 kbps '
                                      'في ZIP. الموقع لا يسجّل الدخول، لذلك تُتخطى فيديوهات الأصدقاء فقط أو '
                                      'المجموعات المغلقة. يمكن أن يشترك YouTube في القائمة.',
                              'crumb': 'Facebook إلى MP3',
                              'tool': True,
                              'howto': [('انسخ كل فيديو مفتوح',
                                         'استخدم مشاركة على فيديو يفتحه أي شخص، ثم انسخ الرابط (facebook.com أو '
                                         'fb.watch).'),
                                        ('اختر صوت (MP3)', 'الصق حتى 33 رابطًا، ويمكن خلط شبكات أخرى، واترك MP3.'),
                                        ('نزّل ZIP', 'يصبح كل فيديو مفتوح ملف MP3 بمعدل 192 kbps في أرشيف واحد.')],
                              'sections': [['صوت فيديوهات Facebook المفتوحة',
                                            'يستخرج صوت (MP3) مسار فيديو Facebook المفتوح ويحفظه بمعدل 192 kbps. '
                                            'تُتخطى منشورات الصور؛ استخدم «تلقائي» في <a '
                                            'href="/facebook-photo-downloader/">منزّل صور Facebook</a>.',
                                            'هذا الحقل هو الأداة نفسها في <a href="/facebook-downloader/">منزّل '
                                            'Facebook</a>. يمكنك خلط فيديو Facebook مع YouTube في مهمة MP3، حتى 33 '
                                            'في الصفحة المجانية. لا تُحفظ منشورات الأصدقاء فقط والمجموعات المغلقة '
                                            'وما يظهر بعد تسجيل الدخول.'],
                                           ['الحدود والأخطاء',
                                            'كثيرًا ما يرفض Facebook زيارات عناوين مراكز البيانات. حينها يظهر '
                                            'السبب في الصف، ويدخل العنوان إلى failures.txt، وتستمر بقية المهمة. '
                                            'تحد الصفحة المجانية كل فيديو بنحو 10 دقائق. تعطي Premium نحو 60 '
                                            'دقيقة. احفظ ZIP؛ تُحذف نسخ الخادم بعد نحو ساعة.',
                                            'انظر <a href="/facebook-downloader/">فيديو Facebook</a> و<a '
                                            'href="/mp3-downloader/">منزّل MP3</a> و<a '
                                            'href="/how-to/facebook/">الدليل</a>.']],
                              'faq': [('جودة MP3؟', '192 kbps من المسار الصوتي المفتوح.'),
                                      ('فيديو Facebook خاص؟',
                                       'لا. لا يوجد وضع للفيديو الخاص ولا تسجيل دخول إلى Facebook.'),
                                      ('منشورات صور؟',
                                       'وضع MP3 يتجاوز الصور. استخدم «تلقائي» في صفحة صور Facebook.'),
                                      ('Facebook وYouTube في ZIP MP3 واحد؟',
                                       'نعم. الصق الاثنين واختر صوت (MP3).')]},
        '/facebook-photo-downloader/': {'title': 'منزّل صور Facebook: صور عامة',
                                        'desc': 'نزّل منشورات صور Facebook المفتوحة دفعة. الصق حتى 33 رابطًا واحفظ '
                                                'الصور في ZIP، بلا تسجيل دخول.',
                                        'h1': 'منزّل صور Facebook لـ<span class="m">الصور العامة</span>',
                                        'lead': 'الصق منشورات صور Facebook مفتوحة واحفظ الصور في ZIP، حتى 33 '
                                                'رابطًا. يمكن خلطها مع فيديو أو شبكات أخرى. الموقع لا يدخل الحساب.',
                                        'crumb': 'صور Facebook',
                                        'tool': True,
                                        'howto': [('انسخ كل منشور صور مفتوح',
                                                   'افتح صورة عامة وانسخ الرابط (مشاركة ثم نسخ الرابط، أو عنوان '
                                                   'facebook.com).'),
                                                  ('أضف حتى 33 رابطًا',
                                                   'الصقها في الأداة أو الصفحة الرئيسية. يمكن إضافة شبكات أخرى. '
                                                   'اترك «تلقائي».'),
                                                  ('نزّل ZIP', 'اضغط تنزيل. تصبح كل صورة مفتوحة صورة في ZIP.')],
                                        'sections': [['منشورات صور مفتوحة، ZIP واحد',
                                                      'تحفظ هذه الصفحة منشورات صور Facebook المفتوحة كصور. اترك '
                                                      '«تلقائي» لتبقى الصور صورًا. إذا كان الرابط لفيديو يبقيه '
                                                      '«تلقائي» كملف MP4؛ يتجاوز صوت (MP3) الصور فلا تختره لمهمة '
                                                      'صور.',
                                                      'هذا الحقل هو الأداة الجماعية نفسها في <a '
                                                      'href="/facebook-downloader/">منزّل Facebook</a>. يمكنك خلط '
                                                      'صور Facebook مع Instagram أو Flickr أو شبكات أخرى، حتى 33 '
                                                      'في الصفحة المجانية.'],
                                                     ['كيف تنسخ الرابط',
                                                      'افتح المنشور العام وانسخ العنوان. في التطبيق استخدم مشاركة '
                                                      'ثم نسخ الرابط. تحقق من الرابط في نافذة خاصة: إذا طلب '
                                                      'Facebook تسجيل الدخول فلن تفتحه هذه الصفحة أيضًا. تُتخطى '
                                                      'منشورات الأصدقاء فقط أو المجموعات المغلقة.'],
                                                     ['ما لا تفعله هذه الصفحة',
                                                      'الموقع لا يدخل Facebook. لا يفتح ألبومات كاملة ولا يزحف إلى '
                                                      'الملف الشخصي من رابط واحد: انسخ كل منشور تحتاجه. لا يعطي '
                                                      'نسختي SD وHD لفيديو واحد؛ من فيديو مفتوح يُحفظ ملف واحد '
                                                      'أفضل، بدقة HD إن وُجدت.',
                                                      'انظر <a href="/facebook-downloader/">فيديو Facebook</a> و<a '
                                                      'href="/facebook-to-mp3/">Facebook إلى MP3</a> و<a '
                                                      'href="/how-to/facebook/">الدليل</a>.']],
                                        'faq': [('هل أحتاج حساب Facebook؟',
                                                 'لا. تُحفظ فقط الصور التي تُفتح بلا تسجيل دخول.'),
                                                ('الألبوم كله برابط واحد؟',
                                                 'لا. أضف رابط كل منشور مفتوح، حتى 33 في الصفحة المجانية.'),
                                                ('فيديو أو Instagram في ZIP نفسه؟',
                                                 'نعم. اترك «تلقائي» لتبقى الصور صورًا والفيديو MP4.'),
                                                ('لماذا تُخطّي صورة؟',
                                                 'قد تكون للأصدقاء فقط أو في مجموعة مغلقة أو تتطلب تسجيل الدخول. '
                                                 'اقرأ ذلك الصف وfailures.txt.')]},
        '/reddit-image-downloader/': {'title': 'منزّل صور Reddit والمعارض',
                                      'desc': 'نزّل صور Reddit المفتوحة وشرائح المعارض دفعة. الصق حتى 33 رابط '
                                              'منشور واحفظ الصور في ZIP.',
                                      'h1': 'منزّل صور Reddit لـ<span class="m">المنشورات والمعارض</span>',
                                      'lead': 'احفظ صور Reddit المفتوحة وكل عنصر في المعرض في ZIP واحد، حتى 33 '
                                              'رابطًا، بلا تسجيل دخول. المنشور النصي لا ملف فيه. يمكن أن يشترك '
                                              'YouTube أو Imgur في القائمة.',
                                      'crumb': 'صور Reddit',
                                      'tool': True,
                                      'howto': [('انسخ كل منشور مفتوح', 'افتح المنشور وانسخ عنوان reddit.com.'),
                                                ('الصق حتى 33 رابطًا',
                                                 'يمكن خلط المعارض والصور المفردة وشبكات أخرى. اترك «تلقائي».'),
                                                ('نزّل ZIP', 'تصبح كل صورة مفتوحة وكل شريحة معرض ملفًا منفصلًا.')],
                                      'sections': [['صور ومعارض لا منشورات نصية',
                                                    'تحفظ هذه الصفحة صور منشورات Reddit المفتوحة. يصبح المعرض، مع '
                                                    '«تلقائي»، ملفًا لكل عنصر بالترتيب. المنشور النصي لا ملف فيه؛ '
                                                    'يدخل ذلك الصف failures.txt وتكتمل البقية.',
                                                    'هذا الحقل هو الأداة نفسها في <a '
                                                    'href="/reddit-downloader/">منزّل Reddit</a>. يمكنك خلط صور '
                                                    'Reddit مع Imgur أو Flickr أو YouTube، حتى 33 في الصفحة '
                                                    'المجانية.'],
                                                   ['ما لا تفعله هذه الصفحة',
                                                    'الموقع لا يدخل Reddit. لا يمرّ على المجتمع كله ولا يحفظ '
                                                    'التعليقات. إذا كان المنشور خاصًا أو محذوفًا أو طلب Reddit '
                                                    'تسجيل الدخول يظهر السبب في الصف.',
                                                    'انظر <a href="/reddit-downloader/">فيديو Reddit</a> و<a '
                                                    'href="/how-to/reddit/">الدليل</a> و<a '
                                                    'href="/troubleshooting/">الأخطاء</a>.']],
                                      'faq': [('هل أحتاج حساب Reddit؟',
                                               'لا. تُحفظ فقط المنشورات التي تُفتح بلا تسجيل دخول.'),
                                              ('المعرض؟',
                                               'تصبح كل صورة أو فيديو في المعرض المفتوح ملفًا منفصلًا، بالترتيب.'),
                                              ('إن كان المنشور نصًا فقط؟',
                                               'لا شيء يُحفظ. يدخل ذلك الصف failures.txt؛ وتكتمل البقية.'),
                                              ('Imgur أو YouTube؟',
                                               'نعم. اترك «تلقائي» ليُحفظ كل نوع ملف بشكل صحيح في ZIP واحد.')]},
        '/pinterest-video-downloader/': {'title': 'منزّل فيديو Pinterest: دبابيس مفتوحة',
                                         'desc': 'نزّل دبابيس فيديو Pinterest المفتوحة دفعة. الصق حتى 33 رابط دبوس '
                                                 'واحفظ الفيديو كملف MP4 في ZIP.',
                                         'h1': 'منزّل فيديو Pinterest لـ<span class="m">دبابيس الفيديو '
                                               'المفتوحة</span>',
                                         'lead': 'الصق دبابيس فيديو Pinterest مفتوحة واحفظها كملف MP4 في ZIP، حتى '
                                                 '33 رابطًا. رابط اللوحة أو الملف الشخصي لا يجلب كل الدبابيس. يمكن '
                                                 'إضافة YouTube أو شبكات أخرى.',
                                         'crumb': 'فيديو Pinterest',
                                         'tool': True,
                                         'howto': [('انسخ رابط كل دبوس فيديو',
                                                    'افتح الدبوس العام وانسخ عنوانه، لا اللوحة أو الملف الشخصي.'),
                                                   ('أضف حتى 33 رابطًا',
                                                    'الصقها في الأداة. يمكن إضافة شبكات أخرى. اترك «تلقائي» أو '
                                                    'فيديو (MP4).'),
                                                   ('نزّل ZIP', 'يصبح كل دبوس فيديو مفتوح ملف MP4 في ZIP واحد.')],
                                         'sections': [['دبابيس فيديو لا اللوحة كلها',
                                                       'تحفظ هذه الصفحة دبابيس الفيديو المفتوحة كملف MP4. اترك '
                                                       '«تلقائي» أو اختر فيديو (MP4). إذا اخترت صوت (MP3) يُحفظ '
                                                       'الصوت فقط بمعدل 192 kbps. لا زحف إلى اللوحات أو الملفات '
                                                       'الشخصية أو البحث: انسخ كل دبوس تحتاجه، حتى 33 في الصفحة '
                                                       'المجانية.',
                                                       'هذا الحقل هو الأداة نفسها في <a '
                                                       'href="/pinterest-downloader/">منزّل Pinterest</a>. يمكنك '
                                                       'خلط دبابيس الفيديو مع دبابيس الصور أو Flickr أو YouTube في '
                                                       'ZIP واحد.'],
                                                      ['ما لا تفعله هذه الصفحة',
                                                       'الموقع لا يدخل Pinterest. إذا طلب Pinterest تسجيل الدخول '
                                                       'لإظهار الدبوس فلن تفتحه هذه الصفحة أيضًا. «مفتوح» ليس إذن '
                                                       'إعادة نشر. نزّل فقط ما يحق لك حفظه.',
                                                       'انظر <a href="/pinterest-downloader/">منزّل Pinterest</a> '
                                                       'و<a href="/how-to/pinterest/">الدليل</a> و<a '
                                                       'href="/terms/">الشروط</a>.']],
                                         'faq': [('اللوحة كلها برابط واحد؟',
                                                  'لا. أضف رابط كل دبوس مفتوح، حتى 33 في الصفحة المجانية.'),
                                                 ('دبابيس صور أيضًا؟',
                                                  'نعم إذا تركت «تلقائي». تركز هذه الصفحة على دبابيس الفيديو؛ '
                                                  'تُحفظ الصور كصور.'),
                                                 ('الصوت فقط؟', 'نعم. اختر صوت (MP3)؛ يُحفظ الصوت بمعدل 192 kbps.'),
                                                 ('لماذا تُخطّي دبوس؟',
                                                  'قد يكون خاصًا أو محذوفًا أو كان الرابط للوحة. اقرأ ذلك الصف '
                                                  'وfailures.txt.')]},
        '/twitter-photo-downloader/': {'title': 'صور X (Twitter): من منشورات عامة',
                                       'desc': 'نزّل الصور من منشورات X (Twitter) المفتوحة دفعة. الصق حتى 33 '
                                               'رابطًا واحفظ الصور في ZIP.',
                                       'h1': 'منزّل صور X لـ<span class="m">المنشورات العامة</span>',
                                       'lead': 'احفظ صور منشورات X (Twitter) المفتوحة في ZIP، حتى 33 رابطًا. إذا '
                                               'احتوى المنشور عدة صور تصبح كل واحدة ملفًا منفصلًا. يعمل x.com '
                                               'وtwitter.com. الموقع لا يدخل الحساب.',
                                       'crumb': 'صور X',
                                       'tool': True,
                                       'howto': [('انسخ كل منشور مفتوح',
                                                  'في التطبيق اختر مشاركة ثم انسخ الرابط، أو انسخ عنوان x.com أو '
                                                  'twitter.com.'),
                                                 ('الصق حتى 33 رابطًا',
                                                  'يمكن خلط صور وفيديو وشبكات أخرى. اترك «تلقائي».'),
                                                 ('نزّل ZIP', 'تصبح كل صورة مفتوحة ملفًا منفصلًا في ZIP واحد.')],
                                       'sections': [['صور من منشورات مفتوحة',
                                                     'تحفظ هذه الصفحة صور منشورات X المفتوحة. إذا احتوى المنشور '
                                                     'عدة صور فمع «تلقائي» تصبح كل صورة ملفًا، بالترتيب. يصبح '
                                                     'فيديو المنشور نفسه MP4. يتجاوز صوت (MP3) الصور الثابتة.',
                                                     'هذا الحقل هو الأداة نفسها في <a '
                                                     'href="/twitter-downloader/">منزّل X</a>. يعمل x.com '
                                                     'وtwitter.com. يمكنك خلط منشورات X مع Instagram أو Reddit، '
                                                     'حتى 33 في الصفحة المجانية. لا زحف إلى السلسلة أو الملف '
                                                     'الشخصي كله: انسخ كل منشور تحتاجه.'],
                                                    ['ما لا تفعله هذه الصفحة',
                                                     'الموقع لا يدخل الحساب. لا يفتح الملفات الشخصية المحمية. لا '
                                                     'يجلب الملف الشخصي كله أو السلسلة كلها من رابط واحد. إذا لم '
                                                     'يفتح المتصفح المنشور بلا حساب فلن تفتحه هذه الأداة أيضًا.',
                                                     'انظر <a href="/twitter-downloader/">فيديو X</a> و<a '
                                                     'href="/how-to/x/">الدليل</a> و<a '
                                                     'href="/troubleshooting/">الأخطاء</a>.']],
                                       'faq': [('هل يعمل x.com وtwitter.com؟',
                                                'نعم. كلاهما يشير إلى المنشور المفتوح نفسه ويُقبلان.'),
                                               ('عدة صور في منشور؟', 'تصبح كل صورة مفتوحة ملفًا منفصلًا في ZIP.'),
                                               ('من حساب محمي؟',
                                                'لا. الموقع لا يسجّل الدخول، لذلك تُحفظ فقط المنشورات التي تُفتح '
                                                'بلا حساب.'),
                                               ('Instagram أو Reddit؟',
                                                'نعم. اترك «تلقائي» لتبقى الصور صورًا في ZIP واحد.')]},
        '/tiktok-photo-downloader/': {'title': 'منزّل صور TikTok: عروض شرائح مفتوحة',
                                      'desc': 'نزّل عروض صور TikTok المفتوحة دفعة. الصق حتى 33 رابطًا واحفظ كل '
                                              'صورة في ZIP.',
                                      'h1': 'منزّل صور TikTok لـ<span class="m">عروض الشرائح المفتوحة</span>',
                                      'lead': 'احفظ كل صورة في منشور صور TikTok مفتوح. الصق حتى 33 رابطًا واحصل '
                                              'على الشرائح في ZIP، وحدها أو مع فيديو.',
                                      'crumb': 'صور TikTok',
                                      'tool': True,
                                      'howto': [('انسخ كل منشور صور',
                                                 'اختر مشاركة ثم انسخ الرابط. يعمل أيضًا vm.tiktok.com.'),
                                                ('الصق حتى 33 رابطًا',
                                                 'يمكن أن تشترك منشورات الصور مع فيديو TikTok العادي أو شبكات أخرى '
                                                 'في المهمة نفسها.'),
                                                ('نزّل ZIP', 'اترك «تلقائي» لتصبح كل شريحة مفتوحة صورة.')],
                                      'sections': [['منشورات صور، شريحة فشريحة',
                                                    'بعض منشورات TikTok المفتوحة عروض صور لا فيديو. تنشئ هذه '
                                                    'الصفحة ملفًا لكل صورة، حسب ترتيب العرض، عندما يظهر TikTok '
                                                    'المنشور بلا تسجيل دخول. اترك «تلقائي». يتجاوز صوت (MP3) الصور '
                                                    'الثابتة، لذلك ليس هذا التنسيق المناسب لمنشور الصور.',
                                                    'هذا الحقل هو الأداة الجماعية نفسها في <a '
                                                    'href="/tiktok-downloader/">منزّل TikTok</a>. يمكنك خلط '
                                                    'منشورات الصور مع فيديو TikTok العادي أو مع Instagram '
                                                    'وYouTube، حتى 33 في الصفحة المجانية. تعمل الروابط المختصرة '
                                                    'vm.tiktok.com كالعناوين الكاملة.'],
                                                   ['ما لا تفعله هذه الصفحة',
                                                    'الموقع لا يدخل TikTok. تُتخطى المنشورات الخاصة والمحذوفة. لا '
                                                    'تنزّل الملف الشخصي كله. إذا أخفى TikTok العرض حتى تسجيل '
                                                    'الدخول يظهر السبب في الصف ويدخل failures.txt؛ وتكتمل البقية.',
                                                    'انظر <a href="/tiktok-downloader/">فيديو TikTok</a> و<a '
                                                    'href="/tiktok-to-mp3/">TikTok إلى MP3</a> و<a '
                                                    'href="/how-to/tiktok/">الدليل</a>.']],
                                      'faq': [('هل تُحفظ الشرائح منفصلة؟',
                                               'نعم. تصبح كل شريحة مفتوحة ملفًا منفصلًا، بالترتيب.'),
                                              ('خلط منشورات صور مع فيديو TikTok؟',
                                               'نعم. اترك «تلقائي» لتبقى الصور صورًا والفيديو MP4.'),
                                              ('vm.tiktok.com؟', 'نعم. يُقبل الرابط المختصر والكامل.'),
                                              ('MP3 لمنشور صور؟',
                                               'لا. يتجاوز وضع MP3 الصور الثابتة. استخدم «تلقائي» لعروض الصور.')]}},
 'ja': {'/instagram-reels-downloader/': {'title': 'Instagram Reelsダウンローダー：縦型動画を一括保存',
                                         'desc': '公開のInstagram '
                                                 'Reelsを、最大33件まとめてZIPに。縦型のまま720pまで（短い辺が上限）。Storiesは非対応。他のサイトのショートも同じリストに入れられます。',
                                         'h1': 'Instagram Reelsを<span class="m">一度に複数保存</span>',
                                         'lead': '公開Reelsのリンクを貼り、縦型のMP4としてZIPに保存します。無料の上限は短い辺で、720×1280のままです。Storiesとハイライトは非対応です。上の同じツールです。',
                                         'crumb': 'Instagram Reels',
                                         'tool': True,
                                         'howto': [('公開Reelのリンクをコピーする', '共有から、誰でも開けるアドレスを取ります。'),
                                                   ('リストを作る', '最大33件。YouTube ShortsやTikTokも入れられます。'),
                                                   ('ZIPを保存する', '自動または動画（MP4）を選び、「ダウンロード」を押します。')],
                                         'sections': [['Reelsだけで、Storiesではない',
                                                       '公開の短い縦型動画が対象です。Storiesとハイライト、非公開アカウントはスキップされます。このサイトはInstagramにログインしません。'],
                                                      ['縦型の画質と他のショート',
                                                       '無料は720pまで、上限は短い辺です。Premiumは元にあれば1080pまでです。長さは無料約10分、Premium約60分ですが、Reelsは通常それより短いです。同じZIPにTikTokやShortsを入れられます。音だけなら音声（MP3）、192 '
                                                       'kbpsです。']],
                                         'faq': [('Storiesも保存できますか？', 'いいえ。ログインしないため、Storiesとハイライトは対象外です。'),
                                                 ('縦のままですか？', 'はい。短い辺が上限で、720×1280の形を保ちます。'),
                                                 ('他のサイトの短い動画も？', 'はい。同じリスト、1つのZIPです。'),
                                                 ('MP3は？', '音声（MP3）を選ぶと、192 kbpsの音だけになります。')]},
        '/instagram-photo-downloader/': {'title': 'Instagram写真ダウンローダー：公開写真を一括保存',
                                         'desc': '公開のInstagram写真とカルーセルを、最大33件まとめてZIPに。Storiesは非対応。FlickrやPinterestの写真も同じリストに入れられます。',
                                         'h1': 'Instagramの写真を<span class="m">一度に複数保存</span>',
                                         'lead': '公開写真とカルーセルのリンクを貼り、画像ファイルとしてZIPに保存します。Storiesとハイライトは対象外です。上の同じツールです。',
                                         'crumb': 'Instagramの写真',
                                         'tool': True,
                                         'howto': [('公開写真のリンクをコピーする', '投稿の共有から、ログインなしで開くアドレスを取ります。'),
                                                   ('リストを作る', '最大33件。「自動（動画または写真）」のままにします。'),
                                                   ('ZIPを保存する', '「ダウンロード」を押します。カルーセルの各公開スライスは別の画像になります。')],
                                         'sections': [['写真とスライスだけで、Storiesではない',
                                                       '公開の写真投稿とカルーセルが対象です。Stories、ハイライト、非公開はスキップされます。音声（MP3）は静止画をスキップするので、このリストでは使わないでください。'],
                                                      ['他のサイトの写真と同じZIP',
                                                       'Flickr、Pinterest、Redditの公開画像も同じ作業に入れられます。1件ずつのInstagram写真ツールでは、この混ぜ方はできません。権利があるものだけ保存してください。']],
                                         'faq': [('Storiesは？', '非対応です。'),
                                                 ('カルーセルは？', '「自動」なら、公開スライスごとに、元の順で別ファイルです。'),
                                                 ('MP3は？', '写真はスキップされます。「自動」のままにしてください。'),
                                                 ('他のサイトの写真も？', 'はい。ZIPは1つです。')]},
        '/instagram-carousel-downloader/': {'title': 'Instagramカルーセルダウンローダー：スライスごとに保存',
                                            'desc': '公開のInstagramカルーセルを、スライスごとにファイルへ。最大33件の投稿を1つのZIPに。非公開のカルーセルとStoriesは対象外です。',
                                            'h1': 'Instagramのカルーセルを<span class="m">スライスごとに保存</span>',
                                            'lead': '公開カルーセルのリンクを貼ると、「自動」は各公開スライスを、元の順で別ファイルにします。動画と写真が混ざっていても構いません。上の同じツールです。',
                                            'crumb': 'Instagramカルーセル',
                                            'tool': True,
                                            'howto': [('カルーセル投稿のリンクをコピーする', '公開されている複数枚の投稿のアドレスを取ります。'),
                                                      ('リストを作る', '最大33件の投稿。「自動」のままにします。'),
                                                      ('ZIPを保存する', '「ダウンロード」を押します。各公開スライスが別ファイルになります。')],
                                            'sections': [['スライスごとに、投稿の順のまま',
                                                          '1つのカルーセルから、開けるスライスの数だけファイルができます。非公開のカルーセルや、途中でログインが必要なものはスキップされます。Storiesは対象外です。'],
                                                         ['形式と他のサイト',
                                                          '写真スライスは画像、動画スライスはMP4です。音声（MP3）は静止画をスキップするので、カルーセルでは自動のままにしてください。RedditのギャラリーやImgurのアルバムも、同じZIPでスライスごとに保存できます。']],
                                            'faq': [('順番は保たれますか？', 'はい。公開スライスは、投稿と同じ順です。'),
                                                    ('非公開のカルーセルは？', 'スキップされます。このサイトはログインしません。'),
                                                    ('MP3は？', '静止画が飛ぶので、「自動」を使ってください。'),
                                                    ('Redditのギャラリーも？', 'はい。同じリストに入れられます。')]},
        '/youtube-shorts-downloader/': {'title': 'YouTube Shortsダウンローダー：縦型を一括保存',
                                        'desc': '公開のYouTube '
                                                'Shortsを、最大33件まとめてZIPに。縦型のまま720pまで（720×1280、短い辺が上限）。長い動画やTikTokも同じリストに入れられます。',
                                        'h1': 'YouTube Shortsを<span class="m">一度に複数保存</span>',
                                        'lead': '公開Shortsのリンクを貼り、縦型のMP4としてZIPに保存します。無料の上限は短い辺で、720×1280のままです。長いYouTube動画や他のサイトのショートも同じリストに入れられます。上の同じツールです。',
                                        'crumb': 'YouTube Shorts',
                                        'tool': True,
                                        'howto': [('Shortsのリンクをコピーする', 'youtube.com/shortsまたは共有のアドレスを取ります。'),
                                                  ('リストを作る', '最大33件。通常のYouTube動画やTikTokも入れられます。'),
                                                  ('ZIPを保存する', '自動またはMP4を選び、「ダウンロード」を押します。')],
                                        'sections': [['縦型のまま、再生リストはたどらない',
                                                      '公開のShortsが対象です。Googleログインが必要な年齢制限はスキップされます。チャンネルや再生リストのリンクでは、Shorts全体は取りません。必要な各本を貼ってください。'],
                                                     ['画質と他の短い動画',
                                                      '無料は720pまで、上限は短い辺（720×1280）です。Premiumは元にあれば1080pまでです。同じZIPに通常の横動画、TikTok、Reelsを入れられます。音だけなら音声（MP3）、192 '
                                                      'kbpsです。']],
                                        'faq': [('横に回転しますか？', 'いいえ。縦のままです。上限は短い辺です。'),
                                                ('長い動画も同じZIPに？', 'はい。同じリストに入れてください。'),
                                                ('年齢制限は？', 'Googleログインが必要なものはスキップされます。'),
                                                ('チャンネルのShorts全部は？', 'いいえ。各Shortsのリンクを貼ってください。')]},
        '/youtube-video-downloader/': {'title': 'YouTube動画ダウンローダー：通常の動画を一括保存',
                                       'desc': '公開の通常YouTube動画を、最大33件まとめてZIPに。再生リスト全体はたどりません。MP4は最大720p、またはMP3。Shortsも同じリストに入れられます。',
                                       'h1': 'YouTubeの通常動画を<span class="m">一度に複数保存</span>',
                                       'lead': 'watchやyoutu.beの公開動画をリストにして、MP4またはMP3をZIPで保存します。再生リストやチャンネル全体はたどりません。Shortsも同じ作業に入れられます。上の同じツールです。',
                                       'crumb': 'YouTube動画',
                                       'tool': True,
                                       'howto': [('各動画のリンクをコピーする', 'watchまたはyoutu.beの、公開されているアドレスを取ります。'),
                                                 ('リストを作る', '最大33件。再生リストのリンクでは、その1本だけです。'),
                                                 ('形式を選んで保存', '自動またはMP4は映像、音声（MP3）は192 kbpsの音だけです。')],
                                       'sections': [['通常の動画と、再生リストの扱い',
                                                     '公開の横動画が主な対象です。再生リスト内の1本なら、その動画だけが保存されます。メンバー限定、非公開、Googleログインが必要な年齢制限はスキップされます。'],
                                                    ['画質、長さ、音声',
                                                     '無料は720p・約10分、Premiumは元にあれば1080p・約60分です。映像と音声が分かれていれば、1つのMP4にまとめます。同じZIPにShortsやVimeoを入れられます。']],
                                       'faq': [('再生リスト全体は？', 'いいえ。必要な各動画のリンクを貼ってください。'),
                                               ('Shortsも一緒に？', 'はい。Shortsは縦のままです。'),
                                               ('無料の長さは？', '約10分です。それを超えるとその行だけが拒否されます。'),
                                               ('MP3の音質は？', '192 kbpsです。')]},
        '/mp3-downloader/': {'title': 'MP3ダウンローダー：複数の動画から音だけを保存',
                             'desc': 'YouTube、TikTok、Vimeo、Instagram、Facebookなど、公開動画の音を192 '
                                     'kbpsのMP3で、最大33件まとめてZIPに。静止画はスキップされます。',
                             'h1': 'MP3を<span class="m">複数のリンクから一度に</span>',
                             'lead': '公開動画のリンクを貼り、形式で「音声（MP3）」を選ぶと、公開トラックが192 '
                                     'kbpsのMP3としてZIPに入ります。写真やスライドの行はスキップされます。上の同じツールです。',
                             'crumb': 'MP3ダウンローダー',
                             'tool': True,
                             'howto': [('公開動画のリンクをコピーする', '音がある公開投稿のアドレスを取ります。'),
                                       ('音声（MP3）を選ぶ', '形式を「音声（MP3）」にします。写真が混ざるリストでは、動画だけを残すか、自動を使ってください。'),
                                       ('ZIPを保存する', '「ダウンロード」を押します。成功した音のファイルが書庫に入ります。')],
                             'sections': [['192 kbpsの公開トラックだけ',
                                           'このサイトは、元が公開している音を取ります。新しい楽器を足したり、別のビットレートに「上げたり」はしません。192 '
                                           'kbpsです。映像は残りません。'],
                                          ['サイトをまたげることと、静止画',
                                           'YouTube、TikTok、Vimeo、公開のInstagramやFacebook動画など、音がある公開リンクを混ぜられます。静止画、カルーセルの写真、テキストだけのRedditは、この形式ではスキップされます。長さは無料約10分、Premium約60分です。']],
                             'faq': [('音質は上げられますか？', 'いいえ。公開トラックを192 kbpsで保存します。'),
                                     ('写真の行は？', 'MP3ではスキップされます。写真があるときは自動を使ってください。'),
                                     ('どのサイトが使えますか？', '音がある公開動画なら、対応12サイトを混ぜられます。'),
                                     ('映像も残りますか？', 'いいえ。音声（MP3）は音だけです。')]},
        '/youtube-to-mp3/': {'title': 'YouTubeをMP3に：複数の動画から音を保存',
                             'desc': '公開のYouTube動画とShortsの音を、192 '
                                     'kbpsのMP3で最大33件まとめてZIPに。再生リスト全体はたどりません。他のサイトの音も同じリストに入れられます。',
                             'h1': 'YouTubeをMP3に、<span class="m">一度に複数</span>',
                             'lead': '公開のYouTubeリンクを貼り、「音声（MP3）」を選ぶと、公開トラックが192 '
                                     'kbpsでZIPに入ります。再生リスト全体はたどりません。上の同じツールです。',
                             'crumb': 'YouTubeをMP3に',
                             'tool': True,
                             'howto': [('各動画またはShortsのリンクをコピーする', '公開のwatch、youtu.be、Shortsのアドレスを取ります。'),
                                       ('音声（MP3）を選ぶ', '形式を「音声（MP3）」にします。最大33件です。'),
                                       ('ZIPを保存する', '「ダウンロード」を押します。映像は残らず、音のファイルだけです。')],
                             'sections': [['公開トラックだけで、再生リストはたどらない',
                                           'Googleログインが必要な年齢制限、メンバー限定、非公開はスキップされます。再生リストのリンクでは、その1本の音だけです。必要な各本を貼ってください。'],
                                          ['音質、長さ、他のサイト',
                                           '192 '
                                           'kbpsです。無料は約10分、Premiumは約60分です。同じリストにTikTokやVimeoの公開動画を入れ、同じ形式で音だけを保存できます。']],
                             'faq': [('再生リストを1本でMP3に？', 'いいえ。各動画のリンクを貼ってください。'),
                                     ('音質は？', '192 kbpsです。それ以上には上げません。'),
                                     ('Shortsも？', 'はい。公開されていれば、音だけが保存されます。'),
                                     ('他のサイトも同じZIPに？', 'はい。形式を音声（MP3）のままにしてください。')]},
        '/tiktok-to-mp3/': {'title': 'TikTokをMP3に：公開動画の音を一括保存',
                            'desc': '公開のTikTok動画の音を、192 '
                                    'kbpsのMP3で最大33件まとめてZIPに。写真スライドの行はスキップされます。YouTubeの音も同じリストに入れられます。',
                            'h1': 'TikTokをMP3に、<span class="m">一度に複数</span>',
                            'lead': '公開TikTokのリンクを貼り、「音声（MP3）」を選ぶと、公開トラックが192 '
                                    'kbpsでZIPに入ります。スライドの静止画はスキップされます。上の同じツールです。',
                            'crumb': 'TikTokをMP3に',
                            'tool': True,
                            'howto': [('公開動画のリンクをコピーする', '音があるTikTokのアドレスを取ります。vm.tiktok.comでも構いません。'),
                                      ('音声（MP3）を選ぶ', '形式を「音声（MP3）」にします。スライドが多いリストでは自動の方が向きます。'),
                                      ('ZIPを保存する', '「ダウンロード」を押します。音のファイルだけが書庫に入ります。')],
                            'sections': [['動画の音だけで、スライドはスキップ',
                                          '公開動画のトラックが対象です。写真スライドには、この形式では保存する音がないことが多く、その行はスキップされます。非公開やStoriesは対象外です。'],
                                         ['音質と他のサイト',
                                          '192 '
                                          'kbpsです。無料は約10分、Premiumは約60分です。同じZIPにYouTubeやInstagramの公開動画の音を入れられます。透かしの有無は、映像を保存するときだけの話です。']],
                            'faq': [('スライドの音は？', '多くのスライド行はスキップされます。画像も残したいときは自動を使ってください。'),
                                    ('音質は？', '192 kbpsです。'),
                                    ('YouTubeも一緒に？', 'はい。形式は音声（MP3）のままです。'),
                                    ('Storiesは？', '非対応です。')]},
        '/vimeo-to-mp3/': {'title': 'VimeoをMP3に：公開動画の音を一括保存',
                           'desc': '公開のVimeo動画の音を、192 kbpsのMP3で最大33件まとめてZIPに。パスワード付きは対象外。YouTubeの音も同じリストに入れられます。',
                           'h1': 'VimeoをMP3に、<span class="m">一度に複数</span>',
                           'lead': '公開のVimeoリンクを貼り、「音声（MP3）」を選ぶと、公開トラックが192 '
                                   'kbpsでZIPに入ります。パスワード付きや非公開はスキップされます。上の同じツールです。',
                           'crumb': 'VimeoをMP3に',
                           'tool': True,
                           'howto': [('公開のvimeo.comリンクをコピーする', 'ログインなしで再生できる動画のアドレスを取ります。'),
                                     ('音声（MP3）を選ぶ', '形式を「音声（MP3）」にします。最大33件です。'),
                                     ('ZIPを保存する', '「ダウンロード」を押します。映像は残らず、音だけです。')],
                           'sections': [['パスワードなしの公開トラック',
                                         'このサイトはVimeoにログインしません。パスワード付き、非公開、ログイン後だけ見える動画はスキップされます。'],
                                        ['音質、長さ、他のサイト',
                                         '192 '
                                         'kbpsです。無料は約10分、Premiumは約60分です。同じリストにYouTubeやDailymotionの公開動画を入れられます。作者がダウンロードを制限している場合は、その行に理由が出ます。']],
                           'faq': [('パスワード付きは？', 'いいえ。入力欄はありません。'),
                                   ('音質は？', '192 kbpsです。'),
                                   ('YouTubeも一緒に？', 'はい。ZIPは1つです。'),
                                   ('長さの上限は？', '無料は約10分、Premiumは約60分です。')]},
        '/instagram-to-mp3/': {'title': 'InstagramをMP3に：Reelsと動画の音を保存',
                               'desc': '公開のInstagram Reelsや動画の音を、192 '
                                       'kbpsのMP3で最大33件まとめてZIPに。写真の行はスキップ。Storiesは非対応です。',
                               'h1': 'InstagramをMP3に、<span class="m">一度に複数</span>',
                               'lead': '公開のReelsや動画のリンクを貼り、「音声（MP3）」を選ぶと、公開トラックが192 '
                                       'kbpsでZIPに入ります。写真とカルーセルの静止画はスキップされます。Storiesは対象外です。上の同じツールです。',
                               'crumb': 'InstagramをMP3に',
                               'tool': True,
                               'howto': [('公開Reelsまたは動画のリンクをコピーする', '音がある公開投稿のアドレスを取ります。'),
                                         ('音声（MP3）を選ぶ', '形式を「音声（MP3）」にします。写真が多いときは自動の方が向きます。'),
                                         ('ZIPを保存する', '「ダウンロード」を押します。音のファイルだけが残ります。')],
                               'sections': [['動画の音だけで、写真とStoriesは対象外',
                                             '公開Reelsと動画投稿が対象です。写真だけの投稿とカルーセルの静止画はスキップされます。Stories、ハイライト、非公開は、ログインしないため対象外です。'],
                                            ['音質と他のサイト',
                                             '192 kbpsです。長さは無料約10分、Premium約60分です。同じZIPにTikTokやYouTubeの音を入れられます。']],
                               'faq': [('写真の投稿は？', 'MP3ではスキップされます。'),
                                       ('Storiesの音は？', 'いいえ。Storiesとハイライトは非対応です。'),
                                       ('音質は？', '192 kbpsです。'),
                                       ('他のサイトも？', 'はい。形式は音声（MP3）のままです。')]},
        '/facebook-to-mp3/': {'title': 'FacebookをMP3に：公開動画の音を一括保存',
                              'desc': '公開のFacebook動画の音を、192 '
                                      'kbpsのMP3で最大33件まとめてZIPに。非公開やグループ限定は対象外。他のサイトの音も同じリストに入れられます。',
                              'h1': 'FacebookをMP3に、<span class="m">一度に複数</span>',
                              'lead': '公開のFacebook動画リンクを貼り、「音声（MP3）」を選ぶと、公開トラックが192 '
                                      'kbpsでZIPに入ります。友だち限定や閉じたグループはスキップされます。上の同じツールです。',
                              'crumb': 'FacebookをMP3に',
                              'tool': True,
                              'howto': [('公開動画のリンクをコピーする', 'ログインなしで開くfacebook.comまたはfb.watchのアドレスを取ります。'),
                                        ('音声（MP3）を選ぶ', '形式を「音声（MP3）」にします。最大33件です。'),
                                        ('ZIPを保存する', '「ダウンロード」を押します。音のファイルだけです。')],
                              'sections': [['公開動画の音だけ',
                                            '誰でも開ける動画が対象です。写真だけの投稿はスキップされます。Stories、非公開、グループ限定は対象外です。データセンターのアドレスをFacebookが拒むことがあり、理由は行に出ます。'],
                                           ['音質と他のサイト',
                                            '192 '
                                            'kbpsです。無料は約10分、Premiumは約60分です。同じリストにYouTubeやInstagramの公開動画を入れられます。']],
                              'faq': [('非公開の動画は？', 'いいえ。ログインしないため開きません。'),
                                      ('写真の投稿は？', 'MP3ではスキップされます。'),
                                      ('音質は？', '192 kbpsです。'),
                                      ('他のサイトも？', 'はい。ZIPは1つです。')]},
        '/facebook-photo-downloader/': {'title': 'Facebook写真ダウンローダー：公開写真を一括保存',
                                        'desc': '公開のFacebook写真を、最大33件まとめてZIPに。アルバム全体はたどりません。非公開やグループ限定は対象外です。',
                                        'h1': 'Facebookの写真を<span class="m">一度に複数保存</span>',
                                        'lead': '公開の写真投稿のリンクを貼り、画像としてZIPに保存します。アルバムやアルバム全体のリンクでは、中身をたどりません。上の同じツールです。',
                                        'crumb': 'Facebookの写真',
                                        'tool': True,
                                        'howto': [('各公開写真のリンクをコピーする', 'ログインなしで開く投稿のアドレスを取ります。'),
                                                  ('リストを作る', '最大33件。「自動」のままにします。'),
                                                  ('ZIPを保存する', '「ダウンロード」を押します。各公開写真が画像ファイルになります。')],
                                        'sections': [['投稿単位で、アルバム単位ではない',
                                                      '必要な各写真投稿を貼ってください。アルバム1本では全体を取りません。友だち限定、閉じたグループ、Storiesはスキップされます。音声（MP3）は静止画をスキップします。'],
                                                     ['他のサイトの写真',
                                                      'Instagram、Flickr、Imgurの公開画像も同じZIPに入れられます。Facebookがデータセンターを拒むことがあり、失敗した行の理由を読んで、そのリンクだけをやり直してください。']],
                                        'faq': [('アルバム全体は？', 'いいえ。各投稿のリンクを貼ってください。'),
                                                ('アカウントは必要ですか？', 'いいえ。公開写真だけです。'),
                                                ('MP3は？', '写真はスキップされます。「自動」を使ってください。'),
                                                ('他のサイトも？', 'はい。ZIPは1つです。')]},
        '/reddit-image-downloader/': {'title': 'Reddit画像ダウンローダー：公開画像を一括保存',
                                      'desc': '公開のReddit画像とギャラリーを、最大33件まとめてZIPに。テキストだけの投稿にはファイルがありません。Imgurの画像も同じリストに入れられます。',
                                      'h1': 'Redditの画像を<span class="m">一度に複数保存</span>',
                                      'lead': '公開の画像投稿やギャラリーのリンクを貼り、画像をZIPに保存します。ギャラリーは公開スライスごとにファイルになります。テキストだけにはファイルがありません。上の同じツールです。',
                                      'crumb': 'Redditの画像',
                                      'tool': True,
                                      'howto': [('画像投稿のリンクをコピーする', '公開されているreddit.comのアドレスを取ります。'),
                                                ('リストを作る', '最大33件。「自動」のままにします。'),
                                                ('ZIPを保存する', '「ダウンロード」を押します。ギャラリーはスライスごとに分かれます。')],
                                      'sections': [['画像とギャラリーだけで、テキストではない',
                                                    '画像とギャラリーが対象です。テキストだけ、または外部リンクだけの投稿はfailures.txtに入ります。コミュニティ全体はたどりません。'],
                                                   ['スライスと他のサイト',
                                                    '自動なら、ギャラリーの各公開画像が元の順で別ファイルになります。MP3は静止画をスキップします。ImgurやFlickrも同じZIPに入れられます。']],
                                      'faq': [('テキスト投稿は？', 'ファイルは作られず、その行はfailures.txtに入ります。'),
                                              ('ギャラリーは分かれますか？', 'はい。公開スライスごとに、元の順です。'),
                                              ('コミュニティ全体は？', 'いいえ。各投稿のリンクを貼ってください。'),
                                              ('Imgurも一緒に？', 'はい。「自動」のままです。')]},
        '/pinterest-video-downloader/': {'title': 'Pinterest動画ダウンローダー：ピンの動画を一括保存',
                                         'desc': '公開のPinterest動画ピンを、最大33件まとめてZIPに。ボード全体はたどりません。画像ピンや他のサイトの動画も同じリストに入れられます。',
                                         'h1': 'Pinterestの動画を<span class="m">一度に複数保存</span>',
                                         'lead': '動画がある公開ピンのリンクを貼り、MP4としてZIPに保存します。ボードやプロフィールはたどりません。画像ピンを混ぜるときは「自動」のままにしてください。上の同じツールです。',
                                         'crumb': 'Pinterest動画',
                                         'tool': True,
                                         'howto': [('動画ピンのリンクをコピーする', '公開されているピンのページを開きます。ボードではありません。'),
                                                   ('リストを作る', '最大33件。画像ピンが混ざるときは「自動」のままにします。'),
                                                   ('ZIPを保存する', '「ダウンロード」を押します。動画はMP4、画像ピンは画像になります。')],
                                         'sections': [['ピン単位で、ボード単位ではない',
                                                       '必要な各動画ピンを貼ってください。ボードや検索はたどりません。ログインが必要なピンは開きません。無料は720p・約10分です。'],
                                                      ['音と他のサイト',
                                                       '音だけなら音声（MP3）、192 '
                                                       'kbpsです。同じZIPにYouTubeやTikTokの公開動画を入れられます。「公開ピン」は利用許諾そのものではありません。']],
                                         'faq': [('ボード全体は？', 'いいえ。各ピンのリンクを貼ってください。'),
                                                 ('画像ピンも同じZIPに？', 'はい。「自動」ならできます。'),
                                                 ('音だけは？', '音声（MP3）を選んでください。'),
                                                 ('ログインが必要なピンは？', '開きません。')]},
        '/twitter-photo-downloader/': {'title': 'X（Twitter）写真ダウンローダー：公開写真を一括保存',
                                       'desc': '公開のX（旧Twitter）投稿から写真を、最大33件まとめてZIPに。複数枚は1枚ずつファイルに。x.comとtwitter.comの両方に対応します。',
                                       'h1': 'Xの写真を<span class="m">一度に複数保存</span>',
                                       'lead': '写真がある公開投稿のリンクを貼り、画像としてZIPに保存します。1つの投稿に複数枚あれば、各写真が別ファイルになります。保護されたアカウントは対象外です。上の同じツールです。',
                                       'crumb': 'Xの写真',
                                       'tool': True,
                                       'howto': [('写真投稿のリンクをコピーする', 'x.comまたはtwitter.comの公開アドレスを取ります。'),
                                                 ('リストを作る', '最大33件。「自動」のままにします。'),
                                                 ('ZIPを保存する', '「ダウンロード」を押します。各公開写真が別ファイルになります。')],
                                       'sections': [['投稿の写真だけで、プロフィール全体ではない',
                                                     '公開されている添付写真が対象です。テキストだけの投稿にはファイルがありません。保護されたアカウントや、プロフィール全体のクロールはしません。'],
                                                    ['複数枚と他のサイト',
                                                     '複数枚は元の順で別ファイルになります。MP3は静止画をスキップします。InstagramやRedditの公開画像も同じZIPに入れられます。']],
                                       'faq': [('x.comとtwitter.comは？', 'はい、両方です。'),
                                               ('複数枚は分かれますか？', 'はい。公開の各写真が、元の順です。'),
                                               ('保護されたアカウントは？', 'いいえ。ログインしません。'),
                                               ('プロフィール全体は？', 'いいえ。各投稿のリンクを貼ってください。')]},
        '/tiktok-photo-downloader/': {'title': 'TikTok写真ダウンローダー：スライドを一括保存',
                                      'desc': '公開のTikTokスライド（写真投稿）を、最大33件まとめてZIPに。各公開スライスが別の画像になります。通常の動画も同じリストに入れられます。',
                                      'h1': 'TikTokの写真スライドを<span class="m">一度に複数保存</span>',
                                      'lead': '公開の写真投稿リンクを貼ると、「自動」は各公開スライスを画像としてZIPに入れます。通常のTikTok動画を混ぜても構いません。上の同じツールです。',
                                      'crumb': 'TikTokの写真',
                                      'tool': True,
                                      'howto': [('スライド投稿のリンクをコピーする', '公開されている写真投稿のアドレスを取ります。'),
                                                ('リストを作る', '最大33件。「自動」のままにします。'),
                                                ('ZIPを保存する', '「ダウンロード」を押します。各公開スライスが別の画像になります。')],
                                      'sections': [['スライスごとに、Storiesではない',
                                                    '公開の写真スライドが対象です。各スライスは別ファイルです。Storiesは非対応です。非公開はスキップされます。音声（MP3）は静止画をスキップするので、スライドでは自動のままにしてください。'],
                                                   ['動画との混在',
                                                    '同じリストに通常のTikTok動画やInstagramのカルーセルを入れられます。自動なら、動画はMP4、スライドは画像のままです。']],
                                      'faq': [('各スライスが分かれますか？', 'はい。「自動」なら、公開スライスごとに別ファイルです。'),
                                              ('Storiesは？', '非対応です。'),
                                              ('MP3は？', '静止画はスキップされます。「自動」を使ってください。'),
                                              ('通常の動画も？', 'はい。同じZIPに入ります。')]}},
 'ko': {'/instagram-reels-downloader/': {'title': 'Instagram Reels 다운로더: 세로 영상을 한 번에',
                                         'desc': '공개 Instagram Reels를 최대 33개까지 ZIP으로 저장하세요. 세로 그대로 720p까지(짧은 변이 '
                                                 '한도). 스토리는 지원하지 않습니다. 다른 사이트의 숏츠도 같은 목록에 넣을 수 있습니다.',
                                         'h1': 'Instagram Reels를 <span class="m">한 번에 여러 개 저장</span>',
                                         'lead': '공개 Reels 링크를 붙여넣고 세로 MP4로 ZIP에 저장합니다. 무료 한도는 짧은 변이며 720×1280을 '
                                                 '유지합니다. 스토리와 하이라이트는 지원하지 않습니다. 위의 같은 도구입니다.',
                                         'crumb': 'Instagram Reels',
                                         'tool': True,
                                         'howto': [('공개 Reel 링크를 복사하세요', '공유에서 누구나 열 수 있는 주소를 가져옵니다.'),
                                                   ('목록을 만드세요', '최대 33개. YouTube Shorts나 TikTok도 넣을 수 있습니다.'),
                                                   ('ZIP을 저장하세요', '자동 또는 동영상(MP4)을 고르고 "다운로드"를 누릅니다.')],
                                         'sections': [['Reels만, 스토리가 아님',
                                                       '공개된 짧은 세로 영상이 대상입니다. 스토리와 하이라이트, 비공개 계정은 건너뜁니다. 이 사이트는 '
                                                       'Instagram에 로그인하지 않습니다.'],
                                                      ['세로 화질과 다른 숏츠',
                                                       '무료는 720p까지이며 한도는 짧은 변입니다. Premium은 원본이 있으면 1080p까지입니다. 길이는 '
                                                       '무료 약 10분, Premium 약 60분이지만 Reels는 보통 그보다 짧습니다. 같은 ZIP에 '
                                                       'TikTok이나 Shorts를 넣을 수 있습니다. 소리만이면 오디오(MP3), 192 kbps입니다.']],
                                         'faq': [('스토리도 저장되나요?', '아니요. 로그인하지 않으므로 스토리와 하이라이트는 대상이 아닙니다.'),
                                                 ('세로가 유지되나요?', '네. 짧은 변이 한도이며 720×1280 형태를 유지합니다.'),
                                                 ('다른 사이트의 짧은 영상도요?', '네. 같은 목록, 하나의 ZIP입니다.'),
                                                 ('MP3는요?', '오디오(MP3)를 고르면 192 kbps의 소리만 됩니다.')]},
        '/instagram-photo-downloader/': {'title': 'Instagram 사진 다운로더: 공개 사진을 한 번에',
                                         'desc': '공개 Instagram 사진과 캐러셀을 최대 33개까지 ZIP으로 저장하세요. 스토리는 지원하지 않습니다. '
                                                 'Flickr나 Pinterest 사진도 같은 목록에 넣을 수 있습니다.',
                                         'h1': 'Instagram 사진을 <span class="m">한 번에 여러 장 저장</span>',
                                         'lead': '공개 사진과 캐러셀 링크를 붙여넣고 이미지 파일로 ZIP에 저장합니다. 스토리와 하이라이트는 대상이 아닙니다. 위의 '
                                                 '같은 도구입니다.',
                                         'crumb': 'Instagram 사진',
                                         'tool': True,
                                         'howto': [('공개 사진 링크를 복사하세요', '게시물 공유에서 로그인 없이 열리는 주소를 가져옵니다.'),
                                                   ('목록을 만드세요', '최대 33개. "자동(동영상 또는 사진)"을 유지하세요.'),
                                                   ('ZIP을 저장하세요', '"다운로드"를 누릅니다. 캐러셀의 각 공개 슬라이스는 별도 이미지가 됩니다.')],
                                         'sections': [['사진과 슬라이스만, 스토리가 아님',
                                                       '공개 사진 게시물과 캐러셀이 대상입니다. 스토리, 하이라이트, 비공개는 건너뜁니다. 오디오(MP3)는 '
                                                       '정지 이미지를 건너뛰므로 이 목록에서는 쓰지 마세요.'],
                                                      ['다른 사이트 사진과 같은 ZIP',
                                                       'Flickr, Pinterest, Reddit의 공개 이미지도 같은 작업에 넣을 수 있습니다. 한 건씩 '
                                                       '다루는 Instagram 사진 도구에서는 이렇게 섞을 수 없습니다. 권리가 있는 것만 저장하세요.']],
                                         'faq': [('스토리는요?', '지원하지 않습니다.'),
                                                 ('캐러셀은요?', '"자동"이면 공개 슬라이스마다 원래 순서로 별도 파일입니다.'),
                                                 ('MP3는요?', '사진은 건너뜁니다. "자동"을 유지하세요.'),
                                                 ('다른 사이트 사진도요?', '네. ZIP은 하나입니다.')]},
        '/instagram-carousel-downloader/': {'title': 'Instagram 캐러셀 다운로더: 슬라이스마다 저장',
                                            'desc': '공개 Instagram 캐러셀을 슬라이스마다 파일로 저장하세요. 게시물 최대 33개를 하나의 ZIP에. 비공개 '
                                                    '캐러셀과 스토리는 대상이 아닙니다.',
                                            'h1': 'Instagram 캐러셀을 <span class="m">슬라이스마다 저장</span>',
                                            'lead': '공개 캐러셀 링크를 붙여넣으면 "자동"은 각 공개 슬라이스를 원래 순서로 별도 파일로 만듭니다. 동영상과 '
                                                    '사진이 섞여 있어도 됩니다. 위의 같은 도구입니다.',
                                            'crumb': 'Instagram 캐러셀',
                                            'tool': True,
                                            'howto': [('캐러셀 게시물 링크를 복사하세요', '공개된 여러 장 게시물의 주소를 가져옵니다.'),
                                                      ('목록을 만드세요', '최대 33개 게시물. "자동"을 유지하세요.'),
                                                      ('ZIP을 저장하세요', '"다운로드"를 누릅니다. 각 공개 슬라이스가 별도 파일이 됩니다.')],
                                            'sections': [['슬라이스마다, 게시물 순서 그대로',
                                                          '하나의 캐러셀에서 열 수 있는 슬라이스 수만큼 파일이 생깁니다. 비공개 캐러셀이나 도중에 로그인이 '
                                                          '필요한 것은 건너뜁니다. 스토리는 대상이 아닙니다.'],
                                                         ['형식과 다른 사이트',
                                                          '사진 슬라이스는 이미지, 동영상 슬라이스는 MP4입니다. 오디오(MP3)는 정지 이미지를 건너뛰므로 '
                                                          '캐러셀에서는 자동을 유지하세요. Reddit 갤러리나 Imgur 앨범도 같은 ZIP에서 슬라이스마다 '
                                                          '저장할 수 있습니다.']],
                                            'faq': [('순서가 유지되나요?', '네. 공개 슬라이스는 게시물과 같은 순서입니다.'),
                                                    ('비공개 캐러셀은요?', '건너뜁니다. 이 사이트는 로그인하지 않습니다.'),
                                                    ('MP3는요?', '정지 이미지가 빠지므로 "자동"을 쓰세요.'),
                                                    ('Reddit 갤러리도요?', '네. 같은 목록에 넣을 수 있습니다.')]},
        '/youtube-shorts-downloader/': {'title': 'YouTube Shorts 다운로더: 세로를 한 번에',
                                        'desc': '공개 YouTube Shorts를 최대 33개까지 ZIP으로 저장하세요. 세로 그대로 720p까지(720×1280, '
                                                '짧은 변이 한도). 긴 영상이나 TikTok도 같은 목록에 넣을 수 있습니다.',
                                        'h1': 'YouTube Shorts를 <span class="m">한 번에 여러 개 저장</span>',
                                        'lead': '공개 Shorts 링크를 붙여넣고 세로 MP4로 ZIP에 저장합니다. 무료 한도는 짧은 변이며 720×1280을 '
                                                '유지합니다. 긴 YouTube 영상이나 다른 사이트의 숏츠도 같은 목록에 넣을 수 있습니다. 위의 같은 도구입니다.',
                                        'crumb': 'YouTube Shorts',
                                        'tool': True,
                                        'howto': [('Shorts 링크를 복사하세요', 'youtube.com/shorts 또는 공유 주소를 가져옵니다.'),
                                                  ('목록을 만드세요', '최대 33개. 일반 YouTube 영상이나 TikTok도 넣을 수 있습니다.'),
                                                  ('ZIP을 저장하세요', '자동 또는 MP4를 고르고 "다운로드"를 누릅니다.')],
                                        'sections': [['세로 유지, 재생목록은 따라가지 않음',
                                                      '공개 Shorts가 대상입니다. Google 로그인이 필요한 연령 제한은 건너뜁니다. 채널이나 재생목록 '
                                                      '링크는 Shorts 전체를 가져오지 않습니다. 필요한 각 편을 붙여넣으세요.'],
                                                     ['화질과 다른 짧은 영상',
                                                      '무료는 720p까지이며 한도는 짧은 변(720×1280)입니다. Premium은 원본이 있으면 '
                                                      '1080p까지입니다. 같은 ZIP에 일반 가로 영상, TikTok, Reels를 넣을 수 있습니다. '
                                                      '소리만이면 오디오(MP3), 192 kbps입니다.']],
                                        'faq': [('가로로 돌아가나요?', '아니요. 세로를 유지합니다. 한도는 짧은 변입니다.'),
                                                ('긴 영상도 같은 ZIP에?', '네. 같은 목록에 넣으세요.'),
                                                ('연령 제한은요?', 'Google 로그인이 필요한 것은 건너뜁니다.'),
                                                ('채널의 Shorts 전부는요?', '아니요. 각 Shorts 링크를 붙여넣으세요.')]},
        '/youtube-video-downloader/': {'title': 'YouTube 동영상 다운로더: 일반 영상을 한 번에',
                                       'desc': '공개된 일반 YouTube 동영상을 최대 33개까지 ZIP으로 저장하세요. 재생목록 전체는 따라가지 않습니다. MP4는 '
                                               '최대 720p, 또는 MP3. Shorts도 같은 목록에 넣을 수 있습니다.',
                                       'h1': 'YouTube 일반 동영상을 <span class="m">한 번에 여러 개 저장</span>',
                                       'lead': 'watch나 youtu.be의 공개 동영상을 목록으로 만들어 MP4 또는 MP3를 ZIP으로 저장합니다. 재생목록이나 '
                                               '채널 전체는 따라가지 않습니다. Shorts도 같은 작업에 넣을 수 있습니다. 위의 같은 도구입니다.',
                                       'crumb': 'YouTube 동영상',
                                       'tool': True,
                                       'howto': [('각 동영상 링크를 복사하세요', '공개된 watch 또는 youtu.be 주소를 가져옵니다.'),
                                                 ('목록을 만드세요', '최대 33개. 재생목록 링크는 그 한 편만입니다.'),
                                                 ('형식을 고르고 저장하세요', '자동 또는 MP4는 영상, 오디오(MP3)는 192 kbps의 소리만입니다.')],
                                       'sections': [['일반 동영상과 재생목록 처리',
                                                     '공개된 가로 영상이 주된 대상입니다. 재생목록 안의 한 편이면 그 동영상만 저장됩니다. 멤버 전용, 비공개, '
                                                     'Google 로그인이 필요한 연령 제한은 건너뜁니다.'],
                                                    ['화질, 길이, 오디오',
                                                     '무료는 720p·약 10분, Premium은 원본이 있으면 1080p·약 60분입니다. 영상과 소리가 나뉘어 '
                                                     '있으면 하나의 MP4로 합칩니다. 같은 ZIP에 Shorts나 Vimeo를 넣을 수 있습니다.']],
                                       'faq': [('재생목록 전체는요?', '아니요. 필요한 각 동영상 링크를 붙여넣으세요.'),
                                               ('Shorts도 함께요?', '네. Shorts는 세로를 유지합니다.'),
                                               ('무료 길이는요?', '약 10분입니다. 이를 넘으면 그 행만 거절됩니다.'),
                                               ('MP3 음질은요?', '192 kbps입니다.')]},
        '/mp3-downloader/': {'title': 'MP3 다운로더: 여러 동영상에서 소리만 저장',
                             'desc': 'YouTube, TikTok, Vimeo, Instagram, Facebook 등 공개 동영상의 소리를 192 kbps MP3로, 최대 '
                                     '33개까지 ZIP에 저장하세요. 정지 이미지는 건너뜁니다.',
                             'h1': 'MP3를 <span class="m">여러 링크에서 한 번에</span>',
                             'lead': '공개 동영상 링크를 붙여넣고 형식에서 "오디오(MP3)"를 고르면, 공개 트랙이 192 kbps MP3로 ZIP에 들어갑니다. 사진이나 '
                                     '슬라이드 행은 건너뜁니다. 위의 같은 도구입니다.',
                             'crumb': 'MP3 다운로더',
                             'tool': True,
                             'howto': [('공개 동영상 링크를 복사하세요', '소리가 있는 공개 게시물의 주소를 가져옵니다.'),
                                       ('오디오(MP3)를 고르세요', '형식을 "오디오(MP3)"로 합니다. 사진이 섞인 목록에서는 동영상만 남기거나 자동을 쓰세요.'),
                                       ('ZIP을 저장하세요', '"다운로드"를 누릅니다. 성공한 소리 파일이 보관 파일에 들어갑니다.')],
                             'sections': [['192 kbps의 공개 트랙만',
                                           '이 사이트는 원본이 공개하는 소리를 가져옵니다. 새 악기를 더하거나 다른 비트레이트로 "올리지는" 않습니다. 192 '
                                           'kbps입니다. 영상은 남지 않습니다.'],
                                          ['사이트를 넘나들 수 있음, 정지 이미지',
                                           'YouTube, TikTok, Vimeo, 공개 Instagram이나 Facebook 동영상처럼 소리가 있는 공개 링크를 섞을 '
                                           '수 있습니다. 정지 이미지, 캐러셀 사진, 텍스트만 있는 Reddit은 이 형식에서 건너뜁니다. 길이는 무료 약 10분, '
                                           'Premium 약 60분입니다.']],
                             'faq': [('음질을 올릴 수 있나요?', '아니요. 공개 트랙을 192 kbps로 저장합니다.'),
                                     ('사진 행은요?', 'MP3에서는 건너뜁니다. 사진이 있으면 자동을 쓰세요.'),
                                     ('어떤 사이트가 되나요?', '소리가 있는 공개 동영상이면 지원하는 12개 사이트를 섞을 수 있습니다.'),
                                     ('영상도 남나요?', '아니요. 오디오(MP3)는 소리만입니다.')]},
        '/youtube-to-mp3/': {'title': 'YouTube를 MP3로: 여러 영상에서 소리를 저장',
                             'desc': '공개 YouTube 동영상과 Shorts의 소리를 192 kbps MP3로 최대 33개까지 ZIP에 저장하세요. 재생목록 전체는 따라가지 '
                                     '않습니다. 다른 사이트의 소리도 같은 목록에 넣을 수 있습니다.',
                             'h1': 'YouTube를 MP3로, <span class="m">한 번에 여러 개</span>',
                             'lead': '공개 YouTube 링크를 붙여넣고 "오디오(MP3)"를 고르면 공개 트랙이 192 kbps로 ZIP에 들어갑니다. 재생목록 전체는 '
                                     '따라가지 않습니다. 위의 같은 도구입니다.',
                             'crumb': 'YouTube를 MP3로',
                             'tool': True,
                             'howto': [('각 동영상 또는 Shorts 링크를 복사하세요', '공개 watch, youtu.be, Shorts 주소를 가져옵니다.'),
                                       ('오디오(MP3)를 고르세요', '형식을 "오디오(MP3)"로 합니다. 최대 33개입니다.'),
                                       ('ZIP을 저장하세요', '"다운로드"를 누릅니다. 영상은 남지 않고 소리 파일만입니다.')],
                             'sections': [['공개 트랙만, 재생목록은 따라가지 않음',
                                           'Google 로그인이 필요한 연령 제한, 멤버 전용, 비공개는 건너뜁니다. 재생목록 링크는 그 한 편의 소리만입니다. 필요한 '
                                           '각 편을 붙여넣으세요.'],
                                          ['음질, 길이, 다른 사이트',
                                           '192 kbps입니다. 무료는 약 10분, Premium은 약 60분입니다. 같은 목록에 TikTok이나 Vimeo 공개 '
                                           '동영상을 넣고 같은 형식으로 소리만 저장할 수 있습니다.']],
                             'faq': [('재생목록을 하나로 MP3로요?', '아니요. 각 동영상 링크를 붙여넣으세요.'),
                                     ('음질은요?', '192 kbps입니다. 그 이상으로 올리지 않습니다.'),
                                     ('Shorts도요?', '네. 공개되어 있으면 소리만 저장됩니다.'),
                                     ('다른 사이트도 같은 ZIP에?', '네. 형식은 오디오(MP3)로 유지하세요.')]},
        '/tiktok-to-mp3/': {'title': 'TikTok을 MP3로: 공개 영상의 소리를 한 번에',
                            'desc': '공개 TikTok 동영상의 소리를 192 kbps MP3로 최대 33개까지 ZIP에 저장하세요. 사진 슬라이드 행은 건너뜁니다. '
                                    'YouTube 소리도 같은 목록에 넣을 수 있습니다.',
                            'h1': 'TikTok을 MP3로, <span class="m">한 번에 여러 개</span>',
                            'lead': '공개 TikTok 링크를 붙여넣고 "오디오(MP3)"를 고르면 공개 트랙이 192 kbps로 ZIP에 들어갑니다. 슬라이드의 정지 이미지는 '
                                    '건너뜁니다. 위의 같은 도구입니다.',
                            'crumb': 'TikTok을 MP3로',
                            'tool': True,
                            'howto': [('공개 동영상 링크를 복사하세요', '소리가 있는 TikTok 주소를 가져옵니다. vm.tiktok.com도 됩니다.'),
                                      ('오디오(MP3)를 고르세요', '형식을 "오디오(MP3)"로 합니다. 슬라이드가 많은 목록에서는 자동이 더 낫습니다.'),
                                      ('ZIP을 저장하세요', '"다운로드"를 누릅니다. 소리 파일만 보관 파일에 들어갑니다.')],
                            'sections': [['동영상 소리만, 슬라이드는 건너뜀',
                                          '공개 동영상의 트랙이 대상입니다. 사진 슬라이드에는 이 형식에서 저장할 소리가 없는 경우가 많아 그 행은 건너뜁니다. 비공개와 '
                                          '스토리는 대상이 아닙니다.'],
                                         ['음질과 다른 사이트',
                                          '192 kbps입니다. 무료는 약 10분, Premium은 약 60분입니다. 같은 ZIP에 YouTube나 Instagram '
                                          '공개 동영상의 소리를 넣을 수 있습니다. 워터마크 여부는 영상을 저장할 때만 해당합니다.']],
                            'faq': [('슬라이드 소리는요?', '많은 슬라이드 행은 건너뜁니다. 이미지도 남기려면 자동을 쓰세요.'),
                                    ('음질은요?', '192 kbps입니다.'),
                                    ('YouTube도 함께요?', '네. 형식은 오디오(MP3)로 유지합니다.'),
                                    ('스토리는요?', '지원하지 않습니다.')]},
        '/vimeo-to-mp3/': {'title': 'Vimeo를 MP3로: 공개 영상의 소리를 한 번에',
                           'desc': '공개 Vimeo 동영상의 소리를 192 kbps MP3로 최대 33개까지 ZIP에 저장하세요. 비밀번호가 걸린 영상은 대상이 아닙니다. '
                                   'YouTube 소리도 같은 목록에 넣을 수 있습니다.',
                           'h1': 'Vimeo를 MP3로, <span class="m">한 번에 여러 개</span>',
                           'lead': '공개 Vimeo 링크를 붙여넣고 "오디오(MP3)"를 고르면 공개 트랙이 192 kbps로 ZIP에 들어갑니다. 비밀번호가 걸린 영상이나 '
                                   '비공개는 건너뜁니다. 위의 같은 도구입니다.',
                           'crumb': 'Vimeo를 MP3로',
                           'tool': True,
                           'howto': [('공개 vimeo.com 링크를 복사하세요', '로그인 없이 재생되는 동영상 주소를 가져옵니다.'),
                                     ('오디오(MP3)를 고르세요', '형식을 "오디오(MP3)"로 합니다. 최대 33개입니다.'),
                                     ('ZIP을 저장하세요', '"다운로드"를 누릅니다. 영상은 남지 않고 소리만입니다.')],
                           'sections': [['비밀번호 없는 공개 트랙',
                                         '이 사이트는 Vimeo에 로그인하지 않습니다. 비밀번호가 걸린 영상, 비공개, 로그인 후에만 보이는 영상은 건너뜁니다.'],
                                        ['음질, 길이, 다른 사이트',
                                         '192 kbps입니다. 무료는 약 10분, Premium은 약 60분입니다. 같은 목록에 YouTube나 Dailymotion '
                                         '공개 동영상을 넣을 수 있습니다. 작가가 다운로드를 제한하면 그 행에 이유가 나옵니다.']],
                           'faq': [('비밀번호가 걸린 영상은요?', '아니요. 입력란은 없습니다.'),
                                   ('음질은요?', '192 kbps입니다.'),
                                   ('YouTube도 함께요?', '네. ZIP은 하나입니다.'),
                                   ('길이 한도는요?', '무료는 약 10분, Premium은 약 60분입니다.')]},
        '/instagram-to-mp3/': {'title': 'Instagram을 MP3로: Reels와 영상의 소리를 저장',
                               'desc': '공개 Instagram Reels와 동영상의 소리를 192 kbps MP3로 최대 33개까지 ZIP에 저장하세요. 사진 행은 '
                                       '건너뜁니다. 스토리는 지원하지 않습니다.',
                               'h1': 'Instagram을 MP3로, <span class="m">한 번에 여러 개</span>',
                               'lead': '공개 Reels나 동영상 링크를 붙여넣고 "오디오(MP3)"를 고르면 공개 트랙이 192 kbps로 ZIP에 들어갑니다. 사진과 '
                                       '캐러셀의 정지 이미지는 건너뜁니다. 스토리는 대상이 아닙니다. 위의 같은 도구입니다.',
                               'crumb': 'Instagram을 MP3로',
                               'tool': True,
                               'howto': [('공개 Reels 또는 동영상 링크를 복사하세요', '소리가 있는 공개 게시물의 주소를 가져옵니다.'),
                                         ('오디오(MP3)를 고르세요', '형식을 "오디오(MP3)"로 합니다. 사진이 많으면 자동이 더 낫습니다.'),
                                         ('ZIP을 저장하세요', '"다운로드"를 누릅니다. 소리 파일만 남습니다.')],
                               'sections': [['동영상 소리만, 사진과 스토리는 대상 아님',
                                             '공개 Reels와 동영상 게시물이 대상입니다. 사진만 있는 게시물과 캐러셀의 정지 이미지는 건너뜁니다. 스토리, '
                                             '하이라이트, 비공개는 로그인하지 않으므로 대상이 아닙니다.'],
                                            ['음질과 다른 사이트',
                                             '192 kbps입니다. 길이는 무료 약 10분, Premium 약 60분입니다. 같은 ZIP에 TikTok이나 '
                                             'YouTube 소리를 넣을 수 있습니다.']],
                               'faq': [('사진 게시물은요?', 'MP3에서는 건너뜁니다.'),
                                       ('스토리 소리는요?', '아니요. 스토리와 하이라이트는 지원하지 않습니다.'),
                                       ('음질은요?', '192 kbps입니다.'),
                                       ('다른 사이트도요?', '네. 형식은 오디오(MP3)로 유지합니다.')]},
        '/facebook-to-mp3/': {'title': 'Facebook을 MP3로: 공개 영상의 소리를 한 번에',
                              'desc': '공개 Facebook 동영상의 소리를 192 kbps MP3로 최대 33개까지 ZIP에 저장하세요. 비공개나 그룹 전용은 대상이 '
                                      '아닙니다. 다른 사이트의 소리도 같은 목록에 넣을 수 있습니다.',
                              'h1': 'Facebook을 MP3로, <span class="m">한 번에 여러 개</span>',
                              'lead': '공개 Facebook 동영상 링크를 붙여넣고 "오디오(MP3)"를 고르면 공개 트랙이 192 kbps로 ZIP에 들어갑니다. 친구만 볼 '
                                      '수 있는 글이나 닫힌 그룹은 건너뜁니다. 위의 같은 도구입니다.',
                              'crumb': 'Facebook을 MP3로',
                              'tool': True,
                              'howto': [('공개 동영상 링크를 복사하세요', '로그인 없이 열리는 facebook.com 또는 fb.watch 주소를 가져옵니다.'),
                                        ('오디오(MP3)를 고르세요', '형식을 "오디오(MP3)"로 합니다. 최대 33개입니다.'),
                                        ('ZIP을 저장하세요', '"다운로드"를 누릅니다. 소리 파일만입니다.')],
                              'sections': [['공개 동영상의 소리만',
                                            '누구나 열 수 있는 동영상이 대상입니다. 사진만 있는 게시물은 건너뜁니다. 스토리, 비공개, 그룹 전용은 대상이 아닙니다. '
                                            'Facebook이 데이터 센터 주소를 거절할 수 있으며, 이유는 행에 나옵니다.'],
                                           ['음질과 다른 사이트',
                                            '192 kbps입니다. 무료는 약 10분, Premium은 약 60분입니다. 같은 목록에 YouTube나 Instagram '
                                            '공개 동영상을 넣을 수 있습니다.']],
                              'faq': [('비공개 영상은요?', '아니요. 로그인하지 않으므로 열리지 않습니다.'),
                                      ('사진 게시물은요?', 'MP3에서는 건너뜁니다.'),
                                      ('음질은요?', '192 kbps입니다.'),
                                      ('다른 사이트도요?', '네. ZIP은 하나입니다.')]},
        '/facebook-photo-downloader/': {'title': 'Facebook 사진 다운로더: 공개 사진을 한 번에',
                                        'desc': '공개 Facebook 사진을 최대 33개까지 ZIP으로 저장하세요. 앨범 전체는 따라가지 않습니다. 비공개나 그룹 '
                                                '전용은 대상이 아닙니다.',
                                        'h1': 'Facebook 사진을 <span class="m">한 번에 여러 장 저장</span>',
                                        'lead': '공개 사진 게시물 링크를 붙여넣고 이미지로 ZIP에 저장합니다. 앨범이나 앨범 전체 링크는 내용을 따라가지 않습니다. '
                                                '위의 같은 도구입니다.',
                                        'crumb': 'Facebook 사진',
                                        'tool': True,
                                        'howto': [('각 공개 사진 링크를 복사하세요', '로그인 없이 열리는 게시물 주소를 가져옵니다.'),
                                                  ('목록을 만드세요', '최대 33개. "자동"을 유지하세요.'),
                                                  ('ZIP을 저장하세요', '"다운로드"를 누릅니다. 각 공개 사진이 이미지 파일이 됩니다.')],
                                        'sections': [['게시물 단위이며, 앨범 단위가 아님',
                                                      '필요한 각 사진 게시물을 붙여넣으세요. 앨범 하나만으로는 전체를 가져오지 않습니다. 친구만, 닫힌 그룹, '
                                                      '스토리는 건너뜁니다. 오디오(MP3)는 정지 이미지를 건너뜁니다.'],
                                                     ['다른 사이트 사진',
                                                      'Instagram, Flickr, Imgur의 공개 이미지도 같은 ZIP에 넣을 수 있습니다. '
                                                      'Facebook이 데이터 센터를 거절할 수 있으니, 실패한 행의 이유를 읽고 그 링크만 다시 '
                                                      '시도하세요.']],
                                        'faq': [('앨범 전체는요?', '아니요. 각 게시물 링크를 붙여넣으세요.'),
                                                ('계정이 필요하나요?', '아니요. 공개 사진만입니다.'),
                                                ('MP3는요?', '사진은 건너뜁니다. "자동"을 쓰세요.'),
                                                ('다른 사이트도요?', '네. ZIP은 하나입니다.')]},
        '/reddit-image-downloader/': {'title': 'Reddit 이미지 다운로더: 공개 이미지를 한 번에',
                                      'desc': '공개 Reddit 이미지와 갤러리를 최대 33개까지 ZIP으로 저장하세요. 텍스트만 있는 게시물에는 파일이 없습니다. '
                                              'Imgur 이미지도 같은 목록에 넣을 수 있습니다.',
                                      'h1': 'Reddit 이미지를 <span class="m">한 번에 여러 장 저장</span>',
                                      'lead': '공개 이미지 게시물이나 갤러리 링크를 붙여넣고 이미지를 ZIP에 저장합니다. 갤러리는 공개 슬라이스마다 파일이 됩니다. '
                                              '텍스트만 있는 글에는 파일이 없습니다. 위의 같은 도구입니다.',
                                      'crumb': 'Reddit 이미지',
                                      'tool': True,
                                      'howto': [('이미지 게시물 링크를 복사하세요', '공개된 reddit.com 주소를 가져옵니다.'),
                                                ('목록을 만드세요', '최대 33개. "자동"을 유지하세요.'),
                                                ('ZIP을 저장하세요', '"다운로드"를 누릅니다. 갤러리는 슬라이스마다 나뉩니다.')],
                                      'sections': [['이미지와 갤러리만, 텍스트가 아님',
                                                    '이미지와 갤러리가 대상입니다. 텍스트만, 또는 외부 링크만 있는 게시물은 failures.txt에 들어갑니다. '
                                                    '커뮤니티 전체는 따라가지 않습니다.'],
                                                   ['슬라이스와 다른 사이트',
                                                    '자동이면 갤러리의 각 공개 이미지가 원래 순서로 별도 파일이 됩니다. MP3는 정지 이미지를 건너뜁니다. '
                                                    'Imgur나 Flickr도 같은 ZIP에 넣을 수 있습니다.']],
                                      'faq': [('텍스트 게시물은요?', '파일이 만들어지지 않고, 그 행은 failures.txt에 들어갑니다.'),
                                              ('갤러리는 나뉘나요?', '네. 공개 슬라이스마다 원래 순서입니다.'),
                                              ('커뮤니티 전체는요?', '아니요. 각 게시물 링크를 붙여넣으세요.'),
                                              ('Imgur도 함께요?', '네. "자동"을 유지합니다.')]},
        '/pinterest-video-downloader/': {'title': 'Pinterest 동영상 다운로더: 핀의 영상을 한 번에',
                                         'desc': '공개 Pinterest 동영상 핀을 최대 33개까지 ZIP으로 저장하세요. 보드 전체는 따라가지 않습니다. 이미지 '
                                                 '핀이나 다른 사이트 영상도 같은 목록에 넣을 수 있습니다.',
                                         'h1': 'Pinterest 동영상을 <span class="m">한 번에 여러 개 저장</span>',
                                         'lead': '동영상이 있는 공개 핀 링크를 붙여넣고 MP4로 ZIP에 저장합니다. 보드나 프로필은 따라가지 않습니다. 이미지 '
                                                 '핀을 섞을 때는 "자동"을 유지하세요. 위의 같은 도구입니다.',
                                         'crumb': 'Pinterest 동영상',
                                         'tool': True,
                                         'howto': [('동영상 핀 링크를 복사하세요', '공개된 핀 페이지를 엽니다. 보드가 아닙니다.'),
                                                   ('목록을 만드세요', '최대 33개. 이미지 핀이 섞이면 "자동"을 유지하세요.'),
                                                   ('ZIP을 저장하세요', '"다운로드"를 누릅니다. 동영상은 MP4, 이미지 핀은 이미지가 됩니다.')],
                                         'sections': [['핀 단위이며, 보드 단위가 아님',
                                                       '필요한 각 동영상 핀을 붙여넣으세요. 보드나 검색은 따라가지 않습니다. 로그인이 필요한 핀은 열리지 '
                                                       '않습니다. 무료는 720p·약 10분입니다.'],
                                                      ['소리와 다른 사이트',
                                                       '소리만이면 오디오(MP3), 192 kbps입니다. 같은 ZIP에 YouTube나 TikTok 공개 '
                                                       '동영상을 넣을 수 있습니다. "공개 핀"은 이용 허락 그 자체가 아닙니다.']],
                                         'faq': [('보드 전체는요?', '아니요. 각 핀 링크를 붙여넣으세요.'),
                                                 ('이미지 핀도 같은 ZIP에?', '네. "자동"이면 됩니다.'),
                                                 ('소리만은요?', '오디오(MP3)를 선택하세요.'),
                                                 ('로그인이 필요한 핀은요?', '열리지 않습니다.')]},
        '/twitter-photo-downloader/': {'title': 'X(Twitter) 사진 다운로더: 공개 사진을 한 번에',
                                       'desc': '공개 X(구 Twitter) 게시물에서 사진을 최대 33개까지 ZIP으로 저장하세요. 여러 장은 장마다 파일로. '
                                               'x.com과 twitter.com 모두 됩니다.',
                                       'h1': 'X 사진을 <span class="m">한 번에 여러 장 저장</span>',
                                       'lead': '사진이 있는 공개 게시물 링크를 붙여넣고 이미지로 ZIP에 저장합니다. 한 게시물에 여러 장이 있으면 각 사진이 별도 '
                                               '파일이 됩니다. 보호된 계정은 대상이 아닙니다. 위의 같은 도구입니다.',
                                       'crumb': 'X 사진',
                                       'tool': True,
                                       'howto': [('사진 게시물 링크를 복사하세요', 'x.com 또는 twitter.com의 공개 주소를 가져옵니다.'),
                                                 ('목록을 만드세요', '최대 33개. "자동"을 유지하세요.'),
                                                 ('ZIP을 저장하세요', '"다운로드"를 누릅니다. 각 공개 사진이 별도 파일이 됩니다.')],
                                       'sections': [['게시물 사진만, 프로필 전체가 아님',
                                                     '공개된 첨부 사진이 대상입니다. 텍스트만 있는 게시물에는 파일이 없습니다. 보호된 계정이나 프로필 전체 '
                                                     '수집은 하지 않습니다.'],
                                                    ['여러 장과 다른 사이트',
                                                     '여러 장은 원래 순서로 별도 파일이 됩니다. MP3는 정지 이미지를 건너뜁니다. Instagram이나 '
                                                     'Reddit의 공개 이미지도 같은 ZIP에 넣을 수 있습니다.']],
                                       'faq': [('x.com과 twitter.com은요?', '네, 둘 다입니다.'),
                                               ('여러 장은 나뉘나요?', '네. 공개된 각 사진이 원래 순서입니다.'),
                                               ('보호된 계정은요?', '아니요. 로그인하지 않습니다.'),
                                               ('프로필 전체는요?', '아니요. 각 게시물 링크를 붙여넣으세요.')]},
        '/tiktok-photo-downloader/': {'title': 'TikTok 사진 다운로더: 슬라이드를 한 번에',
                                      'desc': '공개 TikTok 슬라이드(사진 게시물)를 최대 33개까지 ZIP으로 저장하세요. 각 공개 슬라이스가 별도 이미지가 '
                                              '됩니다. 일반 동영상도 같은 목록에 넣을 수 있습니다.',
                                      'h1': 'TikTok 사진 슬라이드를 <span class="m">한 번에 여러 개 저장</span>',
                                      'lead': '공개 사진 게시물 링크를 붙여넣으면 "자동"은 각 공개 슬라이스를 이미지로 ZIP에 넣습니다. 일반 TikTok 동영상을 '
                                              '섞어도 됩니다. 위의 같은 도구입니다.',
                                      'crumb': 'TikTok 사진',
                                      'tool': True,
                                      'howto': [('슬라이드 게시물 링크를 복사하세요', '공개된 사진 게시물의 주소를 가져옵니다.'),
                                                ('목록을 만드세요', '최대 33개. "자동"을 유지하세요.'),
                                                ('ZIP을 저장하세요', '"다운로드"를 누릅니다. 각 공개 슬라이스가 별도 이미지가 됩니다.')],
                                      'sections': [['슬라이스마다, 스토리가 아님',
                                                    '공개 사진 슬라이드가 대상입니다. 각 슬라이스는 별도 파일입니다. 스토리는 지원하지 않습니다. 비공개는 '
                                                    '건너뜁니다. 오디오(MP3)는 정지 이미지를 건너뛰므로 슬라이드에서는 자동을 유지하세요.'],
                                                   ['동영상과 섞기',
                                                    '같은 목록에 일반 TikTok 동영상이나 Instagram 캐러셀을 넣을 수 있습니다. 자동이면 동영상은 '
                                                    'MP4, 슬라이드는 이미지로 남습니다.']],
                                      'faq': [('각 슬라이스가 나뉘나요?', '네. "자동"이면 공개 슬라이스마다 별도 파일입니다.'),
                                              ('스토리는요?', '지원하지 않습니다.'),
                                              ('MP3는요?', '정지 이미지는 건너뜁니다. "자동"을 쓰세요.'),
                                              ('일반 동영상도요?', '네. 같은 ZIP에 들어갑니다.')]}},
 'pl': {'/instagram-reels-downloader/': {'title': 'Downloader Reels Instagram: pionowe filmy hurtowo',
                                         'desc': 'Publiczne Reels z Instagrama, do 33 w ZIP-ie. Pionowo do 720p '
                                                 '(krótszy bok). Stories odpadają. Inne krótkie filmy możesz dodać '
                                                 'do listy.',
                                         'h1': 'Reels Instagrama <span class="m">wielu naraz</span>',
                                         'lead': 'Wklej publiczne Reels i zapisz je jako pionowe MP4 w ZIP-ie. '
                                                 'Darmowy limit to krótszy bok, zostaje 720×1280. Stories i '
                                                 'Highlights nie są obsługiwane. To samo narzędzie jest powyżej.',
                                         'crumb': 'Reels Instagram',
                                         'tool': True,
                                         'howto': [('Skopiuj publiczny Reel',
                                                    'Z udostępniania weź adres, który otworzy każdy.'),
                                                   ('Zrób listę',
                                                    'Do 33 pozycji. Możesz dodać YouTube Shorts albo TikToka.'),
                                                   ('Zapisz ZIP',
                                                    'Wybierz Auto albo Film (MP4) i naciśnij „Pobierz”.')],
                                         'sections': [['Tylko Reels, nie Stories',
                                                       'Chodzi o publiczne, krótkie pionowe filmy. Stories, '
                                                       'Highlights i prywatne konta są pomijane. Strona nie loguje '
                                                       'się do Instagrama.'],
                                                      ['Pionowa jakość i inne krótkie filmy',
                                                       'Darmowo do 720p, limit to krótszy bok. Premium dochodzi do '
                                                       '1080p, gdy jest w źródle. Długość to około 10 minut za '
                                                       'darmo i około 60 w Premium, choć Reels zwykle są krótsze. '
                                                       'W tym samym ZIP-ie mogą być TikTok i Shorts. Sam dźwięk to '
                                                       'Dźwięk (MP3), 192 kbps.']],
                                         'faq': [('Czy zapiszą się też Stories?',
                                                  'Nie. Strona się nie loguje, więc Stories i Highlights '
                                                  'odpadają.'),
                                                 ('Czy zostaje pionowy?',
                                                  'Tak. Limit to krótszy bok, zostaje kształt 720×1280.'),
                                                 ('Inne krótkie filmy?', 'Tak. Jedna lista, jeden ZIP.'),
                                                 ('MP3?', 'Dźwięk (MP3) daje tylko dźwięk w 192 kbps.')]},
        '/instagram-photo-downloader/': {'title': 'Downloader zdjęć Instagram: publiczne zdjęcia hurtowo',
                                         'desc': 'Publiczne zdjęcia i karuzele z Instagrama, do 33 w ZIP-ie. '
                                                 'Stories odpadają. Zdjęcia z Flickra albo Pinteresta możesz dodać '
                                                 'do listy.',
                                         'h1': 'Zdjęcia Instagrama <span class="m">wielu naraz</span>',
                                         'lead': 'Wklej publiczne zdjęcia i karuzele i zapisz je jako pliki '
                                                 'obrazów w ZIP-ie. Stories i Highlights odpadają. To samo '
                                                 'narzędzie jest powyżej.',
                                         'crumb': 'Zdjęcia Instagram',
                                         'tool': True,
                                         'howto': [('Skopiuj publiczne zdjęcie',
                                                    'Z udostępniania posta weź adres otwierany bez logowania.'),
                                                   ('Zrób listę',
                                                    'Do 33 pozycji. Zostaw „Auto (film lub zdjęcia)”.'),
                                                   ('Zapisz ZIP',
                                                    'Naciśnij „Pobierz”. Każdy publiczny slajd karuzeli to osobny '
                                                    'obraz.')],
                                         'sections': [['Zdjęcia i slajdy, nie Stories',
                                                       'Publiczne posty ze zdjęciami i karuzele. Stories, '
                                                       'Highlights i prywatne treści są pomijane. Dźwięk (MP3) '
                                                       'pomija nieruchome zdjęcia, więc przy tej liście go nie '
                                                       'używaj.'],
                                                      ['Zdjęcia z innych serwisów w jednym ZIP-ie',
                                                       'Publiczne obrazy z Flickra, Pinteresta i Reddita możesz '
                                                       'wrzucić do tego samego zadania. Downloader zdjęć '
                                                       'Instagrama na jeden link tego nie pozwala. Zapisuj tylko '
                                                       'to, do czego masz prawo.']],
                                         'faq': [('Stories?', 'Nieobsługiwane.'),
                                                 ('Karuzela?',
                                                  'W Autcie każdy publiczny slajd to osobny plik, w tej samej '
                                                  'kolejności.'),
                                                 ('MP3?', 'Zdjęcia są pomijane. Zostaw Auto.'),
                                                 ('Zdjęcia z innych serwisów?', 'Tak. Jeden ZIP.')]},
        '/instagram-carousel-downloader/': {'title': 'Downloader karuzeli Instagram: slajd po slajdzie',
                                            'desc': 'Publiczne karuzele Instagrama, slajd jako osobny plik, do 33 '
                                                    'postów w jednym ZIP-ie. Prywatne karuzele i Stories odpadają.',
                                            'h1': 'Karuzele Instagrama <span class="m">slajd po slajdzie</span>',
                                            'lead': 'Wklej publiczne karuzele, a Auto zapisze każdy publiczny '
                                                    'slajd jako osobny plik, w oryginalnej kolejności. Mogą być '
                                                    'razem filmy i zdjęcia. To samo narzędzie jest powyżej.',
                                            'crumb': 'Karuzela Instagram',
                                            'tool': True,
                                            'howto': [('Skopiuj link karuzeli',
                                                       'Weź adres publicznego posta z wieloma slajdami.'),
                                                      ('Zrób listę', 'Do 33 postów. Zostaw Auto.'),
                                                      ('Zapisz ZIP',
                                                       'Naciśnij „Pobierz”. Każdy publiczny slajd to osobny '
                                                       'plik.')],
                                            'sections': [['Slajd po slajdzie, w kolejności posta',
                                                          'Z jednej karuzeli powstaje tyle plików, ile slajdów da '
                                                          'się otworzyć. Prywatne karuzele i te, które w połowie '
                                                          'wymagają logowania, są pomijane. Stories odpadają.'],
                                                         ['Format i inne serwisy',
                                                          'Slajd ze zdjęciem to obraz, slajd z filmem to MP4. '
                                                          'Dźwięk (MP3) pomija nieruchome zdjęcia, więc przy '
                                                          'karuzelach zostaw Auto. Galerie Reddita i albumy Imgura '
                                                          'też możesz rozdzielać w tym samym ZIP-ie.']],
                                            'faq': [('Czy kolejność zostaje?',
                                                     'Tak. Publiczne slajdy idą w tej samej kolejności co w '
                                                     'poście.'),
                                                    ('Prywatna karuzela?', 'Jest pomijana. Strona się nie loguje.'),
                                                    ('MP3?', 'Nieruchome zdjęcia wypadają, więc użyj Auta.'),
                                                    ('Galeria Reddita też?',
                                                     'Tak. Możesz dodać ją do tej samej listy.')]},
        '/youtube-shorts-downloader/': {'title': 'Downloader YouTube Shorts: pionowe filmy hurtowo',
                                        'desc': 'Publiczne YouTube Shorts, do 33 w ZIP-ie. Pionowo do 720p '
                                                '(720×1280). Długie filmy i TikTok możesz dodać do tej samej '
                                                'listy.',
                                        'h1': 'YouTube Shorts <span class="m">wielu naraz</span>',
                                        'lead': 'Wklej publiczne Shorts i zapisz je jako pionowe MP4 w ZIP-ie. '
                                                'Darmowy limit to krótszy bok, zostaje 720×1280. Długie filmy '
                                                'YouTube i krótkie filmy z innych serwisów mogą być na tej samej '
                                                'liście. To samo narzędzie jest powyżej.',
                                        'crumb': 'YouTube Shorts',
                                        'tool': True,
                                        'howto': [('Skopiuj link Shorts',
                                                   'Weź youtube.com/shorts albo adres z udostępniania.'),
                                                  ('Zrób listę',
                                                   'Do 33 pozycji. Możesz dodać zwykłe filmy YouTube albo '
                                                   'TikToka.'),
                                                  ('Zapisz ZIP', 'Wybierz Auto albo MP4 i naciśnij „Pobierz”.')],
                                        'sections': [['Zostaje pionowy, playlisty nie są przeglądane',
                                                      'Publiczne Shorts. Ograniczenie wieku wymagające logowania '
                                                      'Google jest pomijane. Link kanału albo playlisty nie ściąga '
                                                      'wszystkich Shorts. Wklej każdy potrzebny film.'],
                                                     ['Jakość i inne krótkie filmy',
                                                      'Darmowo do 720p, limit to krótszy bok (720×1280). Premium '
                                                      'dochodzi do 1080p, gdy jest w źródle. W tym samym ZIP-ie '
                                                      'mogą być zwykłe poziome filmy, TikTok i Reels. Sam dźwięk '
                                                      'to Dźwięk (MP3), 192 kbps.']],
                                        'faq': [('Czy obraca się w poziom?',
                                                 'Nie. Zostaje pionowy. Limit to krótszy bok.'),
                                                ('Długi film w tym samym ZIP-ie?',
                                                 'Tak. Dodaj go do tej samej listy.'),
                                                ('Ograniczenie wieku?',
                                                 'Treści wymagające logowania Google są pomijane.'),
                                                ('Wszystkie Shorts z kanału?', 'Nie. Wklej link każdego Shorts.')]},
        '/youtube-video-downloader/': {'title': 'Downloader filmów YouTube: zwykłe filmy hurtowo',
                                       'desc': 'Publiczne zwykłe filmy YouTube, do 33 w ZIP-ie. Playlisty strona '
                                               'nie przegląda. MP4 do 720p albo MP3. Shorts możesz dodać do listy.',
                                       'h1': 'Zwykłe filmy YouTube <span class="m">wielu naraz</span>',
                                       'lead': 'Zrób listę publicznych filmów watch albo youtu.be i zapisz MP4 '
                                               'albo MP3 w ZIP-ie. Całej playlisty ani kanału strona nie '
                                               'przegląda. Shorts możesz dodać do tego samego zadania. To samo '
                                               'narzędzie jest powyżej.',
                                       'crumb': 'Filmy YouTube',
                                       'tool': True,
                                       'howto': [('Skopiuj link każdego filmu',
                                                  'Weź publiczny adres watch albo youtu.be.'),
                                                 ('Zrób listę',
                                                  'Do 33 pozycji. Link playlisty to tylko ten jeden film.'),
                                                 ('Wybierz format i zapisz',
                                                  'Auto albo MP4 to obraz, Dźwięk (MP3) to tylko dźwięk w 192 '
                                                  'kbps.')],
                                       'sections': [['Zwykłe filmy i playlista',
                                                     'Głównie publiczne poziome filmy. Film z playlisty zapisuje '
                                                     'tylko ten film. Treści dla członków, prywatne i ograniczenie '
                                                     'wieku wymagające logowania Google są pomijane.'],
                                                    ['Jakość, długość, dźwięk',
                                                     'Darmowo 720p i około 10 minut, Premium 1080p i około 60 '
                                                     'minut, gdy jest w źródle. Gdy obraz i dźwięk są osobno, '
                                                     'składamy jeden MP4. W tym samym ZIP-ie mogą być Shorts i '
                                                     'Vimeo.']],
                                       'faq': [('Cała playlista?', 'Nie. Wklej link każdego potrzebnego filmu.'),
                                               ('Shorts razem?', 'Tak. Shorts zostaje pionowy.'),
                                               ('Darmowa długość?',
                                                'Około 10 minut. Powyżej odrzucany jest tylko ten wiersz.'),
                                               ('Jakość MP3?', '192 kbps.')]},
        '/mp3-downloader/': {'title': 'Downloader MP3: dźwięk z wielu filmów naraz',
                             'desc': 'Dźwięk z publicznych filmów YouTube, TikTok, Vimeo, Instagram i Facebook, '
                                     '192 kbps MP3, do 33 w ZIP-ie. Nieruchome zdjęcia są pomijane.',
                             'h1': 'MP3 z <span class="m">wielu linków naraz</span>',
                             'lead': 'Wklej publiczne filmy, wybierz „Dźwięk (MP3)”, a publiczna ścieżka trafi do '
                                     'ZIP-a jako MP3 192 kbps. Wiersze ze zdjęciami i slajdami są pomijane. To '
                                     'samo narzędzie jest powyżej.',
                             'crumb': 'Downloader MP3',
                             'tool': True,
                             'howto': [('Skopiuj publiczny film',
                                        'Weź adres publicznego posta, w którym jest dźwięk.'),
                                       ('Wybierz Dźwięk (MP3)',
                                        'Ustaw format na „Dźwięk (MP3)”. Gdy na liście są zdjęcia, zostaw tylko '
                                        'filmy albo użyj Auta.'),
                                       ('Zapisz ZIP',
                                        'Naciśnij „Pobierz”. Do archiwum trafiają udane pliki dźwięku.')],
                             'sections': [['Tylko publiczna ścieżka 192 kbps',
                                           'Strona bierze dźwięk, który źródło udostępnia publicznie. Nie dokłada '
                                           'instrumentów ani nie „podbija” bitrate. Jest 192 kbps. Obraz nie '
                                           'zostaje.'],
                                          ['Wiele serwisów, nieruchome zdjęcia',
                                           'Możesz mieszać YouTube, TikTok, Vimeo oraz publiczne filmy Instagrama '
                                           'i Facebooka. Nieruchome zdjęcia, zdjęcia w karuzeli i sam tekst na '
                                           'Reddicie w tym formacie odpadają. Długość to około 10 minut za darmo i '
                                           'około 60 w Premium.']],
                             'faq': [('Czy da się podnieść jakość?',
                                      'Nie. Zapisujemy publiczną ścieżkę w 192 kbps.'),
                                     ('Wiersze ze zdjęciami?', 'W MP3 są pomijane. Gdy są zdjęcia, użyj Auta.'),
                                     ('Które serwisy?',
                                      'Publiczne filmy z dźwiękiem z 12 obsługiwanych serwisów możesz mieszać.'),
                                     ('Czy zostaje obraz?', 'Nie. Dźwięk (MP3) to tylko dźwięk.')]},
        '/youtube-to-mp3/': {'title': 'YouTube do MP3: dźwięk z wielu filmów',
                             'desc': 'Dźwięk z publicznych filmów i Shorts YouTube, 192 kbps MP3, do 33 w ZIP-ie. '
                                     'Playlisty strona nie przegląda. Dźwięk z innych serwisów możesz dodać do '
                                     'listy.',
                             'h1': 'YouTube do MP3, <span class="m">wielu naraz</span>',
                             'lead': 'Wklej publiczne linki YouTube, wybierz „Dźwięk (MP3)”, a publiczna ścieżka '
                                     'trafi do ZIP-a w 192 kbps. Całej playlisty strona nie przegląda. To samo '
                                     'narzędzie jest powyżej.',
                             'crumb': 'YouTube do MP3',
                             'tool': True,
                             'howto': [('Skopiuj każdy film albo Shorts',
                                        'Weź publiczny adres watch, youtu.be albo Shorts.'),
                                       ('Wybierz Dźwięk (MP3)', 'Ustaw format na „Dźwięk (MP3)”. Do 33 pozycji.'),
                                       ('Zapisz ZIP',
                                        'Naciśnij „Pobierz”. Obraz nie zostaje, tylko pliki dźwięku.')],
                             'sections': [['Tylko publiczna ścieżka, playlisty nie są przeglądane',
                                           'Ograniczenie wieku wymagające logowania Google, treści dla członków i '
                                           'prywatne filmy są pomijane. Link playlisty to tylko dźwięk tego '
                                           'jednego filmu. Wklej każdy potrzebny tytuł.'],
                                          ['Jakość, długość, inne serwisy',
                                           '192 kbps. Darmowo około 10 minut, Premium około 60. Na tę samą listę '
                                           'możesz dodać publiczne filmy TikToka albo Vimeo i zapisać sam dźwięk w '
                                           'tym samym formacie.']],
                             'faq': [('Cała playlista jednym MP3?', 'Nie. Wklej link każdego filmu.'),
                                     ('Jakość?', '192 kbps. Wyżej jej nie podnosimy.'),
                                     ('Shorts też?', 'Tak. Jeśli są publiczne, zapisuje się tylko dźwięk.'),
                                     ('Inne serwisy w tym samym ZIP-ie?', 'Tak. Zostaw format Dźwięk (MP3).')]},
        '/tiktok-to-mp3/': {'title': 'TikTok do MP3: dźwięk z publicznych filmów',
                            'desc': 'Dźwięk z publicznych filmów TikToka, 192 kbps MP3, do 33 w ZIP-ie. Wiersze ze '
                                    'slajdami są pomijane. Dźwięk z YouTube możesz dodać do listy.',
                            'h1': 'TikTok do MP3, <span class="m">wielu naraz</span>',
                            'lead': 'Wklej publiczne linki TikToka, wybierz „Dźwięk (MP3)”, a publiczna ścieżka '
                                    'trafi do ZIP-a w 192 kbps. Nieruchome slajdy są pomijane. To samo narzędzie '
                                    'jest powyżej.',
                            'crumb': 'TikTok do MP3',
                            'tool': True,
                            'howto': [('Skopiuj publiczny film',
                                       'Weź adres TikToka z dźwiękiem. Może być vm.tiktok.com.'),
                                      ('Wybierz Dźwięk (MP3)',
                                       'Ustaw format na „Dźwięk (MP3)”. Przy wielu slajdach lepiej sprawdzi się '
                                       'Auto.'),
                                      ('Zapisz ZIP',
                                       'Naciśnij „Pobierz”. Do archiwum trafiają tylko pliki dźwięku.')],
                            'sections': [['Tylko dźwięk filmu, slajdy są pomijane',
                                          'Chodzi o ścieżkę publicznych filmów. Przy slajdach ze zdjęciami często '
                                          'nie ma dźwięku do zapisania, więc ten wiersz jest pomijany. Prywatne '
                                          'treści i Stories odpadają.'],
                                         ['Jakość i inne serwisy',
                                          '192 kbps. Darmowo około 10 minut, Premium około 60. W tym samym ZIP-ie '
                                          'może być dźwięk z YouTube albo Instagrama. Znak wodny dotyczy tylko '
                                          'zapisu obrazu.']],
                            'faq': [('Dźwięk ze slajdów?',
                                     'Wiele wierszy ze slajdami jest pomijanych. Jeśli chcesz też obrazy, użyj '
                                     'Auta.'),
                                    ('Jakość?', '192 kbps.'),
                                    ('YouTube razem?', 'Tak. Format zostaje Dźwięk (MP3).'),
                                    ('Stories?', 'Nieobsługiwane.')]},
        '/vimeo-to-mp3/': {'title': 'Vimeo do MP3: dźwięk z publicznych filmów',
                           'desc': 'Dźwięk z publicznych filmów Vimeo, 192 kbps MP3, do 33 w ZIP-ie. Filmy z '
                                   'hasłem odpadają. Dźwięk z YouTube możesz dodać do listy.',
                           'h1': 'Vimeo do MP3, <span class="m">wielu naraz</span>',
                           'lead': 'Wklej publiczne linki Vimeo, wybierz „Dźwięk (MP3)”, a publiczna ścieżka trafi '
                                   'do ZIP-a w 192 kbps. Filmy z hasłem i prywatne są pomijane. To samo narzędzie '
                                   'jest powyżej.',
                           'crumb': 'Vimeo do MP3',
                           'tool': True,
                           'howto': [('Skopiuj publiczny link vimeo.com',
                                      'Weź adres filmu, który gra bez logowania.'),
                                     ('Wybierz Dźwięk (MP3)', 'Ustaw format na „Dźwięk (MP3)”. Do 33 pozycji.'),
                                     ('Zapisz ZIP', 'Naciśnij „Pobierz”. Obraz nie zostaje, tylko dźwięk.')],
                           'sections': [['Publiczna ścieżka bez hasła',
                                         'Strona nie loguje się do Vimeo. Filmy z hasłem, prywatne i widoczne po '
                                         'zalogowaniu są pomijane.'],
                                        ['Jakość, długość, inne serwisy',
                                         '192 kbps. Darmowo około 10 minut, Premium około 60. Na tę samą listę '
                                         'możesz dodać publiczne filmy YouTube albo Dailymotion. Jeśli autor '
                                         'ogranicza pobieranie, powód widać w wierszu.']],
                           'faq': [('Film z hasłem?', 'Nie. Nie ma pola na hasło.'),
                                   ('Jakość?', '192 kbps.'),
                                   ('YouTube razem?', 'Tak. Jeden ZIP.'),
                                   ('Limit długości?', 'Darmowo około 10 minut, Premium około 60.')]},
        '/instagram-to-mp3/': {'title': 'Instagram do MP3: dźwięk z Reels i filmów',
                               'desc': 'Dźwięk z publicznych Reels i filmów Instagrama, 192 kbps MP3, do 33 w '
                                       'ZIP-ie. Zdjęcia są pomijane. Stories odpadają.',
                               'h1': 'Instagram do MP3, <span class="m">wielu naraz</span>',
                               'lead': 'Wklej publiczne Reels albo filmy, wybierz „Dźwięk (MP3)”, a publiczna '
                                       'ścieżka trafi do ZIP-a w 192 kbps. Zdjęcia i nieruchome slajdy karuzeli są '
                                       'pomijane. Stories odpadają. To samo narzędzie jest powyżej.',
                               'crumb': 'Instagram do MP3',
                               'tool': True,
                               'howto': [('Skopiuj publiczny Reel albo film',
                                          'Weź adres publicznego posta z dźwiękiem.'),
                                         ('Wybierz Dźwięk (MP3)',
                                          'Ustaw format na „Dźwięk (MP3)”. Przy wielu zdjęciach lepiej sprawdzi '
                                          'się Auto.'),
                                         ('Zapisz ZIP', 'Naciśnij „Pobierz”. Zostają tylko pliki dźwięku.')],
                               'sections': [['Tylko dźwięk filmu, zdjęcia i Stories odpadają',
                                             'Publiczne Reels i posty z filmem. Posty tylko ze zdjęciami i '
                                             'nieruchome slajdy karuzeli są pomijane. Stories, Highlights i '
                                             'prywatne treści odpadają, bo strona się nie loguje.'],
                                            ['Jakość i inne serwisy',
                                             '192 kbps. Długość to około 10 minut za darmo i około 60 w Premium. W '
                                             'tym samym ZIP-ie może być dźwięk z TikToka albo YouTube.']],
                               'faq': [('Posty ze zdjęciami?', 'W MP3 są pomijane.'),
                                       ('Dźwięk ze Stories?', 'Nie. Stories i Highlights nie są obsługiwane.'),
                                       ('Jakość?', '192 kbps.'),
                                       ('Inne serwisy?', 'Tak. Format zostaje Dźwięk (MP3).')]},
        '/facebook-to-mp3/': {'title': 'Facebook do MP3: dźwięk z publicznych filmów',
                              'desc': 'Dźwięk z publicznych filmów Facebooka, 192 kbps MP3, do 33 w ZIP-ie. Treści '
                                      'prywatne i grupowe odpadają. Dźwięk z innych serwisów możesz dodać do '
                                      'listy.',
                              'h1': 'Facebook do MP3, <span class="m">wielu naraz</span>',
                              'lead': 'Wklej publiczne filmy z Facebooka, wybierz „Dźwięk (MP3)”, a publiczna '
                                      'ścieżka trafi do ZIP-a w 192 kbps. Posty tylko dla znajomych i zamknięte '
                                      'grupy są pomijane. To samo narzędzie jest powyżej.',
                              'crumb': 'Facebook do MP3',
                              'tool': True,
                              'howto': [('Skopiuj publiczny film',
                                         'Weź facebook.com albo fb.watch otwierany bez logowania.'),
                                        ('Wybierz Dźwięk (MP3)', 'Ustaw format na „Dźwięk (MP3)”. Do 33 pozycji.'),
                                        ('Zapisz ZIP', 'Naciśnij „Pobierz”. Zostaje tylko plik dźwięku.')],
                              'sections': [['Tylko dźwięk publicznych filmów',
                                            'Chodzi o filmy, które otworzy każdy. Posty tylko ze zdjęciami są '
                                            'pomijane. Stories, treści prywatne i grupowe odpadają. Facebook bywa '
                                            'odrzucać adresy centrów danych; powód widać w wierszu.'],
                                           ['Jakość i inne serwisy',
                                            '192 kbps. Darmowo około 10 minut, Premium około 60. Na tę samą listę '
                                            'możesz dodać publiczne filmy YouTube albo Instagrama.']],
                              'faq': [('Prywatny film?', 'Nie. Strona się nie loguje, więc się nie otworzy.'),
                                      ('Posty ze zdjęciami?', 'W MP3 są pomijane.'),
                                      ('Jakość?', '192 kbps.'),
                                      ('Inne serwisy?', 'Tak. Jeden ZIP.')]},
        '/facebook-photo-downloader/': {'title': 'Downloader zdjęć Facebook: publiczne zdjęcia hurtowo',
                                        'desc': 'Publiczne zdjęcia z Facebooka, do 33 w ZIP-ie. Całego albumu '
                                                'strona nie przegląda. Treści prywatne i grupowe odpadają.',
                                        'h1': 'Zdjęcia Facebooka <span class="m">wielu naraz</span>',
                                        'lead': 'Wklej publiczne posty ze zdjęciami i zapisz je jako obrazy w '
                                                'ZIP-ie. Link albumu nie otwiera całej zawartości. To samo '
                                                'narzędzie jest powyżej.',
                                        'crumb': 'Zdjęcia Facebook',
                                        'tool': True,
                                        'howto': [('Skopiuj każde publiczne zdjęcie',
                                                   'Weź adres posta otwieranego bez logowania.'),
                                                  ('Zrób listę', 'Do 33 pozycji. Zostaw Auto.'),
                                                  ('Zapisz ZIP',
                                                   'Naciśnij „Pobierz”. Każde publiczne zdjęcie to plik obrazu.')],
                                        'sections': [['Post po poście, nie cały album',
                                                      'Wklej każdy potrzebny post ze zdjęciem. Jeden link albumu '
                                                      'nie ściąga całości. Treści tylko dla znajomych, zamknięte '
                                                      'grupy i Stories są pomijane. Dźwięk (MP3) pomija nieruchome '
                                                      'zdjęcia.'],
                                                     ['Zdjęcia z innych serwisów',
                                                      'Publiczne obrazy z Instagrama, Flickra i Imgura mogą być w '
                                                      'tym samym ZIP-ie. Facebook bywa odrzucać centra danych; '
                                                      'przeczytaj powód w nieudanym wierszu i spróbuj ponownie '
                                                      'tylko te linki.']],
                                        'faq': [('Cały album?', 'Nie. Wklej link każdego posta.'),
                                                ('Czy potrzebuję konta?', 'Nie. Tylko publiczne zdjęcia.'),
                                                ('MP3?', 'Zdjęcia są pomijane. Użyj Auta.'),
                                                ('Inne serwisy?', 'Tak. Jeden ZIP.')]},
        '/reddit-image-downloader/': {'title': 'Downloader obrazów Reddit: publiczne obrazy hurtowo',
                                      'desc': 'Publiczne obrazy i galerie z Reddita, do 33 w ZIP-ie. Sam tekst nie '
                                              'daje pliku. Obrazy z Imgura możesz dodać do tej samej listy.',
                                      'h1': 'Obrazy Reddita <span class="m">wielu naraz</span>',
                                      'lead': 'Wklej publiczne posty z obrazami albo galerie i zapisz obrazy w '
                                              'ZIP-ie. Galeria daje plik na każdy publiczny slajd. Sam tekst nie '
                                              'daje pliku. To samo narzędzie jest powyżej.',
                                      'crumb': 'Obrazy Reddit',
                                      'tool': True,
                                      'howto': [('Skopiuj link posta z obrazem', 'Weź publiczny adres reddit.com.'),
                                                ('Zrób listę', 'Do 33 pozycji. Zostaw Auto.'),
                                                ('Zapisz ZIP',
                                                 'Naciśnij „Pobierz”. Galeria rozdziela się na slajdy.')],
                                      'sections': [['Tylko obrazy i galerie, nie sam tekst',
                                                    'Chodzi o obrazy i galerie. Sam tekst albo sam link zewnętrzny '
                                                    'trafia do failures.txt. Całej społeczności strona nie '
                                                    'przegląda.'],
                                                   ['Slajdy i inne serwisy',
                                                    'W Autcie każdy publiczny obraz galerii to osobny plik, w '
                                                    'oryginalnej kolejności. MP3 pomija nieruchome zdjęcia. Imgur '
                                                    'i Flickr mogą być w tym samym ZIP-ie.']],
                                      'faq': [('Post tekstowy?',
                                               'Plik nie powstaje, wiersz trafia do failures.txt.'),
                                              ('Czy galeria się rozdziela?',
                                               'Tak. Każdy publiczny slajd osobno, w tej samej kolejności.'),
                                              ('Cała społeczność?', 'Nie. Wklej link każdego posta.'),
                                              ('Imgur razem?', 'Tak. Zostaw Auto.')]},
        '/pinterest-video-downloader/': {'title': 'Downloader filmów Pinterest: filmy z pinów hurtowo',
                                         'desc': 'Publiczne piny wideo Pinteresta, do 33 w ZIP-ie. Całej tablicy '
                                                 'strona nie przegląda. Piny ze zdjęciami i inne filmy możesz '
                                                 'dodać do listy.',
                                         'h1': 'Filmy Pinteresta <span class="m">wielu naraz</span>',
                                         'lead': 'Wklej publiczne piny z filmem i zapisz je jako MP4 w ZIP-ie. '
                                                 'Tablic i profili strona nie przegląda. Gdy dodajesz piny ze '
                                                 'zdjęciami, zostaw Auto. To samo narzędzie jest powyżej.',
                                         'crumb': 'Filmy Pinterest',
                                         'tool': True,
                                         'howto': [('Skopiuj link pina z filmem',
                                                    'Otwórz stronę publicznego pina, nie tablicy.'),
                                                   ('Zrób listę',
                                                    'Do 33 pozycji. Gdy są piny ze zdjęciami, zostaw Auto.'),
                                                   ('Zapisz ZIP',
                                                    'Naciśnij „Pobierz”. Film to MP4, pin ze zdjęciem to obraz.')],
                                         'sections': [['Pin po pinie, nie cała tablica',
                                                       'Wklej każdy potrzebny pin z filmem. Tablic i wyszukiwania '
                                                       'strona nie przegląda. Piny wymagające logowania się nie '
                                                       'otworzą. Darmowo 720p i około 10 minut.'],
                                                      ['Dźwięk i inne serwisy',
                                                       'Sam dźwięk to Dźwięk (MP3), 192 kbps. W tym samym ZIP-ie '
                                                       'mogą być publiczne filmy YouTube albo TikToka. „Publiczny '
                                                       'pin” to nie zgoda na dowolny użytek.']],
                                         'faq': [('Cała tablica?', 'Nie. Wklej link każdego pina.'),
                                                 ('Piny ze zdjęciami w tym samym ZIP-ie?', 'Tak, w Autcie.'),
                                                 ('Tylko dźwięk?', 'Wybierz Dźwięk (MP3).'),
                                                 ('Piny wymagające logowania?', 'Nie otworzą się.')]},
        '/twitter-photo-downloader/': {'title': 'Downloader zdjęć X (Twitter): publiczne zdjęcia hurtowo',
                                       'desc': 'Zdjęcia z publicznych postów X, do 33 w ZIP-ie. Kilka zdjęć to '
                                               'osobne pliki. Działa x.com i twitter.com.',
                                       'h1': 'Zdjęcia X <span class="m">wielu naraz</span>',
                                       'lead': 'Wklej publiczne posty ze zdjęciami i zapisz je jako obrazy w '
                                               'ZIP-ie. Przy kilku zdjęciach w jednym poście każde jest osobnym '
                                               'plikiem. Chronione konta odpadają. To samo narzędzie jest powyżej.',
                                       'crumb': 'Zdjęcia X',
                                       'tool': True,
                                       'howto': [('Skopiuj link posta ze zdjęciem',
                                                  'Weź publiczny adres x.com albo twitter.com.'),
                                                 ('Zrób listę', 'Do 33 pozycji. Zostaw Auto.'),
                                                 ('Zapisz ZIP',
                                                  'Naciśnij „Pobierz”. Każde publiczne zdjęcie to osobny plik.')],
                                       'sections': [['Zdjęcia z postów, nie cały profil',
                                                     'Chodzi o publiczne załączniki. Sam tekst nie daje pliku. '
                                                     'Chronionych kont i całego profilu strona nie otwiera.'],
                                                    ['Kilka zdjęć i inne serwisy',
                                                     'Kilka zdjęć idzie osobno, w oryginalnej kolejności. MP3 '
                                                     'pomija nieruchome zdjęcia. Publiczne obrazy z Instagrama '
                                                     'albo Reddita mogą być w tym samym ZIP-ie.']],
                                       'faq': [('x.com i twitter.com?', 'Tak, oba.'),
                                               ('Czy kilka zdjęć się rozdziela?',
                                                'Tak. Każde publiczne zdjęcie osobno, w tej samej kolejności.'),
                                               ('Chronione konto?', 'Nie. Strona się nie loguje.'),
                                               ('Cały profil?', 'Nie. Wklej link każdego posta.')]},
        '/tiktok-photo-downloader/': {'title': 'Downloader zdjęć TikTok: slajdy hurtowo',
                                      'desc': 'Publiczne slajdy TikToka, do 33 w ZIP-ie. Każdy publiczny slajd to '
                                              'osobny obraz. Zwykłe filmy możesz dodać do tej samej listy.',
                                      'h1': 'Slajdy zdjęć TikToka <span class="m">wielu naraz</span>',
                                      'lead': 'Wklej publiczne posty ze zdjęciami, a Auto zapisze każdy publiczny '
                                              'slajd jako obraz w ZIP-ie. Możesz dodać zwykłe filmy TikToka. To '
                                              'samo narzędzie jest powyżej.',
                                      'crumb': 'Zdjęcia TikTok',
                                      'tool': True,
                                      'howto': [('Skopiuj link posta ze slajdami',
                                                 'Weź adres publicznego posta ze zdjęciami.'),
                                                ('Zrób listę', 'Do 33 pozycji. Zostaw Auto.'),
                                                ('Zapisz ZIP',
                                                 'Naciśnij „Pobierz”. Każdy publiczny slajd to osobny obraz.')],
                                      'sections': [['Slajd po slajdzie, nie Stories',
                                                    'Publiczne slajdy ze zdjęciami. Każdy slajd to osobny plik. '
                                                    'Stories nie są obsługiwane. Prywatne treści są pomijane. '
                                                    'Dźwięk (MP3) pomija nieruchome zdjęcia, więc przy slajdach '
                                                    'zostaw Auto.'],
                                                   ['Mieszanie z filmami',
                                                    'Na tę samą listę możesz dodać zwykłe filmy TikToka albo '
                                                    'karuzele Instagrama. W Autcie film zostaje MP4, a slajd '
                                                    'obrazem.']],
                                      'faq': [('Czy każdy slajd jest osobno?',
                                               'Tak. W Autcie każdy publiczny slajd to osobny plik.'),
                                              ('Stories?', 'Nieobsługiwane.'),
                                              ('MP3?', 'Nieruchome zdjęcia są pomijane. Użyj Auta.'),
                                              ('Zwykłe filmy też?', 'Tak. Trafiają do tego samego ZIP-a.')]}},
 'nl': {'/instagram-reels-downloader/': {'title': 'Instagram Reels-downloader: meerdere Reels tegelijk',
                                         'desc': 'Openbare Instagram Reels, tot 33 in een ZIP als MP4 of MP3. '
                                                 'Stories en Highlights vallen af. Andere sites kun je aan '
                                                 'dezelfde lijst toevoegen.',
                                         'h1': 'Reels-downloader voor <span class="m">meerdere links '
                                               'tegelijk</span>',
                                         'lead': 'Plak openbare Instagram Reels en sla ze op in één ZIP. De site '
                                                 'logt niet in, dus Stories, Highlights en privé-Reels vallen af. '
                                                 'Hetzelfde hulpmiddel staat hierboven.',
                                         'crumb': 'Instagram Reels-downloader',
                                         'tool': True,
                                         'howto': [('Kopieer de Reel-link',
                                                    'Kopieer het adres van een openbare Reel, niet het profiel.'),
                                                   ('Zet de links in de lijst',
                                                    'Tot 33 op de gratis site. Foto’s of andere sites mogen '
                                                    'ernaast; laat Auto dan aan.'),
                                                   ('Download de ZIP',
                                                    'Laat Auto of Video (MP4) staan, of kies Audio (MP3), en druk '
                                                    'op “Downloaden”.')],
                                         'sections': [['Alleen openbare Reels',
                                                       'Een Reel die zonder account zichtbaar is, kan als MP4 in '
                                                       'de ZIP komen. Stories en Highlights worden niet '
                                                       'ondersteund. Een profiellink haalt niet alle Reels op: '
                                                       'plak elke Reel apart.'],
                                                      ['Kwaliteit en audio',
                                                       'Gratis tot 720p op de korte zijde en ongeveer 10 minuten. '
                                                       'Audio (MP3) haalt het openbare spoor als 192 kbps. Als de '
                                                       'lijst ook foto’s bevat, laat je Auto aan, anders worden '
                                                       'die rijen bij MP3 overgeslagen.']],
                                         'faq': [('Ook Stories?',
                                                  'Nee. Alleen openbare Reels en andere ondersteunde openbare '
                                                  'media in de lijst.'),
                                                 ('Een heel profiel?',
                                                  'Nee. Elke Reel heeft een eigen link nodig.'),
                                                 ('MP3 van een Reel?', 'Ja, kies Audio (MP3) voor 192 kbps.'),
                                                 ('Andere netwerken ernaast?', 'Ja. Eén ZIP.')]},
        '/instagram-photo-downloader/': {'title': 'Instagram-fotodownloader: meerdere foto’s tegelijk',
                                         'desc': 'Openbare Instagram-foto’s en carrousels, tot 33 in een ZIP. '
                                                 'Stories en Highlights vallen af. Laat Auto aan; MP3 slaat '
                                                 'stilstaande beelden over.',
                                         'h1': 'Instagram-fotodownloader voor <span class="m">meerdere foto’s '
                                               'tegelijk</span>',
                                         'lead': 'Plak openbare Instagram-foto’s of carrousels en sla de beelden '
                                                 'op in één ZIP. Stories en Highlights vallen af. Laat “Auto '
                                                 '(video of foto’s)” aan. Hetzelfde hulpmiddel staat hierboven.',
                                         'crumb': 'Instagram-fotodownloader',
                                         'tool': True,
                                         'howto': [('Kopieer de fotolink',
                                                    'Kopieer het adres van een openbare foto of carrousel.'),
                                                   ('Maak een lijst',
                                                    'Tot 33 items. Reels of andere sites mogen in dezelfde lijst.'),
                                                   ('Laat Auto aan en download',
                                                    'Kies geen Audio (MP3): stilstaande foto’s worden dan '
                                                    'overgeslagen. Druk op “Downloaden”.')],
                                         'sections': [['Foto’s en carrousels, geen Stories',
                                                       'Een openbare foto wordt een afbeelding. Een carrousel '
                                                       'geeft een bestand per openbare dia. Stories en Highlights '
                                                       'opent de site niet, omdat ze niet inlogt. Privé-accounts '
                                                       'vallen af.'],
                                                      ['Waarom Auto en niet MP3',
                                                       'Audio (MP3) is bedoeld voor een openbaar geluidsspoor van '
                                                       'een video. Stilstaande foto’s en dia’s worden in die modus '
                                                       'overgeslagen. Laat Auto staan als de lijst foto’s bevat.']],
                                         'faq': [('Werken Stories?', 'Nee.'),
                                                 ('Carrousel: hoeveel bestanden?', 'Eén per openbare dia.'),
                                                 ('Mag ik Reels in dezelfde lijst zetten?', 'Ja, met Auto aan.'),
                                                 ('MP3 van een foto?',
                                                  'Nee. Een stilstaand beeld heeft geen geluidsspoor.')]},
        '/instagram-carousel-downloader/': {'title': 'Instagram-carrouseldownloader: elke dia apart',
                                            'desc': 'Openbare Instagram-carrousels, één bestand per openbare dia, '
                                                    'tot 33 posts in een ZIP. Stories vallen af. Laat Auto aan.',
                                            'h1': 'Carrouseldownloader voor <span class="m">meerdere posts '
                                                  'tegelijk</span>',
                                            'lead': 'Plak openbare Instagram-carrousels; elke openbare dia wordt '
                                                    'een eigen bestand in de ZIP. Stories en Highlights vallen af. '
                                                    'Hetzelfde hulpmiddel staat hierboven.',
                                            'crumb': 'Instagram-carrouseldownloader',
                                            'tool': True,
                                            'howto': [('Kopieer de carrousellink',
                                                       'Kopieer het adres van de openbare carrouselpost, niet het '
                                                       'profiel.'),
                                                      ('Zet meerdere carrousels in de lijst',
                                                       'Tot 33 posts op de gratis site. Elke post kan meerdere '
                                                       'bestanden geven.'),
                                                      ('Download met Auto',
                                                       'Laat “Auto (video of foto’s)” staan en druk op '
                                                       '“Downloaden”.')],
                                            'sections': [['Eén bestand per openbare dia',
                                                          'De site splitst een openbare carrousel in aparte '
                                                          'bestanden, foto of video, afhankelijk van de dia. '
                                                          'Verborgen of verwijderde dia’s komen niet mee. Een '
                                                          'profiel wordt niet als album afgelopen.'],
                                                         ['Bulk van meerdere carrousels',
                                                          'Elke carrouselpost telt als één link in de limiet van '
                                                          '33, ook als die post meerdere bestanden oplevert. Je '
                                                          'kunt losse foto’s of Reels in dezelfde lijst zetten. '
                                                          'Laat Auto aan.']],
                                            'faq': [('Telt elke dia als een link?',
                                                     'Nee. De post telt als één link; de dia’s worden extra '
                                                     'bestanden in de ZIP.'),
                                                    ('Stories?', 'Nee.'),
                                                    ('Gemengde foto en video in één carrousel?',
                                                     'Ja, Auto bewaart elk openbaar item in het juiste formaat.'),
                                                    ('Andere sites ernaast?', 'Ja.')]},
        '/youtube-shorts-downloader/': {'title': 'YouTube Shorts-downloader: meerdere Shorts tegelijk',
                                        'desc': 'Openbare YouTube Shorts, tot 33 in een ZIP. Gratis tot 720p op de '
                                                'korte zijde (720×1280). Een afspeellijst loopt de site niet af.',
                                        'h1': 'Shorts-downloader voor <span class="m">meerdere links '
                                              'tegelijk</span>',
                                        'lead': 'Plak openbare YouTube Shorts en sla ze op als MP4 of MP3 in één '
                                                'ZIP. De gratis 720p-limiet geldt op de korte zijde, dus 720×1280 '
                                                'voor een verticale Short. Hetzelfde hulpmiddel staat hierboven.',
                                        'crumb': 'YouTube Shorts-downloader',
                                        'tool': True,
                                        'howto': [('Kopieer de Short-link',
                                                   'Kopieer het adres van de Short zelf, niet alleen de '
                                                   'afspeellijst of het kanaal.'),
                                                  ('Maak een lijst',
                                                   'Tot 33 Shorts, eventueel naast gewone YouTube-video’s of '
                                                   'andere sites.'),
                                                  ('Download MP4 of MP3',
                                                   'Laat Auto of Video (MP4) staan, of kies Audio (MP3), en druk '
                                                   'op “Downloaden”.')],
                                        'sections': [['720p op de korte zijde',
                                                      'Bij een verticale Short is de gratis limiet 720×1280: de '
                                                      'limiet zit op de korte zijde, niet op 720p in de hoogte. '
                                                      'Premium kan 1080p geven als de bron dat heeft. '
                                                      'Leeftijdsbeperkte Shorts die een Google-aanmelding vragen, '
                                                      'worden overgeslagen.'],
                                                     ['Geen hele Shorts-afspeellijst',
                                                      'Een playlist- of kanaallink opent niet alle Shorts. Plak '
                                                      'elke Short die je nodig hebt. Geslaagde bestanden komen in '
                                                      'één ZIP; mislukte rijen staan in failures.txt.']],
                                        'faq': [('Is 720p dan 720 breed of hoog?',
                                                 'De limiet is de korte zijde. Verticaal is dat 720×1280.'),
                                                ('Eén afspeellijst voor alle Shorts?',
                                                 'Nee. Elke Short heeft een eigen link nodig.'),
                                                ('Ook MP3?', 'Ja, 192 kbps van het openbare spoor.'),
                                                ('Gewone video’s ernaast?', 'Ja.')]},
        '/youtube-video-downloader/': {'title': 'YouTube-videodownloader: lange video’s in bulk',
                                       'desc': 'Openbare YouTube-video’s, tot 33 in een ZIP als MP4 of MP3. Gratis '
                                               'tot 720p en ongeveer 10 minuten. Een playlistlink opent niet '
                                               'alles.',
                                       'h1': 'YouTube-videodownloader voor <span class="m">meerdere links '
                                             'tegelijk</span>',
                                       'lead': 'Plak openbare YouTube-video’s en sla ze op als MP4 of als MP3 van '
                                               '192 kbps. Een afspeellijst of kanaal wordt niet als collectie '
                                               'afgelopen. Hetzelfde hulpmiddel staat hierboven.',
                                       'crumb': 'YouTube-videodownloader',
                                       'tool': True,
                                       'howto': [('Kopieer de videolink',
                                                  'Kopieer het adres van de openbare video, niet alleen de '
                                                  'afspeellijst.'),
                                                 ('Zet tot 33 links in de lijst',
                                                  'Shorts of andere sites mogen in dezelfde lijst.'),
                                                 ('Kies het formaat en download',
                                                  'Auto of Video (MP4) voor het beeld, Audio (MP3) voor alleen '
                                                  'geluid, daarna “Downloaden”.')],
                                       'sections': [['Lange video’s en de tijdslimiet',
                                                     'Op de gratis site is een video ongeveer 10 minuten. Een '
                                                     'langere openbare video kan in die modus mislukken of niet '
                                                     'volledig binnenkomen; Premium verhoogt dat tot ongeveer 60 '
                                                     'minuten. Kwaliteit is gratis tot 720p, Premium tot 1080p als '
                                                     'de bron dat heeft.'],
                                                    ['Geen playlist-crawl, wel mixen',
                                                     'Plak elke video apart. Je kunt Shorts, TikTok of Instagram '
                                                     'in dezelfde lijst zetten. Video’s met een leeftijdsbeperking '
                                                     'die een Google-aanmelding vragen, worden overgeslagen.']],
                                       'faq': [('Werkt een video van 20 minuten gratis?',
                                                'De gratis limiet is ongeveer 10 minuten. Daarvoor is Premium '
                                                'bedoeld (ongeveer 60 minuten).'),
                                               ('Playlist in één keer?', 'Nee. Elke video apart plakken.'),
                                               ('1080p?', 'Bij Premium, als de bron 1080p heeft.'),
                                               ('Shorts in dezelfde ZIP?', 'Ja.')]},
        '/mp3-downloader/': {'title': 'MP3-downloader: audio van meerdere video’s tegelijk',
                             'desc': 'Audio van openbare video’s op YouTube, TikTok, Vimeo, Instagram en Facebook, '
                                     '192 kbps MP3, tot 33 in een ZIP. Stilstaande foto’s worden overgeslagen.',
                             'h1': 'MP3 uit <span class="m">meerdere links tegelijk</span>',
                             'lead': 'Plak openbare video’s, kies “Audio (MP3)”, en het openbare spoor komt als '
                                     'MP3 van 192 kbps in de ZIP. Rijen met foto’s en stilstaande dia’s worden '
                                     'overgeslagen. Hetzelfde hulpmiddel staat hierboven.',
                             'crumb': 'MP3-downloader',
                             'tool': True,
                             'howto': [('Plak openbare videolinks',
                                        'YouTube, TikTok, Vimeo, Instagram, Facebook en andere ondersteunde '
                                        'videosites. Foto’s in deze modus overslaan.'),
                                       ('Kies Audio (MP3)',
                                        'Niet Auto, tenzij je ook beelden wilt bewaren. MP3 is 192 kbps van het '
                                        'openbare spoor.'),
                                       ('Download de ZIP',
                                        'Druk op “Downloaden”. Geslaagde audiobestanden komen in één archief.')],
                             'sections': [['192 kbps van het openbare spoor',
                                           'De site maakt geen hogere bitrate dan 192 kbps en verzint geen spoor '
                                           'dat niet openbaar is. Privévideo’s, wachtwoordvideo’s en '
                                           'leeftijdsbeperkte YouTube-items die een Google-aanmelding vragen, '
                                           'vallen af.'],
                                          ['Foto’s worden overgeslagen',
                                           'Een stilstaande foto, een fotodia of een carrousel zonder geluid '
                                           'levert in de MP3-modus geen bestand op. Zet die items in een aparte '
                                           'lijst met Auto, of laat video’s en foto’s niet door elkaar lopen in '
                                           'deze modus.']],
                             'faq': [('Is het altijd 192 kbps?', 'Ja, van het openbare spoor, niet hoger.'),
                                     ('Werkt een foto in deze modus?', 'Nee. Die rij wordt overgeslagen.'),
                                     ['Welke sites?',
                                      'Onder andere YouTube, TikTok, Vimeo, Instagram en Facebook, als de video '
                                      'openbaar is.'],
                                     ('Hoeveel links?',
                                      'Gratis 33, Premium 100, met de gewone tijds- en uurlimieten.')]},
        '/youtube-to-mp3/': {'title': 'YouTube naar MP3: meerdere video’s tegelijk',
                             'desc': 'Openbare YouTube-video’s en Shorts naar MP3 van 192 kbps, tot 33 in een ZIP. '
                                     'Afspeellijsten en leeftijdsbeperkte items die inloggen vragen, vallen af.',
                             'h1': 'YouTube naar MP3 voor <span class="m">meerdere links tegelijk</span>',
                             'lead': 'Plak openbare YouTube-video’s of Shorts, kies “Audio (MP3)” en sla 192 '
                                     'kbps-bestanden op in één ZIP. Een afspeellijst wordt niet als collectie '
                                     'afgelopen. Hetzelfde hulpmiddel staat hierboven.',
                             'crumb': 'YouTube naar MP3',
                             'tool': True,
                             'howto': [('Kopieer openbare YouTube-links',
                                        'Video’s of Shorts, elk als eigen link. Geen playlistlink voor de hele '
                                        'set.'),
                                       ('Kies Audio (MP3)',
                                        'Het openbare spoor wordt 192 kbps. Beeld wordt niet bewaard in deze '
                                        'modus.'),
                                       ('Download de ZIP',
                                        'Druk op “Downloaden” en bewaar het archief in de browser.')],
                             'sections': [['Alleen het openbare spoor',
                                           'Er komt geen hogere bitrate dan 192 kbps, en geen spoor uit een privé- '
                                           'of leeftijdsbeperkte video die een Google-aanmelding vraagt. Die rijen '
                                           'worden overgeslagen.'],
                                          ['Tijdslimiet en mixen',
                                           'Gratis ongeveer 10 minuten per video, Premium ongeveer 60. Je kunt '
                                           'TikTok of Vimeo in dezelfde MP3-lijst zetten. Wil je ook het beeld, '
                                           'gebruik dan Auto of Video (MP4) in een aparte taak.']],
                             'faq': [('Ook Shorts naar MP3?', 'Ja, als ze openbaar zijn.'),
                                     ('Playlist in één keer?', 'Nee. Elke video apart.'),
                                     ('Hogere bitrate dan 192?', 'Nee.'),
                                     ('Blijft de video ook bewaard?',
                                      'Niet in de MP3-modus. Gebruik Auto of MP4 als je het beeld wilt.')]},
        '/tiktok-to-mp3/': {'title': 'TikTok naar MP3: geluid van meerdere video’s',
                            'desc': 'Openbaar TikTok-geluid als MP3 van 192 kbps, tot 33 in een ZIP. Stilstaande '
                                    'fotodia’s worden overgeslagen. Andere videosites kun je mengen.',
                            'h1': 'TikTok naar MP3 voor <span class="m">meerdere links tegelijk</span>',
                            'lead': 'Plak openbare TikTok-video’s, kies “Audio (MP3)” en sla het openbare spoor op '
                                    'als 192 kbps. Fotodia’s zonder geluidsspoor worden overgeslagen. Hetzelfde '
                                    'hulpmiddel staat hierboven.',
                            'crumb': 'TikTok naar MP3',
                            'tool': True,
                            'howto': [('Kopieer openbare TikTok-videolinks',
                                       'Gebruik video’s, niet alleen fotoposts, als je MP3 wilt.'),
                                      ('Kies Audio (MP3)',
                                       'Niet Auto, tenzij je ook beelden wilt. MP3 is 192 kbps.'),
                                      ('Download de ZIP',
                                       'Druk op “Downloaden”. Mislukte rijen, zoals dia’s zonder spoor, staan in '
                                       'failures.txt.')],
                            'sections': [['Geluid, geen watermerkvraag',
                                          'Deze pagina haalt het openbare audiospoor. Of de bijbehorende video een '
                                          'watermerk zou hebben, is hier niet aan de orde: je bewaart alleen de '
                                          'MP3 van 192 kbps.'],
                                         ['Fotodia’s overslaan',
                                          'Een TikTok met alleen stilstaande beelden levert in deze modus meestal '
                                          'geen bestand op. Gebruik de gewone TikTok-downloader met Auto als je de '
                                          'dia’s wilt. Andere videosites mogen in dezelfde MP3-lijst.']],
                            'faq': [('Werkt een fotodia naar MP3?', 'Meestal niet. Daar is Auto voor bedoeld.'),
                                    ('192 kbps?', 'Ja, niet hoger.'),
                                    ('YouTube ernaast in dezelfde MP3-lijst?',
                                     'Ja, als die video’s openbaar zijn.'),
                                    ('Een heel profiel?', 'Nee. Elke video apart plakken.')]},
        '/vimeo-to-mp3/': {'title': 'Vimeo naar MP3: meerdere video’s tegelijk',
                           'desc': 'Openbare Vimeo-video’s naar MP3 van 192 kbps, tot 33 in een ZIP. Video’s met '
                                   'een wachtwoord vallen af. Andere videosites kun je toevoegen.',
                           'h1': 'Vimeo naar MP3 voor <span class="m">meerdere links tegelijk</span>',
                           'lead': 'Plak openbare Vimeo-video’s, kies “Audio (MP3)” en sla 192 kbps-bestanden op. '
                                   'Video’s met een wachtwoord vallen af, omdat de site niet inlogt. Hetzelfde '
                                   'hulpmiddel staat hierboven.',
                           'crumb': 'Vimeo naar MP3',
                           'tool': True,
                           'howto': [('Kopieer een openbare Vimeo-link',
                                      'Alleen video’s die zonder wachtwoord zichtbaar zijn.'),
                                     ('Kies Audio (MP3)', 'Het openbare spoor wordt 192 kbps.'),
                                     ('Download de ZIP', 'Tot 33 links op de gratis site, daarna “Downloaden”.')],
                           'sections': [['Geen wachtwoord, geen privé',
                                         'De site vult geen wachtwoord in en logt niet in. Die rijen mislukken met '
                                         'een reden in de lijst. Openbare video’s kunnen als MP3, binnen de gewone '
                                         'tijds- en kwaliteitslimieten voor de duur van de bron.'],
                                        ['Zelfde hulpmiddel, andere modus',
                                         'Wil je het beeld bewaren, gebruik dan Auto of Video (MP4). In de '
                                         'MP3-modus komt alleen het geluid. YouTube of TikTok mag in dezelfde '
                                         'audio-lijst.']],
                           'faq': [('Video met wachtwoord?', 'Nee.'),
                                   ('Ook het beeld?', 'Niet in deze modus. Gebruik Auto of MP4.'),
                                   ('Bitrate?', '192 kbps.'),
                                   ('Andere sites?', 'Ja, als het openbare video’s zijn.')]},
        '/instagram-to-mp3/': {'title': 'Instagram naar MP3: Reels en video’s als audio',
                               'desc': 'Openbare Instagram Reels en video’s naar MP3 van 192 kbps, tot 33 in een '
                                       'ZIP. Foto’s en Stories vallen af. Andere videosites kun je mengen.',
                               'h1': 'Instagram naar MP3 voor <span class="m">meerdere links tegelijk</span>',
                               'lead': 'Plak openbare Reels of Instagram-video’s, kies “Audio (MP3)” en sla het '
                                       'openbare spoor op als 192 kbps. Stilstaande foto’s en Stories vallen af. '
                                       'Hetzelfde hulpmiddel staat hierboven.',
                               'crumb': 'Instagram naar MP3',
                               'tool': True,
                               'howto': [('Kopieer openbare Reel- of videolinks',
                                          'Geen fotoposts of Stories als je MP3 wilt.'),
                                         ('Kies Audio (MP3)', '192 kbps van het openbare spoor.'),
                                         ('Download de ZIP',
                                          'Druk op “Downloaden”. Foto-rijen worden overgeslagen.')],
                               'sections': [['Alleen video met een openbaar spoor',
                                             'Reels en videoposts die zonder account hoorbaar zijn, kunnen MP3 '
                                             'worden. Foto’s, carrousels zonder geluid, Stories en Highlights '
                                             'leveren in deze modus geen bestand op.'],
                                            ['Mixen en limieten',
                                             'Je kunt YouTube of TikTok in dezelfde MP3-lijst zetten. Gratis 33 '
                                             'links en ongeveer 10 minuten. Wil je de Reel als video bewaren, '
                                             'gebruik dan Auto of Video (MP4).']],
                               'faq': [('Werkt een foto naar MP3?', 'Nee.'),
                                       ('Stories?', 'Nee. Geen enkel plan opent ze.'),
                                       ('Reels wel?', 'Ja, als ze openbaar zijn.'),
                                       ('Bitrate?', '192 kbps.')]},
        '/facebook-to-mp3/': {'title': 'Facebook naar MP3: geluid van openbare video’s',
                              'desc': 'Openbare Facebook-video’s naar MP3 van 192 kbps, tot 33 in een ZIP. Privé- '
                                      'en groepsberichten vallen af. Foto’s worden overgeslagen.',
                              'h1': 'Facebook naar MP3 voor <span class="m">meerdere links tegelijk</span>',
                              'lead': 'Plak openbare Facebook-video’s, kies “Audio (MP3)” en sla 192 kbps op in '
                                      'één ZIP. Privé- of groepsberichten die een aanmelding vragen, vallen af. '
                                      'Hetzelfde hulpmiddel staat hierboven.',
                              'crumb': 'Facebook naar MP3',
                              'tool': True,
                              'howto': [('Kopieer een openbare videolink',
                                         'Alleen video’s die zonder account zichtbaar zijn.'),
                                        ('Kies Audio (MP3)',
                                         'Het openbare spoor wordt 192 kbps. Foto’s sla je in deze modus over.'),
                                        ('Download de ZIP', 'Tot 33 links, daarna “Downloaden”.')],
                              'sections': [['Openbare video’s, geen groeps-login',
                                            'De site logt niet in op Facebook. Een video die alleen voor vrienden '
                                            'of in een gesloten groep staat, valt af. Openbare video’s kunnen als '
                                            'MP3, binnen de gewone duurlimiet.'],
                                           ['Eén spoor, geen dubbele video',
                                            'In deze modus komt alleen het geluid, niet het HD- of SD-beeld. Wil '
                                            'je het beeld (één best bestand, HD als het er is), gebruik dan Auto '
                                            'of Video (MP4) op de Facebook-downloader.']],
                              'faq': [('Ook privévideo’s?', 'Nee.'),
                                      ('Foto naar MP3?', 'Nee, die rij wordt overgeslagen.'),
                                      ('Bitrate?', '192 kbps.'),
                                      ['Wil ik ook het beeld?', 'Gebruik Auto of Video (MP4), niet deze modus.']]},
        '/facebook-photo-downloader/': {'title': 'Facebook-fotodownloader: openbare foto’s in bulk',
                                        'desc': 'Openbare Facebook-foto’s, tot 33 in een ZIP. Privé- en '
                                                'groepsberichten vallen af. Laat Auto aan; MP3 slaat stilstaande '
                                                'foto’s over.',
                                        'h1': 'Facebook-fotodownloader voor <span class="m">meerdere foto’s '
                                              'tegelijk</span>',
                                        'lead': 'Plak openbare Facebook-foto’s en sla ze op in één ZIP. De site '
                                                'logt niet in, dus privé-albums en veel groepsfoto’s vallen af. '
                                                'Laat Auto aan. Hetzelfde hulpmiddel staat hierboven.',
                                        'crumb': 'Facebook-fotodownloader',
                                        'tool': True,
                                        'howto': [('Kopieer de openbare fotolink',
                                                   'Het adres van de foto die zonder account zichtbaar is.'),
                                                  ('Maak een lijst',
                                                   'Tot 33 items, eventueel naast openbare video’s met Auto aan.'),
                                                  ('Download met Auto',
                                                   'Kies geen Audio (MP3). Druk op “Downloaden”.')],
                                        'sections': [['Alleen openbare foto’s',
                                                      'Foto’s die iedereen kan openen, worden afbeeldingen in de '
                                                      'ZIP. Albums of profielen worden niet als collectie '
                                                      'afgelopen: plak elke foto apart. Stories vallen af.'],
                                                     ['Video’s ernaast: één best bestand',
                                                      'Zet je een openbare Facebook-video in dezelfde Auto-lijst, '
                                                      'dan komt er één best bestand, HD als dat publiek '
                                                      'beschikbaar is, niet apart SD en HD. MP3 is voor deze '
                                                      'fotopagina de verkeerde modus.']],
                                        'faq': [('Een heel album in één link?', 'Nee. Elke foto apart plakken.'),
                                                ('Groepsfoto’s?',
                                                 'Alleen als de link zonder aanmelding openbaar is.'),
                                                ('MP3?', 'Niet voor stilstaande foto’s. Laat Auto aan.'),
                                                ('Video’s in dezelfde lijst?',
                                                 'Ja, met Auto. Eén best videobestand per post.')]},
        '/reddit-image-downloader/': {'title': 'Reddit-beelddownloader: foto’s en galerijen in bulk',
                                      'desc': 'Openbare Reddit-afbeeldingen en galerijen, tot 33 in een ZIP. '
                                              'Alleen tekst levert geen bestand op. Laat Auto aan.',
                                      'h1': 'Reddit-beelddownloader voor <span class="m">meerdere posts '
                                            'tegelijk</span>',
                                      'lead': 'Plak openbare Reddit-posts met afbeeldingen of galerijen en sla de '
                                              'beelden op in één ZIP. Een tekstpost zonder media geeft geen '
                                              'bestand. Hetzelfde hulpmiddel staat hierboven.',
                                      'crumb': 'Reddit-beelddownloader',
                                      'tool': True,
                                      'howto': [('Kopieer de postlink met beeld',
                                                 'Een openbare post met foto of galerij, niet alleen tekst.'),
                                                ('Zet de links in de lijst',
                                                 'Tot 33 posts. Een galerij kan meerdere bestanden geven.'),
                                                ('Laat Auto aan en download',
                                                 'Druk op “Downloaden”. Tekstposts mislukken bewust.')],
                                      'sections': [['Afbeeldingen en galerijen',
                                                    'Een enkele openbare afbeelding wordt één bestand. Een galerij '
                                                    'geeft een bestand per openbaar beeld. Video’s in dezelfde '
                                                    'Auto-lijst kunnen als video binnenkomen; voor alleen geluid '
                                                    'is er de MP3-modus op video’s.'],
                                                   ['Geen subreddit-crawl',
                                                    'Een link naar de start van een subreddit haalt niet alle '
                                                    'posts op. Plak elke post apart. Privé of geblokkeerde content '
                                                    'die een account nodig heeft, valt af.']],
                                      'faq': [('Werkt een tekstpost?', 'Nee.'),
                                              ('Galerij: meerdere bestanden?', 'Ja, één per openbaar beeld.'),
                                              ('Een hele subreddit?', 'Nee.'),
                                              ('Video’s ernaast?', 'Ja, met Auto aan.')]},
        '/pinterest-video-downloader/': {'title': 'Pinterest-videodownloader: pins met video in bulk',
                                         'desc': 'Openbare Pinterest-pins met video, tot 33 in een ZIP. Een heel '
                                                 'bord loopt de site niet af. Stilstaande pins laat je in Auto '
                                                 'staan.',
                                         'h1': 'Pinterest-videodownloader voor <span class="m">meerdere pins '
                                               'tegelijk</span>',
                                         'lead': 'Plak openbare Pinterest-pins met video en sla ze op in één ZIP. '
                                                 'Een bordlink opent niet alle pins. Hetzelfde hulpmiddel staat '
                                                 'hierboven.',
                                         'crumb': 'Pinterest-videodownloader',
                                         'tool': True,
                                         'howto': [('Kopieer de pin met video',
                                                    'Het adres van de openbare pin zelf, niet het bord.'),
                                                   ('Maak een lijst', 'Tot 33 pins, eventueel naast andere sites.'),
                                                   ('Kies Auto of Video (MP4)',
                                                    'Of Audio (MP3) voor alleen het spoor. Daarna “Downloaden”.')],
                                         'sections': [['Video-pins, geen bord als collectie',
                                                       'Alleen de pin die je plakt, wordt geopend. Een bord, '
                                                       'profiel of zoekpagina loopt de site niet af. Als de pin '
                                                       'geen openbare video heeft maar alleen een stilstaand '
                                                       'beeld, bewaart Auto de afbeelding in plaats van een MP4.'],
                                                      ['MP4 of MP3',
                                                       'Video (MP4) of Auto bewaart de bewegende pin als video '
                                                       'wanneer die openbaar is. Audio (MP3) haalt 192 kbps van '
                                                       'het openbare spoor en slaat stilstaande pins over. Gratis '
                                                       'tot 720p en ongeveer 10 minuten.']],
                                         'faq': [('Eén bordlink voor alle video’s?', 'Nee. Elke pin apart.'),
                                                 ('En een gewone fotopin?',
                                                  'In Auto wordt dat een afbeelding, geen video.'),
                                                 ('MP3?', 'Ja, als de pin een openbaar geluidsspoor heeft.'),
                                                 ('Andere sites ernaast?', 'Ja.')]},
        '/twitter-photo-downloader/': {'title': 'X-fotodownloader: foto’s uit openbare posts',
                                       'desc': 'Foto’s uit openbare posts op X, tot 33 in een ZIP. x.com en '
                                               'twitter.com werken. Een profiel loopt de site niet af. Laat Auto '
                                               'aan.',
                                       'h1': 'X-fotodownloader voor <span class="m">meerdere posts tegelijk</span>',
                                       'lead': 'Plak openbare posts van X met foto’s en sla de beelden op in één '
                                               'ZIP. x.com en twitter.com werken allebei. Een profiellink haalt '
                                               'niet alle foto’s op. Hetzelfde hulpmiddel staat hierboven.',
                                       'crumb': 'X-fotodownloader',
                                       'tool': True,
                                       'howto': [('Kopieer de post met foto',
                                                  'Van x.com of twitter.com, een openbare post.'),
                                                 ('Zet de links in de lijst',
                                                  'Tot 33 posts. Meerdere beelden in één post worden aparte '
                                                  'bestanden.'),
                                                 ('Laat Auto aan en download',
                                                  'Kies geen Audio (MP3) voor stilstaande foto’s. Druk op '
                                                  '“Downloaden”.')],
                                       'sections': [['Meerdere beelden in één post',
                                                     'Als een openbare post meerdere foto’s heeft, geeft Auto een '
                                                     'bestand per openbaar beeld. Alleen tekst levert niets op. '
                                                     'Beschermde accounts vallen af, omdat de site niet inlogt.'],
                                                    ['Foto’s en video’s in dezelfde lijst',
                                                     'Een post met video kan in Auto als MP4 binnenkomen. Voor '
                                                     'alleen geluid kies je Audio (MP3) in een lijst zonder '
                                                     'stilstaande foto’s. Een heel profiel wordt niet afgelopen.']],
                                       'faq': [('Werkt twitter.com?', 'Ja, naast x.com.'),
                                               ('Meerdere foto’s in één post?',
                                                'Ja, één bestand per openbaar beeld.'),
                                               ('Een heel profiel?', 'Nee.'),
                                               ('MP3 van een foto?', 'Nee. Laat Auto aan.')]},
        '/tiktok-photo-downloader/': {'title': 'TikTok-fotodownloader: dia’s uit openbare posts',
                                      'desc': 'Openbare TikTok-fotodia’s, tot 33 posts in een ZIP, één bestand per '
                                              'openbare dia. Laat Auto aan; MP3 slaat stilstaande beelden over.',
                                      'h1': 'TikTok-fotodownloader voor <span class="m">meerdere posts '
                                            'tegelijk</span>',
                                      'lead': 'Plak openbare TikTok-fotoposts; elke openbare dia wordt een bestand '
                                              'in de ZIP. Laat Auto aan. Hetzelfde hulpmiddel staat hierboven.',
                                      'crumb': 'TikTok-fotodownloader',
                                      'tool': True,
                                      'howto': [('Kopieer de fotopostlink',
                                                 'Een openbare TikTok met dia’s, niet per se een gewone video.'),
                                                ('Maak een lijst',
                                                 'Tot 33 posts. Elke post kan meerdere beelden geven.'),
                                                ('Download met Auto', 'Niet Audio (MP3). Druk op “Downloaden”.')],
                                      'sections': [['Eén bestand per openbare dia',
                                                    'Auto bewaart elk openbaar beeld uit de fotopost. Een gewone '
                                                    'TikTok-video in dezelfde lijst kan als MP4 binnenkomen, vaak '
                                                    'zonder watermerk als er een afspeelbestand is, maar dat is '
                                                    'geen garantie.'],
                                                   ['Waarom geen MP3 op deze pagina',
                                                    'Stilstaande dia’s hebben meestal geen bruikbaar spoor in de '
                                                    'MP3-modus en worden overgeslagen. Wil je geluid van een '
                                                    'TikTok-video, gebruik dan TikTok naar MP3 of kies Audio (MP3) '
                                                    'in een lijst met alleen video’s.']],
                                      'faq': [('Hoeveel bestanden per post?', 'Eén per openbare dia.'),
                                              ('MP3 van dia’s?', 'Meestal niet. Laat Auto aan.'),
                                              ('Video’s in dezelfde lijst?', 'Ja, met Auto.'),
                                              ('Een heel profiel?', 'Nee. Elke post apart.')]}}}
