"""Remaining network landers for the eight wave-1 locales (not home/pricing/main five)."""

LANDERS = {'es': {'/pinterest-downloader/': {'title': 'Descargar Pinterest: pines, fotos y vídeos',
                                   'desc': 'Descarga pines públicos de Pinterest en lote: fotos, carruseles y '
                                           'vídeos. Hasta 33 enlaces y un ZIP, sin iniciar sesión.',
                                   'h1': 'Descargador de Pinterest para <span class="m">muchos pines a la '
                                         'vez</span>',
                                   'lead': 'Pega enlaces de pines públicos de Pinterest —fotos, carruseles o '
                                           'vídeos— hasta 33, y guarda un ZIP. Puedes mezclarlos con otras redes '
                                           'en la misma lista.',
                                   'crumb': 'Descargador de Pinterest',
                                   'howto': [('Copia el enlace del pin',
                                              'Abre el pin público y copia la dirección del pin, no un tablero ni '
                                              'un perfil.'),
                                             ('Añade hasta 33 enlaces',
                                              'Los pines pueden ir en el mismo lote que YouTube o Instagram.'),
                                             ('Descarga el ZIP',
                                              'Deja Auto para guardar la foto, el carrusel o el vídeo MP4.')],
                                   'sections': [['Pines, no un tablero entero',
                                                 'Esta página guarda pines públicos. Cada pin es un archivo (o '
                                                 'varios, si es un carrusel). Un enlace de tablero, de perfil o de '
                                                 'búsqueda no descarga todos los pines: copia cada pin que '
                                                 'quieras.',
                                                 'La caja de arriba es la misma herramienta masiva que en la <a '
                                                 'href="/">página de inicio</a>. En Auto, una foto se queda en '
                                                 'imagen, un vídeo en MP4 y un carrusel en un archivo por '
                                                 'diapositiva. Audio (MP3) solo guarda el sonido de un pin de '
                                                 'vídeo a 192 kbps y omite las fotos.'],
                                                ['Lo que esta página no hace',
                                                 'No inicia sesión en Pinterest. Los pines secretos o los que solo '
                                                 'se ven al entrar en una cuenta no se pueden guardar. Si un pin '
                                                 'no está disponible, esa fila muestra el motivo y queda en '
                                                 'failures.txt; el resto del lote sigue.',
                                                 'Relacionado: <a href="/pinterest-video-downloader/">vídeos de '
                                                 'Pinterest</a>, <a href="/how-to/pinterest/">guía masiva de '
                                                 'Pinterest</a>, <a href="/mp3-downloader/">MP3</a>.']],
                                   'faq': [('¿Puedo pegar un tablero y obtener todos los pines?',
                                            'No. Copia cada pin público. Un tablero no es una lista de archivos.'),
                                           ('¿También se guardan las fotos?',
                                            'Sí, si dejas Auto. El modo MP3 omite las imágenes.'),
                                           ('¿Hace falta una cuenta de Pinterest?',
                                            'No. Solo se guardan pines públicos que se abren sin iniciar sesión.'),
                                           ('¿Puedo mezclar Pinterest con YouTube?',
                                            'Sí. Hasta 33 enlaces en la página gratuita, en un solo ZIP.')],
                                   'tool': True},
        '/reddit-downloader/': {'title': 'Descargar Reddit: vídeos públicos y galerías',
                                'desc': 'Descarga vídeos e imágenes públicos de Reddit en lote. Pega hasta 33 '
                                        'enlaces y guarda un ZIP, sin iniciar sesión.',
                                'h1': 'Descargador de Reddit para <span class="m">vídeos y galerías</span>',
                                'lead': 'Guarda vídeos públicos de Reddit como MP4 y las diapositivas de una '
                                        'galería como fotos. Pega hasta 33 enlaces y descarga un ZIP.',
                                'crumb': 'Descargador de Reddit',
                                'howto': [('Copia el enlace público',
                                           'Usa un enlace reddit.com, redd.it o v.redd.it que se abra sin iniciar '
                                           'sesión.'),
                                          ('Pega la lista',
                                           'Hasta 33 enlaces, mezclados con otros sitios si quieres.'),
                                          ('Descarga el ZIP', 'Auto guarda MP4 y las fotos de la galería.')],
                                'sections': [['Vídeos y galerías, no posts de texto',
                                              'Un vídeo público se guarda como MP4. Una galería se guarda '
                                              'diapositiva a diapositiva, en el mismo orden. Un post solo de texto '
                                              'no tiene archivo y queda como error. Los cruces (cross-posts) '
                                              'pueden funcionar si el archivo original es público.',
                                              'No hace falta una cuenta. Los posts que Reddit oculta hasta que '
                                              'entras, incluido mucho contenido marcado como NSFW, no se pueden '
                                              'guardar aquí.'],
                                             ['Lo que esta página no hace',
                                              'No inicia sesión. No guarda comentarios ni un subreddit entero. Si '
                                              'una fila falla, el motivo aparece y se escribe en failures.txt; las '
                                              'demás filas terminan.',
                                              'Relacionado: <a href="/reddit-image-downloader/">imágenes de '
                                              'Reddit</a>, <a href="/how-to/reddit/">guía masiva de Reddit</a>, <a '
                                              'href="/imgur-downloader/">Imgur</a>.']],
                                'faq': [('¿Se guardan las diapositivas de una galería?',
                                         'Sí. Cada diapositiva pública es su propio archivo, en orden.'),
                                        ('¿Qué pasa con un post de texto?',
                                         'Esa fila no genera archivo y se lista en failures.txt. El resto sigue.'),
                                        ('¿Hace falta una cuenta de Reddit?',
                                         'No. Solo se guardan posts que se abren sin iniciar sesión.'),
                                        ('¿Puedo mezclar Reddit con YouTube?',
                                         'Sí. Hasta 33 enlaces en la página gratuita, en un ZIP.')],
                                'tool': True},
        '/vimeo-downloader/': {'title': 'Descargar Vimeo: vídeos públicos a MP4',
                               'desc': 'Descarga vídeos públicos de Vimeo en lote, en MP4 o MP3. Hasta 33 enlaces '
                                       'y un ZIP. Sin contraseña ni inicio de sesión.',
                               'h1': 'Descargador de Vimeo para <span class="m">vídeos públicos</span>',
                               'lead': 'Pega enlaces públicos de Vimeo, hasta 33, y guarda cada vídeo como MP4 o '
                                       'solo el sonido como MP3 a 192 kbps, en un ZIP.',
                               'crumb': 'Descargador de Vimeo',
                               'howto': [('Copia el enlace de Vimeo',
                                          'Abre el vídeo público y copia la dirección vimeo.com. Las páginas con '
                                          'contraseña no sirven.'),
                                         ('Añade hasta 33 enlaces', 'Puedes mezclarlos con YouTube u otras redes.'),
                                         ('Descarga el ZIP',
                                          'Auto o Vídeo (MP4) guarda la imagen. Audio (MP3) guarda el sonido a 192 '
                                          'kbps.')],
                               'sections': [['Solo vídeos públicos',
                                             'Esta página no inicia sesión en Vimeo y no escribe contraseñas. Un '
                                             'vídeo privado, con contraseña o que solo se abre tras entrar en una '
                                             'cuenta se omite, con el motivo en esa fila.',
                                             'En la página gratuita el vídeo llega hasta 720p y unos 10 minutos. '
                                             'Premium permite 1080p y unos 60 minutos cuando existe un archivo '
                                             'público de ese tamaño.'],
                                            ['Lo que esta página no hace',
                                             'No descarga un canal entero ni una carpeta de Vimeo con un solo '
                                             'enlace: copia cada vídeo. Si una fila falla, queda en failures.txt y '
                                             'el resto del lote sigue.',
                                             'Relacionado: <a href="/vimeo-to-mp3/">Vimeo a MP3</a>, <a '
                                             'href="/how-to/vimeo/">guía masiva de Vimeo</a>, <a '
                                             'href="/mp3-downloader/">MP3</a>.']],
                               'faq': [('¿Funcionan los vídeos con contraseña?',
                                        'No. El sitio nunca introduce una contraseña ni inicia sesión.'),
                                       ('¿Puedo guardar solo el sonido?',
                                        'Sí. Elige Audio (MP3); la calidad es 192 kbps.'),
                                       ('¿Puedo mezclar Vimeo y YouTube?', 'Sí. Hasta 33 enlaces en un ZIP.'),
                                       ('¿Se descarga un canal entero?',
                                        'No. Pega el enlace de cada vídeo público.')],
                               'tool': True},
        '/dailymotion-downloader/': {'title': 'Descargar Dailymotion: vídeos públicos en MP4',
                                     'desc': 'Descarga vídeos públicos de Dailymotion en lote. Hasta 33 enlaces y '
                                             'un ZIP. Sin inicio de sesión; a menudo la calidad pública es 288p.',
                                     'h1': 'Descargador de Dailymotion para <span class="m">vídeos públicos</span>',
                                     'lead': 'Pega enlaces públicos de Dailymotion y guarda MP4 o MP3 en un ZIP. '
                                             'Sin inicio de sesión, la calidad que ofrece Dailymotion suele ser '
                                             '288p.',
                                     'crumb': 'Descargador de Dailymotion',
                                     'howto': [('Copia el enlace público',
                                                'Abre el vídeo en Dailymotion y copia la dirección de la página '
                                                'del vídeo.'),
                                               ('Pega hasta 33 enlaces',
                                                'Puedes mezclarlos con otras redes en el mismo lote.'),
                                               ('Descarga el ZIP',
                                                'Auto o MP4 guarda el vídeo. MP3 guarda el sonido a 192 kbps.')],
                                     'sections': [['Una nota honesta sobre la calidad',
                                                   'Sin iniciar sesión, Dailymotion a menudo solo ofrece un '
                                                   'archivo público de unos 288p. Esta página no inventa una '
                                                   'imagen más nítida. Premium sube el tope a 1080p, pero no crea '
                                                   'una calidad que Dailymotion no sirva al público.',
                                                   'Si existe un archivo público más nítido, se usará hasta el '
                                                   'tope de tu plan (720p en la página gratuita). Un vídeo privado '
                                                   'o eliminado falla solo en esa fila.'],
                                                  ['Lo que esta página no hace',
                                                   'No inicia sesión en Dailymotion. No descarga un canal entero '
                                                   'con un solo enlace. Las filas fallidas se listan en '
                                                   'failures.txt; el resto termina.',
                                                   'Relacionado: <a href="/how-to/dailymotion/">guía masiva de '
                                                   'Dailymotion</a>, <a href="/vimeo-downloader/">Vimeo</a>, <a '
                                                   'href="/mp3-downloader/">MP3</a>.']],
                                     'faq': [('¿Por qué el vídeo se ve en 288p?',
                                              'Dailymotion suele ofrecer solo esa calidad pública sin iniciar '
                                              'sesión. Esta página no inventa una resolución mayor. Premium '
                                              'tampoco la inventa.'),
                                             ('¿Hace falta una cuenta?',
                                              'No. Solo se guardan vídeos que se abren sin iniciar sesión.'),
                                             ('¿Puedo mezclar Dailymotion con YouTube?',
                                              'Sí. Hasta 33 enlaces en un ZIP.'),
                                             ('¿Se descarga un canal entero?',
                                              'No. Copia cada vídeo que quieras.')],
                                     'tool': True},
        '/imgur-downloader/': {'title': 'Descargar Imgur: imágenes y álbumes públicos',
                               'desc': 'Descarga imágenes, álbumes y vídeos públicos de Imgur en lote. Hasta 33 '
                                       'enlaces y un ZIP, sin iniciar sesión.',
                               'h1': 'Descargador de Imgur para <span class="m">muchos archivos públicos</span>',
                               'lead': 'Pega enlaces públicos de Imgur —una imagen, un álbum o un vídeo— hasta 33, '
                                       'y guarda un ZIP. Puedes mezclarlos con otras redes.',
                               'crumb': 'Descargador de Imgur',
                               'howto': [('Copia el enlace de Imgur',
                                          'Abre la imagen, el álbum o el vídeo y copia la dirección, o usa '
                                          'Compartir si aparece.'),
                                         ('Añade hasta 33 enlaces',
                                          'Los enlaces de Imgur pueden ir junto a YouTube o Instagram.'),
                                         ('Descarga el ZIP',
                                          'Auto guarda las fotos como fotos. Un álbum es un archivo por imagen.')],
                               'sections': [['Álbumes, imágenes y vídeos',
                                             'Un álbum público se guarda como un archivo por imagen, en orden. Un '
                                             'vídeo público de Imgur se guarda como MP4. Auto es la opción '
                                             'correcta si la lista mezcla fotos y vídeos; MP3 omite las imágenes.',
                                             'Si Imgur limita el ritmo de las peticiones, esa fila muestra el '
                                             'motivo. Espera unos minutos y reintenta ese enlace. El resto del '
                                             'lote puede terminar.'],
                                            ['Lo que esta página no hace',
                                             'No inicia sesión en Imgur. Las imágenes privadas o no publicadas se '
                                             'omiten. Descarga solo archivos que hayas creado o que tengas derecho '
                                             'a guardar.',
                                             'Relacionado: <a href="/flickr-downloader/">Flickr</a>, <a '
                                             'href="/wikimedia-downloader/">Wikimedia</a>, <a '
                                             'href="/how-to/imgur/">guía masiva de Imgur</a>.']],
                               'faq': [('¿Un álbum se convierte en un solo archivo?',
                                        'No. Cada imagen de un álbum público se guarda por separado, en orden, '
                                        'dentro del ZIP.'),
                                       ('¿Hace falta una cuenta de Imgur?',
                                        'No. Solo se guardan páginas públicas que se abren sin iniciar sesión.'),
                                       ('¿Qué hago si Imgur bloquea la descarga?',
                                        'Esa fila muestra el motivo y va a failures.txt. Espera unos minutos y '
                                        'reintenta ese enlace.'),
                                       ('¿Puedo mezclar Imgur con YouTube?',
                                        'Sí. Hasta 33 enlaces en la página gratuita, en un ZIP.')],
                               'tool': True},
        '/flickr-downloader/': {'title': 'Descargar Flickr: fotos públicas en lote',
                                'desc': 'Descarga fotos públicas de Flickr en lote. Pega hasta 33 enlaces de fotos '
                                        'y guarda un ZIP, solo o mezclado con otras redes.',
                                'h1': 'Descargador de Flickr para <span class="m">muchas fotos públicas</span>',
                                'lead': 'Pega enlaces públicos de fotos de Flickr, hasta 33, y guarda las imágenes '
                                        'en un ZIP. También valen los enlaces cortos flic.kr.',
                                'crumb': 'Descargador de Flickr',
                                'howto': [('Copia el enlace de la foto',
                                           'Abre la página de la foto y copia la dirección, incluidos los enlaces '
                                           'cortos flic.kr.'),
                                          ('Añade hasta 33 enlaces',
                                           'Puedes mezclarlos con otras redes en el mismo lote.'),
                                          ('Descarga el ZIP',
                                           'Cada foto pública se guarda como imagen. Auto es la opción correcta.')],
                                'sections': [['Fotos públicas, un ZIP',
                                              'Esta página guarda la foto de cada enlace público que pegues. Un '
                                              'enlace de álbum o de perfil no descarga automáticamente todas las '
                                              'fotos: copia cada foto que quieras, hasta 33 en la página gratuita.',
                                              'El sitio no inicia sesión en Flickr. Las fotos privadas o que solo '
                                              'se ven al entrar en una cuenta se omiten.'],
                                             ['Lo que esta página no hace',
                                              'No ignora las licencias: descarga solo lo que hayas creado o tengas '
                                              'derecho a guardar. Si una fila falla, el motivo queda en '
                                              'failures.txt y el resto sigue.',
                                              'Relacionado: <a href="/imgur-downloader/">Imgur</a>, <a '
                                              'href="/wikimedia-downloader/">Wikimedia</a>, <a '
                                              'href="/how-to/flickr/">guía masiva de Flickr</a>.']],
                                'faq': [('¿Valen los enlaces flic.kr?',
                                         'Sí. Los enlaces cortos y las páginas completas de una foto pública '
                                         'funcionan.'),
                                        ('¿Un álbum se descarga entero con un enlace?',
                                         'No. Copia cada foto que quieras.'),
                                        ('¿Hace falta una cuenta de Flickr?',
                                         'No. Solo se guardan fotos públicas que se abren sin iniciar sesión.'),
                                        ('¿Puedo mezclar Flickr con YouTube?', 'Sí. Hasta 33 enlaces en un ZIP.')],
                                'tool': True},
        '/wikimedia-downloader/': {'title': 'Descargar Wikimedia: el archivo actual en lote',
                                   'desc': 'Descarga archivos públicos actuales de Wikimedia Commons o Wikipedia. '
                                           'Hasta 33 enlaces y un ZIP; no se incluyen revisiones antiguas.',
                                   'h1': 'Descargador de Wikimedia para <span class="m">el archivo actual</span>',
                                   'lead': 'Pega enlaces a la página de un archivo público de Wikimedia Commons o '
                                           'Wikipedia y guarda la versión actual, no las revisiones antiguas, en '
                                           'un ZIP.',
                                   'crumb': 'Descargador de Wikimedia',
                                   'howto': [('Copia la página del archivo',
                                              'Usa la dirección de la página actual del archivo, no un enlace a '
                                              'una revisión antigua.'),
                                             ('Añade hasta 33 enlaces',
                                              'Puedes mezclarlos con otras redes en el mismo lote.'),
                                             ('Descarga el ZIP',
                                              'Se guarda el archivo actual. Auto mantiene imágenes y vídeos.')],
                                   'sections': [['Solo la versión actual',
                                                 'Esta página guarda el archivo que se muestra ahora en la página '
                                                 'del fichero, no una revisión antigua. Si el enlace apunta a una '
                                                 'versión histórica, se omite o se guarda solo el archivo actual, '
                                                 'no el historial completo.',
                                                 'Muchos archivos de Commons tienen una licencia que permite '
                                                 'reutilizarlos; no todos. Revisa la licencia en la página del '
                                                 'archivo y descarga solo lo que tengas derecho a usar.'],
                                                ['Lo que esta página no hace',
                                                 'No descarga una categoría entera ni una galería de Wikipedia con '
                                                 'un solo enlace. Copia cada archivo. Las filas fallidas van a '
                                                 'failures.txt.',
                                                 'Relacionado: <a href="/how-to/wikimedia/">guía masiva de '
                                                 'Wikimedia</a>, <a href="/imgur-downloader/">Imgur</a>, <a '
                                                 'href="/flickr-downloader/">Flickr</a>.']],
                                   'faq': [('¿Se descargan las revisiones antiguas?',
                                            'No. Solo se guarda el archivo actual de esa página.'),
                                           ('¿Puedo pegar una categoría de Commons?',
                                            'No. Copia la página de cada archivo que quieras.'),
                                           ('¿Todos los archivos se pueden reutilizar?',
                                            'No. Mira la licencia en la página del archivo antes de usar el '
                                            'fichero.'),
                                           ('¿Puedo mezclar Wikimedia con YouTube?',
                                            'Sí. Hasta 33 enlaces en un ZIP.')],
                                   'tool': True}},
 'pt': {'/pinterest-downloader/': {'title': 'Baixar Pinterest: pins, fotos e vídeos',
                                   'desc': 'Baixe pins públicos do Pinterest em lote: fotos, carrosséis e vídeos. '
                                           'Até 33 links e um ZIP, sem iniciar sessão.',
                                   'h1': 'Downloader de Pinterest para <span class="m">muitos pins de uma '
                                         'vez</span>',
                                   'lead': 'Cole links de pins públicos do Pinterest — fotos, carrosséis ou vídeos '
                                           '— até 33, e grave um ZIP. Você pode misturá-los com outras redes na '
                                           'mesma lista.',
                                   'crumb': 'Downloader de Pinterest',
                                   'howto': [('Copie o link do pin',
                                              'Abra o pin público e copie o endereço do pin, não um quadro nem um '
                                              'perfil.'),
                                             ('Adicione até 33 links',
                                              'Os pins podem ir no mesmo lote que YouTube ou Instagram.'),
                                             ('Baixe o ZIP',
                                              'Deixe Auto para gravar a foto, o carrossel ou o vídeo MP4.')],
                                   'sections': [['Pins, não um quadro inteiro',
                                                 'Esta página grava pins públicos. Cada pin vira um arquivo (ou '
                                                 'vários, se for um carrossel). Um link de quadro, perfil ou busca '
                                                 'não baixa todos os pins: copie cada pin que quiser.',
                                                 'A caixa acima é a mesma ferramenta em lote da <a href="/">página '
                                                 'inicial</a>. Em Auto, uma foto continua imagem, um vídeo vira '
                                                 'MP4 e um carrossel vira um arquivo por slide. Áudio (MP3) guarda '
                                                 'só o som de um pin de vídeo a 192 kbps e ignora as fotos.'],
                                                ['O que esta página não faz',
                                                 'Não inicia sessão no Pinterest. Pins secretos ou visíveis só '
                                                 'após o login não podem ser gravados. Se um pin estiver '
                                                 'indisponível, essa linha mostra o motivo e vai para '
                                                 'failures.txt; o resto do lote continua.',
                                                 'Relacionado: <a href="/pinterest-video-downloader/">vídeos do '
                                                 'Pinterest</a>, <a href="/how-to/pinterest/">guia em lote do '
                                                 'Pinterest</a>, <a href="/mp3-downloader/">MP3</a>.']],
                                   'faq': [('Posso colar um quadro e obter todos os pins?',
                                            'Não. Copie cada pin público. Um quadro não é uma lista de arquivos.'),
                                           ('As fotos também são gravadas?',
                                            'Sim, se você deixar Auto. O modo MP3 ignora imagens.'),
                                           ('Preciso de uma conta no Pinterest?',
                                            'Não. Só pins públicos que abrem sem login podem ser gravados.'),
                                           ('Posso misturar Pinterest com YouTube?',
                                            'Sim. Até 33 links na página gratuita, num único ZIP.')],
                                   'tool': True},
        '/reddit-downloader/': {'title': 'Baixar Reddit: vídeos públicos e galerias',
                                'desc': 'Baixe vídeos e imagens públicos do Reddit em lote. Cole até 33 links e '
                                        'grave um ZIP, sem iniciar sessão.',
                                'h1': 'Downloader de Reddit para <span class="m">vídeos e galerias</span>',
                                'lead': 'Grave vídeos públicos do Reddit como MP4 e os slides de uma galeria como '
                                        'fotos. Cole até 33 links e baixe um ZIP.',
                                'crumb': 'Downloader de Reddit',
                                'howto': [('Copie o link público',
                                           'Use um link reddit.com, redd.it ou v.redd.it que abra sem iniciar '
                                           'sessão.'),
                                          ('Cole a lista', 'Até 33 links, misturados com outros sites se quiser.'),
                                          ('Baixe o ZIP', 'Auto grava MP4 e as fotos da galeria.')],
                                'sections': [['Vídeos e galerias, não posts de texto',
                                              'Um vídeo público é gravado como MP4. Uma galeria é gravada slide a '
                                              'slide, na mesma ordem. Um post só de texto não tem arquivo e fica '
                                              'como erro. Cross-posts podem funcionar se o arquivo original for '
                                              'público.',
                                              'Não é preciso uma conta. Posts que o Reddit esconde até você '
                                              'entrar, inclusive muito conteúdo marcado como NSFW, não podem ser '
                                              'gravados aqui.'],
                                             ['O que esta página não faz',
                                              'Não inicia sessão. Não grava comentários nem um subreddit inteiro. '
                                              'Se uma linha falhar, o motivo aparece e vai para failures.txt; as '
                                              'outras terminam.',
                                              'Relacionado: <a href="/reddit-image-downloader/">imagens do '
                                              'Reddit</a>, <a href="/how-to/reddit/">guia em lote do Reddit</a>, '
                                              '<a href="/imgur-downloader/">Imgur</a>.']],
                                'faq': [('Os slides de uma galeria são gravados?',
                                         'Sim. Cada slide público vira o seu próprio arquivo, em ordem.'),
                                        ('E um post só de texto?',
                                         'Essa linha não gera arquivo e entra em failures.txt. O resto continua.'),
                                        ('Preciso de uma conta no Reddit?',
                                         'Não. Só posts que abrem sem login podem ser gravados.'),
                                        ('Posso misturar Reddit com YouTube?',
                                         'Sim. Até 33 links na página gratuita, num ZIP.')],
                                'tool': True},
        '/vimeo-downloader/': {'title': 'Baixar Vimeo: vídeos públicos em MP4',
                               'desc': 'Baixe vídeos públicos do Vimeo em lote, em MP4 ou MP3. Até 33 links e um '
                                       'ZIP. Sem senha e sem iniciar sessão.',
                               'h1': 'Downloader de Vimeo para <span class="m">vídeos públicos</span>',
                               'lead': 'Cole links públicos do Vimeo, até 33, e grave cada vídeo como MP4 ou só o '
                                       'som como MP3 a 192 kbps, num ZIP.',
                               'crumb': 'Downloader de Vimeo',
                               'howto': [('Copie o link do Vimeo',
                                          'Abra o vídeo público e copie o endereço vimeo.com. Páginas com senha '
                                          'não funcionam.'),
                                         ('Adicione até 33 links',
                                          'Você pode misturá-los com YouTube ou outras redes.'),
                                         ('Baixe o ZIP',
                                          'Auto ou Vídeo (MP4) guarda a imagem. Áudio (MP3) guarda o som a 192 '
                                          'kbps.')],
                               'sections': [['Só vídeos públicos',
                                             'Esta página não inicia sessão no Vimeo e não preenche senhas. Um '
                                             'vídeo privado, com senha ou que só abre após o login é omitido, com '
                                             'o motivo nessa linha.',
                                             'Na página gratuita o vídeo vai até 720p e cerca de 10 minutos. O '
                                             'Premium permite 1080p e cerca de 60 minutos quando existe um arquivo '
                                             'público desse tamanho.'],
                                            ['O que esta página não faz',
                                             'Não baixa um canal inteiro nem uma pasta do Vimeo com um só link: '
                                             'copie cada vídeo. Se uma linha falhar, entra em failures.txt e o '
                                             'resto do lote continua.',
                                             'Relacionado: <a href="/vimeo-to-mp3/">Vimeo para MP3</a>, <a '
                                             'href="/how-to/vimeo/">guia em lote do Vimeo</a>, <a '
                                             'href="/mp3-downloader/">MP3</a>.']],
                               'faq': [('Vídeos com senha funcionam?',
                                        'Não. O site nunca digita uma senha nem inicia sessão.'),
                                       ('Posso gravar só o som?',
                                        'Sim. Escolha Áudio (MP3); a qualidade é 192 kbps.'),
                                       ('Posso misturar Vimeo e YouTube?', 'Sim. Até 33 links num ZIP.'),
                                       ('Um canal inteiro é baixado?', 'Não. Cole o link de cada vídeo público.')],
                               'tool': True},
        '/dailymotion-downloader/': {'title': 'Baixar Dailymotion: vídeos públicos em MP4',
                                     'desc': 'Baixe vídeos públicos do Dailymotion em lote. Até 33 links e um ZIP. '
                                             'Sem login; a qualidade pública costuma ser 288p.',
                                     'h1': 'Downloader de Dailymotion para <span class="m">vídeos públicos</span>',
                                     'lead': 'Cole links públicos do Dailymotion e grave MP4 ou MP3 num ZIP. Sem '
                                             'iniciar sessão, a qualidade que o Dailymotion oferece costuma ser '
                                             '288p.',
                                     'crumb': 'Downloader de Dailymotion',
                                     'howto': [('Copie o link público',
                                                'Abra o vídeo no Dailymotion e copie o endereço da página do '
                                                'vídeo.'),
                                               ('Cole até 33 links',
                                                'Você pode misturá-los com outras redes no mesmo lote.'),
                                               ('Baixe o ZIP',
                                                'Auto ou MP4 grava o vídeo. MP3 grava o som a 192 kbps.')],
                                     'sections': [['Uma nota honesta sobre a qualidade',
                                                   'Sem iniciar sessão, o Dailymotion muitas vezes só oferece um '
                                                   'arquivo público de cerca de 288p. Esta página não inventa uma '
                                                   'imagem mais nítida. O Premium sobe o teto para 1080p, mas não '
                                                   'cria uma qualidade que o Dailymotion não sirva ao público.',
                                                   'Se existir um arquivo público mais nítido, ele será usado até '
                                                   'o teto do seu plano (720p na página gratuita). Um vídeo '
                                                   'privado ou apagado falha só nessa linha.'],
                                                  ['O que esta página não faz',
                                                   'Não inicia sessão no Dailymotion. Não baixa um canal inteiro '
                                                   'com um só link. As linhas com falha entram em failures.txt; o '
                                                   'resto termina.',
                                                   'Relacionado: <a href="/how-to/dailymotion/">guia em lote do '
                                                   'Dailymotion</a>, <a href="/vimeo-downloader/">Vimeo</a>, <a '
                                                   'href="/mp3-downloader/">MP3</a>.']],
                                     'faq': [('Por que o vídeo aparece em 288p?',
                                              'O Dailymotion costuma oferecer só essa qualidade pública sem login. '
                                              'Esta página não inventa uma resolução maior. O Premium também não a '
                                              'inventa.'),
                                             ('Preciso de uma conta?',
                                              'Não. Só vídeos que abrem sem iniciar sessão podem ser gravados.'),
                                             ('Posso misturar Dailymotion com YouTube?',
                                              'Sim. Até 33 links num ZIP.'),
                                             ('Um canal inteiro é baixado?', 'Não. Copie cada vídeo que quiser.')],
                                     'tool': True},
        '/imgur-downloader/': {'title': 'Baixar Imgur: imagens e álbuns públicos',
                               'desc': 'Baixe imagens, álbuns e vídeos públicos do Imgur em lote. Até 33 links e '
                                       'um ZIP, sem iniciar sessão.',
                               'h1': 'Downloader de Imgur para <span class="m">muitos arquivos públicos</span>',
                               'lead': 'Cole links públicos do Imgur — uma imagem, um álbum ou um vídeo — até 33, '
                                       'e grave um ZIP. Você pode misturá-los com outras redes.',
                               'crumb': 'Downloader de Imgur',
                               'howto': [('Copie o link do Imgur',
                                          'Abra a imagem, o álbum ou o vídeo e copie o endereço, ou use '
                                          'Compartilhar se aparecer.'),
                                         ('Adicione até 33 links',
                                          'Os links do Imgur podem ir junto com YouTube ou Instagram.'),
                                         ('Baixe o ZIP',
                                          'Auto grava as fotos como fotos. Um álbum vira um arquivo por imagem.')],
                               'sections': [['Álbuns, imagens e vídeos',
                                             'Um álbum público é gravado como um arquivo por imagem, em ordem. Um '
                                             'vídeo público do Imgur vira MP4. Auto é a escolha certa se a lista '
                                             'mistura fotos e vídeos; MP3 ignora as imagens.',
                                             'Se o Imgur limitar o ritmo dos pedidos, essa linha mostra o motivo. '
                                             'Espere alguns minutos e tente de novo esse link. O resto do lote '
                                             'pode terminar.'],
                                            ['O que esta página não faz',
                                             'Não inicia sessão no Imgur. Imagens privadas ou não publicadas são '
                                             'omitidas. Baixe só arquivos que você criou ou tem o direito de '
                                             'guardar.',
                                             'Relacionado: <a href="/flickr-downloader/">Flickr</a>, <a '
                                             'href="/wikimedia-downloader/">Wikimedia</a>, <a '
                                             'href="/how-to/imgur/">guia em lote do Imgur</a>.']],
                               'faq': [('Um álbum vira um só arquivo?',
                                        'Não. Cada imagem de um álbum público é gravada em separado, em ordem, '
                                        'dentro do ZIP.'),
                                       ('Preciso de uma conta no Imgur?',
                                        'Não. Só páginas públicas que abrem sem login podem ser gravadas.'),
                                       ('E se o Imgur bloquear o download?',
                                        'Essa linha mostra o motivo e vai para failures.txt. Espere alguns minutos '
                                        'e tente de novo esse link.'),
                                       ('Posso misturar Imgur com YouTube?',
                                        'Sim. Até 33 links na página gratuita, num ZIP.')],
                               'tool': True},
        '/flickr-downloader/': {'title': 'Baixar Flickr: fotos públicas em lote',
                                'desc': 'Baixe fotos públicas do Flickr em lote. Cole até 33 links de fotos e '
                                        'grave um ZIP, sozinho ou misturado com outras redes.',
                                'h1': 'Downloader de Flickr para <span class="m">muitas fotos públicas</span>',
                                'lead': 'Cole links públicos de fotos do Flickr, até 33, e grave as imagens num '
                                        'ZIP. Links curtos flic.kr também funcionam.',
                                'crumb': 'Downloader de Flickr',
                                'howto': [('Copie o link da foto',
                                           'Abra a página da foto e copie o endereço, inclusive os links curtos '
                                           'flic.kr.'),
                                          ('Adicione até 33 links',
                                           'Você pode misturá-los com outras redes no mesmo lote.'),
                                          ('Baixe o ZIP',
                                           'Cada foto pública é gravada como imagem. Auto é a escolha certa.')],
                                'sections': [['Fotos públicas, um ZIP',
                                              'Esta página grava a foto de cada link público que você colar. Um '
                                              'link de álbum ou de perfil não baixa automaticamente todas as '
                                              'fotos: copie cada foto que quiser, até 33 na página gratuita.',
                                              'O site não inicia sessão no Flickr. Fotos privadas ou visíveis só '
                                              'após o login são omitidas.'],
                                             ['O que esta página não faz',
                                              'Não ignora as licenças: baixe só o que você criou ou tem o direito '
                                              'de guardar. Se uma linha falhar, o motivo vai para failures.txt e o '
                                              'resto continua.',
                                              'Relacionado: <a href="/imgur-downloader/">Imgur</a>, <a '
                                              'href="/wikimedia-downloader/">Wikimedia</a>, <a '
                                              'href="/how-to/flickr/">guia em lote do Flickr</a>.']],
                                'faq': [('Os links flic.kr funcionam?',
                                         'Sim. Links curtos e páginas completas de uma foto pública são aceitos.'),
                                        ('Um álbum é baixado inteiro com um link?',
                                         'Não. Copie cada foto que quiser.'),
                                        ('Preciso de uma conta no Flickr?',
                                         'Não. Só fotos públicas que abrem sem login podem ser gravadas.'),
                                        ('Posso misturar Flickr com YouTube?', 'Sim. Até 33 links num ZIP.')],
                                'tool': True},
        '/wikimedia-downloader/': {'title': 'Baixar Wikimedia: o arquivo atual em lote',
                                   'desc': 'Baixe arquivos públicos atuais do Wikimedia Commons ou da Wikipédia. '
                                           'Até 33 links e um ZIP; revisões antigas não entram.',
                                   'h1': 'Downloader de Wikimedia para <span class="m">o arquivo atual</span>',
                                   'lead': 'Cole links da página de um arquivo público do Wikimedia Commons ou da '
                                           'Wikipédia e grave a versão atual, não as revisões antigas, num ZIP.',
                                   'crumb': 'Downloader de Wikimedia',
                                   'howto': [('Copie a página do arquivo',
                                              'Use o endereço da página atual do arquivo, não um link para uma '
                                              'revisão antiga.'),
                                             ('Adicione até 33 links',
                                              'Você pode misturá-los com outras redes no mesmo lote.'),
                                             ('Baixe o ZIP',
                                              'É gravado o arquivo atual. Auto mantém imagens e vídeos.')],
                                   'sections': [['Só a versão atual',
                                                 'Esta página grava o arquivo que aparece agora na página do '
                                                 'ficheiro, não uma revisão antiga. Se o link apontar para uma '
                                                 'versão histórica, ela é omitida ou só o arquivo atual é gravado, '
                                                 'não o histórico completo.',
                                                 'Muitos arquivos do Commons têm uma licença que permite '
                                                 'reutilizar; nem todos. Veja a licença na página do arquivo e '
                                                 'baixe só o que você tem o direito de usar.'],
                                                ['O que esta página não faz',
                                                 'Não baixa uma categoria inteira nem uma galeria da Wikipédia com '
                                                 'um só link. Copie cada arquivo. As linhas com falha vão para '
                                                 'failures.txt.',
                                                 'Relacionado: <a href="/how-to/wikimedia/">guia em lote da '
                                                 'Wikimedia</a>, <a href="/imgur-downloader/">Imgur</a>, <a '
                                                 'href="/flickr-downloader/">Flickr</a>.']],
                                   'faq': [('As revisões antigas são baixadas?',
                                            'Não. Só o arquivo atual dessa página é gravado.'),
                                           ('Posso colar uma categoria do Commons?',
                                            'Não. Copie a página de cada arquivo que quiser.'),
                                           ('Todos os arquivos podem ser reutilizados?',
                                            'Não. Veja a licença na página do arquivo antes de usar o ficheiro.'),
                                           ('Posso misturar Wikimedia com YouTube?', 'Sim. Até 33 links num ZIP.')],
                                   'tool': True}},
 'fr': {'/pinterest-downloader/': {'title': 'Télécharger Pinterest : épingles, photos, vidéos',
                                   'desc': 'Téléchargez des épingles publiques Pinterest en lot : photos, '
                                           'carrousels et vidéos. Jusqu’à 33 liens et un ZIP, sans connexion.',
                                   'h1': 'Téléchargeur Pinterest pour <span class="m">plusieurs épingles à la '
                                         'fois</span>',
                                   'lead': 'Collez des liens d’épingles publiques Pinterest — photos, carrousels '
                                           'ou vidéos — jusqu’à 33, et enregistrez un ZIP. Vous pouvez les '
                                           'mélanger à d’autres réseaux dans la même liste.',
                                   'crumb': 'Téléchargeur Pinterest',
                                   'howto': [('Copiez le lien de l’épingle',
                                              'Ouvrez l’épingle publique et copiez l’adresse de l’épingle, pas un '
                                              'tableau ni un profil.'),
                                             ('Ajoutez jusqu’à 33 liens',
                                              'Les épingles peuvent partager un lot avec YouTube ou Instagram.'),
                                             ('Téléchargez le ZIP',
                                              'Laissez Auto pour enregistrer la photo, le carrousel ou la vidéo '
                                              'MP4.')],
                                   'sections': [['Des épingles, pas tout un tableau',
                                                 'Cette page enregistre des épingles publiques. Chaque épingle '
                                                 'devient un fichier (ou plusieurs, pour un carrousel). Un lien de '
                                                 'tableau, de profil ou de recherche ne télécharge pas toutes les '
                                                 'épingles : copiez chaque épingle voulue.',
                                                 'La zone en haut est le même outil de lot que sur la <a '
                                                 'href="/">page d’accueil</a>. En Auto, une photo reste une image, '
                                                 'une vidéo devient un MP4 et un carrousel un fichier par '
                                                 'diapositive. Audio (MP3) ne garde que le son d’une épingle vidéo '
                                                 'à 192 kbps et ignore les photos.'],
                                                ['Ce que cette page ne fait pas',
                                                 'Elle ne se connecte pas à Pinterest. Les épingles secrètes, ou '
                                                 'visibles seulement après une connexion, ne peuvent pas être '
                                                 'enregistrées. Si une épingle est indisponible, la ligne indique '
                                                 'la raison et va dans failures.txt ; le reste du lot continue.',
                                                 'Voir aussi : <a href="/pinterest-video-downloader/">vidéos '
                                                 'Pinterest</a>, <a href="/how-to/pinterest/">guide Pinterest en '
                                                 'lot</a>, <a href="/mp3-downloader/">MP3</a>.']],
                                   'faq': [('Puis-je coller un tableau pour tout récupérer ?',
                                            'Non. Copiez chaque épingle publique. Un tableau n’est pas une liste '
                                            'de fichiers.'),
                                           ('Les photos sont-elles aussi enregistrées ?',
                                            'Oui, si vous laissez Auto. Le mode MP3 ignore les images.'),
                                           ('Faut-il un compte Pinterest ?',
                                            'Non. Seules les épingles publiques qui s’ouvrent sans connexion '
                                            'peuvent être enregistrées.'),
                                           ('Puis-je mélanger Pinterest et YouTube ?',
                                            'Oui. Jusqu’à 33 liens sur la page gratuite, dans un seul ZIP.')],
                                   'tool': True},
        '/reddit-downloader/': {'title': 'Télécharger Reddit : vidéos et galeries publiques',
                                'desc': 'Téléchargez des vidéos et des images publiques Reddit en lot. Collez '
                                        'jusqu’à 33 liens et enregistrez un ZIP, sans connexion.',
                                'h1': 'Téléchargeur Reddit pour <span class="m">vidéos et galeries</span>',
                                'lead': 'Enregistrez les vidéos publiques Reddit en MP4 et les diapositives d’une '
                                        'galerie en images. Collez jusqu’à 33 liens et téléchargez un ZIP.',
                                'crumb': 'Téléchargeur Reddit',
                                'howto': [('Copiez le lien public',
                                           'Utilisez un lien reddit.com, redd.it ou v.redd.it qui s’ouvre sans '
                                           'connexion.'),
                                          ('Collez la liste',
                                           'Jusqu’à 33 liens, mélangés à d’autres sites si vous voulez.'),
                                          ('Téléchargez le ZIP',
                                           'Auto enregistre le MP4 et les photos de la galerie.')],
                                'sections': [['Vidéos et galeries, pas les posts texte',
                                              'Une vidéo publique est enregistrée en MP4. Une galerie est '
                                              'enregistrée diapositive par diapositive, dans le même ordre. Un '
                                              'post uniquement textuel n’a pas de fichier et est signalé en échec. '
                                              'Les publications croisées peuvent fonctionner si le fichier '
                                              'd’origine est public.',
                                              'Aucun compte n’est nécessaire. Les posts que Reddit masque jusqu’à '
                                              'une connexion, y compris beaucoup de contenus marqués NSFW, ne '
                                              'peuvent pas être enregistrés ici.'],
                                             ['Ce que cette page ne fait pas',
                                              'Elle ne se connecte pas. Elle n’enregistre ni les commentaires ni '
                                              'tout un subreddit. Si une ligne échoue, la raison s’affiche et va '
                                              'dans failures.txt ; les autres lignes se terminent.',
                                              'Voir aussi : <a href="/reddit-image-downloader/">images Reddit</a>, '
                                              '<a href="/how-to/reddit/">guide Reddit en lot</a>, <a '
                                              'href="/imgur-downloader/">Imgur</a>.']],
                                'faq': [('Les diapositives d’une galerie sont-elles enregistrées ?',
                                         'Oui. Chaque diapositive publique devient son propre fichier, dans '
                                         'l’ordre.'),
                                        ('Que devient un post uniquement textuel ?',
                                         'Cette ligne ne produit pas de fichier et figure dans failures.txt. Le '
                                         'reste continue.'),
                                        ('Faut-il un compte Reddit ?',
                                         'Non. Seuls les posts qui s’ouvrent sans connexion peuvent être '
                                         'enregistrés.'),
                                        ('Puis-je mélanger Reddit et YouTube ?',
                                         'Oui. Jusqu’à 33 liens sur la page gratuite, dans un ZIP.')],
                                'tool': True},
        '/vimeo-downloader/': {'title': 'Télécharger Vimeo : vidéos publiques en MP4',
                               'desc': 'Téléchargez des vidéos publiques Vimeo en lot, en MP4 ou MP3. Jusqu’à 33 '
                                       'liens et un ZIP. Sans mot de passe ni connexion.',
                               'h1': 'Téléchargeur Vimeo pour <span class="m">vidéos publiques</span>',
                               'lead': 'Collez des liens Vimeo publics, jusqu’à 33, et enregistrez chaque vidéo en '
                                       'MP4, ou seulement le son en MP3 à 192 kbps, dans un ZIP.',
                               'crumb': 'Téléchargeur Vimeo',
                               'howto': [('Copiez le lien Vimeo',
                                          'Ouvrez la vidéo publique et copiez l’adresse vimeo.com. Les pages '
                                          'protégées par mot de passe ne fonctionnent pas.'),
                                         ('Ajoutez jusqu’à 33 liens',
                                          'Vous pouvez les mélanger à YouTube ou à d’autres réseaux.'),
                                         ('Téléchargez le ZIP',
                                          'Auto ou Vidéo (MP4) garde l’image. Audio (MP3) garde le son à 192 '
                                          'kbps.')],
                               'sections': [['Uniquement des vidéos publiques',
                                             'Cette page ne se connecte pas à Vimeo et ne saisit aucun mot de '
                                             'passe. Une vidéo privée, protégée ou visible seulement après une '
                                             'connexion est ignorée, avec la raison sur cette ligne.',
                                             'Sur la page gratuite, la vidéo va jusqu’à 720p et environ 10 '
                                             'minutes. Premium permet 1080p et environ 60 minutes lorsqu’un '
                                             'fichier public de cette taille existe.'],
                                            ['Ce que cette page ne fait pas',
                                             'Elle ne télécharge pas toute une chaîne ni un dossier Vimeo avec un '
                                             'seul lien : copiez chaque vidéo. Si une ligne échoue, elle va dans '
                                             'failures.txt et le reste du lot continue.',
                                             'Voir aussi : <a href="/vimeo-to-mp3/">Vimeo vers MP3</a>, <a '
                                             'href="/how-to/vimeo/">guide Vimeo en lot</a>, <a '
                                             'href="/mp3-downloader/">MP3</a>.']],
                               'faq': [('Les vidéos avec mot de passe fonctionnent-elles ?',
                                        'Non. Le site ne saisit jamais un mot de passe et ne se connecte pas.'),
                                       ('Puis-je n’enregistrer que le son ?',
                                        'Oui. Choisissez Audio (MP3) ; le débit est de 192 kbps.'),
                                       ('Puis-je mélanger Vimeo et YouTube ?',
                                        'Oui. Jusqu’à 33 liens dans un ZIP.'),
                                       ('Toute une chaîne est-elle téléchargée ?',
                                        'Non. Collez le lien de chaque vidéo publique.')],
                               'tool': True},
        '/dailymotion-downloader/': {'title': 'Télécharger Dailymotion : vidéos publiques en MP4',
                                     'desc': 'Téléchargez des vidéos publiques Dailymotion en lot. Jusqu’à 33 '
                                             'liens et un ZIP. Sans connexion ; la qualité publique est souvent '
                                             '288p.',
                                     'h1': 'Téléchargeur Dailymotion pour <span class="m">vidéos publiques</span>',
                                     'lead': 'Collez des liens Dailymotion publics et enregistrez des MP4 ou des '
                                             'MP3 dans un ZIP. Sans connexion, la qualité proposée par Dailymotion '
                                             'est souvent 288p.',
                                     'crumb': 'Téléchargeur Dailymotion',
                                     'howto': [('Copiez le lien public',
                                                'Ouvrez la vidéo sur Dailymotion et copiez l’adresse de la page de '
                                                'la vidéo.'),
                                               ('Collez jusqu’à 33 liens',
                                                'Vous pouvez les mélanger à d’autres réseaux dans le même lot.'),
                                               ('Téléchargez le ZIP',
                                                'Auto ou MP4 enregistre la vidéo. MP3 enregistre le son à 192 '
                                                'kbps.')],
                                     'sections': [['Une note honnête sur la qualité',
                                                   'Sans connexion, Dailymotion n’offre souvent qu’un fichier '
                                                   'public d’environ 288p. Cette page n’invente pas une image plus '
                                                   'nette. Premium relève le plafond à 1080p, mais ne crée pas une '
                                                   'qualité que Dailymotion ne sert pas au public.',
                                                   'S’il existe un fichier public plus net, il sera utilisé '
                                                   'jusqu’au plafond de votre offre (720p sur la page gratuite). '
                                                   'Une vidéo privée ou supprimée échoue seulement sur cette '
                                                   'ligne.'],
                                                  ['Ce que cette page ne fait pas',
                                                   'Elle ne se connecte pas à Dailymotion. Elle ne télécharge pas '
                                                   'toute une chaîne avec un seul lien. Les lignes en échec vont '
                                                   'dans failures.txt ; le reste se termine.',
                                                   'Voir aussi : <a href="/how-to/dailymotion/">guide Dailymotion '
                                                   'en lot</a>, <a href="/vimeo-downloader/">Vimeo</a>, <a '
                                                   'href="/mp3-downloader/">MP3</a>.']],
                                     'faq': [('Pourquoi la vidéo est-elle en 288p ?',
                                              'Dailymotion n’offre souvent que cette qualité publique sans '
                                              'connexion. Cette page n’invente pas une résolution plus élevée. '
                                              'Premium ne l’invente pas non plus.'),
                                             ('Faut-il un compte ?',
                                              'Non. Seules les vidéos qui s’ouvrent sans connexion peuvent être '
                                              'enregistrées.'),
                                             ('Puis-je mélanger Dailymotion et YouTube ?',
                                              'Oui. Jusqu’à 33 liens dans un ZIP.'),
                                             ('Toute une chaîne est-elle téléchargée ?',
                                              'Non. Copiez chaque vidéo voulue.')],
                                     'tool': True},
        '/imgur-downloader/': {'title': 'Télécharger Imgur : images et albums publics',
                               'desc': 'Téléchargez des images, albums et vidéos publics Imgur en lot. Jusqu’à 33 '
                                       'liens et un ZIP, sans connexion.',
                               'h1': 'Téléchargeur Imgur pour <span class="m">plusieurs fichiers publics</span>',
                               'lead': 'Collez des liens Imgur publics — une image, un album ou une vidéo — '
                                       'jusqu’à 33, et enregistrez un ZIP. Vous pouvez les mélanger à d’autres '
                                       'réseaux.',
                               'crumb': 'Téléchargeur Imgur',
                               'howto': [('Copiez le lien Imgur',
                                          'Ouvrez l’image, l’album ou la vidéo et copiez l’adresse, ou utilisez '
                                          'Partager s’il apparaît.'),
                                         ('Ajoutez jusqu’à 33 liens',
                                          'Les liens Imgur peuvent côtoyer YouTube ou Instagram.'),
                                         ('Téléchargez le ZIP',
                                          'Auto enregistre les photos comme photos. Un album donne un fichier par '
                                          'image.')],
                               'sections': [['Albums, images et vidéos',
                                             'Un album public est enregistré comme un fichier par image, dans '
                                             'l’ordre. Une vidéo publique Imgur est enregistrée en MP4. Auto '
                                             'convient si la liste mélange photos et vidéos ; MP3 ignore les '
                                             'images.',
                                             'Si Imgur limite le rythme des requêtes, cette ligne indique la '
                                             'raison. Attendez quelques minutes et réessayez ce lien. Le reste du '
                                             'lot peut se terminer.'],
                                            ['Ce que cette page ne fait pas',
                                             'Elle ne se connecte pas à Imgur. Les images privées ou non publiées '
                                             'sont ignorées. Ne téléchargez que des fichiers que vous avez créés '
                                             'ou que vous avez le droit de conserver.',
                                             'Voir aussi : <a href="/flickr-downloader/">Flickr</a>, <a '
                                             'href="/wikimedia-downloader/">Wikimedia</a>, <a '
                                             'href="/how-to/imgur/">guide Imgur en lot</a>.']],
                               'faq': [('Un album devient-il un seul fichier ?',
                                        'Non. Chaque image d’un album public est enregistrée séparément, dans '
                                        'l’ordre, dans le ZIP.'),
                                       ('Faut-il un compte Imgur ?',
                                        'Non. Seules les pages publiques qui s’ouvrent sans connexion peuvent être '
                                        'enregistrées.'),
                                       ('Que faire si Imgur bloque le téléchargement ?',
                                        'Cette ligne indique la raison et va dans failures.txt. Attendez quelques '
                                        'minutes et réessayez ce lien.'),
                                       ('Puis-je mélanger Imgur et YouTube ?',
                                        'Oui. Jusqu’à 33 liens sur la page gratuite, dans un ZIP.')],
                               'tool': True},
        '/flickr-downloader/': {'title': 'Télécharger Flickr : photos publiques en lot',
                                'desc': 'Téléchargez des photos publiques Flickr en lot. Collez jusqu’à 33 liens '
                                        'de photos et enregistrez un ZIP, seul ou mélangé à d’autres réseaux.',
                                'h1': 'Téléchargeur Flickr pour <span class="m">plusieurs photos publiques</span>',
                                'lead': 'Collez des liens de photos publiques Flickr, jusqu’à 33, et enregistrez '
                                        'les images dans un ZIP. Les liens courts flic.kr fonctionnent aussi.',
                                'crumb': 'Téléchargeur Flickr',
                                'howto': [('Copiez le lien de la photo',
                                           'Ouvrez la page de la photo et copiez l’adresse, y compris les liens '
                                           'courts flic.kr.'),
                                          ('Ajoutez jusqu’à 33 liens',
                                           'Vous pouvez les mélanger à d’autres réseaux dans le même lot.'),
                                          ('Téléchargez le ZIP',
                                           'Chaque photo publique est enregistrée comme image. Auto est le bon '
                                           'choix.')],
                                'sections': [['Photos publiques, un ZIP',
                                              'Cette page enregistre la photo de chaque lien public que vous '
                                              'collez. Un lien d’album ou de profil ne télécharge pas '
                                              'automatiquement toutes les photos : copiez chaque photo voulue, '
                                              'jusqu’à 33 sur la page gratuite.',
                                              'Le site ne se connecte pas à Flickr. Les photos privées, ou '
                                              'visibles seulement après une connexion, sont ignorées.'],
                                             ['Ce que cette page ne fait pas',
                                              'Il ne fait pas abstraction des licences : ne téléchargez que ce que '
                                              'vous avez créé ou que vous avez le droit de conserver. Si une ligne '
                                              'échoue, la raison va dans failures.txt et le reste continue.',
                                              'Voir aussi : <a href="/imgur-downloader/">Imgur</a>, <a '
                                              'href="/wikimedia-downloader/">Wikimedia</a>, <a '
                                              'href="/how-to/flickr/">guide Flickr en lot</a>.']],
                                'faq': [('Les liens flic.kr fonctionnent-ils ?',
                                         'Oui. Les liens courts et les pages complètes d’une photo publique sont '
                                         'acceptés.'),
                                        ('Un album entier se télécharge-t-il avec un lien ?',
                                         'Non. Copiez chaque photo voulue.'),
                                        ('Faut-il un compte Flickr ?',
                                         'Non. Seules les photos publiques qui s’ouvrent sans connexion peuvent '
                                         'être enregistrées.'),
                                        ('Puis-je mélanger Flickr et YouTube ?',
                                         'Oui. Jusqu’à 33 liens dans un ZIP.')],
                                'tool': True},
        '/wikimedia-downloader/': {'title': 'Télécharger Wikimedia : le fichier actuel en lot',
                                   'desc': 'Téléchargez des fichiers publics actuels de Wikimedia Commons ou '
                                           'Wikipédia. Jusqu’à 33 liens et un ZIP ; pas d’anciennes révisions.',
                                   'h1': 'Téléchargeur Wikimedia pour <span class="m">le fichier actuel</span>',
                                   'lead': 'Collez des liens vers la page d’un fichier public de Wikimedia Commons '
                                           'ou Wikipédia et enregistrez la version actuelle, pas les anciennes '
                                           'révisions, dans un ZIP.',
                                   'crumb': 'Téléchargeur Wikimedia',
                                   'howto': [('Copiez la page du fichier',
                                              'Utilisez l’adresse de la page actuelle du fichier, pas un lien vers '
                                              'une ancienne révision.'),
                                             ('Ajoutez jusqu’à 33 liens',
                                              'Vous pouvez les mélanger à d’autres réseaux dans le même lot.'),
                                             ('Téléchargez le ZIP',
                                              'Le fichier actuel est enregistré. Auto conserve images et vidéos.')],
                                   'sections': [['Uniquement la version actuelle',
                                                 'Cette page enregistre le fichier affiché maintenant sur la page '
                                                 'du fichier, pas une ancienne révision. Si le lien pointe vers '
                                                 'une version historique, elle est ignorée ou seul le fichier '
                                                 'actuel est enregistré, pas tout l’historique.',
                                                 'Beaucoup de fichiers de Commons ont une licence qui permet la '
                                                 'réutilisation ; pas tous. Vérifiez la licence sur la page du '
                                                 'fichier et ne téléchargez que ce que vous avez le droit '
                                                 'd’utiliser.'],
                                                ['Ce que cette page ne fait pas',
                                                 'Elle ne télécharge pas toute une catégorie ni une galerie '
                                                 'Wikipédia avec un seul lien. Copiez chaque fichier. Les lignes '
                                                 'en échec vont dans failures.txt.',
                                                 'Voir aussi : <a href="/how-to/wikimedia/">guide Wikimedia en '
                                                 'lot</a>, <a href="/imgur-downloader/">Imgur</a>, <a '
                                                 'href="/flickr-downloader/">Flickr</a>.']],
                                   'faq': [('Les anciennes révisions sont-elles téléchargées ?',
                                            'Non. Seul le fichier actuel de cette page est enregistré.'),
                                           ('Puis-je coller une catégorie de Commons ?',
                                            'Non. Copiez la page de chaque fichier voulu.'),
                                           ('Tous les fichiers sont-ils réutilisables ?',
                                            'Non. Consultez la licence sur la page du fichier avant d’utiliser le '
                                            'fichier.'),
                                           ('Puis-je mélanger Wikimedia et YouTube ?',
                                            'Oui. Jusqu’à 33 liens dans un ZIP.')],
                                   'tool': True}},
 'de': {'/pinterest-downloader/': {'title': 'Pinterest-Downloader: Pins, Fotos und Videos',
                                   'desc': 'Laden Sie öffentliche Pinterest-Pins gesammelt herunter: Fotos, '
                                           'Karussells und Videos. Bis zu 33 Links und eine ZIP-Datei, ohne '
                                           'Anmeldung.',
                                   'h1': 'Pinterest-Downloader für <span class="m">viele Pins auf einmal</span>',
                                   'lead': 'Fügen Sie Links zu öffentlichen Pinterest-Pins ein — Fotos, Karussells '
                                           'oder Videos — bis zu 33, und speichern Sie eine ZIP-Datei. Sie können '
                                           'sie in derselben Liste mit anderen Netzen mischen.',
                                   'crumb': 'Pinterest-Downloader',
                                   'howto': [('Kopieren Sie den Pin-Link',
                                              'Öffnen Sie den öffentlichen Pin und kopieren Sie die Pin-Adresse, '
                                              'nicht ein Board oder ein Profil.'),
                                             ('Fügen Sie bis zu 33 Links hinzu',
                                              'Pins können im selben Stapel wie YouTube oder Instagram stehen.'),
                                             ('Laden Sie die ZIP-Datei herunter',
                                              'Lassen Sie Auto an, um das Foto, das Karussell oder das MP4-Video '
                                              'zu speichern.')],
                                   'sections': [['Pins, nicht ein ganzes Board',
                                                 'Diese Seite speichert öffentliche Pins. Jeder Pin wird zu einer '
                                                 'Datei (oder zu mehreren, bei einem Karussell). Ein Board-, '
                                                 'Profil- oder Such-Link lädt nicht alle Pins herunter: Kopieren '
                                                 'Sie jeden gewünschten Pin.',
                                                 'Das Feld oben ist dasselbe Sammel-Tool wie auf der <a '
                                                 'href="/">Startseite</a>. Bei Auto bleibt ein Foto ein Bild, ein '
                                                 'Video wird zu MP4 und ein Karussell zu einer Datei pro Folie. '
                                                 'Audio (MP3) speichert nur den Ton eines Video-Pins mit 192 kbps '
                                                 'und überspringt Fotos.'],
                                                ['Was diese Seite nicht tut',
                                                 'Sie meldet sich nicht bei Pinterest an. Geheime Pins oder Pins, '
                                                 'die nur nach einer Anmeldung sichtbar sind, können nicht '
                                                 'gespeichert werden. Wenn ein Pin nicht verfügbar ist, zeigt die '
                                                 'Zeile den Grund und steht in failures.txt; der Rest des Stapels '
                                                 'läuft weiter.',
                                                 'Siehe auch: <a '
                                                 'href="/pinterest-video-downloader/">Pinterest-Videos</a>, <a '
                                                 'href="/how-to/pinterest/">Pinterest-Sammelanleitung</a>, <a '
                                                 'href="/mp3-downloader/">MP3</a>.']],
                                   'faq': [('Kann ich einen Board-Link einfügen und alle Pins erhalten?',
                                            'Nein. Kopieren Sie jeden öffentlichen Pin. Ein Board ist keine '
                                            'Dateiliste.'),
                                           ('Werden Fotos auch gespeichert?',
                                            'Ja, wenn Auto ausgewählt bleibt. Der MP3-Modus überspringt Bilder.'),
                                           ('Brauche ich ein Pinterest-Konto?',
                                            'Nein. Es werden nur öffentliche Pins gespeichert, die ohne Anmeldung '
                                            'zu öffnen sind.'),
                                           ('Kann ich Pinterest mit YouTube mischen?',
                                            'Ja. Bis zu 33 Links auf der kostenlosen Seite, in einer ZIP-Datei.')],
                                   'tool': True},
        '/reddit-downloader/': {'title': 'Reddit-Downloader: Öffentliche Videos und Galerien',
                                'desc': 'Laden Sie öffentliche Reddit-Videos und -Bilder gesammelt herunter. Fügen '
                                        'Sie bis zu 33 Links ein und speichern Sie eine ZIP-Datei, ohne Anmeldung.',
                                'h1': 'Reddit-Downloader für <span class="m">Videos und Galerien</span>',
                                'lead': 'Speichern Sie öffentliche Reddit-Videos als MP4 und die Folien einer '
                                        'Galerie als Bilder. Fügen Sie bis zu 33 Links ein und laden Sie eine '
                                        'ZIP-Datei herunter.',
                                'crumb': 'Reddit-Downloader',
                                'howto': [('Kopieren Sie den öffentlichen Link',
                                           'Verwenden Sie einen reddit.com-, redd.it- oder v.redd.it-Link, der '
                                           'ohne Anmeldung öffnet.'),
                                          ('Fügen Sie die Liste ein',
                                           'Bis zu 33 Links, bei Bedarf gemischt mit anderen Seiten.'),
                                          ('Laden Sie die ZIP-Datei herunter',
                                           'Auto speichert MP4 und die Galeriebilder.')],
                                'sections': [['Videos und Galerien, keine Textbeiträge',
                                              'Ein öffentliches Video wird als MP4 gespeichert. Eine Galerie wird '
                                              'Folie für Folie in derselben Reihenfolge gespeichert. Ein reiner '
                                              'Textbeitrag hat keine Datei und gilt als Fehler. Cross-Posts können '
                                              'funktionieren, wenn die Originaldatei öffentlich ist.',
                                              'Kein Konto nötig. Beiträge, die Reddit bis zur Anmeldung verbirgt, '
                                              'einschließlich vieler als NSFW markierter Inhalte, können hier '
                                              'nicht gespeichert werden.'],
                                             ['Was diese Seite nicht tut',
                                              'Sie meldet sich nicht an. Sie speichert weder Kommentare noch ein '
                                              'ganzes Subreddit. Wenn eine Zeile fehlschlägt, erscheint der Grund '
                                              'in failures.txt; die anderen Zeilen werden fertig.',
                                              'Siehe auch: <a href="/reddit-image-downloader/">Reddit-Bilder</a>, '
                                              '<a href="/how-to/reddit/">Reddit-Sammelanleitung</a>, <a '
                                              'href="/imgur-downloader/">Imgur</a>.']],
                                'faq': [('Werden Galerie-Folien gespeichert?',
                                         'Ja. Jede öffentliche Folie wird zur eigenen Datei, in der ursprünglichen '
                                         'Reihenfolge.'),
                                        ('Was passiert mit einem Textbeitrag?',
                                         'Diese Zeile erzeugt keine Datei und steht in failures.txt. Der Rest '
                                         'läuft weiter.'),
                                        ('Brauche ich ein Reddit-Konto?',
                                         'Nein. Es werden nur Beiträge gespeichert, die ohne Anmeldung zu öffnen '
                                         'sind.'),
                                        ('Kann ich Reddit mit YouTube mischen?',
                                         'Ja. Bis zu 33 Links auf der kostenlosen Seite, in einer ZIP-Datei.')],
                                'tool': True},
        '/vimeo-downloader/': {'title': 'Vimeo-Downloader: Öffentliche Videos als MP4',
                               'desc': 'Laden Sie öffentliche Vimeo-Videos gesammelt als MP4 oder MP3 herunter. '
                                       'Bis zu 33 Links und eine ZIP-Datei. Ohne Passwort und ohne Anmeldung.',
                               'h1': 'Vimeo-Downloader für <span class="m">öffentliche Videos</span>',
                               'lead': 'Fügen Sie öffentliche Vimeo-Links ein, bis zu 33, und speichern Sie jedes '
                                       'Video als MP4 oder nur den Ton als MP3 mit 192 kbps, in einer ZIP-Datei.',
                               'crumb': 'Vimeo-Downloader',
                               'howto': [('Kopieren Sie den Vimeo-Link',
                                          'Öffnen Sie das öffentliche Video und kopieren Sie die '
                                          'vimeo.com-Adresse. Seiten mit Passwort funktionieren nicht.'),
                                         ('Fügen Sie bis zu 33 Links hinzu',
                                          'Sie können sie mit YouTube oder anderen Netzen mischen.'),
                                         ('Laden Sie die ZIP-Datei herunter',
                                          'Auto oder Video (MP4) behält das Bild. Audio (MP3) speichert den Ton '
                                          'mit 192 kbps.')],
                               'sections': [['Nur öffentliche Videos',
                                             'Diese Seite meldet sich nicht bei Vimeo an und gibt keine Passwörter '
                                             'ein. Ein privates, passwortgeschütztes oder nur nach Anmeldung '
                                             'sichtbares Video wird übersprungen, mit dem Grund in dieser Zeile.',
                                             'Auf der kostenlosen Seite geht das Video bis 720p und etwa 10 '
                                             'Minuten. Premium erlaubt 1080p und etwa 60 Minuten, wenn eine '
                                             'öffentliche Datei dieser Größe existiert.'],
                                            ['Was diese Seite nicht tut',
                                             'Sie lädt nicht einen ganzen Kanal oder einen Vimeo-Ordner mit einem '
                                             'Link herunter: Kopieren Sie jedes Video. Wenn eine Zeile '
                                             'fehlschlägt, steht sie in failures.txt und der Rest läuft weiter.',
                                             'Siehe auch: <a href="/vimeo-to-mp3/">Vimeo zu MP3</a>, <a '
                                             'href="/how-to/vimeo/">Vimeo-Sammelanleitung</a>, <a '
                                             'href="/mp3-downloader/">MP3</a>.']],
                               'faq': [('Funktionieren Videos mit Passwort?',
                                        'Nein. Die Seite gibt nie ein Passwort ein und meldet sich nicht an.'),
                                       ('Kann ich nur den Ton speichern?',
                                        'Ja. Wählen Sie Audio (MP3); die Bitrate ist 192 kbps.'),
                                       ('Kann ich Vimeo und YouTube mischen?',
                                        'Ja. Bis zu 33 Links in einer ZIP-Datei.'),
                                       ('Wird ein ganzer Kanal heruntergeladen?',
                                        'Nein. Fügen Sie den Link jedes öffentlichen Videos ein.')],
                               'tool': True},
        '/dailymotion-downloader/': {'title': 'Dailymotion-Downloader: Öffentliche Videos als MP4',
                                     'desc': 'Laden Sie öffentliche Dailymotion-Videos gesammelt herunter. Bis zu '
                                             '33 Links und eine ZIP-Datei. Ohne Anmeldung ist die öffentliche '
                                             'Qualität oft 288p.',
                                     'h1': 'Dailymotion-Downloader für <span class="m">öffentliche Videos</span>',
                                     'lead': 'Fügen Sie öffentliche Dailymotion-Links ein und speichern Sie MP4 '
                                             'oder MP3 in einer ZIP-Datei. Ohne Anmeldung bietet Dailymotion oft '
                                             'nur 288p.',
                                     'crumb': 'Dailymotion-Downloader',
                                     'howto': [('Kopieren Sie den öffentlichen Link',
                                                'Öffnen Sie das Video auf Dailymotion und kopieren Sie die Adresse '
                                                'der Videoseite.'),
                                               ('Fügen Sie bis zu 33 Links ein',
                                                'Sie können sie im selben Stapel mit anderen Netzen mischen.'),
                                               ('Laden Sie die ZIP-Datei herunter',
                                                'Auto oder MP4 speichert das Video. MP3 speichert den Ton mit 192 '
                                                'kbps.')],
                                     'sections': [['Ein ehrlicher Hinweis zur Qualität',
                                                   'Ohne Anmeldung bietet Dailymotion oft nur eine öffentliche '
                                                   'Datei von etwa 288p. Diese Seite erfindet kein schärferes '
                                                   'Bild. Premium hebt die Obergrenze auf 1080p, erzeugt aber '
                                                   'keine Qualität, die Dailymotion der Öffentlichkeit nicht '
                                                   'liefert.',
                                                   'Gibt es eine schärfere öffentliche Datei, wird sie bis zur '
                                                   'Grenze Ihres Tarifs genutzt (720p auf der kostenlosen Seite). '
                                                   'Ein privates oder gelöschtes Video schlägt nur in dieser Zeile '
                                                   'fehl.'],
                                                  ['Was diese Seite nicht tut',
                                                   'Sie meldet sich nicht bei Dailymotion an. Sie lädt nicht einen '
                                                   'ganzen Kanal mit einem Link herunter. Fehlgeschlagene Zeilen '
                                                   'stehen in failures.txt; der Rest wird fertig.',
                                                   'Siehe auch: <a '
                                                   'href="/how-to/dailymotion/">Dailymotion-Sammelanleitung</a>, '
                                                   '<a href="/vimeo-downloader/">Vimeo</a>, <a '
                                                   'href="/mp3-downloader/">MP3</a>.']],
                                     'faq': [('Warum ist das Video in 288p?',
                                              'Dailymotion bietet ohne Anmeldung oft nur diese öffentliche '
                                              'Qualität. Diese Seite erfindet keine höhere Auflösung. Premium '
                                              'erfindet sie ebenfalls nicht.'),
                                             ('Brauche ich ein Konto?',
                                              'Nein. Es werden nur Videos gespeichert, die ohne Anmeldung zu '
                                              'öffnen sind.'),
                                             ('Kann ich Dailymotion mit YouTube mischen?',
                                              'Ja. Bis zu 33 Links in einer ZIP-Datei.'),
                                             ('Wird ein ganzer Kanal heruntergeladen?',
                                              'Nein. Kopieren Sie jedes gewünschte Video.')],
                                     'tool': True},
        '/imgur-downloader/': {'title': 'Imgur-Downloader: Öffentliche Bilder und Alben',
                               'desc': 'Laden Sie öffentliche Imgur-Bilder, -Alben und -Videos gesammelt herunter. '
                                       'Bis zu 33 Links und eine ZIP-Datei, ohne Anmeldung.',
                               'h1': 'Imgur-Downloader für <span class="m">viele öffentliche Dateien</span>',
                               'lead': 'Fügen Sie öffentliche Imgur-Links ein — ein Bild, ein Album oder ein Video '
                                       '— bis zu 33, und speichern Sie eine ZIP-Datei. Sie können sie mit anderen '
                                       'Netzen mischen.',
                               'crumb': 'Imgur-Downloader',
                               'howto': [('Kopieren Sie den Imgur-Link',
                                          'Öffnen Sie das Bild, das Album oder das Video und kopieren Sie die '
                                          'Adresse, oder nutzen Sie Teilen, falls angezeigt.'),
                                         ('Fügen Sie bis zu 33 Links hinzu',
                                          'Imgur-Links können neben YouTube oder Instagram stehen.'),
                                         ('Laden Sie die ZIP-Datei herunter',
                                          'Auto speichert Fotos als Bilder. Ein Album ergibt eine Datei pro '
                                          'Bild.')],
                               'sections': [['Alben, Bilder und Videos',
                                             'Ein öffentliches Album wird als eine Datei pro Bild gespeichert, in '
                                             'der Reihenfolge. Ein öffentliches Imgur-Video wird als MP4 '
                                             'gespeichert. Auto ist richtig, wenn die Liste Fotos und Videos '
                                             'mischt; MP3 überspringt Bilder.',
                                             'Wenn Imgur die Anfragerate begrenzt, zeigt diese Zeile den Grund. '
                                             'Warten Sie ein paar Minuten und versuchen Sie diesen Link erneut. '
                                             'Der Rest des Stapels kann fertig werden.'],
                                            ['Was diese Seite nicht tut',
                                             'Sie meldet sich nicht bei Imgur an. Private oder unveröffentlichte '
                                             'Bilder werden übersprungen. Laden Sie nur Dateien herunter, die Sie '
                                             'erstellt haben oder die Sie behalten dürfen.',
                                             'Siehe auch: <a href="/flickr-downloader/">Flickr</a>, <a '
                                             'href="/wikimedia-downloader/">Wikimedia</a>, <a '
                                             'href="/how-to/imgur/">Imgur-Sammelanleitung</a>.']],
                               'faq': [('Wird ein Album zu einer Datei?',
                                        'Nein. Jedes Bild eines öffentlichen Albums wird einzeln, in der '
                                        'Reihenfolge, in der ZIP-Datei gespeichert.'),
                                       ('Brauche ich ein Imgur-Konto?',
                                        'Nein. Es werden nur öffentliche Seiten gespeichert, die ohne Anmeldung zu '
                                        'öffnen sind.'),
                                       ('Was tun, wenn Imgur den Download blockiert?',
                                        'Diese Zeile zeigt den Grund und steht in failures.txt. Warten Sie ein '
                                        'paar Minuten und versuchen Sie diesen Link erneut.'),
                                       ('Kann ich Imgur mit YouTube mischen?',
                                        'Ja. Bis zu 33 Links auf der kostenlosen Seite, in einer ZIP-Datei.')],
                               'tool': True},
        '/flickr-downloader/': {'title': 'Flickr-Downloader: Öffentliche Fotos gesammelt',
                                'desc': 'Laden Sie öffentliche Flickr-Fotos gesammelt herunter. Fügen Sie bis zu '
                                        '33 Foto-Links ein und speichern Sie eine ZIP-Datei, allein oder mit '
                                        'anderen Netzen.',
                                'h1': 'Flickr-Downloader für <span class="m">viele öffentliche Fotos</span>',
                                'lead': 'Fügen Sie öffentliche Flickr-Foto-Links ein, bis zu 33, und speichern Sie '
                                        'die Bilder in einer ZIP-Datei. Kurze flic.kr-Links funktionieren '
                                        'ebenfalls.',
                                'crumb': 'Flickr-Downloader',
                                'howto': [('Kopieren Sie den Foto-Link',
                                           'Öffnen Sie die Fotoseite und kopieren Sie die Adresse, einschließlich '
                                           'kurzer flic.kr-Links.'),
                                          ('Fügen Sie bis zu 33 Links hinzu',
                                           'Sie können sie im selben Stapel mit anderen Netzen mischen.'),
                                          ('Laden Sie die ZIP-Datei herunter',
                                           'Jedes öffentliche Foto wird als Bild gespeichert. Auto ist die '
                                           'richtige Wahl.')],
                                'sections': [['Öffentliche Fotos, eine ZIP-Datei',
                                              'Diese Seite speichert das Foto jedes öffentlichen Links, den Sie '
                                              'einfügen. Ein Album- oder Profil-Link lädt nicht automatisch alle '
                                              'Fotos: Kopieren Sie jedes gewünschte Foto, bis zu 33 auf der '
                                              'kostenlosen Seite.',
                                              'Die Seite meldet sich nicht bei Flickr an. Private Fotos oder '
                                              'Fotos, die nur nach einer Anmeldung sichtbar sind, werden '
                                              'übersprungen.'],
                                             ['Was diese Seite nicht tut',
                                              'Sie ignoriert Lizenzen nicht: Laden Sie nur herunter, was Sie '
                                              'erstellt haben oder behalten dürfen. Wenn eine Zeile fehlschlägt, '
                                              'steht der Grund in failures.txt und der Rest läuft weiter.',
                                              'Siehe auch: <a href="/imgur-downloader/">Imgur</a>, <a '
                                              'href="/wikimedia-downloader/">Wikimedia</a>, <a '
                                              'href="/how-to/flickr/">Flickr-Sammelanleitung</a>.']],
                                'faq': [('Funktionieren flic.kr-Links?',
                                         'Ja. Kurze Links und vollständige Seiten eines öffentlichen Fotos werden '
                                         'akzeptiert.'),
                                        ('Wird ein ganzes Album mit einem Link heruntergeladen?',
                                         'Nein. Kopieren Sie jedes gewünschte Foto.'),
                                        ('Brauche ich ein Flickr-Konto?',
                                         'Nein. Es werden nur öffentliche Fotos gespeichert, die ohne Anmeldung zu '
                                         'öffnen sind.'),
                                        ('Kann ich Flickr mit YouTube mischen?',
                                         'Ja. Bis zu 33 Links in einer ZIP-Datei.')],
                                'tool': True},
        '/wikimedia-downloader/': {'title': 'Wikimedia-Downloader: Die aktuelle Datei im Stapel',
                                   'desc': 'Laden Sie aktuelle öffentliche Dateien von Wikimedia Commons oder '
                                           'Wikipedia herunter. Bis zu 33 Links und eine ZIP-Datei; keine alten '
                                           'Versionen.',
                                   'h1': 'Wikimedia-Downloader für <span class="m">die aktuelle Datei</span>',
                                   'lead': 'Fügen Sie Links zur Dateiseite einer öffentlichen Datei auf Wikimedia '
                                           'Commons oder Wikipedia ein und speichern Sie die aktuelle Version, '
                                           'nicht alte Überarbeitungen, in einer ZIP-Datei.',
                                   'crumb': 'Wikimedia-Downloader',
                                   'howto': [('Kopieren Sie die Dateiseite',
                                              'Verwenden Sie die Adresse der aktuellen Dateiseite, nicht einen '
                                              'Link zu einer alten Überarbeitung.'),
                                             ('Fügen Sie bis zu 33 Links hinzu',
                                              'Sie können sie im selben Stapel mit anderen Netzen mischen.'),
                                             ('Laden Sie die ZIP-Datei herunter',
                                              'Gespeichert wird die aktuelle Datei. Auto behält Bilder und '
                                              'Videos.')],
                                   'sections': [['Nur die aktuelle Version',
                                                 'Diese Seite speichert die Datei, die jetzt auf der Dateiseite '
                                                 'angezeigt wird, nicht eine alte Überarbeitung. Zeigt der Link '
                                                 'auf eine historische Version, wird sie übersprungen oder nur die '
                                                 'aktuelle Datei gespeichert, nicht die gesamte Geschichte.',
                                                 'Viele Commons-Dateien haben eine Lizenz, die die '
                                                 'Weiterverwendung erlaubt; nicht alle. Prüfen Sie die Lizenz auf '
                                                 'der Dateiseite und laden Sie nur herunter, was Sie nutzen '
                                                 'dürfen.'],
                                                ['Was diese Seite nicht tut',
                                                 'Sie lädt nicht eine ganze Kategorie oder eine Wikipedia-Galerie '
                                                 'mit einem Link herunter. Kopieren Sie jede Datei. '
                                                 'Fehlgeschlagene Zeilen stehen in failures.txt.',
                                                 'Siehe auch: <a '
                                                 'href="/how-to/wikimedia/">Wikimedia-Sammelanleitung</a>, <a '
                                                 'href="/imgur-downloader/">Imgur</a>, <a '
                                                 'href="/flickr-downloader/">Flickr</a>.']],
                                   'faq': [('Werden alte Überarbeitungen heruntergeladen?',
                                            'Nein. Nur die aktuelle Datei dieser Seite wird gespeichert.'),
                                           ('Kann ich eine Commons-Kategorie einfügen?',
                                            'Nein. Kopieren Sie die Seite jeder gewünschten Datei.'),
                                           ('Dürfen alle Dateien weiterverwendet werden?',
                                            'Nein. Lesen Sie die Lizenz auf der Dateiseite, bevor Sie die Datei '
                                            'nutzen.'),
                                           ('Kann ich Wikimedia mit YouTube mischen?',
                                            'Ja. Bis zu 33 Links in einer ZIP-Datei.')],
                                   'tool': True}},
 'it': {'/pinterest-downloader/': {'title': 'Scaricare Pinterest: pin, foto e video',
                                   'desc': 'Scarica pin pubblici di Pinterest in blocco: foto, caroselli e video. '
                                           'Fino a 33 link e uno ZIP, senza accedere.',
                                   'h1': 'Downloader di Pinterest per <span class="m">molti pin alla volta</span>',
                                   'lead': 'Incolla link di pin pubblici di Pinterest — foto, caroselli o video — '
                                           'fino a 33, e salva uno ZIP. Puoi mescolarli con altre reti nella '
                                           'stessa lista.',
                                   'crumb': 'Downloader di Pinterest',
                                   'howto': [('Copia il link del pin',
                                              'Apri il pin pubblico e copia l’indirizzo del pin, non una bacheca '
                                              'né un profilo.'),
                                             ('Aggiungi fino a 33 link',
                                              'I pin possono stare nello stesso lotto di YouTube o Instagram.'),
                                             ('Scarica lo ZIP',
                                              'Lascia Auto per salvare la foto, il carosello o il video MP4.')],
                                   'sections': [['Pin, non un’intera bacheca',
                                                 'Questa pagina salva pin pubblici. Ogni pin diventa un file (o '
                                                 'più file, se è un carosello). Un link di bacheca, profilo o '
                                                 'ricerca non scarica tutti i pin: copia ogni pin che vuoi.',
                                                 'La casella in alto è lo stesso strumento collettivo della <a '
                                                 'href="/">home</a>. In Auto una foto resta un’immagine, un video '
                                                 'diventa MP4 e un carosello un file per diapositiva. Audio (MP3) '
                                                 'tiene solo il suono di un pin video a 192 kbps e salta le foto.'],
                                                ['Cosa questa pagina non fa',
                                                 'Non accede a Pinterest. I pin segreti o visibili solo dopo '
                                                 'l’accesso non si possono salvare. Se un pin non è disponibile, '
                                                 'la riga mostra il motivo e va in failures.txt; il resto del '
                                                 'lotto continua.',
                                                 'Vedi anche: <a href="/pinterest-video-downloader/">video di '
                                                 'Pinterest</a>, <a href="/how-to/pinterest/">guida collettiva '
                                                 'Pinterest</a>, <a href="/mp3-downloader/">MP3</a>.']],
                                   'faq': [('Posso incollare una bacheca e ottenere tutti i pin?',
                                            'No. Copia ogni pin pubblico. Una bacheca non è un elenco di file.'),
                                           ('Vengono salvate anche le foto?',
                                            'Sì, se lasci Auto. La modalità MP3 salta le immagini.'),
                                           ('Serve un account Pinterest?',
                                            'No. Si salvano solo i pin pubblici che si aprono senza accedere.'),
                                           ('Posso mescolare Pinterest e YouTube?',
                                            'Sì. Fino a 33 link nella pagina gratuita, in un solo ZIP.')],
                                   'tool': True},
        '/reddit-downloader/': {'title': 'Scaricare Reddit: video pubblici e gallerie',
                                'desc': 'Scarica video e immagini pubblici di Reddit in blocco. Incolla fino a 33 '
                                        'link e salva uno ZIP, senza accedere.',
                                'h1': 'Downloader di Reddit per <span class="m">video e gallerie</span>',
                                'lead': 'Salva i video pubblici di Reddit come MP4 e le diapositive di una '
                                        'galleria come foto. Incolla fino a 33 link e scarica uno ZIP.',
                                'crumb': 'Downloader di Reddit',
                                'howto': [('Copia il link pubblico',
                                           'Usa un link reddit.com, redd.it o v.redd.it che si apre senza '
                                           'accedere.'),
                                          ('Incolla l’elenco', 'Fino a 33 link, mescolati con altri siti se vuoi.'),
                                          ('Scarica lo ZIP', 'Auto salva MP4 e le foto della galleria.')],
                                'sections': [['Video e gallerie, non i post di testo',
                                              'Un video pubblico viene salvato come MP4. Una galleria viene '
                                              'salvata diapositiva per diapositiva, nello stesso ordine. Un post '
                                              'solo di testo non ha file e risulta un errore. I cross-post possono '
                                              'funzionare se il file originale è pubblico.',
                                              'Non serve un account. I post che Reddit nasconde fino all’accesso, '
                                              'incluso molto contenuto contrassegnato come NSFW, non si possono '
                                              'salvare qui.'],
                                             ['Cosa questa pagina non fa',
                                              'Non accede. Non salva i commenti né un intero subreddit. Se una '
                                              'riga fallisce, il motivo compare e va in failures.txt; le altre '
                                              'righe finiscono.',
                                              'Vedi anche: <a href="/reddit-image-downloader/">immagini di '
                                              'Reddit</a>, <a href="/how-to/reddit/">guida collettiva Reddit</a>, '
                                              '<a href="/imgur-downloader/">Imgur</a>.']],
                                'faq': [('Le diapositive di una galleria vengono salvate?',
                                         'Sì. Ogni diapositiva pubblica diventa un file proprio, in ordine.'),
                                        ('Che succede a un post solo di testo?',
                                         'Quella riga non produce un file e finisce in failures.txt. Il resto '
                                         'continua.'),
                                        ('Serve un account Reddit?',
                                         'No. Si salvano solo i post che si aprono senza accedere.'),
                                        ('Posso mescolare Reddit e YouTube?',
                                         'Sì. Fino a 33 link nella pagina gratuita, in uno ZIP.')],
                                'tool': True},
        '/vimeo-downloader/': {'title': 'Scaricare Vimeo: video pubblici in MP4',
                               'desc': 'Scarica video pubblici di Vimeo in blocco, in MP4 o MP3. Fino a 33 link e '
                                       'uno ZIP. Senza password e senza accesso.',
                               'h1': 'Downloader di Vimeo per <span class="m">video pubblici</span>',
                               'lead': 'Incolla link pubblici di Vimeo, fino a 33, e salva ogni video come MP4 o '
                                       'solo l’audio come MP3 a 192 kbps, in uno ZIP.',
                               'crumb': 'Downloader di Vimeo',
                               'howto': [('Copia il link Vimeo',
                                          'Apri il video pubblico e copia l’indirizzo vimeo.com. Le pagine con '
                                          'password non funzionano.'),
                                         ('Aggiungi fino a 33 link', 'Puoi mescolarli con YouTube o altre reti.'),
                                         ('Scarica lo ZIP',
                                          'Auto o Video (MP4) tiene l’immagine. Audio (MP3) tiene il suono a 192 '
                                          'kbps.')],
                               'sections': [['Solo video pubblici',
                                             'Questa pagina non accede a Vimeo e non inserisce password. Un video '
                                             'privato, protetto da password o visibile solo dopo l’accesso viene '
                                             'saltato, con il motivo su quella riga.',
                                             'Nella pagina gratuita il video arriva a 720p e circa 10 minuti. '
                                             'Premium consente 1080p e circa 60 minuti quando esiste un file '
                                             'pubblico di quelle dimensioni.'],
                                            ['Cosa questa pagina non fa',
                                             'Non scarica un intero canale o una cartella Vimeo con un solo link: '
                                             'copia ogni video. Se una riga fallisce, va in failures.txt e il '
                                             'resto del lotto continua.',
                                             'Vedi anche: <a href="/vimeo-to-mp3/">Vimeo in MP3</a>, <a '
                                             'href="/how-to/vimeo/">guida collettiva Vimeo</a>, <a '
                                             'href="/mp3-downloader/">MP3</a>.']],
                               'faq': [('I video con password funzionano?',
                                        'No. Il sito non inserisce mai una password e non accede.'),
                                       ('Posso salvare solo l’audio?',
                                        'Sì. Scegli Audio (MP3); il bitrate è 192 kbps.'),
                                       ('Posso mescolare Vimeo e YouTube?', 'Sì. Fino a 33 link in uno ZIP.'),
                                       ('Si scarica un intero canale?',
                                        'No. Incolla il link di ogni video pubblico.')],
                               'tool': True},
        '/dailymotion-downloader/': {'title': 'Scaricare Dailymotion: video pubblici in MP4',
                                     'desc': 'Scarica video pubblici di Dailymotion in blocco. Fino a 33 link e '
                                             'uno ZIP. Senza accesso; la qualità pubblica è spesso 288p.',
                                     'h1': 'Downloader di Dailymotion per <span class="m">video pubblici</span>',
                                     'lead': 'Incolla link pubblici di Dailymotion e salva MP4 o MP3 in uno ZIP. '
                                             'Senza accedere, la qualità offerta da Dailymotion è spesso 288p.',
                                     'crumb': 'Downloader di Dailymotion',
                                     'howto': [('Copia il link pubblico',
                                                'Apri il video su Dailymotion e copia l’indirizzo della pagina del '
                                                'video.'),
                                               ('Incolla fino a 33 link',
                                                'Puoi mescolarli con altre reti nello stesso lotto.'),
                                               ('Scarica lo ZIP',
                                                'Auto o MP4 salva il video. MP3 salva l’audio a 192 kbps.')],
                                     'sections': [['Una nota onesta sulla qualità',
                                                   'Senza accedere, Dailymotion spesso offre solo un file pubblico '
                                                   'di circa 288p. Questa pagina non inventa un’immagine più '
                                                   'nitida. Premium alza il tetto a 1080p, ma non crea una qualità '
                                                   'che Dailymotion non fornisce al pubblico.',
                                                   'Se esiste un file pubblico più nitido, verrà usato fino al '
                                                   'tetto del tuo piano (720p nella pagina gratuita). Un video '
                                                   'privato o cancellato fallisce solo su quella riga.'],
                                                  ['Cosa questa pagina non fa',
                                                   'Non accede a Dailymotion. Non scarica un intero canale con un '
                                                   'solo link. Le righe non riuscite vanno in failures.txt; il '
                                                   'resto termina.',
                                                   'Vedi anche: <a href="/how-to/dailymotion/">guida collettiva '
                                                   'Dailymotion</a>, <a href="/vimeo-downloader/">Vimeo</a>, <a '
                                                   'href="/mp3-downloader/">MP3</a>.']],
                                     'faq': [('Perché il video è a 288p?',
                                              'Dailymotion spesso offre solo quella qualità pubblica senza '
                                              'accesso. Questa pagina non inventa una risoluzione più alta. '
                                              'Premium non la inventa nemmeno.'),
                                             ('Serve un account?',
                                              'No. Si salvano solo i video che si aprono senza accedere.'),
                                             ('Posso mescolare Dailymotion e YouTube?',
                                              'Sì. Fino a 33 link in uno ZIP.'),
                                             ('Si scarica un intero canale?', 'No. Copia ogni video che vuoi.')],
                                     'tool': True},
        '/imgur-downloader/': {'title': 'Scaricare Imgur: immagini e album pubblici',
                               'desc': 'Scarica immagini, album e video pubblici di Imgur in blocco. Fino a 33 '
                                       'link e uno ZIP, senza accedere.',
                               'h1': 'Downloader di Imgur per <span class="m">molti file pubblici</span>',
                               'lead': 'Incolla link pubblici di Imgur — un’immagine, un album o un video — fino a '
                                       '33, e salva uno ZIP. Puoi mescolarli con altre reti.',
                               'crumb': 'Downloader di Imgur',
                               'howto': [('Copia il link Imgur',
                                          'Apri l’immagine, l’album o il video e copia l’indirizzo, oppure usa '
                                          'Condividi se compare.'),
                                         ('Aggiungi fino a 33 link',
                                          'I link Imgur possono stare insieme a YouTube o Instagram.'),
                                         ('Scarica lo ZIP',
                                          'Auto salva le foto come foto. Un album diventa un file per immagine.')],
                               'sections': [['Album, immagini e video',
                                             'Un album pubblico viene salvato come un file per immagine, in '
                                             'ordine. Un video pubblico di Imgur viene salvato come MP4. Auto è la '
                                             'scelta giusta se l’elenco mescola foto e video; MP3 salta le '
                                             'immagini.',
                                             'Se Imgur limita il ritmo delle richieste, quella riga mostra il '
                                             'motivo. Aspetta qualche minuto e riprova quel link. Il resto del '
                                             'lotto può terminare.'],
                                            ['Cosa questa pagina non fa',
                                             'Non accede a Imgur. Le immagini private o non pubblicate vengono '
                                             'saltate. Scarica solo file che hai creato o che hai il diritto di '
                                             'conservare.',
                                             'Vedi anche: <a href="/flickr-downloader/">Flickr</a>, <a '
                                             'href="/wikimedia-downloader/">Wikimedia</a>, <a '
                                             'href="/how-to/imgur/">guida collettiva Imgur</a>.']],
                               'faq': [('Un album diventa un solo file?',
                                        'No. Ogni immagine di un album pubblico viene salvata a parte, in ordine, '
                                        'nello ZIP.'),
                                       ('Serve un account Imgur?',
                                        'No. Si salvano solo le pagine pubbliche che si aprono senza accedere.'),
                                       ('E se Imgur blocca il download?',
                                        'Quella riga mostra il motivo e va in failures.txt. Aspetta qualche minuto '
                                        'e riprova quel link.'),
                                       ('Posso mescolare Imgur e YouTube?',
                                        'Sì. Fino a 33 link nella pagina gratuita, in uno ZIP.')],
                               'tool': True},
        '/flickr-downloader/': {'title': 'Scaricare Flickr: foto pubbliche in blocco',
                                'desc': 'Scarica foto pubbliche di Flickr in blocco. Incolla fino a 33 link di '
                                        'foto e salva uno ZIP, da solo o mescolato con altre reti.',
                                'h1': 'Downloader di Flickr per <span class="m">molte foto pubbliche</span>',
                                'lead': 'Incolla link pubblici di foto Flickr, fino a 33, e salva le immagini in '
                                        'uno ZIP. Funzionano anche i link brevi flic.kr.',
                                'crumb': 'Downloader di Flickr',
                                'howto': [('Copia il link della foto',
                                           'Apri la pagina della foto e copia l’indirizzo, compresi i link brevi '
                                           'flic.kr.'),
                                          ('Aggiungi fino a 33 link',
                                           'Puoi mescolarli con altre reti nello stesso lotto.'),
                                          ('Scarica lo ZIP',
                                           'Ogni foto pubblica viene salvata come immagine. Auto è la scelta '
                                           'giusta.')],
                                'sections': [['Foto pubbliche, uno ZIP',
                                              'Questa pagina salva la foto di ogni link pubblico che incolli. Un '
                                              'link di album o di profilo non scarica automaticamente tutte le '
                                              'foto: copia ogni foto che vuoi, fino a 33 nella pagina gratuita.',
                                              'Il sito non accede a Flickr. Le foto private o visibili solo dopo '
                                              'l’accesso vengono saltate.'],
                                             ['Cosa questa pagina non fa',
                                              'Non ignora le licenze: scarica solo ciò che hai creato o che hai il '
                                              'diritto di conservare. Se una riga fallisce, il motivo va in '
                                              'failures.txt e il resto continua.',
                                              'Vedi anche: <a href="/imgur-downloader/">Imgur</a>, <a '
                                              'href="/wikimedia-downloader/">Wikimedia</a>, <a '
                                              'href="/how-to/flickr/">guida collettiva Flickr</a>.']],
                                'faq': [('I link flic.kr funzionano?',
                                         'Sì. I link brevi e le pagine complete di una foto pubblica sono '
                                         'accettati.'),
                                        ('Un album intero si scarica con un link?',
                                         'No. Copia ogni foto che vuoi.'),
                                        ('Serve un account Flickr?',
                                         'No. Si salvano solo le foto pubbliche che si aprono senza accedere.'),
                                        ('Posso mescolare Flickr e YouTube?', 'Sì. Fino a 33 link in uno ZIP.')],
                                'tool': True},
        '/wikimedia-downloader/': {'title': 'Scaricare Wikimedia: il file attuale in blocco',
                                   'desc': 'Scarica file pubblici attuali di Wikimedia Commons o Wikipedia. Fino a '
                                           '33 link e uno ZIP; le revisioni vecchie non sono incluse.',
                                   'h1': 'Downloader di Wikimedia per <span class="m">il file attuale</span>',
                                   'lead': 'Incolla link alla pagina di un file pubblico di Wikimedia Commons o '
                                           'Wikipedia e salva la versione attuale, non le revisioni vecchie, in '
                                           'uno ZIP.',
                                   'crumb': 'Downloader di Wikimedia',
                                   'howto': [('Copia la pagina del file',
                                              'Usa l’indirizzo della pagina attuale del file, non un link a una '
                                              'revisione vecchia.'),
                                             ('Aggiungi fino a 33 link',
                                              'Puoi mescolarli con altre reti nello stesso lotto.'),
                                             ('Scarica lo ZIP',
                                              'Viene salvato il file attuale. Auto mantiene immagini e video.')],
                                   'sections': [['Solo la versione attuale',
                                                 'Questa pagina salva il file mostrato ora nella pagina del file, '
                                                 'non una revisione vecchia. Se il link punta a una versione '
                                                 'storica, viene saltata oppure si salva solo il file attuale, non '
                                                 'tutta la cronologia.',
                                                 'Molti file di Commons hanno una licenza che ne consente il '
                                                 'riutilizzo; non tutti. Controlla la licenza nella pagina del '
                                                 'file e scarica solo ciò che hai il diritto di usare.'],
                                                ['Cosa questa pagina non fa',
                                                 'Non scarica un’intera categoria o una galleria di Wikipedia con '
                                                 'un solo link. Copia ogni file. Le righe non riuscite vanno in '
                                                 'failures.txt.',
                                                 'Vedi anche: <a href="/how-to/wikimedia/">guida collettiva '
                                                 'Wikimedia</a>, <a href="/imgur-downloader/">Imgur</a>, <a '
                                                 'href="/flickr-downloader/">Flickr</a>.']],
                                   'faq': [('Vengono scaricate le revisioni vecchie?',
                                            'No. Viene salvato solo il file attuale di quella pagina.'),
                                           ('Posso incollare una categoria di Commons?',
                                            'No. Copia la pagina di ogni file che vuoi.'),
                                           ('Tutti i file si possono riutilizzare?',
                                            'No. Leggi la licenza nella pagina del file prima di usare il file.'),
                                           ('Posso mescolare Wikimedia e YouTube?',
                                            'Sì. Fino a 33 link in uno ZIP.')],
                                   'tool': True}},
 'id': {'/pinterest-downloader/': {'title': 'Unduh Pinterest: pin, foto, dan video',
                                   'desc': 'Unduh pin Pinterest publik sekaligus: foto, karousel, dan video. '
                                           'Hingga 33 tautan dan satu ZIP, tanpa masuk akun.',
                                   'h1': 'Pengunduh Pinterest untuk <span class="m">banyak pin sekaligus</span>',
                                   'lead': 'Tempel tautan pin Pinterest publik — foto, karousel, atau video — '
                                           'hingga 33, lalu simpan satu ZIP. Anda bisa mencampurnya dengan '
                                           'jaringan lain dalam daftar yang sama.',
                                   'crumb': 'Pengunduh Pinterest',
                                   'howto': [('Salin tautan pin',
                                              'Buka pin publik dan salin alamat pin, bukan papan atau profil.'),
                                             ('Tambahkan hingga 33 tautan',
                                              'Pin dapat berada dalam batch yang sama dengan YouTube atau '
                                              'Instagram.'),
                                             ('Unduh ZIP',
                                              'Biarkan Auto untuk menyimpan foto, karousel, atau video MP4.')],
                                   'sections': [['Pin, bukan seluruh papan',
                                                 'Halaman ini menyimpan pin publik. Setiap pin menjadi satu berkas '
                                                 '(atau beberapa, jika karousel). Tautan papan, profil, atau '
                                                 'pencarian tidak mengunduh semua pin: salin setiap pin yang Anda '
                                                 'inginkan.',
                                                 'Kotak di atas adalah alat unduhan massal yang sama seperti di <a '
                                                 'href="/">beranda</a>. Pada Auto, foto tetap gambar, video '
                                                 'menjadi MP4, dan karousel menjadi satu berkas per slide. Audio '
                                                 '(MP3) hanya menyimpan suara pin video pada 192 kbps dan melewati '
                                                 'foto.'],
                                                ['Yang tidak dilakukan halaman ini',
                                                 'Halaman ini tidak masuk ke Pinterest. Pin rahasia atau yang '
                                                 'hanya terlihat setelah masuk tidak dapat disimpan. Jika sebuah '
                                                 'pin tidak tersedia, baris itu menampilkan alasan dan masuk ke '
                                                 'failures.txt; sisa batch tetap berjalan.',
                                                 'Lihat juga: <a href="/pinterest-video-downloader/">video '
                                                 'Pinterest</a>, <a href="/how-to/pinterest/">panduan massal '
                                                 'Pinterest</a>, <a href="/mp3-downloader/">MP3</a>.']],
                                   'faq': [('Bisakah saya menempel tautan papan dan mendapat semua pin?',
                                            'Tidak. Salin setiap pin publik. Papan bukan daftar berkas.'),
                                           ('Apakah foto juga disimpan?',
                                            'Ya, jika Auto dibiarkan. Mode MP3 melewati gambar.'),
                                           ('Perlukah akun Pinterest?',
                                            'Tidak. Hanya pin publik yang terbuka tanpa masuk yang dapat '
                                            'disimpan.'),
                                           ('Bisakah saya mencampur Pinterest dengan YouTube?',
                                            'Ya. Hingga 33 tautan di halaman gratis, dalam satu ZIP.')],
                                   'tool': True},
        '/reddit-downloader/': {'title': 'Unduh Reddit: video publik dan galeri',
                                'desc': 'Unduh video dan gambar Reddit publik sekaligus. Tempel hingga 33 tautan '
                                        'dan simpan satu ZIP, tanpa masuk akun.',
                                'h1': 'Pengunduh Reddit untuk <span class="m">video dan galeri</span>',
                                'lead': 'Simpan video Reddit publik sebagai MP4 dan slide galeri sebagai foto. '
                                        'Tempel hingga 33 tautan dan unduh satu ZIP.',
                                'crumb': 'Pengunduh Reddit',
                                'howto': [('Salin tautan publik',
                                           'Gunakan tautan reddit.com, redd.it, atau v.redd.it yang terbuka tanpa '
                                           'masuk.'),
                                          ('Tempel daftar',
                                           'Hingga 33 tautan, dicampur dengan situs lain jika ingin.'),
                                          ('Unduh ZIP', 'Auto menyimpan MP4 dan foto galeri.')],
                                'sections': [['Video dan galeri, bukan pos teks',
                                              'Video publik disimpan sebagai MP4. Galeri disimpan slide demi '
                                              'slide, dalam urutan yang sama. Pos hanya teks tidak punya berkas '
                                              'dan dicatat sebagai gagal. Cross-post dapat berhasil jika berkas '
                                              'aslinya publik.',
                                              'Tidak perlu akun. Pos yang disembunyikan Reddit sampai Anda masuk, '
                                              'termasuk banyak konten bertanda NSFW, tidak dapat disimpan di '
                                              'sini.'],
                                             ['Yang tidak dilakukan halaman ini',
                                              'Halaman ini tidak masuk akun. Tidak menyimpan komentar atau seluruh '
                                              'subreddit. Jika satu baris gagal, alasannya muncul dan masuk ke '
                                              'failures.txt; baris lain tetap selesai.',
                                              'Lihat juga: <a href="/reddit-image-downloader/">gambar Reddit</a>, '
                                              '<a href="/how-to/reddit/">panduan massal Reddit</a>, <a '
                                              'href="/imgur-downloader/">Imgur</a>.']],
                                'faq': [('Apakah slide galeri disimpan?',
                                         'Ya. Setiap slide publik menjadi berkas sendiri, sesuai urutan.'),
                                        ('Bagaimana dengan pos hanya teks?',
                                         'Baris itu tidak menghasilkan berkas dan masuk ke failures.txt. Sisanya '
                                         'tetap berjalan.'),
                                        ('Perlukah akun Reddit?',
                                         'Tidak. Hanya pos yang terbuka tanpa masuk yang dapat disimpan.'),
                                        ('Bisakah saya mencampur Reddit dengan YouTube?',
                                         'Ya. Hingga 33 tautan di halaman gratis, dalam satu ZIP.')],
                                'tool': True},
        '/vimeo-downloader/': {'title': 'Unduh Vimeo: video publik menjadi MP4',
                               'desc': 'Unduh video Vimeo publik sekaligus, sebagai MP4 atau MP3. Hingga 33 tautan '
                                       'dan satu ZIP. Tanpa kata sandi dan tanpa masuk.',
                               'h1': 'Pengunduh Vimeo untuk <span class="m">video publik</span>',
                               'lead': 'Tempel tautan Vimeo publik, hingga 33, dan simpan setiap video sebagai MP4 '
                                       'atau hanya suaranya sebagai MP3 192 kbps, dalam satu ZIP.',
                               'crumb': 'Pengunduh Vimeo',
                               'howto': [('Salin tautan Vimeo',
                                          'Buka video publik dan salin alamat vimeo.com. Halaman berkata sandi '
                                          'tidak berfungsi.'),
                                         ('Tambahkan hingga 33 tautan',
                                          'Anda dapat mencampurnya dengan YouTube atau jaringan lain.'),
                                         ('Unduh ZIP',
                                          'Auto atau Video (MP4) menyimpan gambar. Audio (MP3) menyimpan suara '
                                          'pada 192 kbps.')],
                               'sections': [['Hanya video publik',
                                             'Halaman ini tidak masuk ke Vimeo dan tidak mengetik kata sandi. '
                                             'Video pribadi, berkata sandi, atau yang hanya terbuka setelah masuk '
                                             'dilewati, dengan alasan pada baris itu.',
                                             'Di halaman gratis, video hingga 720p dan sekitar 10 menit. Premium '
                                             'mengizinkan 1080p dan sekitar 60 menit jika ada berkas publik '
                                             'sebesar itu.'],
                                            ['Yang tidak dilakukan halaman ini',
                                             'Tidak mengunduh seluruh saluran atau folder Vimeo dengan satu '
                                             'tautan: salin setiap video. Jika satu baris gagal, masuk ke '
                                             'failures.txt dan sisa batch tetap berjalan.',
                                             'Lihat juga: <a href="/vimeo-to-mp3/">Vimeo ke MP3</a>, <a '
                                             'href="/how-to/vimeo/">panduan massal Vimeo</a>, <a '
                                             'href="/mp3-downloader/">MP3</a>.']],
                               'faq': [('Apakah video berkata sandi berfungsi?',
                                        'Tidak. Situs ini tidak pernah mengetik kata sandi dan tidak masuk akun.'),
                                       ('Bisakah saya hanya menyimpan suara?',
                                        'Ya. Pilih Audio (MP3); bitrate-nya 192 kbps.'),
                                       ('Bisakah saya mencampur Vimeo dan YouTube?',
                                        'Ya. Hingga 33 tautan dalam satu ZIP.'),
                                       ('Apakah seluruh saluran diunduh?',
                                        'Tidak. Tempel tautan setiap video publik.')],
                               'tool': True},
        '/dailymotion-downloader/': {'title': 'Unduh Dailymotion: video publik sebagai MP4',
                                     'desc': 'Unduh video Dailymotion publik sekaligus. Hingga 33 tautan dan satu '
                                             'ZIP. Tanpa masuk; kualitas publik sering 288p.',
                                     'h1': 'Pengunduh Dailymotion untuk <span class="m">video publik</span>',
                                     'lead': 'Tempel tautan Dailymotion publik dan simpan MP4 atau MP3 dalam satu '
                                             'ZIP. Tanpa masuk, kualitas yang disediakan Dailymotion sering 288p.',
                                     'crumb': 'Pengunduh Dailymotion',
                                     'howto': [('Salin tautan publik',
                                                'Buka video di Dailymotion dan salin alamat halaman video.'),
                                               ('Tempel hingga 33 tautan',
                                                'Anda dapat mencampurnya dengan jaringan lain dalam batch yang '
                                                'sama.'),
                                               ('Unduh ZIP',
                                                'Auto atau MP4 menyimpan video. MP3 menyimpan suara pada 192 '
                                                'kbps.')],
                                     'sections': [['Catatan jujur tentang kualitas',
                                                   'Tanpa masuk, Dailymotion sering hanya menyediakan berkas '
                                                   'publik sekitar 288p. Halaman ini tidak membuat gambar yang '
                                                   'lebih tajam. Premium menaikkan batas hingga 1080p, tetapi '
                                                   'tidak menciptakan kualitas yang tidak disajikan Dailymotion ke '
                                                   'publik.',
                                                   'Jika ada berkas publik yang lebih tajam, itu akan dipakai '
                                                   'hingga batas paket Anda (720p di halaman gratis). Video '
                                                   'pribadi atau yang dihapus gagal hanya pada baris itu.'],
                                                  ['Yang tidak dilakukan halaman ini',
                                                   'Tidak masuk ke Dailymotion. Tidak mengunduh seluruh saluran '
                                                   'dengan satu tautan. Baris yang gagal masuk ke failures.txt; '
                                                   'sisanya selesai.',
                                                   'Lihat juga: <a href="/how-to/dailymotion/">panduan massal '
                                                   'Dailymotion</a>, <a href="/vimeo-downloader/">Vimeo</a>, <a '
                                                   'href="/mp3-downloader/">MP3</a>.']],
                                     'faq': [('Mengapa videonya 288p?',
                                              'Dailymotion sering hanya menawarkan kualitas publik itu tanpa '
                                              'masuk. Halaman ini tidak membuat resolusi yang lebih tinggi. '
                                              'Premium juga tidak membuatnya.'),
                                             ('Perlukah akun?',
                                              'Tidak. Hanya video yang terbuka tanpa masuk yang dapat disimpan.'),
                                             ('Bisakah saya mencampur Dailymotion dengan YouTube?',
                                              'Ya. Hingga 33 tautan dalam satu ZIP.'),
                                             ('Apakah seluruh saluran diunduh?',
                                              'Tidak. Salin setiap video yang Anda inginkan.')],
                                     'tool': True},
        '/imgur-downloader/': {'title': 'Unduh Imgur: gambar dan album publik',
                               'desc': 'Unduh gambar, album, dan video Imgur publik sekaligus. Hingga 33 tautan '
                                       'dan satu ZIP, tanpa masuk akun.',
                               'h1': 'Pengunduh Imgur untuk <span class="m">banyak berkas publik</span>',
                               'lead': 'Tempel tautan Imgur publik — satu gambar, album, atau video — hingga 33, '
                                       'lalu simpan satu ZIP. Anda dapat mencampurnya dengan jaringan lain.',
                               'crumb': 'Pengunduh Imgur',
                               'howto': [('Salin tautan Imgur',
                                          'Buka gambar, album, atau video dan salin alamatnya, atau gunakan '
                                          'Bagikan jika muncul.'),
                                         ('Tambahkan hingga 33 tautan',
                                          'Tautan Imgur dapat berada bersama YouTube atau Instagram.'),
                                         ('Unduh ZIP',
                                          'Auto menyimpan foto sebagai foto. Album menjadi satu berkas per '
                                          'gambar.')],
                               'sections': [['Album, gambar, dan video',
                                             'Album publik disimpan sebagai satu berkas per gambar, berurutan. '
                                             'Video Imgur publik disimpan sebagai MP4. Auto tepat jika daftar '
                                             'mencampur foto dan video; MP3 melewati gambar.',
                                             'Jika Imgur membatasi laju permintaan, baris itu menampilkan alasan. '
                                             'Tunggu beberapa menit dan coba lagi tautan itu. Sisa batch dapat '
                                             'selesai.'],
                                            ['Yang tidak dilakukan halaman ini',
                                             'Tidak masuk ke Imgur. Gambar pribadi atau yang belum diterbitkan '
                                             'dilewati. Unduh hanya berkas yang Anda buat atau yang berhak Anda '
                                             'simpan.',
                                             'Lihat juga: <a href="/flickr-downloader/">Flickr</a>, <a '
                                             'href="/wikimedia-downloader/">Wikimedia</a>, <a '
                                             'href="/how-to/imgur/">panduan massal Imgur</a>.']],
                               'faq': [('Apakah album menjadi satu berkas?',
                                        'Tidak. Setiap gambar album publik disimpan terpisah, berurutan, di dalam '
                                        'ZIP.'),
                                       ('Perlukah akun Imgur?',
                                        'Tidak. Hanya halaman publik yang terbuka tanpa masuk yang dapat '
                                        'disimpan.'),
                                       ('Bagaimana jika Imgur memblokir unduhan?',
                                        'Baris itu menampilkan alasan dan masuk ke failures.txt. Tunggu beberapa '
                                        'menit dan coba lagi tautan itu.'),
                                       ('Bisakah saya mencampur Imgur dengan YouTube?',
                                        'Ya. Hingga 33 tautan di halaman gratis, dalam satu ZIP.')],
                               'tool': True},
        '/flickr-downloader/': {'title': 'Unduh Flickr: foto publik sekaligus',
                                'desc': 'Unduh foto Flickr publik sekaligus. Tempel hingga 33 tautan foto dan '
                                        'simpan satu ZIP, sendiri atau dicampur dengan jaringan lain.',
                                'h1': 'Pengunduh Flickr untuk <span class="m">banyak foto publik</span>',
                                'lead': 'Tempel tautan foto Flickr publik, hingga 33, dan simpan gambarnya dalam '
                                        'satu ZIP. Tautan pendek flic.kr juga berfungsi.',
                                'crumb': 'Pengunduh Flickr',
                                'howto': [('Salin tautan foto',
                                           'Buka halaman foto dan salin alamatnya, termasuk tautan pendek '
                                           'flic.kr.'),
                                          ('Tambahkan hingga 33 tautan',
                                           'Anda dapat mencampurnya dengan jaringan lain dalam batch yang sama.'),
                                          ('Unduh ZIP',
                                           'Setiap foto publik disimpan sebagai gambar. Auto adalah pilihan yang '
                                           'tepat.')],
                                'sections': [['Foto publik, satu ZIP',
                                              'Halaman ini menyimpan foto dari setiap tautan publik yang Anda '
                                              'tempel. Tautan album atau profil tidak mengunduh semua foto secara '
                                              'otomatis: salin setiap foto yang Anda inginkan, hingga 33 di '
                                              'halaman gratis.',
                                              'Situs ini tidak masuk ke Flickr. Foto pribadi atau yang hanya '
                                              'terlihat setelah masuk dilewati.'],
                                             ['Yang tidak dilakukan halaman ini',
                                              'Tidak mengabaikan lisensi: unduh hanya yang Anda buat atau yang '
                                              'berhak Anda simpan. Jika satu baris gagal, alasannya masuk ke '
                                              'failures.txt dan sisanya tetap berjalan.',
                                              'Lihat juga: <a href="/imgur-downloader/">Imgur</a>, <a '
                                              'href="/wikimedia-downloader/">Wikimedia</a>, <a '
                                              'href="/how-to/flickr/">panduan massal Flickr</a>.']],
                                'faq': [('Apakah tautan flic.kr berfungsi?',
                                         'Ya. Tautan pendek dan halaman lengkap foto publik diterima.'),
                                        ('Apakah seluruh album terunduh dengan satu tautan?',
                                         'Tidak. Salin setiap foto yang Anda inginkan.'),
                                        ('Perlukah akun Flickr?',
                                         'Tidak. Hanya foto publik yang terbuka tanpa masuk yang dapat disimpan.'),
                                        ('Bisakah saya mencampur Flickr dengan YouTube?',
                                         'Ya. Hingga 33 tautan dalam satu ZIP.')],
                                'tool': True},
        '/wikimedia-downloader/': {'title': 'Unduh Wikimedia: berkas terkini sekaligus',
                                   'desc': 'Unduh berkas publik terkini dari Wikimedia Commons atau Wikipedia. '
                                           'Hingga 33 tautan dan satu ZIP; revisi lama tidak disertakan.',
                                   'h1': 'Pengunduh Wikimedia untuk <span class="m">berkas terkini</span>',
                                   'lead': 'Tempel tautan ke halaman berkas publik di Wikimedia Commons atau '
                                           'Wikipedia dan simpan versi terkini, bukan revisi lama, dalam satu ZIP.',
                                   'crumb': 'Pengunduh Wikimedia',
                                   'howto': [('Salin halaman berkas',
                                              'Gunakan alamat halaman berkas terkini, bukan tautan ke revisi '
                                              'lama.'),
                                             ('Tambahkan hingga 33 tautan',
                                              'Anda dapat mencampurnya dengan jaringan lain dalam batch yang '
                                              'sama.'),
                                             ('Unduh ZIP',
                                              'Berkas terkini yang disimpan. Auto menjaga gambar dan video.')],
                                   'sections': [['Hanya versi terkini',
                                                 'Halaman ini menyimpan berkas yang tampil sekarang di halaman '
                                                 'berkas, bukan revisi lama. Jika tautan mengarah ke versi lama, '
                                                 'itu dilewati atau hanya berkas terkini yang disimpan, bukan '
                                                 'seluruh riwayat.',
                                                 'Banyak berkas Commons memiliki lisensi yang memungkinkan '
                                                 'penggunaan ulang; tidak semua. Periksa lisensi di halaman berkas '
                                                 'dan unduh hanya yang berhak Anda gunakan.'],
                                                ['Yang tidak dilakukan halaman ini',
                                                 'Tidak mengunduh seluruh kategori atau galeri Wikipedia dengan '
                                                 'satu tautan. Salin setiap berkas. Baris yang gagal masuk ke '
                                                 'failures.txt.',
                                                 'Lihat juga: <a href="/how-to/wikimedia/">panduan massal '
                                                 'Wikimedia</a>, <a href="/imgur-downloader/">Imgur</a>, <a '
                                                 'href="/flickr-downloader/">Flickr</a>.']],
                                   'faq': [('Apakah revisi lama diunduh?',
                                            'Tidak. Hanya berkas terkini halaman itu yang disimpan.'),
                                           ('Bisakah saya menempel kategori Commons?',
                                            'Tidak. Salin halaman setiap berkas yang Anda inginkan.'),
                                           ('Apakah semua berkas boleh digunakan ulang?',
                                            'Tidak. Baca lisensi di halaman berkas sebelum memakai berkas itu.'),
                                           ('Bisakah saya mencampur Wikimedia dengan YouTube?',
                                            'Ya. Hingga 33 tautan dalam satu ZIP.')],
                                   'tool': True}},
 'tr': {'/pinterest-downloader/': {'title': 'Pinterest indirme: pinler, fotoğraflar, videolar',
                                   'desc': 'Herkese açık Pinterest pinlerini toplu indirin: fotoğraflar, slaytlar '
                                           've videolar. 33 bağlantıya kadar, tek ZIP, oturum açmadan.',
                                   'h1': 'Pinterest indirici: <span class="m">birden fazla pin birden</span>',
                                   'lead': 'Herkese açık Pinterest pinlerinin — fotoğraf, slayt veya video — '
                                           'bağlantılarını, en fazla 33 tane, yapıştırın ve bir ZIP kaydedin. Aynı '
                                           'listede başka ağlarla karıştırabilirsiniz.',
                                   'crumb': 'Pinterest indirici',
                                   'howto': [('Pin bağlantısını kopyalayın',
                                              'Herkese açık pini açın ve pinin adresini kopyalayın, bir panoyu '
                                              'veya profili değil.'),
                                             ('En fazla 33 bağlantı ekleyin',
                                              'Pinler YouTube veya Instagram ile aynı grupta olabilir.'),
                                             ('ZIP’i indirin',
                                              'Fotoğrafı, slaytları veya MP4 videoyu kaydetmek için Auto’yu '
                                              'bırakın.')],
                                   'sections': [['Pinler, tüm pano değil',
                                                 'Bu sayfa herkese açık pinleri kaydeder. Her pin bir dosya olur '
                                                 '(karuselse birkaç dosya). Pano, profil veya arama bağlantısı '
                                                 'bütün pinleri indirmez: istediğiniz her pini kopyalayın.',
                                                 'Üstteki kutu, <a href="/">ana sayfadaki</a> ile aynı toplu '
                                                 'araçtır. Auto’da fotoğraf görüntü kalır, video MP4 olur, karusel '
                                                 'her slayt için bir dosya olur. Ses (MP3) yalnızca bir video '
                                                 'pininin sesini 192 kbps olarak kaydeder ve fotoğrafları atlar.'],
                                                ['Bu sayfanın yapmadıkları',
                                                 'Pinterest’te oturum açmaz. Gizli pinler veya yalnızca girişten '
                                                 'sonra görünen pinler kaydedilemez. Bir pin yoksa o satır nedeni '
                                                 'gösterir ve failures.txt’ye yazılır; grubun geri kalanı devam '
                                                 'eder.',
                                                 'İlgili: <a href="/pinterest-video-downloader/">Pinterest '
                                                 'videoları</a>, <a href="/how-to/pinterest/">toplu Pinterest '
                                                 'rehberi</a>, <a href="/mp3-downloader/">MP3</a>.']],
                                   'faq': [('Bir pano yapıştırıp tüm pinleri alabilir miyim?',
                                            'Hayır. Herkese açık her pini kopyalayın. Pano bir dosya listesi '
                                            'değildir.'),
                                           ('Fotoğraflar da kaydedilir mi?',
                                            'Evet, Auto seçili kalırsa. MP3 kipi görüntüleri atlar.'),
                                           ('Pinterest hesabı gerekir mi?',
                                            'Hayır. Yalnızca oturum açmadan açılan herkese açık pinler '
                                            'kaydedilir.'),
                                           ('Pinterest’i YouTube ile karıştırabilir miyim?',
                                            'Evet. Ücretsiz sayfada en fazla 33 bağlantı, tek ZIP’te.')],
                                   'tool': True},
        '/reddit-downloader/': {'title': 'Reddit indirme: herkese açık videolar ve galeriler',
                                'desc': 'Herkese açık Reddit videolarını ve görsellerini toplu indirin. En fazla '
                                        '33 bağlantı yapıştırın ve bir ZIP kaydedin, oturum açmadan.',
                                'h1': 'Reddit indirici: <span class="m">videolar ve galeriler</span>',
                                'lead': 'Herkese açık Reddit videolarını MP4, galeri slaytlarını fotoğraf olarak '
                                        'kaydedin. En fazla 33 bağlantı yapıştırın ve bir ZIP indirin.',
                                'crumb': 'Reddit indirici',
                                'howto': [('Herkese açık bağlantıyı kopyalayın',
                                           'Oturum açmadan açılan reddit.com, redd.it veya v.redd.it bağlantısı '
                                           'kullanın.'),
                                          ('Listeyi yapıştırın',
                                           'En fazla 33 bağlantı, isterseniz başka sitelerle karışık.'),
                                          ('ZIP’i indirin', 'Auto MP4 ve galeri fotoğraflarını kaydeder.')],
                                'sections': [['Videolar ve galeriler, metin gönderileri değil',
                                              'Herkese açık bir video MP4 olarak kaydedilir. Galeri, aynı sırada '
                                              'slayt slayt kaydedilir. Yalnızca metin olan gönderinin dosyası '
                                              'yoktur ve hata sayılır. Asıl dosya herkese açıksa çapraz gönderiler '
                                              'çalışabilir.',
                                              'Hesap gerekmez. Reddit’in girişe kadar gizlediği gönderiler, birçok '
                                              'NSFW işaretli içerik dahil, burada kaydedilemez.'],
                                             ['Bu sayfanın yapmadıkları',
                                              'Oturum açmaz. Yorumları veya tüm bir subreddit’i kaydetmez. Bir '
                                              'satır başarısız olursa neden failures.txt’de yer alır; diğer '
                                              'satırlar biter.',
                                              'İlgili: <a href="/reddit-image-downloader/">Reddit görselleri</a>, '
                                              '<a href="/how-to/reddit/">toplu Reddit rehberi</a>, <a '
                                              'href="/imgur-downloader/">Imgur</a>.']],
                                'faq': [('Galeri slaytları kaydedilir mi?',
                                         'Evet. Herkese açık her slayt, sırayla kendi dosyası olur.'),
                                        ('Yalnızca metin olan gönderiye ne olur?',
                                         'O satır dosya üretmez ve failures.txt’de listelenir. Gerisi devam eder.'),
                                        ('Reddit hesabı gerekir mi?',
                                         'Hayır. Yalnızca oturum açmadan açılan gönderiler kaydedilir.'),
                                        ('Reddit’i YouTube ile karıştırabilir miyim?',
                                         'Evet. Ücretsiz sayfada en fazla 33 bağlantı, bir ZIP’te.')],
                                'tool': True},
        '/vimeo-downloader/': {'title': 'Vimeo indirme: herkese açık videolar MP4',
                               'desc': 'Herkese açık Vimeo videolarını toplu olarak MP4 veya MP3 indirin. 33 '
                                       'bağlantıya kadar, tek ZIP. Parola ve oturum yok.',
                               'h1': 'Vimeo indirici: <span class="m">herkese açık videolar</span>',
                               'lead': 'Herkese açık Vimeo bağlantılarını, en fazla 33, yapıştırın ve her videoyu '
                                       'MP4 ya da yalnızca sesi 192 kbps MP3 olarak bir ZIP’te kaydedin.',
                               'crumb': 'Vimeo indirici',
                               'howto': [('Vimeo bağlantısını kopyalayın',
                                          'Herkese açık videoyu açın ve vimeo.com adresini kopyalayın. Parola '
                                          'sayfaları çalışmaz.'),
                                         ('En fazla 33 bağlantı ekleyin',
                                          'Bunları YouTube veya başka ağlarla karıştırabilirsiniz.'),
                                         ('ZIP’i indirin',
                                          'Auto veya Video (MP4) görüntüyü tutar. Ses (MP3) 192 kbps kaydeder.')],
                               'sections': [['Yalnızca herkese açık videolar',
                                             'Bu sayfa Vimeo’da oturum açmaz ve parola yazmaz. Özel, parolalı veya '
                                             'yalnızca girişten sonra görünen bir video atlanır; neden o satırda '
                                             'yazar.',
                                             'Ücretsiz sayfada video 720p ve yaklaşık 10 dakikaya kadar gider. '
                                             'Premium, bu boyutta herkese açık bir dosya varsa 1080p ve yaklaşık '
                                             '60 dakikaya izin verir.'],
                                            ['Bu sayfanın yapmadıkları',
                                             'Tek bağlantıyla tüm bir kanalı veya Vimeo klasörünü indirmez: her '
                                             'videoyu kopyalayın. Bir satır başarısız olursa failures.txt’ye '
                                             'yazılır, grubun gerisi devam eder.',
                                             'İlgili: <a href="/vimeo-to-mp3/">Vimeo’dan MP3</a>, <a '
                                             'href="/how-to/vimeo/">toplu Vimeo rehberi</a>, <a '
                                             'href="/mp3-downloader/">MP3</a>.']],
                               'faq': [('Parolalı videolar çalışır mı?',
                                        'Hayır. Site asla parola yazmaz ve oturum açmaz.'),
                                       ('Yalnızca sesi kaydedebilir miyim?',
                                        'Evet. Ses (MP3) seçin; hız 192 kbps’dir.'),
                                       ('Vimeo ve YouTube’u karıştırabilir miyim?',
                                        'Evet. Bir ZIP’te en fazla 33 bağlantı.'),
                                       ('Tüm kanal indirilir mi?',
                                        'Hayır. Herkese açık her videonun bağlantısını yapıştırın.')],
                               'tool': True},
        '/dailymotion-downloader/': {'title': 'Dailymotion indirme: herkese açık MP4 videolar',
                                     'desc': 'Herkese açık Dailymotion videolarını toplu indirin. 33 bağlantıya '
                                             'kadar, tek ZIP. Oturum yok; herkese açık kalite çoğu kez 288p.',
                                     'h1': 'Dailymotion indirici: <span class="m">herkese açık videolar</span>',
                                     'lead': 'Herkese açık Dailymotion bağlantılarını yapıştırın ve MP4 veya MP3’ü '
                                             'bir ZIP’te kaydedin. Oturum olmadan Dailymotion’ın sunduğu kalite '
                                             'çoğu kez 288p’dir.',
                                     'crumb': 'Dailymotion indirici',
                                     'howto': [('Herkese açık bağlantıyı kopyalayın',
                                                'Videoyu Dailymotion’da açın ve video sayfasının adresini '
                                                'kopyalayın.'),
                                               ('En fazla 33 bağlantı yapıştırın',
                                                'Aynı grupta başka ağlarla karıştırabilirsiniz.'),
                                               ('ZIP’i indirin',
                                                'Auto veya MP4 videoyu kaydeder. MP3 sesi 192 kbps kaydeder.')],
                                     'sections': [['Kalite hakkında dürüst bir not',
                                                   'Oturum olmadan Dailymotion çoğu kez yalnızca yaklaşık 288p '
                                                   'herkese açık bir dosya sunar. Bu sayfa daha keskin bir görüntü '
                                                   'uydurmaz. Premium tavanı 1080p’ye çıkarır ama Dailymotion’ın '
                                                   'herkese sunmadığı bir kalite yaratmaz.',
                                                   'Daha keskin herkese açık bir dosya varsa, planınızın tavanına '
                                                   'kadar kullanılır (ücretsiz sayfada 720p). Özel veya silinmiş '
                                                   'bir video yalnızca o satırda başarısız olur.'],
                                                  ['Bu sayfanın yapmadıkları',
                                                   'Dailymotion’da oturum açmaz. Tek bağlantıyla tüm kanalı '
                                                   'indirmez. Başarısız satırlar failures.txt’dedir; gerisi biter.',
                                                   'İlgili: <a href="/how-to/dailymotion/">toplu Dailymotion '
                                                   'rehberi</a>, <a href="/vimeo-downloader/">Vimeo</a>, <a '
                                                   'href="/mp3-downloader/">MP3</a>.']],
                                     'faq': [('Video neden 288p?',
                                              'Dailymotion oturum olmadan çoğu kez yalnızca bu herkese açık '
                                              'kaliteyi sunar. Bu sayfa daha yüksek çözünürlük uydurmaz. Premium '
                                              'da uydurmaz.'),
                                             ('Hesap gerekir mi?',
                                              'Hayır. Yalnızca oturum açmadan açılan videolar kaydedilir.'),
                                             ('Dailymotion’ı YouTube ile karıştırabilir miyim?',
                                              'Evet. Bir ZIP’te en fazla 33 bağlantı.'),
                                             ('Tüm kanal indirilir mi?',
                                              'Hayır. İstediğiniz her videoyu kopyalayın.')],
                                     'tool': True},
        '/imgur-downloader/': {'title': 'Imgur indirme: herkese açık görseller ve albümler',
                               'desc': 'Herkese açık Imgur görsellerini, albümlerini ve videolarını toplu indirin. '
                                       '33 bağlantıya kadar, tek ZIP, oturum açmadan.',
                               'h1': 'Imgur indirici: <span class="m">birçok herkese açık dosya</span>',
                               'lead': 'Herkese açık Imgur bağlantılarını — bir görsel, bir albüm veya bir video — '
                                       'en fazla 33, yapıştırın ve bir ZIP kaydedin. Başka ağlarla '
                                       'karıştırabilirsiniz.',
                               'crumb': 'Imgur indirici',
                               'howto': [('Imgur bağlantısını kopyalayın',
                                          'Görseli, albümü veya videoyu açın ve adresi kopyalayın; varsa Paylaş’ı '
                                          'kullanın.'),
                                         ('En fazla 33 bağlantı ekleyin',
                                          'Imgur bağlantıları YouTube veya Instagram’ın yanında durabilir.'),
                                         ('ZIP’i indirin',
                                          'Auto fotoğrafları görsel olarak kaydeder. Bir albüm, görsel başına bir '
                                          'dosya olur.')],
                               'sections': [['Albümler, görseller ve videolar',
                                             'Herkese açık bir albüm, sırayla görsel başına bir dosya olarak '
                                             'kaydedilir. Herkese açık bir Imgur videosu MP4 olur. Liste fotoğraf '
                                             've video karışıksa Auto doğrudur; MP3 görselleri atlar.',
                                             'Imgur istek hızını sınırlarsa o satır nedeni gösterir. Birkaç dakika '
                                             'bekleyip o bağlantıyı yeniden deneyin. Grubun gerisi bitebilir.'],
                                            ['Bu sayfanın yapmadıkları',
                                             'Imgur’da oturum açmaz. Özel veya yayımlanmamış görseller atlanır. '
                                             'Yalnızca oluşturduğunuz veya saklama hakkınız olan dosyaları '
                                             'indirin.',
                                             'İlgili: <a href="/flickr-downloader/">Flickr</a>, <a '
                                             'href="/wikimedia-downloader/">Wikimedia</a>, <a '
                                             'href="/how-to/imgur/">toplu Imgur rehberi</a>.']],
                               'faq': [('Albüm tek dosya mı olur?',
                                        'Hayır. Herkese açık albümdeki her görsel, sırayla, ZIP içinde ayrı '
                                        'kaydedilir.'),
                                       ('Imgur hesabı gerekir mi?',
                                        'Hayır. Yalnızca oturum açmadan açılan herkese açık sayfalar kaydedilir.'),
                                       ('Imgur indirmeyi engellerse ne yapmalıyım?',
                                        'O satır nedeni gösterir ve failures.txt’ye yazılır. Birkaç dakika '
                                        'bekleyip o bağlantıyı yeniden deneyin.'),
                                       ('Imgur’u YouTube ile karıştırabilir miyim?',
                                        'Evet. Ücretsiz sayfada en fazla 33 bağlantı, bir ZIP’te.')],
                               'tool': True},
        '/flickr-downloader/': {'title': 'Flickr indirme: herkese açık fotoğraflar toplu',
                                'desc': 'Herkese açık Flickr fotoğraflarını toplu indirin. En fazla 33 fotoğraf '
                                        'bağlantısı yapıştırın ve bir ZIP kaydedin, yalnız veya başka ağlarla.',
                                'h1': 'Flickr indirici: <span class="m">birçok herkese açık fotoğraf</span>',
                                'lead': 'Herkese açık Flickr fotoğraf bağlantılarını, en fazla 33, yapıştırın ve '
                                        'görselleri bir ZIP’te kaydedin. Kısa flic.kr bağlantıları da çalışır.',
                                'crumb': 'Flickr indirici',
                                'howto': [('Fotoğraf bağlantısını kopyalayın',
                                           'Fotoğraf sayfasını açın ve adresi kopyalayın; kısa flic.kr '
                                           'bağlantıları dahildir.'),
                                          ('En fazla 33 bağlantı ekleyin',
                                           'Aynı grupta başka ağlarla karıştırabilirsiniz.'),
                                          ('ZIP’i indirin',
                                           'Herkese açık her fotoğraf görsel olarak kaydedilir. Auto doğru '
                                           'seçimdir.')],
                                'sections': [['Herkese açık fotoğraflar, bir ZIP',
                                              'Bu sayfa yapıştırdığınız her herkese açık bağlantının fotoğrafını '
                                              'kaydeder. Albüm veya profil bağlantısı bütün fotoğrafları '
                                              'kendiliğinden indirmez: istediğiniz her fotoğrafı kopyalayın, '
                                              'ücretsiz sayfada en fazla 33.',
                                              'Site Flickr’da oturum açmaz. Özel fotoğraflar veya yalnızca '
                                              'girişten sonra görünenler atlanır.'],
                                             ['Bu sayfanın yapmadıkları',
                                              'Lisansları yok saymaz: yalnızca oluşturduğunuz veya saklama '
                                              'hakkınız olanı indirin. Bir satır başarısız olursa neden '
                                              'failures.txt’dedir, gerisi devam eder.',
                                              'İlgili: <a href="/imgur-downloader/">Imgur</a>, <a '
                                              'href="/wikimedia-downloader/">Wikimedia</a>, <a '
                                              'href="/how-to/flickr/">toplu Flickr rehberi</a>.']],
                                'faq': [('flic.kr bağlantıları çalışır mı?',
                                         'Evet. Kısa bağlantılar ve herkese açık bir fotoğrafın tam sayfası kabul '
                                         'edilir.'),
                                        ('Tek bağlantıyla tüm albüm iner mi?',
                                         'Hayır. İstediğiniz her fotoğrafı kopyalayın.'),
                                        ('Flickr hesabı gerekir mi?',
                                         'Hayır. Yalnızca oturum açmadan açılan herkese açık fotoğraflar '
                                         'kaydedilir.'),
                                        ('Flickr’ı YouTube ile karıştırabilir miyim?',
                                         'Evet. Bir ZIP’te en fazla 33 bağlantı.')],
                                'tool': True},
        '/wikimedia-downloader/': {'title': 'Wikimedia indirme: güncel dosya, toplu',
                                   'desc': 'Wikimedia Commons veya Wikipedia’dan güncel herkese açık dosyaları '
                                           'indirin. 33 bağlantıya kadar, tek ZIP; eski sürümler dahil edilmez.',
                                   'h1': 'Wikimedia indirici: <span class="m">güncel dosya</span>',
                                   'lead': 'Wikimedia Commons veya Wikipedia’daki herkese açık bir dosya '
                                           'sayfasının bağlantısını yapıştırın ve eski revizyonları değil, güncel '
                                           'sürümü bir ZIP’te kaydedin.',
                                   'crumb': 'Wikimedia indirici',
                                   'howto': [('Dosya sayfasını kopyalayın',
                                              'Eski bir revizyon bağlantısı değil, dosyanın güncel sayfa adresini '
                                              'kullanın.'),
                                             ('En fazla 33 bağlantı ekleyin',
                                              'Aynı grupta başka ağlarla karıştırabilirsiniz.'),
                                             ('ZIP’i indirin',
                                              'Güncel dosya kaydedilir. Auto görselleri ve videoları tutar.')],
                                   'sections': [['Yalnızca güncel sürüm',
                                                 'Bu sayfa dosya sayfasında şu anda gösterilen dosyayı kaydeder, '
                                                 'eski bir revizyonu değil. Bağlantı tarihî bir sürüme gidiyorsa '
                                                 'atlanır veya yalnızca güncel dosya kaydedilir, tüm geçmiş değil.',
                                                 'Commons’taki birçok dosyanın yeniden kullanıma izin veren bir '
                                                 'lisansı vardır; hepsinin değil. Dosya sayfasındaki lisansı '
                                                 'kontrol edin ve yalnızca kullanma hakkınız olanı indirin.'],
                                                ['Bu sayfanın yapmadıkları',
                                                 'Tek bağlantıyla tüm bir kategoriyi veya Wikipedia galerisini '
                                                 'indirmez. Her dosyayı kopyalayın. Başarısız satırlar '
                                                 'failures.txt’dedir.',
                                                 'İlgili: <a href="/how-to/wikimedia/">toplu Wikimedia '
                                                 'rehberi</a>, <a href="/imgur-downloader/">Imgur</a>, <a '
                                                 'href="/flickr-downloader/">Flickr</a>.']],
                                   'faq': [('Eski revizyonlar indirilir mi?',
                                            'Hayır. Yalnızca o sayfanın güncel dosyası kaydedilir.'),
                                           ('Bir Commons kategorisi yapıştırabilir miyim?',
                                            'Hayır. İstediğiniz her dosyanın sayfasını kopyalayın.'),
                                           ('Tüm dosyalar yeniden kullanılabilir mi?',
                                            'Hayır. Dosyayı kullanmadan önce dosya sayfasındaki lisansa bakın.'),
                                           ('Wikimedia’yı YouTube ile karıştırabilir miyim?',
                                            'Evet. Bir ZIP’te en fazla 33 bağlantı.')],
                                   'tool': True}},
 'ru': {'/pinterest-downloader/': {'title': 'Скачать Pinterest: пины, фото и видео',
                                   'desc': 'Скачивайте публичные пины Pinterest пакетом: фото, карусели и видео. '
                                           'До 33 ссылок и один ZIP, без входа в аккаунт.',
                                   'h1': 'Загрузчик Pinterest для <span class="m">многих пинов сразу</span>',
                                   'lead': 'Вставьте ссылки на публичные пины Pinterest — фото, карусели или видео '
                                           '— до 33 штук и сохраните один ZIP. Их можно смешать с другими сетями в '
                                           'том же списке.',
                                   'crumb': 'Загрузчик Pinterest',
                                   'howto': [('Скопируйте ссылку на пин',
                                              'Откройте публичный пин и скопируйте адрес пина, а не доски или '
                                              'профиля.'),
                                             ('Добавьте до 33 ссылок',
                                              'Пины могут быть в одном пакете с YouTube или Instagram.'),
                                             ('Скачайте ZIP',
                                              'Оставьте Авто, чтобы сохранить фото, карусель или видео MP4.')],
                                   'sections': [['Пины, а не вся доска',
                                                 'Эта страница сохраняет публичные пины. Каждый пин становится '
                                                 'файлом (или несколькими, если это карусель). Ссылка на доску, '
                                                 'профиль или поиск не скачивает все пины: копируйте каждый нужный '
                                                 'пин.',
                                                 'Поле сверху — тот же пакетный инструмент, что и на <a '
                                                 'href="/">главной</a>. В режиме Авто фото остаётся изображением, '
                                                 'видео становится MP4, а карусель — по файлу на слайд. Аудио '
                                                 '(MP3) сохраняет только звук видеопина с битрейтом 192 кбит/с и '
                                                 'пропускает фото.'],
                                                ['Чего эта страница не делает',
                                                 'Она не входит в Pinterest. Секретные пины и пины, которые видны '
                                                 'только после входа, сохранить нельзя. Если пин недоступен, '
                                                 'строка показывает причину и попадает в failures.txt; остальной '
                                                 'пакет продолжается.',
                                                 'См. также: <a href="/pinterest-video-downloader/">видео '
                                                 'Pinterest</a>, <a href="/how-to/pinterest/">массовое руководство '
                                                 'по Pinterest</a>, <a href="/mp3-downloader/">MP3</a>.']],
                                   'faq': [('Можно ли вставить доску и получить все пины?',
                                            'Нет. Копируйте каждый публичный пин. Доска — это не список файлов.'),
                                           ('Сохраняются ли фото?',
                                            'Да, если оставить Авто. Режим MP3 пропускает изображения.'),
                                           ('Нужен ли аккаунт Pinterest?',
                                            'Нет. Сохраняются только публичные пины, которые открываются без '
                                            'входа.'),
                                           ('Можно ли смешать Pinterest с YouTube?',
                                            'Да. До 33 ссылок на бесплатной странице, в одном ZIP.')],
                                   'tool': True},
        '/reddit-downloader/': {'title': 'Скачать Reddit: публичные видео и галереи',
                                'desc': 'Скачивайте публичные видео и изображения Reddit пакетом. Вставьте до 33 '
                                        'ссылок и сохраните один ZIP, без входа в аккаунт.',
                                'h1': 'Загрузчик Reddit для <span class="m">видео и галерей</span>',
                                'lead': 'Сохраняйте публичные видео Reddit как MP4, а слайды галереи — как фото. '
                                        'Вставьте до 33 ссылок и скачайте один ZIP.',
                                'crumb': 'Загрузчик Reddit',
                                'howto': [('Скопируйте публичную ссылку',
                                           'Используйте ссылку reddit.com, redd.it или v.redd.it, которая '
                                           'открывается без входа.'),
                                          ('Вставьте список',
                                           'До 33 ссылок, при желании смешанных с другими сайтами.'),
                                          ('Скачайте ZIP', 'Авто сохраняет MP4 и фото галереи.')],
                                'sections': [['Видео и галереи, не текстовые посты',
                                              'Публичное видео сохраняется как MP4. Галерея сохраняется слайд за '
                                              'слайдом в том же порядке. У текстового поста нет файла, это '
                                              'считается ошибкой. Кросс-посты могут сработать, если исходный файл '
                                              'публичный.',
                                              'Аккаунт не нужен. Посты, которые Reddit скрывает до входа, включая '
                                              'многие материалы с пометкой NSFW, здесь сохранить нельзя.'],
                                             ['Чего эта страница не делает',
                                              'Она не входит в аккаунт. Не сохраняет комментарии и не скачивает '
                                              'весь сабреддит. Если строка не удалась, причина попадает в '
                                              'failures.txt; остальные строки завершаются.',
                                              'См. также: <a href="/reddit-image-downloader/">изображения '
                                              'Reddit</a>, <a href="/how-to/reddit/">массовое руководство по '
                                              'Reddit</a>, <a href="/imgur-downloader/">Imgur</a>.']],
                                'faq': [('Сохраняются ли слайды галереи?',
                                         'Да. Каждый публичный слайд становится отдельным файлом, по порядку.'),
                                        ('Что с текстовым постом?',
                                         'Эта строка не создаёт файл и попадает в failures.txt. Остальные '
                                         'продолжаются.'),
                                        ('Нужен ли аккаунт Reddit?',
                                         'Нет. Сохраняются только посты, которые открываются без входа.'),
                                        ('Можно ли смешать Reddit с YouTube?',
                                         'Да. До 33 ссылок на бесплатной странице, в одном ZIP.')],
                                'tool': True},
        '/vimeo-downloader/': {'title': 'Скачать Vimeo: публичные видео в MP4',
                               'desc': 'Скачивайте публичные видео Vimeo пакетом, в MP4 или MP3. До 33 ссылок и '
                                       'один ZIP. Без пароля и без входа.',
                               'h1': 'Загрузчик Vimeo для <span class="m">публичных видео</span>',
                               'lead': 'Вставьте публичные ссылки Vimeo, до 33, и сохраните каждое видео как MP4 '
                                       'или только звук как MP3 с битрейтом 192 кбит/с, в одном ZIP.',
                               'crumb': 'Загрузчик Vimeo',
                               'howto': [('Скопируйте ссылку Vimeo',
                                          'Откройте публичное видео и скопируйте адрес vimeo.com. Страницы с '
                                          'паролем не работают.'),
                                         ('Добавьте до 33 ссылок',
                                          'Их можно смешать с YouTube или другими сетями.'),
                                         ('Скачайте ZIP',
                                          'Авто или Видео (MP4) сохраняет изображение. Аудио (MP3) сохраняет звук '
                                          'с битрейтом 192 кбит/с.')],
                               'sections': [['Только публичные видео',
                                             'Эта страница не входит в Vimeo и не вводит пароли. Частное, '
                                             'защищённое паролем или видимое только после входа видео '
                                             'пропускается, с причиной в этой строке.',
                                             'На бесплатной странице видео до 720p и около 10 минут. Premium '
                                             'позволяет 1080p и около 60 минут, если есть публичный файл такого '
                                             'размера.'],
                                            ['Чего эта страница не делает',
                                             'Она не скачивает весь канал или папку Vimeo по одной ссылке: '
                                             'копируйте каждое видео. Если строка не удалась, она попадает в '
                                             'failures.txt, остальной пакет продолжается.',
                                             'См. также: <a href="/vimeo-to-mp3/">Vimeo в MP3</a>, <a '
                                             'href="/how-to/vimeo/">массовое руководство по Vimeo</a>, <a '
                                             'href="/mp3-downloader/">MP3</a>.']],
                               'faq': [('Работают ли видео с паролем?',
                                        'Нет. Сайт никогда не вводит пароль и не входит в аккаунт.'),
                                       ('Можно ли сохранить только звук?',
                                        'Да. Выберите Аудио (MP3); битрейт 192 кбит/с.'),
                                       ('Можно ли смешать Vimeo и YouTube?', 'Да. До 33 ссылок в одном ZIP.'),
                                       ('Скачивается ли весь канал?',
                                        'Нет. Вставьте ссылку на каждое публичное видео.')],
                               'tool': True},
        '/dailymotion-downloader/': {'title': 'Скачать Dailymotion: публичные видео в MP4',
                                     'desc': 'Скачивайте публичные видео Dailymotion пакетом. До 33 ссылок и один '
                                             'ZIP. Без входа; публичное качество часто 288p.',
                                     'h1': 'Загрузчик Dailymotion для <span class="m">публичных видео</span>',
                                     'lead': 'Вставьте публичные ссылки Dailymotion и сохраните MP4 или MP3 в '
                                             'одном ZIP. Без входа качество, которое отдаёт Dailymotion, часто '
                                             'составляет 288p.',
                                     'crumb': 'Загрузчик Dailymotion',
                                     'howto': [('Скопируйте публичную ссылку',
                                                'Откройте видео на Dailymotion и скопируйте адрес страницы видео.'),
                                               ('Вставьте до 33 ссылок',
                                                'Их можно смешать с другими сетями в том же пакете.'),
                                               ('Скачайте ZIP',
                                                'Авто или MP4 сохраняет видео. MP3 сохраняет звук с битрейтом 192 '
                                                'кбит/с.')],
                                     'sections': [['Честное замечание о качестве',
                                                   'Без входа Dailymotion часто отдаёт только публичный файл '
                                                   'примерно 288p. Эта страница не создаёт более чёткую картинку. '
                                                   'Premium поднимает потолок до 1080p, но не изобретает качество, '
                                                   'которое Dailymotion не отдаёт публично.',
                                                   'Если есть более чёткий публичный файл, он будет использован до '
                                                   'потолка вашего плана (720p на бесплатной странице). Частное '
                                                   'или удалённое видео не удаётся только в этой строке.'],
                                                  ['Чего эта страница не делает',
                                                   'Она не входит в Dailymotion. Не скачивает весь канал по одной '
                                                   'ссылке. Неудачные строки попадают в failures.txt; остальные '
                                                   'завершаются.',
                                                   'См. также: <a href="/how-to/dailymotion/">массовое руководство '
                                                   'по Dailymotion</a>, <a href="/vimeo-downloader/">Vimeo</a>, <a '
                                                   'href="/mp3-downloader/">MP3</a>.']],
                                     'faq': [('Почему видео в 288p?',
                                              'Dailymotion без входа часто отдаёт только это публичное качество. '
                                              'Эта страница не создаёт более высокое разрешение. Premium тоже его '
                                              'не создаёт.'),
                                             ('Нужен ли аккаунт?',
                                              'Нет. Сохраняются только видео, которые открываются без входа.'),
                                             ('Можно ли смешать Dailymotion с YouTube?',
                                              'Да. До 33 ссылок в одном ZIP.'),
                                             ('Скачивается ли весь канал?', 'Нет. Копируйте каждое нужное видео.')],
                                     'tool': True},
        '/imgur-downloader/': {'title': 'Скачать Imgur: публичные изображения и альбомы',
                               'desc': 'Скачивайте публичные изображения, альбомы и видео Imgur пакетом. До 33 '
                                       'ссылок и один ZIP, без входа в аккаунт.',
                               'h1': 'Загрузчик Imgur для <span class="m">многих публичных файлов</span>',
                               'lead': 'Вставьте публичные ссылки Imgur — изображение, альбом или видео — до 33 '
                                       'штук и сохраните один ZIP. Их можно смешать с другими сетями.',
                               'crumb': 'Загрузчик Imgur',
                               'howto': [('Скопируйте ссылку Imgur',
                                          'Откройте изображение, альбом или видео и скопируйте адрес, либо '
                                          'используйте «Поделиться», если оно есть.'),
                                         ('Добавьте до 33 ссылок',
                                          'Ссылки Imgur могут стоять рядом с YouTube или Instagram.'),
                                         ('Скачайте ZIP',
                                          'Авто сохраняет фото как изображения. Альбом даёт по файлу на '
                                          'изображение.')],
                               'sections': [['Альбомы, изображения и видео',
                                             'Публичный альбом сохраняется как по файлу на изображение, по '
                                             'порядку. Публичное видео Imgur сохраняется как MP4. Авто подходит, '
                                             'если в списке есть и фото, и видео; MP3 пропускает изображения.',
                                             'Если Imgur ограничивает частоту запросов, строка показывает причину. '
                                             'Подождите несколько минут и повторите эту ссылку. Остальной пакет '
                                             'может завершиться.'],
                                            ['Чего эта страница не делает',
                                             'Она не входит в Imgur. Частные или неопубликованные изображения '
                                             'пропускаются. Скачивайте только файлы, которые вы создали или имеете '
                                             'право хранить.',
                                             'См. также: <a href="/flickr-downloader/">Flickr</a>, <a '
                                             'href="/wikimedia-downloader/">Wikimedia</a>, <a '
                                             'href="/how-to/imgur/">массовое руководство по Imgur</a>.']],
                               'faq': [('Становится ли альбом одним файлом?',
                                        'Нет. Каждое изображение публичного альбома сохраняется отдельно, по '
                                        'порядку, внутри ZIP.'),
                                       ('Нужен ли аккаунт Imgur?',
                                        'Нет. Сохраняются только публичные страницы, которые открываются без '
                                        'входа.'),
                                       ('Что делать, если Imgur блокирует загрузку?',
                                        'Эта строка показывает причину и попадает в failures.txt. Подождите '
                                        'несколько минут и повторите эту ссылку.'),
                                       ('Можно ли смешать Imgur с YouTube?',
                                        'Да. До 33 ссылок на бесплатной странице, в одном ZIP.')],
                               'tool': True},
        '/flickr-downloader/': {'title': 'Скачать Flickr: публичные фото пакетом',
                                'desc': 'Скачивайте публичные фото Flickr пакетом. Вставьте до 33 ссылок на фото и '
                                        'сохраните один ZIP, отдельно или вместе с другими сетями.',
                                'h1': 'Загрузчик Flickr для <span class="m">многих публичных фото</span>',
                                'lead': 'Вставьте публичные ссылки на фото Flickr, до 33, и сохраните изображения '
                                        'в одном ZIP. Короткие ссылки flic.kr тоже работают.',
                                'crumb': 'Загрузчик Flickr',
                                'howto': [('Скопируйте ссылку на фото',
                                           'Откройте страницу фото и скопируйте адрес, включая короткие ссылки '
                                           'flic.kr.'),
                                          ('Добавьте до 33 ссылок',
                                           'Их можно смешать с другими сетями в том же пакете.'),
                                          ('Скачайте ZIP',
                                           'Каждое публичное фото сохраняется как изображение. Авто — правильный '
                                           'выбор.')],
                                'sections': [['Публичные фото, один ZIP',
                                              'Эта страница сохраняет фото по каждой публичной ссылке, которую вы '
                                              'вставляете. Ссылка на альбом или профиль не скачивает все фото '
                                              'автоматически: копируйте каждое нужное фото, до 33 на бесплатной '
                                              'странице.',
                                              'Сайт не входит в Flickr. Частные фото и фото, видимые только после '
                                              'входа, пропускаются.'],
                                             ['Чего эта страница не делает',
                                              'Она не игнорирует лицензии: скачивайте только то, что вы создали '
                                              'или имеете право хранить. Если строка не удалась, причина попадает '
                                              'в failures.txt, остальные продолжаются.',
                                              'См. также: <a href="/imgur-downloader/">Imgur</a>, <a '
                                              'href="/wikimedia-downloader/">Wikimedia</a>, <a '
                                              'href="/how-to/flickr/">массовое руководство по Flickr</a>.']],
                                'faq': [('Работают ли ссылки flic.kr?',
                                         'Да. Короткие ссылки и полные страницы публичного фото принимаются.'),
                                        ('Скачивается ли весь альбом по одной ссылке?',
                                         'Нет. Копируйте каждое нужное фото.'),
                                        ('Нужен ли аккаунт Flickr?',
                                         'Нет. Сохраняются только публичные фото, которые открываются без входа.'),
                                        ('Можно ли смешать Flickr с YouTube?', 'Да. До 33 ссылок в одном ZIP.')],
                                'tool': True},
        '/wikimedia-downloader/': {'title': 'Скачать Wikimedia: только актуальный файл',
                                   'desc': 'Скачивайте актуальные публичные файлы Wikimedia Commons или Википедии. '
                                           'До 33 ссылок и один ZIP; старые версии не включаются.',
                                   'h1': 'Загрузчик Wikimedia для <span class="m">актуального файла</span>',
                                   'lead': 'Вставьте ссылки на страницу публичного файла Wikimedia Commons или '
                                           'Википедии и сохраните текущую версию, а не старые правки, в одном ZIP.',
                                   'crumb': 'Загрузчик Wikimedia',
                                   'howto': [('Скопируйте страницу файла',
                                              'Используйте адрес текущей страницы файла, а не ссылку на старую '
                                              'правку.'),
                                             ('Добавьте до 33 ссылок',
                                              'Их можно смешать с другими сетями в том же пакете.'),
                                             ('Скачайте ZIP',
                                              'Сохраняется актуальный файл. Авто оставляет изображения и видео.')],
                                   'sections': [['Только текущая версия',
                                                 'Эта страница сохраняет файл, который сейчас показан на странице '
                                                 'файла, а не старую правку. Если ссылка ведёт на историческую '
                                                 'версию, она пропускается или сохраняется только актуальный файл, '
                                                 'а не вся история.',
                                                 'У многих файлов Commons есть лицензия, допускающая повторное '
                                                 'использование; не у всех. Проверьте лицензию на странице файла и '
                                                 'скачивайте только то, что имеете право использовать.'],
                                                ['Чего эта страница не делает',
                                                 'Она не скачивает целую категорию или галерею Википедии по одной '
                                                 'ссылке. Копируйте каждый файл. Неудачные строки попадают в '
                                                 'failures.txt.',
                                                 'См. также: <a href="/how-to/wikimedia/">массовое руководство по '
                                                 'Wikimedia</a>, <a href="/imgur-downloader/">Imgur</a>, <a '
                                                 'href="/flickr-downloader/">Flickr</a>.']],
                                   'faq': [('Скачиваются ли старые правки?',
                                            'Нет. Сохраняется только актуальный файл этой страницы.'),
                                           ('Можно ли вставить категорию Commons?',
                                            'Нет. Копируйте страницу каждого нужного файла.'),
                                           ('Можно ли повторно использовать все файлы?',
                                            'Нет. Прочитайте лицензию на странице файла, прежде чем использовать '
                                            'файл.'),
                                           ('Можно ли смешать Wikimedia с YouTube?',
                                            'Да. До 33 ссылок в одном ZIP.')],
                                   'tool': True}},
 'hi': {'/instagram-downloader/': {'title': 'Instagram डाउनलोडर: वीडियो, फ़ोटो, Reels',
                                   'desc': 'सार्वजनिक Instagram वीडियो, Reels, फ़ोटो और कैरसेल डाउनलोड करें। 33 '
                                           'लिंक तक चिपकाएँ और एक ZIP सहेजें। लॉग इन नहीं, कुछ इंस्टॉल नहीं।',
                                   'h1': 'Instagram डाउनलोडर <span class="m">कई लिंक एक साथ</span>',
                                   'lead': 'Instagram के वीडियो, Reels, फ़ोटो और कैरसेल स्लाइड डाउनलोड करें। 33 '
                                           'सार्वजनिक लिंक तक चिपकाएँ और एक ZIP सहेजें।',
                                   'crumb': 'Instagram डाउनलोडर',
                                   'tool': True,
                                   'howto': [('URL कॉपी करें',
                                              'Instagram खोलें। Reel या पोस्ट पर पेपर प्लेन या तीन बिंदु दबाएँ, '
                                              'फिर लिंक कॉपी करें। पूरा instagram.com पता और छोटी लिंक दोनों चलते '
                                              'हैं।'),
                                             ('लिंक चिपकाएँ',
                                              'हर पोस्ट के लिए “लिंक जोड़ें” दबाएँ, या एक फ़ील्ड में कई लिंक '
                                              'चिपकाएँ। काउंटर 33 पर रुकता है। Reels और फ़ोटो मिलाने पर ऑटो रखें।'),
                                             ('डाउनलोड करें',
                                              'डाउनलोड दबाएँ। सार्वजनिक Reel या वीडियो MP4 बनता है, इस मुफ़्त पेज '
                                              'पर 720p तक। फ़ोटो चित्र बनती है, कैरसेल की हर स्लाइड एक फ़ाइल। फिर '
                                              'एक ZIP सहेजें।')],
                                   'sections': [['वीडियो, फ़ोटो, Reels और कैरसेल',
                                                 'सार्वजनिक वीडियो पोस्ट MP4 के रूप में सहेजती है। Instagram अक्सर '
                                                 'चित्र और ध्वनि अलग रखता है; तब सर्वर ZIP से पहले उन्हें एक फ़ाइल '
                                                 'में जोड़ता है। मुफ़्त पेज पर लगभग 10 मिनट से लंबे वीडियो '
                                                 'अस्वीकृत होते हैं। केवल ध्वनि चाहिए तो ऑडियो (MP3) चुनें।',
                                                 'सार्वजनिक फ़ोटो पोस्ट उसी आकार में चित्र बनती है जो बिना लॉग इन '
                                                 'दिखता है। ऑटो रखें। MP3 फ़ोटो छोड़ देता है, क्योंकि MP3 काम केवल '
                                                 'साउंडट्रैक है। Reels छोटे ऊर्ध्वाधर वीडियो हैं और उसी आकार में '
                                                 'MP4, 720p तक, सहेजते हैं। Stories और हाइलाइट्स समर्थित नहीं हैं, '
                                                 'क्योंकि साइट Instagram में लॉग इन नहीं करती।'],
                                                ['कई लिंक, एक ZIP',
                                                 'एक-लिंक वाला Instagram टूल हर पते पर वही कदम दोहराता है। यहाँ '
                                                 'सूची एक काम है। आप Reels को YouTube या TikTok के साथ उसी बैच में '
                                                 'मिला सकते हैं, मुफ़्त पेज पर 33 तक। जो पोस्ट निजी, हटाई हुई या '
                                                 'लॉग इन के पीछे है, वह पंक्ति कारण दिखाती है और failures.txt में '
                                                 'जाती है; बाकी पूरा होता है।',
                                                 'ZIP ब्राउज़र में बनता है। जो फ़ाइलें सर्वर को रखनी पड़ती हैं, वे '
                                                 'तैयार होने के लगभग एक घंटे बाद हट जाती हैं। केवल वही सहेजें '
                                                 'जिसके अधिकार आपके पास हैं। देखें <a '
                                                 'href="/instagram-reels-downloader/">Reels</a>, <a '
                                                 'href="/instagram-photo-downloader/">फ़ोटो</a>, <a '
                                                 'href="/how-to/instagram/">Instagram बल्क गाइड</a>।']],
                                   'faq': [('क्या Instagram खाता चाहिए?',
                                            'नहीं। केवल वे पोस्ट बचते हैं जो बिना लॉग इन खुलते हैं।'),
                                           ('Stories या हाइलाइट्स?',
                                            'नहीं। साइट लॉग इन नहीं करती, इसलिए वे छूट जाते हैं।'),
                                           ('कैरसेल कैसे सहेजता है?',
                                            'ऑटो पर हर सार्वजनिक स्लाइड अलग फ़ाइल बनती है, क्रम में — फ़ोटो चित्र, '
                                            'वीडियो MP4।'),
                                           ('अन्य नेटवर्क मिला सकते हैं?',
                                            'हाँ। ऑटो रखें ताकि फ़ोटो चित्र रहें और वीडियो MP4, एक ही ZIP में।')]},
        '/tiktok-downloader/': {'title': 'TikTok डाउनलोडर: वीडियो अक्सर बिना लोगो',
                                'desc': 'सार्वजनिक TikTok वीडियो डाउनलोड करें। प्लेयर फ़ाइल अक्सर बिना वॉटरमार्क '
                                        'MP4 होती है। 33 लिंक या स्लाइडशो चिपकाएँ, एक ZIP सहेजें।',
                                'h1': 'TikTok वीडियो डाउनलोडर <span class="m">कई लिंक एक साथ</span>',
                                'lead': 'जब TikTok वह प्लेयर फ़ाइल देता है, तो वीडियो अक्सर वॉटरमार्क के बिना '
                                        'मिलते हैं। 33 लिंक तक चिपकाएँ और MP4, MP3 या स्लाइडशो फ़ोटो का एक ZIP '
                                        'सहेजें।',
                                'crumb': 'TikTok डाउनलोडर',
                                'tool': True,
                                'howto': [('वीडियो ढूँढें और लिंक कॉपी करें',
                                           'TikTok खोलें, सही वीडियो चलाएँ, शेयर फिर लिंक कॉपी करें। vm.tiktok.com '
                                           'जैसी छोटी लिंक और पूरी tiktok.com लिंक दोनों चलती हैं।'),
                                          ('लिंक चिपकाएँ',
                                           'इस पेज पर हर वीडियो के लिए “लिंक जोड़ें” दबाएँ, या एक फ़ील्ड में कई '
                                           'लिंक चिपकाएँ, 33 तक। उपयोगकर्ता नाम नहीं लिखना, खाता नहीं जोड़ना।'),
                                          ('फ़ाइल सहेजें',
                                           'डाउनलोड दबाएँ। वीडियो MP4 बनता है, मुफ़्त पेज पर 720p तक। केवल ध्वनि '
                                           'हो तो MP3 चुनें। फ़ोटो स्लाइडशो ऑटो पर चित्र बनते हैं। फिर एक ZIP '
                                           'डाउनलोड करें।')],
                                'sections': [['वॉटरमार्क के बिना, जब प्लेयर फ़ाइल साफ़ हो',
                                              'TikTok ऐप में वीडियो पर लोगो दिखता है। जो फ़ाइल प्लेयर स्ट्रीम करता '
                                              'है, वह अक्सर साफ़ MP4 होती है। यह डाउनलोडर उसी प्लेयर फ़ाइल माँगता '
                                              'है। यह लोगो पर पेंट नहीं करता और अलग रिमूवर नहीं चलाता। अगर TikTok '
                                              'केवल लोगो वाली फ़ाइल दे, तो वही मिलेगी। लोगो बनाम साफ़ का कोई स्विच '
                                              'नहीं है।',
                                              'वीडियो (MP4) चित्र और ध्वनि एक फ़ाइल में रखता है। ऑडियो (MP3) केवल '
                                              'ध्वनि, 192 kbps। मुफ़्त सीमाएँ: लगभग 10 मिनट, वीडियो 720p। यह '
                                              'असीमित HD का दावा नहीं है।'],
                                             ['फ़ोटो स्लाइडशो और कई लिंक',
                                              'कुछ सार्वजनिक TikTok पोस्ट वीडियो नहीं, फ़ोटो की श्रृंखला हैं। ऑटो '
                                              'पर हर स्लाइड अलग चित्र बनती है। MP3 स्थिर चित्र छोड़ देता है, इसलिए '
                                              'स्लाइडशो के लिए ऑटो रखें। Stories समर्थित नहीं हैं।',
                                              'एक-लिंक वाला TikTok टूल हर पते पर दोहराव करता है। यहाँ सूची एक ZIP '
                                              'है, और आप YouTube या Instagram मिला सकते हैं। देखें <a '
                                              'href="/tiktok-photo-downloader/">TikTok फ़ोटो</a>, <a '
                                              'href="/tiktok-to-mp3/">TikTok से MP3</a>, <a '
                                              'href="/how-to/tiktok/">TikTok बल्क गाइड</a>।']],
                                'faq': [('क्या हमेशा वॉटरमार्क हटता है?',
                                         'नहीं। साइट प्लेयर फ़ाइल माँगती है, जो अक्सर साफ़ होती है। अगर TikTok '
                                         'केवल लोगो वाली फ़ाइल दे, तो वही सहेजती है।'),
                                        ('छोटी लिंक vm.tiktok.com चलेगी?',
                                         'हाँ। छोटी और पूरी दोनों लिंक स्वीकार हैं।'),
                                        ('फ़ोटो स्लाइडशो?',
                                         'ऑटो पर हर सार्वजनिक स्लाइड अलग फ़ाइल बनती है। MP3 मोड चित्र छोड़ देता '
                                         'है।'),
                                        ('अन्य साइटें मिला सकते हैं?',
                                         'हाँ। यह केवल TikTok का पेज नहीं है; 12 नेटवर्क एक बैच में आ सकते हैं।')]},
        '/youtube-downloader/': {'title': 'YouTube डाउनलोडर: कई वीडियो MP4 में',
                                 'desc': 'एक साथ कई YouTube लिंक डाउनलोड करें। MP4 720p तक, या MP3, एक ZIP में। '
                                         'एक्सटेंशन नहीं। मुफ़्त पेज पर वीडियो लगभग 10 मिनट तक।',
                                 'h1': 'YouTube वीडियो डाउनलोडर <span class="m">पूरी सूची एक साथ</span>',
                                 'lead': 'YouTube वीडियो को MP4 या MP3 में डाउनलोड करें। 33 लिंक तक चिपकाएँ, '
                                         'Shorts सहित, और एक ZIP सहेजें।',
                                 'crumb': 'YouTube डाउनलोडर',
                                 'tool': True,
                                 'howto': [('वीडियो URL कॉपी करें',
                                            'YouTube पर वीडियो खोलें। शेयर, फिर लिंक कॉपी करें। youtu.be, '
                                            'youtube.com/watch और youtube.com/shorts यहाँ एक जैसी लिंक हैं।'),
                                           ('सूची चिपकाएँ',
                                            'हर वीडियो के लिए “लिंक जोड़ें” दबाएँ, या एक फ़ील्ड में कई लिंक '
                                            'चिपकाएँ, 33 तक। प्लेलिस्ट में किसी एक वीडियो की लिंक केवल वही वीडियो '
                                            'सहेजती है, पूरी प्लेलिस्ट नहीं।'),
                                           ('MP4 या MP3 चुनें और डाउनलोड करें',
                                            'ऑटो रखें, या वीडियो (MP4) या ऑडियो (MP3) चुनें। डाउनलोड दबाएँ। '
                                            'पंक्तियाँ पूरी होने पर एक ZIP सहेजें। ब्राउज़र ऐड-ऑन नहीं चाहिए।')],
                                 'sections': [['YouTube से MP4 और MP3',
                                               'YouTube अक्सर चित्र और ध्वनि दो स्ट्रीम में रखता है। यह डाउनलोडर '
                                               'उन्हें एक MP4 में जोड़ता है, ताकि सामान्य प्लेयर चला सके। मुफ़्त '
                                               'पेज पर चित्र 720p पर रुकता है। छोटी फ़ाइल के लिए गुणवत्ता मेनू में '
                                               '480p या 360p चुन सकते हैं। लगभग 10 मिनट से लंबे वीडियो यहाँ '
                                               'अस्वीकृत होते हैं।',
                                               'केवल साउंडट्रैक चाहिए तो ऑडियो (MP3) चुनें। सर्वर ध्वनि निकालता '
                                               'है, 192 किबिट/सেকেंड, और ZIP में MP3 फ़ाइलें होती हैं। यह संगीत '
                                               'स्टोर नहीं है, और कलाकार टैग उसी तक सीमित हैं जो स्रोत पहले से '
                                               'जानता है।'],
                                              ['Shorts, प्लेलिस्ट और सीमाएँ',
                                               'Shorts ऊर्ध्वाधर रहते हैं। उन्हें सामान्य वीडियो के साथ उसी सूची '
                                               'में चिपकाएँ। आयु-सीमित वीडियो जिनके लिए Google लॉग इन चाहिए, छूट '
                                               'जाते हैं — साइट YouTube में कभी प्रवेश नहीं करती।',
                                               'एक सामान्य YouTube डाउनलोडर एक वीडियो सहेजता है, फिर अगले के लिए '
                                               'लौटना पड़ता है। यहाँ सूची एक काम है। TikTok या Instagram उसी ZIP '
                                               'में मिल सकते हैं। देखें <a '
                                               'href="/youtube-shorts-downloader/">Shorts</a>, <a '
                                               'href="/youtube-to-mp3/">YouTube से MP3</a>, <a '
                                               'href="/how-to/youtube/">YouTube बल्क गाइड</a>।']],
                                 'faq': [('प्लेलिस्ट की लिंक सारे वीडियो लाएगी?',
                                          'नहीं। अगर लिंक प्लेलिस्ट के अंदर एक वीडियो है, तो केवल वही बनेगा। हर '
                                          'चाहिए वीडियो कॉपी करें, मुफ़्त पेज पर 33 तक।'),
                                         ('मुफ़्त गुणवत्ता क्या है?',
                                          'वीडियो 720p तक (Shorts पर छोटी भुजा 720; खड़े Short के लिए 720×1280)। '
                                          'प्रीमियम 1080p तक।'),
                                         ('आयु-सीमित वीडियो?',
                                          'जो वीडियो Google लॉग इन माँगते हैं, वे छूट जाते हैं। साइट लॉग इन नहीं '
                                          'करती।'),
                                         ('अन्य नेटवर्क मिला सकते हैं?', 'हाँ। एक सूची, एक ZIP।')]},
        '/facebook-downloader/': {'title': 'Facebook डाउनलोडर: सार्वजनिक वीडियो',
                                  'desc': 'सार्वजनिक Facebook वीडियो और फ़ोटो पोस्ट डाउनलोड करें। 33 लिंक तक '
                                          'चिपकाएँ और एक ZIP सहेजें। सॉफ़्टवेयर नहीं, Facebook लॉग इन नहीं।',
                                  'h1': 'Facebook वीडियो डाउनलोडर <span class="m">खुली पोस्ट के लिए</span>',
                                  'lead': 'सार्वजनिक Facebook वीडियो MP4 में और सार्वजनिक फ़ोटो पोस्ट चित्र के रूप '
                                          'में डाउनलोड करें। 33 लिंक तक चिपकाएँ और एक ZIP सहेजें।',
                                  'crumb': 'Facebook डाउनलोडर',
                                  'tool': True,
                                  'howto': [('वीडियो लिंक कॉपी करें',
                                             'Facebook पर सार्वजनिक वीडियो या पोस्ट खोलें। शेयर, फिर लिंक कॉपी '
                                             'करें (facebook.com या fb.watch)। अगर वीडियो केवल लॉग इन के बाद दिखे, '
                                             'तो यह पेज भी उसे नहीं देख सकता।'),
                                            ('अन्य लिंक के साथ चिपकाएँ',
                                             'हर पोस्ट के लिए “लिंक जोड़ें” दबाएँ, या एक फ़ील्ड में कई लिंक '
                                             'चिपकाएँ। Facebook लिंक उसी बैच में YouTube या Instagram के साथ बैठ '
                                             'सकती हैं।'),
                                            ('एक ZIP डाउनलोड करें',
                                             'डाउनलोड दबाएँ। सार्वजनिक वीडियो MP4 बनता है, 720p और लगभग 10 मिनट '
                                             'तक। सार्वजनिक फ़ोटो ऑटो पर चित्र बनती हैं। ब्राउज़र एक ZIP सहेजता '
                                             'है।')],
                                  'sections': [['सार्वजनिक वीडियो और फ़ोटो',
                                                'वीडियो पोस्ट MP4 बनते हैं। जब Facebook चित्र और ध्वनि अलग रखता '
                                                'है, सर्वर उन्हें एक फ़ाइल में जोड़ता है। एक खुले वीडियो से एक '
                                                'सबसे अच्छी फ़ाइल बचती है, HD अगर वह मौजूद हो — SD और HD दोनों '
                                                'नहीं। फ़ोटो पोस्ट हर चित्र की एक फ़ाइल बनती हैं। सार्वजनिक Reels '
                                                'वीडियो की तरह चलते हैं।',
                                                'साइट Facebook में कभी लॉग इन नहीं करती। केवल मित्रों वाली पोस्ट, '
                                                'बंद समूह और लॉग इन के बाद दिखने वाली चीज़ें छूट जाती हैं। Stories '
                                                'समर्थित नहीं हैं।'],
                                               ['कई लिंक और वास्तविक सीमाएँ',
                                                'एक-लिंक वाले टूल हर वीडियो पर दोहराव करते हैं। यहाँ सूची एक काम '
                                                'है। Facebook अक्सर डेटा-सेंटर पते को मना कर देता है। यह वास्तविक '
                                                'सीमा है, छिपी सफलता नहीं। कारण पंक्ति पर दिखता है; थोड़ी देर बाद '
                                                'केवल असफल लिंक दोहराना कभी-कभी मदद करता है। पासवर्ड माँगना काम '
                                                'नहीं करेगा — यह साइट उसे माँगती भी नहीं।',
                                                'देखें <a href="/facebook-photo-downloader/">Facebook फ़ोटो</a>, '
                                                '<a href="/facebook-to-mp3/">Facebook से MP3</a>, <a '
                                                'href="/how-to/facebook/">Facebook बल्क गाइड</a>।']],
                                  'faq': [('क्या Facebook खाता चाहिए?',
                                           'नहीं। केवल वे पोस्ट बचती हैं जो बिना लॉग इन खुलती हैं।'),
                                          ('एक वीडियो की SD और HD दोनों?',
                                           'नहीं। एक सबसे अच्छी फ़ाइल बचती है, HD अगर उपलब्ध हो।'),
                                          ('बंद समूह या केवल मित्र?', 'नहीं। साइट लॉग इन नहीं करती।'),
                                          ('YouTube उसी ZIP में?', 'हाँ। दोनों चिपकाएँ और ऑटो या MP4 रखें।')]},
        '/twitter-downloader/': {'title': 'X (Twitter) डाउनलोडर: खुली पोस्ट',
                                 'desc': 'X की सार्वजनिक पोस्ट से वीडियो MP4 में या छवियाँ चित्र के रूप में '
                                         'सहेजें। 33 लिंक तक चिपकाएँ और एक ZIP डाउनलोड करें।',
                                 'h1': 'X वीडियो डाउनलोडर <span class="m">सार्वजनिक पोस्ट के लिए</span>',
                                 'lead': 'X (पूर्व Twitter) की सार्वजनिक वीडियो और छवियाँ डाउनलोड करें। 33 पोस्ट '
                                         'लिंक तक चिपकाएँ और एक ZIP सहेजें।',
                                 'crumb': 'X डाउनलोडर',
                                 'tool': True,
                                 'howto': [('पोस्ट लिंक कॉपी करें',
                                            'X पर पोस्ट खोलें। शेयर, फिर लिंक कॉपी करें। x.com और twitter.com '
                                            'दोनों चलते हैं। केवल टेक्स्ट वाली पोस्ट में सहेजने को कुछ नहीं होता।'),
                                           ('सूची चिपकाएँ',
                                            'हर पोस्ट के लिए “लिंक जोड़ें” दबाएँ, या एक फ़ील्ड में कई लिंक '
                                            'चिपकाएँ। ऑटो रखें ताकि वीडियो और पोस्ट की छवियाँ दोनों बचें।'),
                                           ('ZIP डाउनलोड करें',
                                            'डाउनलोड दबाएँ। सार्वजनिक वीडियो 720p तक MP4 बनता है। छवियाँ अलग फ़ाइल '
                                            'बनती हैं। ब्राउज़र एक ZIP सहेजता है।')],
                                 'sections': [['वीडियो और छवियाँ',
                                               'वीडियो पोस्ट MP4 बनते हैं। छवि पोस्ट, और पोस्ट से जुड़े चित्र, छवि '
                                               'फ़ाइलें बनते हैं — एक पोस्ट में कई चित्र हों तो हर एक अलग फ़ाइल, '
                                               'क्रम में। ऑडियो (MP3) केवल वीडियो की ध्वनि रखता है और स्थिर चित्र '
                                               'छोड़ देता है।',
                                               'साइट खाते में प्रवेश नहीं करती। सुरक्षित प्रोफ़ाइल और केवल लॉग इन '
                                               'पर दिखने वाली पोस्ट नहीं बचतीं। अगर बिना खाते ब्राउज़र पोस्ट न '
                                               'खोले, तो यह डाउनलोडर भी नहीं खोल सकता।'],
                                              ['कई पोस्ट, एक ZIP',
                                               'जो थ्रेड या पोस्ट चाहिए उनकी लिंक चिपकाएँ, पूरा प्रोफ़ाइल नहीं। यह '
                                               'पेज खाता क्रॉल नहीं करता। असफल पोस्ट सूची में रहती है, बाकी पूरे '
                                               'होते हैं।',
                                               'देखें <a href="/twitter-photo-downloader/">X फ़ोटो</a>, <a '
                                               'href="/how-to/x/">X बल्क गाइड</a>, <a href="/terms/">नियम</a>।']],
                                 'faq': [('x.com और twitter.com दोनों चलते हैं?',
                                          'हाँ। दोनों एक ही सार्वजनिक पोस्ट की ओर जाते हैं और स्वीकार हैं।'),
                                         ('पोस्ट में कई छवियाँ हों तो?',
                                          'हर सार्वजनिक छवि ZIP में अलग फ़ाइल बनती है।'),
                                         ('सुरक्षित खाते से?', 'नहीं। साइट लॉग इन नहीं करती।'),
                                         ('Instagram या Reddit मिला सकते हैं?',
                                          'हाँ। ऑटो रखें ताकि फ़ोटो चित्र रहें, एक ZIP में।')]},
        '/pinterest-downloader/': {'title': 'Pinterest डाउनलोडर: पिन, फ़ोटो, वीडियो',
                                   'desc': 'सार्वजनिक Pinterest पिन बल्क में डाउनलोड करें: फ़ोटो, कैरसेल और '
                                           'वीडियो। 33 लिंक तक चिपकाएँ और एक ZIP सहेजें। बोर्ड क्रॉल नहीं।',
                                   'h1': 'Pinterest डाउनलोडर <span class="m">कई पिन एक साथ</span>',
                                   'lead': 'सार्वजनिक Pinterest पिन — फ़ोटो, कैरसेल या वीडियो — 33 तक चिपकाएँ और '
                                           'एक ZIP सहेजें। बोर्ड या प्रोफ़ाइल की लिंक सभी पिन नहीं लाती।',
                                   'crumb': 'Pinterest डाउनलोडर',
                                   'tool': True,
                                   'howto': [('हर पिन की लिंक कॉपी करें',
                                              'खुला पिन खोलें और उसका पता कॉपी करें, बोर्ड या प्रोफ़ाइल का नहीं।'),
                                             ('33 लिंक तक जोड़ें',
                                              'उन्हें डाउनलोडर में चिपकाएँ। अन्य नेटवर्क भी जोड़ सकते हैं। ऑटो '
                                              'रखें।'),
                                             ('ZIP डाउनलोड करें',
                                              'डाउनलोड दबाएँ। हर सार्वजनिक पिन अपनी तरह की फ़ाइल बनता है: चित्र, '
                                              'स्लाइड या MP4।')],
                                   'sections': [['पिन, पूरा बोर्ड नहीं',
                                                 'यह पेज खुले पिन सहेजता है। ऑटो फ़ोटो को चित्र, वीडियो को MP4 '
                                                 'रखता है। ऑडियो (MP3) केवल वीडियो पिन की ध्वनि, 192 kbps। बोर्ड, '
                                                 'प्रोफ़ाइल या खोज क्रॉल नहीं होते: हर चाहिए पिन कॉपी करें, मुफ़्त '
                                                 'पेज पर 33 तक।',
                                                 'आप वीडियो पिन को Flickr या YouTube के साथ एक ZIP में मिला सकते '
                                                 'हैं। “सार्वजनिक” का अर्थ दोबारा प्रकाशित करने की अनुमति नहीं है। '
                                                 'केवल वही डाउनलोड करें जिसे सहेजने का अधिकार हो।'],
                                                ['लॉग इन और सीमाएँ',
                                                 'साइट Pinterest में प्रवेश नहीं करती। अगर पिन दिखाने के लिए '
                                                 'Pinterest लॉग इन माँगे, तो यह साइट भी उसे नहीं खोलेगी। असफल '
                                                 'पंक्ति failures.txt में जाती है; बाकी चलता रहता है।',
                                                 'देखें <a href="/pinterest-video-downloader/">Pinterest '
                                                 'वीडियो</a>, <a href="/how-to/pinterest/">Pinterest बल्क '
                                                 'गाइड</a>।']],
                                   'faq': [('पूरा बोर्ड एक लिंक से?',
                                            'नहीं। हर खुले पिन की लिंक जोड़ें, मुफ़्त पेज पर 33 तक।'),
                                           ('फ़ोटो और वीडियो दोनों?',
                                            'हाँ, ऑटो पर। फ़ोटो चित्र रहती हैं, वीडियो MP4।'),
                                           ('केवल ध्वनि?', 'हाँ। ऑडियो (MP3) चुनें; ध्वनि 192 kbps पर सहेजती है।'),
                                           ('पिन क्यों छूटा?',
                                            'वह बंद, हटाया हुआ हो सकता है, या लिंक बोर्ड की थी। वह पंक्ति और '
                                            'failures.txt पढ़ें।')]},
        '/reddit-downloader/': {'title': 'Reddit डाउनलोडर: वीडियो, छवियाँ, गैलरी',
                                'desc': 'सार्वजनिक Reddit वीडियो, छवियाँ और गैलरी स्लाइड बल्क में डाउनलोड करें। 33 '
                                        'पोस्ट लिंक तक चिपकाएँ और एक ZIP सहेजें।',
                                'h1': 'Reddit डाउनलोडर <span class="m">पोस्ट और गैलरी के लिए</span>',
                                'lead': 'सार्वजनिक Reddit वीडियो, छवियाँ और गैलरी के हर तत्व एक ZIP में सहेजें, 33 '
                                        'लिंक तक, बिना लॉग इन। टेक्स्ट पोस्ट में फ़ाइल नहीं होती।',
                                'crumb': 'Reddit डाउनलोडर',
                                'tool': True,
                                'howto': [('हर खुली पोस्ट कॉपी करें',
                                           'पोस्ट खोलें और reddit.com पता कॉपी करें (या वह छोटी लिंक जो Reddit '
                                           'दिखाए)।'),
                                          ('33 लिंक तक चिपकाएँ',
                                           'गैलरी, अकेली फ़ोटो, वीडियो और अन्य नेटवर्क मिला सकते हैं। ऑटो रखें।'),
                                          ('ZIP डाउनलोड करें',
                                           'हर सार्वजनिक छवि और गैलरी की हर स्लाइड अलग फ़ाइल बनती है; वीडियो '
                                           'MP4।')],
                                'sections': [['मीडिया पोस्ट, टेक्स्ट पोस्ट नहीं',
                                              'यह पेज खुली Reddit पोस्ट का मीडिया सहेजता है। गैलरी ऑटो पर हर तत्व '
                                              'की एक फ़ाइल, क्रम में। केवल टेक्स्ट वाली पोस्ट में सहेजने को कुछ '
                                              'नहीं होता; वह पंक्ति failures.txt में जाती है, बाकी पूरा होता है।',
                                              'आप Reddit छवियों को Imgur, Flickr या YouTube के साथ मिला सकते हैं, '
                                              'मुफ़्त पेज पर 33 तक। Reddit खाता नहीं चाहिए।'],
                                             ['क्या यह पेज नहीं करता',
                                              'यह Reddit में लॉग इन नहीं करता। यह पूरे समुदाय को नहीं घूमता और '
                                              'टिप्पणियाँ नहीं सहेजता। अगर पोस्ट बंद, हटाई हुई हो या Reddit लॉग इन '
                                              'माँगे, पंक्ति कारण दिखाती है।',
                                              'देखें <a href="/reddit-image-downloader/">Reddit छवियाँ</a>, <a '
                                              'href="/how-to/reddit/">Reddit बल्क गाइड</a>।']],
                                'faq': [('क्या Reddit खाता चाहिए?',
                                         'नहीं। केवल वे पोस्ट बचती हैं जो बिना लॉग इन खुलती हैं।'),
                                        ('गैलरी?', 'खुली गैलरी की हर छवि या वीडियो अलग फ़ाइल बनती है, क्रम में।'),
                                        ('केवल टेक्स्ट हो तो?',
                                         'सहेजने को कुछ नहीं। वह पंक्ति failures.txt में जाती है; बाकी पूरा होता '
                                         'है।'),
                                        ('Imgur या YouTube मिला सकते हैं?',
                                         'हाँ। ऑटो रखें ताकि हर फ़ाइल सही प्रकार से, एक ZIP में बचे।')]},
        '/vimeo-downloader/': {'title': 'Vimeo डाउनलोडर: खुले वीडियो एक साथ',
                               'desc': 'सार्वजनिक Vimeo वीडियो बल्क में डाउनलोड करें। 33 लिंक तक चिपकाएँ और MP4 या '
                                       'MP3 एक ZIP में सहेजें। पासवर्ड वाले वीडियो नहीं।',
                               'h1': 'Vimeo डाउनलोडर <span class="m">खुली सूची के लिए</span>',
                               'lead': 'सार्वजनिक Vimeo लिंक चिपकाएँ और MP4, मुफ़्त पेज पर 720p तक, एक ZIP में '
                                       'सहेजें। बंद या पासवर्ड वाले वीडियो छूटते हैं, क्योंकि साइट लॉग इन नहीं '
                                       'करती।',
                               'crumb': 'Vimeo डाउनलोडर',
                               'tool': True,
                               'howto': [('हर खुली Vimeo लिंक कॉपी करें',
                                          'खुला वीडियो खोलें और vimeo.com पता कॉपी करें।'),
                                         ('33 लिंक तक चिपकाएँ',
                                          'प्रारूप ऑटो या वीडियो (MP4) रखें। अन्य नेटवर्क भी जोड़ सकते हैं।'),
                                         ('ZIP डाउनलोड करें',
                                          'डाउनलोड दबाएँ। हर खुला वीडियो MP4 बनता है, मुफ़्त सीमाओं के भीतर।')],
                               'sections': [['केवल खुले Vimeo वीडियो',
                                             'यह पेज सार्वजनिक Vimeo वीडियो सहेजता है। ऑटो या MP4 चित्र रखता है। '
                                             'ऑडियो (MP3) ध्वनि 192 kbps पर निकालता है। आप Vimeo को YouTube के साथ '
                                             'उसी बैच में मिला सकते हैं, मुफ़्त पेज पर 33 तक।',
                                             'साइट Vimeo में प्रवेश नहीं करती, इसलिए बंद या पासवर्ड-सुरक्षित '
                                             'वीडियो नहीं बचते।'],
                                            ['सीमाएँ और त्रुटियाँ',
                                             'आपके प्लान से लंबा वीडियो (मुफ़्त पर लगभग 10 मिनट, प्रीमियम पर लगभग '
                                             '60) केवल उसी पंक्ति में अस्वीकृत होता है। अगर Vimeo लॉग इन या '
                                             'पासवर्ड माँगे, पंक्ति कारण दिखाती है और failures.txt में जाती है; '
                                             'बाकी काम चलता है। ZIP सहेजें; सर्वर की प्रतियाँ लगभग एक घंटे बाद '
                                             'हटती हैं।',
                                             'देखें <a href="/vimeo-to-mp3/">Vimeo से MP3</a>, <a '
                                             'href="/how-to/vimeo/">Vimeo बल्क गाइड</a>।']],
                               'faq': [('बंद या पासवर्ड वाला वीडियो?',
                                        'नहीं। बंद वीडियो का मोड नहीं है, Vimeo लॉग इन भी नहीं।'),
                                       ('केवल ध्वनि?', 'हाँ। ऑडियो (MP3) चुनें, 192 kbps।'),
                                       ('YouTube उसी ZIP में?', 'हाँ। दोनों चिपकाएँ।'),
                                       ('गुणवत्ता?',
                                        'मुफ़्त पेज पर 720p तक। प्रीमियम 1080p तक, जब स्रोत में हो।')]},
        '/dailymotion-downloader/': {'title': 'Dailymotion डाउनलोडर: खुले वीडियो',
                                     'desc': 'सार्वजनिक Dailymotion वीडियो बल्क में डाउनलोड करें। 33 लिंक तक '
                                             'चिपकाएँ और एक ZIP सहेजें। बिना लॉग इन अक्सर 288p मिलता है।',
                                     'h1': 'Dailymotion डाउनलोडर <span class="m">कई खुले लिंक</span>',
                                     'lead': 'सार्वजनिक Dailymotion वीडियो चिपकाएँ और एक ZIP में सहेजें, 33 लिंक '
                                             'तक। बिना लॉग इन Dailymotion अक्सर 288p देता है। प्रीमियम तेज़ स्रोत '
                                             'नहीं गढ़ता।',
                                     'crumb': 'Dailymotion डाउनलोडर',
                                     'tool': True,
                                     'howto': [('हर खुली लिंक कॉपी करें',
                                                'खुला Dailymotion वीडियो खोलें और उसका पता कॉपी करें।'),
                                               ('33 लिंक तक चिपकाएँ',
                                                'अन्य नेटवर्क मिला सकते हैं। ऑटो या MP4 रखें।'),
                                               ('ZIP डाउनलोड करें',
                                                'डाउनलोड दबाएँ। जो सार्वजनिक फ़ाइल मिलती है वह ZIP में जाती है।')],
                                     'sections': [['जो गुणवत्ता स्रोत देता है',
                                                   'लॉग इन के बिना Dailymotion अक्सर 288p देता है। यह डाउनलोडर उसी '
                                                   'खुली फ़ाइल को सहेजता है। मुफ़्त पेज 720p तक जाता है और '
                                                   'प्रीमियम 1080p तक, लेकिन केवल जब स्रोत में वह गुणवत्ता हो। '
                                                   'प्रीमियम तेज़ पिक्चर नहीं बनाता।',
                                                   'ऑडियो (MP3) खुली ध्वनि 192 kbps पर निकालता है। बंद या लॉग इन '
                                                   'वाले वीडियो छूटते हैं।'],
                                                  ['बल्क सूची, एक ZIP',
                                                   'आप Dailymotion को YouTube या Vimeo के साथ मिला सकते हैं, '
                                                   'मुफ़्त पेज पर 33 तक। असफल पंक्ति कारण दिखाती है; बाकी पूरा '
                                                   'होता है।',
                                                   'देखें <a href="/how-to/dailymotion/">Dailymotion बल्क '
                                                   'गाइड</a>, <a href="/mp3-downloader/">MP3 डाउनलोडर</a>।']],
                                     'faq': [('मुझे 1080p क्यों नहीं मिला?',
                                              'बिना लॉग इन Dailymotion अक्सर 288p ही देता है। प्रीमियम उस स्रोत से '
                                              'बेहतर गुणवत्ता नहीं गढ़ता।'),
                                             ('लॉग इन से बेहतर गुणवत्ता?',
                                              'यह साइट Dailymotion में लॉग इन नहीं करती, इसलिए वही सार्वजनिक फ़ाइल '
                                              'मिलती है।'),
                                             ('अन्य नेटवर्क?', 'हाँ। एक सूची, एक ZIP।'),
                                             ('केवल ध्वनि?', 'ऑडियो (MP3) चुनें, 192 kbps।')]},
        '/imgur-downloader/': {'title': 'Imgur डाउनलोडर: छवियाँ और एल्बम',
                               'desc': 'सार्वजनिक Imgur छवियाँ, एल्बम और वीडियो बल्क में डाउनलोड करें। 33 लिंक तक '
                                       'चिपकाएँ। खुले एल्बम की हर छवि एक फ़ाइल बनती है।',
                               'h1': 'Imgur डाउनलोडर <span class="m">छवियाँ और एल्बम</span>',
                               'lead': 'सार्वजनिक Imgur छवियाँ, वीडियो और एल्बम सहेजें। खुले एल्बम की हर सार्वजनिक '
                                       'छवि अलग फ़ाइल बनती है। 33 लिंक तक, एक ZIP।',
                               'crumb': 'Imgur डाउनलोडर',
                               'tool': True,
                               'howto': [('हर खुली Imgur लिंक कॉपी करें',
                                          'छवि, वीडियो या एल्बम का सार्वजनिक पता कॉपी करें।'),
                                         ('33 लिंक तक चिपकाएँ',
                                          'एल्बम और अकेली फ़ाइलें, साथ में अन्य नेटवर्क, एक सूची में आ सकते हैं। '
                                          'ऑटो रखें।'),
                                         ('ZIP डाउनलोड करें',
                                          'डाउनलोड दबाएँ। खुले एल्बम का हर तत्व अलग फ़ाइल बनता है, क्रम में।')],
                               'sections': [['एल्बम अपवाद: हर छवि एक फ़ाइल',
                                             'ज़्यादातर साइटों पर प्रोफ़ाइल या बोर्ड की लिंक पूरी संग्रह नहीं '
                                             'घूमती। Imgur एल्बम अपवाद है: एक सार्वजनिक एल्बम लिंक उसकी हर खुली '
                                             'छवि या वीडियो को, क्रम में, अलग फ़ाइल बनाती है। अकेली छवि या वीडियो '
                                             'एक फ़ाइल बनती है।',
                                             'आप Imgur को Reddit या Flickr के साथ मिला सकते हैं, मुफ़्त पेज पर 33 '
                                             'तक। साइट Imgur में लॉग इन नहीं करती, इसलिए छिपे या हटाए आइटम छूटते '
                                             'हैं।'],
                                            ['सीमाएँ',
                                             'ऑडियो (MP3) स्थिर छवियाँ छोड़ देता है। एल्बम या फ़ोटो के लिए ऑटो '
                                             'रखें। ZIP ब्राउज़र में बनता है; सर्वर प्रतियाँ लगभग एक घंटे बाद हटती '
                                             'हैं।',
                                             'देखें <a href="/how-to/imgur/">Imgur बल्क गाइड</a>, <a '
                                             'href="/reddit-image-downloader/">Reddit छवियाँ</a>।']],
                               'faq': [('एक एल्बम लिंक सारी छवियाँ लाएगी?',
                                        'हाँ, अगर एल्बम बिना लॉग इन खुलता है। हर सार्वजनिक छवि या वीडियो अलग फ़ाइल '
                                        'बनती है।'),
                                       ('छिपा एल्बम?', 'नहीं। साइट लॉग इन नहीं करती।'),
                                       ('Reddit मिला सकते हैं?', 'हाँ। ऑटो रखें, एक ZIP।'),
                                       ('MP3 मोड?',
                                        'स्थिर छवियाँ छूट जाती हैं। फ़ोटो या एल्बम के लिए ऑटो इस्तेमाल करें।')]},
        '/flickr-downloader/': {'title': 'Flickr डाउनलोडर: सार्वजनिक फ़ोटो',
                                'desc': 'सार्वजनिक Flickr फ़ोटो बल्क में डाउनलोड करें। 33 लिंक तक चिपकाएँ और चित्र '
                                        'एक ZIP में सहेजें। फ़ोटोस्ट्रीम या एल्बम क्रॉल नहीं होते।',
                                'h1': 'Flickr डाउनलोडर <span class="m">खुली फ़ोटो के लिए</span>',
                                'lead': 'सार्वजनिक Flickr फ़ोटो चिपकाएँ और उन्हें चित्र के रूप में एक ZIP में '
                                        'सहेजें, 33 लिंक तक। फ़ोटोस्ट्रीम या प्रोफ़ाइल की एक लिंक सारी फ़ोटो नहीं '
                                        'लाती।',
                                'crumb': 'Flickr डाउनलोडर',
                                'tool': True,
                                'howto': [('हर खुली फ़ोटो की लिंक कॉपी करें',
                                           'फ़ोटो खोलें और उसका flickr.com पता कॉपी करें, सेट या प्रोफ़ाइल का '
                                           'नहीं।'),
                                          ('33 लिंक तक जोड़ें', 'अन्य नेटवर्क मिला सकते हैं। ऑटो रखें।'),
                                          ('ZIP डाउनलोड करें',
                                           'डाउनलोड दबाएँ। हर सार्वजनिक फ़ोटो एक चित्र फ़ाइल बनती है।')],
                                'sections': [['अलग फ़ोटो, पूरा स्ट्रीम नहीं',
                                              'यह पेज खुली Flickr फ़ोटो सहेजता है। ऑटो चित्र रखता है। '
                                              'फ़ोटोस्ट्रीम, एल्बम या प्रोफ़ाइल क्रॉल नहीं होते: हर चाहिए फ़ोटो '
                                              'कॉपी करें, मुफ़्त पेज पर 33 तक।',
                                              'ऑडियो (MP3) स्थिर छवियाँ छोड़ देता है, इसलिए फ़ोटो सूची पर MP3 न '
                                              'चुनें। आप Flickr को Imgur या Instagram के साथ मिला सकते हैं।'],
                                             ['अधिकार और सीमाएँ',
                                              'साइट Flickr में लॉग इन नहीं करती। निजी, मित्र-केवल या परिवार-केवल '
                                              'फ़ोटो छूटती हैं। “सार्वजनिक” का अर्थ यह नहीं कि लाइसेंस किसी भी '
                                              'उपयोग की अनुमति देता है। केवल वही सहेजें जिसका अधिकार हो।',
                                              'देखें <a href="/how-to/flickr/">Flickr बल्क गाइड</a>, <a '
                                              'href="/imgur-downloader/">Imgur</a>।']],
                                'faq': [('पूरा फ़ोटोस्ट्रीम एक लिंक से?',
                                         'नहीं। हर खुली फ़ोटो की लिंक जोड़ें, मुफ़्त पेज पर 33 तक।'),
                                        ('क्या Flickr खाता चाहिए?',
                                         'नहीं। केवल वे फ़ोटो बचती हैं जो बिना लॉग इन खुलती हैं।'),
                                        ('MP3 मोड?', 'स्थिर छवियाँ छूट जाती हैं। फ़ोटो के लिए ऑटो रखें।'),
                                        ('Instagram मिला सकते हैं?', 'हाँ। ऑटो, एक ZIP।')]},
        '/wikimedia-downloader/': {'title': 'Wikimedia डाउनलोडर: वर्तमान फ़ाइलें',
                                   'desc': 'Wikimedia Commons और Wikipedia की वर्तमान सार्वजनिक फ़ाइलें बल्क में '
                                           'डाउनलोड करें। 33 लिंक तक। पुराने संस्करण या श्रेणियाँ नहीं।',
                                   'h1': 'Wikimedia डाउनलोडर <span class="m">वर्तमान फ़ाइलों के लिए</span>',
                                   'lead': 'Wikimedia Commons या Wikipedia की वर्तमान सार्वजनिक फ़ाइलें चिपकाएँ और '
                                           'एक ZIP में सहेजें, 33 लिंक तक। यह पुराने संस्करण, लेख या पूरी श्रेणी '
                                           'नहीं लाता।',
                                   'crumb': 'Wikimedia डाउनलोडर',
                                   'tool': True,
                                   'howto': [('फ़ाइल पृष्ठ की लिंक कॉपी करें',
                                              'Commons या Wikipedia पर वर्तमान फ़ाइल का पृष्ठ खोलें और उसका पता '
                                              'कॉपी करें, श्रेणी या लेख का नहीं।'),
                                             ('33 लिंक तक चिपकाएँ', 'अन्य नेटवर्क मिला सकते हैं। ऑटो रखें।'),
                                             ('ZIP डाउनलोड करें',
                                              'डाउनलोड दबाएँ। हर लिंक की वर्तमान फ़ाइल ZIP में जाती है।')],
                                   'sections': [['वर्तमान फ़ाइल, इतिहास नहीं',
                                                 'यह पेज वही वर्तमान सार्वजनिक फ़ाइल सहेजता है जो फ़ाइल पृष्ठ बिना '
                                                 'लॉग इन दिखाता है। यह पुराने संशोधन नहीं लाता, और लेख या श्रेणी '
                                                 'की लिंक संग्रह नहीं घूमती। हर चाहिए फ़ाइल की लिंक चिपकाएँ, '
                                                 'मुफ़्त पेज पर 33 तक।',
                                                 'छवियाँ चित्र बनती हैं; जहाँ वीडियो उपलब्ध हो, ऑटो उसे वीडियो '
                                                 'फ़ाइल रख सकता है।'],
                                                ['लाइसेंस और सीमाएँ',
                                                 'कई Commons फ़ाइलें मुक्त लाइसेंस पर हैं, लेकिन लाइसेंस के साथ '
                                                 'श्रेय और शर्तें पढ़ें। यह साइट लाइसेंस का काम आपके स्थान पर नहीं '
                                                 'करती। ZIP ब्राउज़र में बनता है।',
                                                 'देखें <a href="/how-to/wikimedia/">Wikimedia बल्क गाइड</a>, <a '
                                                 'href="/supported-sites/">समर्थित साइटें</a>।']],
                                   'faq': [('श्रेणी की लिंक सारी फ़ाइलें लाएगी?',
                                            'नहीं। हर चाहिए फ़ाइल के पृष्ठ की लिंक जोड़ें।'),
                                           ('पुराना संस्करण?',
                                            'नहीं। केवल वर्तमान फ़ाइल बचती है, पुराने संशोधन नहीं।'),
                                           ('लेख की लिंक?',
                                            'लेख क्रॉल नहीं होता। फ़ाइल पृष्ठ की लिंक इस्तेमाल करें।'),
                                           ('अन्य नेटवर्क?', 'हाँ। ऑटो, एक ZIP।')]}},
 'vi': {'/instagram-downloader/': {'title': 'Trình tải Instagram: video, ảnh, Reels',
                                   'desc': 'Tải video, Reels, ảnh và carousel Instagram công khai. Dán tối đa 33 '
                                           'liên kết và lưu một ZIP. Không đăng nhập, không cần cài gì.',
                                   'h1': 'Trình tải Instagram cho <span class="m">nhiều liên kết một lúc</span>',
                                   'lead': 'Tải video, Reels, ảnh và slide carousel Instagram. Dán tối đa 33 liên '
                                           'kết công khai và lưu một ZIP.',
                                   'crumb': 'Trình tải Instagram',
                                   'tool': True,
                                   'howto': [('Sao chép URL',
                                              'Mở Instagram. Trên Reel hoặc bài, nhấn máy bay giấy hoặc ba chấm, '
                                              'rồi Sao chép liên kết. Địa chỉ instagram.com đầy đủ và liên kết '
                                              'ngắn đều dùng được.'),
                                             ('Dán liên kết',
                                              'Nhấn “Thêm liên kết” cho mỗi bài, hoặc dán nhiều liên kết vào một '
                                              'ô. Bộ đếm dừng ở 33. Để Tự động nếu danh sách xen Reels và bài '
                                              'ảnh.'),
                                             ('Tải xuống',
                                              'Nhấn Tải xuống. Reel hoặc video công khai thành MP4, tối đa 720p '
                                              'trên trang miễn phí. Ảnh thành hình; mỗi slide carousel một tệp. '
                                              'Rồi lưu một ZIP.')],
                                   'sections': [['Video, ảnh, Reels và carousel',
                                                 'Bài video công khai được lưu thành MP4. Instagram thường tách '
                                                 'hình và tiếng; khi đó máy chủ ghép chúng thành một tệp trước khi '
                                                 'tạo ZIP. Video dài hơn khoảng 10 phút bị từ chối trên trang miễn '
                                                 'phí. Chỉ cần tiếng thì chọn Âm thanh (MP3).',
                                                 'Bài ảnh công khai được lưu thành hình ở kích thước Instagram đưa '
                                                 'cho người chưa đăng nhập. Hãy để Tự động. MP3 bỏ qua ảnh vì công '
                                                 'việc MP3 chỉ lấy nhạc nền. Reels là video dọc ngắn và được lưu '
                                                 'thành MP4 cùng hình dạng đó, tối đa 720p. Stories và Highlights '
                                                 'không được hỗ trợ vì trang không đăng nhập Instagram.'],
                                                ['Nhiều liên kết, một ZIP',
                                                 'Công cụ Instagram một liên kết bắt bạn lặp lại cùng bước cho mọi '
                                                 'địa chỉ. Ở đây danh sách là một việc. Bạn có thể trộn Reels với '
                                                 'YouTube hoặc TikTok trong cùng lô, tối đa 33 trên trang miễn '
                                                 'phí. Bài riêng tư, đã xóa hoặc sau đăng nhập hiện lý do trên '
                                                 'dòng và vào failures.txt; phần còn lại hoàn tất.',
                                                 'ZIP được tạo trong trình duyệt. Các tệp máy chủ phải giữ lại sẽ '
                                                 'bị xóa khoảng một giờ sau khi sẵn sàng. Chỉ lưu những gì bạn có '
                                                 'quyền. Xem <a href="/instagram-reels-downloader/">Reels</a>, <a '
                                                 'href="/instagram-photo-downloader/">ảnh</a>, <a '
                                                 'href="/how-to/instagram/">hướng dẫn Instagram hàng loạt</a>.']],
                                   'faq': [('Tôi có cần tài khoản Instagram không?',
                                            'Không. Chỉ những bài mở được mà không đăng nhập mới được lưu.'),
                                           ('Còn Stories hoặc Highlights?',
                                            'Không. Trang không đăng nhập nên chúng bị bỏ qua.'),
                                           ('Carousel được lưu thế nào?',
                                            'Với Tự động, mỗi slide công khai thành một tệp, theo thứ tự — ảnh là '
                                            'hình, video là MP4.'),
                                           ('Có trộn mạng khác được không?',
                                            'Có. Để Tự động để ảnh vẫn là hình và video là MP4, trong một ZIP.')]},
        '/tiktok-downloader/': {'title': 'Trình tải TikTok: video thường không logo',
                                'desc': 'Tải video TikTok công khai. Tệp trình phát thường là MP4 không thủy ấn. '
                                        'Dán tối đa 33 liên kết hoặc trình chiếu, lưu một ZIP.',
                                'h1': 'Trình tải video TikTok cho <span class="m">nhiều liên kết một lúc</span>',
                                'lead': 'Khi TikTok cung cấp tệp trình phát đó, video thường không có thủy ấn. Dán '
                                        'tối đa 33 liên kết và lưu một ZIP gồm MP4, MP3 hoặc ảnh trình chiếu.',
                                'crumb': 'Trình tải TikTok',
                                'tool': True,
                                'howto': [('Tìm video và sao chép liên kết',
                                           'Mở TikTok, phát đúng video, chọn Chia sẻ rồi Sao chép liên kết. Liên '
                                           'kết ngắn như vm.tiktok.com và liên kết tiktok.com đầy đủ đều dùng '
                                           'được.'),
                                          ('Dán liên kết',
                                           'Trên trang này, nhấn “Thêm liên kết” cho mỗi video, hoặc dán nhiều '
                                           'liên kết vào một ô, tối đa 33. Không cần gõ tên người dùng hay kết nối '
                                           'tài khoản.'),
                                          ('Lưu tệp',
                                           'Nhấn Tải xuống. Video thành MP4, tối đa 720p trên trang miễn phí. Chỉ '
                                           'cần tiếng thì chọn MP3. Trình chiếu ảnh được lưu thành hình khi để Tự '
                                           'động. Rồi tải một ZIP.')],
                                'sections': [['Không thủy ấn, khi tệp trình phát sạch',
                                              'Trong ứng dụng TikTok, video có thể hiện logo. Tệp trình phát '
                                              'thường là MP4 sạch. Trình tải này yêu cầu đúng tệp đó. Nó không vẽ '
                                              'đè lên logo và không chạy bộ gỡ riêng. Nếu TikTok chỉ trả phiên bản '
                                              'có logo, đó là tệp bạn nhận. Không có công tắc logo so với bản '
                                              'sạch.',
                                              'Video (MP4) giữ hình và tiếng trong một tệp. Âm thanh (MP3) chỉ giữ '
                                              'tiếng, 192 kbps. Giới hạn miễn phí: khoảng 10 phút, video 720p. Đây '
                                              'không phải lời hứa HD không giới hạn.'],
                                             ['Trình chiếu ảnh và nhiều liên kết',
                                              'Một số bài TikTok công khai là chuỗi ảnh chứ không phải video. Với '
                                              'Tự động, mỗi slide thành một hình riêng. MP3 bỏ qua hình tĩnh, nên '
                                              'hãy để Tự động cho trình chiếu. Stories không được hỗ trợ.',
                                              'Công cụ chỉ dành cho TikTok bắt bạn lặp lại từng địa chỉ. Ở đây '
                                              'danh sách thành một ZIP, và bạn có thể trộn YouTube hoặc Instagram. '
                                              'Xem <a href="/tiktok-photo-downloader/">ảnh TikTok</a>, <a '
                                              'href="/tiktok-to-mp3/">TikTok sang MP3</a>, <a '
                                              'href="/how-to/tiktok/">hướng dẫn TikTok hàng loạt</a>.']],
                                'faq': [('Thủy ấn có luôn được gỡ không?',
                                         'Không. Trang yêu cầu tệp trình phát, thường là bản sạch. Nếu TikTok chỉ '
                                         'đưa tệp có logo, trang lưu đúng tệp đó.'),
                                        ('Liên kết ngắn vm.tiktok.com có dùng được không?',
                                         'Có. Cả liên kết ngắn và đầy đủ đều được chấp nhận.'),
                                        ('Còn trình chiếu ảnh?',
                                         'Với Tự động, mỗi slide công khai thành một tệp riêng. Chế độ MP3 bỏ qua '
                                         'hình.'),
                                        ('Có trộn trang khác được không?',
                                         'Có. Đây không phải trang chỉ dành cho TikTok; mười hai mạng có thể chung '
                                         'một lô.')]},
        '/youtube-downloader/': {'title': 'Trình tải YouTube: nhiều video thành MP4',
                                 'desc': 'Tải nhiều liên kết YouTube cùng lúc. Lưu MP4 tối đa 720p, hoặc MP3, '
                                         'trong một ZIP. Không cần tiện ích. Video khoảng 10 phút trên trang miễn '
                                         'phí.',
                                 'h1': 'Trình tải video YouTube cho <span class="m">cả danh sách một lúc</span>',
                                 'lead': 'Tải video YouTube thành MP4 hoặc MP3. Dán tối đa 33 liên kết, gồm cả '
                                         'Shorts, và lưu một ZIP.',
                                 'crumb': 'Trình tải YouTube',
                                 'tool': True,
                                 'howto': [('Sao chép URL video',
                                            'Mở video trên YouTube. Chọn Chia sẻ, rồi Sao chép liên kết. youtu.be, '
                                            'youtube.com/watch và youtube.com/shorts đều cùng loại liên kết ở '
                                            'đây.'),
                                           ('Dán danh sách',
                                            'Nhấn “Thêm liên kết” cho mỗi video, hoặc dán nhiều liên kết vào một '
                                            'ô, tối đa 33. Liên kết tới một video trong danh sách phát chỉ lưu '
                                            'video đó, không duyệt hết danh sách.'),
                                           ('Chọn MP4 hoặc MP3 rồi tải',
                                            'Để Tự động, hoặc chọn Video (MP4) hay Âm thanh (MP3). Nhấn Tải xuống. '
                                            'Khi các dòng xong, lưu một ZIP. Không cần tiện ích trình duyệt.')],
                                 'sections': [['YouTube sang MP4 và MP3',
                                               'YouTube thường tách hình và tiếng thành hai luồng. Trình tải này '
                                               'ghép chúng thành một MP4 để phát trong trình phát thông thường. '
                                               'Trên trang miễn phí, hình dừng ở 720p. Bạn có thể chọn 480p hoặc '
                                               '360p nếu muốn tệp nhỏ hơn. Video dài hơn khoảng 10 phút bị từ chối '
                                               'tại đây.',
                                               'Chỉ cần nhạc nền thì chọn Âm thanh (MP3). Máy chủ trích tiếng, 192 '
                                               'kbps, và ZIP chứa tệp MP3. Đây không phải cửa hàng nhạc, và thẻ '
                                               'nghệ sĩ chỉ ở mức bộ trích đã biết.'],
                                              ['Shorts, danh sách phát và giới hạn',
                                               'Shorts vẫn giữ dạng dọc. Dán chúng cùng video thường trong một '
                                               'danh sách. Video giới hạn độ tuổi cần đăng nhập Google sẽ bị bỏ '
                                               'qua — trang không bao giờ vào YouTube.',
                                               'Một trình tải YouTube điển hình lưu một video rồi phải quay lại '
                                               'cho video tiếp. Ở đây danh sách là một việc. TikTok hoặc Instagram '
                                               'có thể chung ZIP. Xem <a '
                                               'href="/youtube-shorts-downloader/">Shorts</a>, <a '
                                               'href="/youtube-to-mp3/">YouTube sang MP3</a>, <a '
                                               'href="/how-to/youtube/">hướng dẫn YouTube hàng loạt</a>.']],
                                 'faq': [('Liên kết danh sách phát có tải hết video không?',
                                          'Không. Nếu liên kết là một video trong danh sách phát, chỉ video đó '
                                          'được lưu. Sao chép từng video bạn cần, tối đa 33 trên trang miễn phí.'),
                                         ('Chất lượng miễn phí là gì?',
                                          'Video tối đa 720p (cạnh ngắn 720 với Shorts; Short dọc là 720×1280). '
                                          'Premium tối đa 1080p.'),
                                         ('Video giới hạn độ tuổi?',
                                          'Những video yêu cầu đăng nhập Google sẽ bị bỏ qua. Trang không đăng '
                                          'nhập.'),
                                         ('Có trộn mạng khác được không?', 'Có. Một danh sách, một ZIP.')]},
        '/facebook-downloader/': {'title': 'Trình tải Facebook: video công khai',
                                  'desc': 'Tải video và bài ảnh Facebook công khai. Dán tối đa 33 liên kết và lưu '
                                          'một ZIP. Không phần mềm, không đăng nhập Facebook.',
                                  'h1': 'Trình tải video Facebook cho <span class="m">bài công khai</span>',
                                  'lead': 'Tải video Facebook công khai thành MP4, và bài ảnh công khai thành '
                                          'hình. Dán tối đa 33 liên kết và lưu một ZIP.',
                                  'crumb': 'Trình tải Facebook',
                                  'tool': True,
                                  'howto': [('Sao chép liên kết video',
                                             'Mở video hoặc bài công khai trên Facebook. Chọn Chia sẻ, rồi Sao '
                                             'chép liên kết (facebook.com hoặc fb.watch). Nếu Facebook chỉ hiện '
                                             'video sau khi đăng nhập, trang này cũng không thấy được.'),
                                            ('Dán cùng các liên kết khác',
                                             'Nhấn “Thêm liên kết” cho mỗi bài, hoặc dán nhiều liên kết vào một ô. '
                                             'Liên kết Facebook có thể đứng cạnh YouTube hoặc Instagram trong cùng '
                                             'lô.'),
                                            ('Tải một ZIP',
                                             'Nhấn Tải xuống. Video công khai thành MP4, tối đa 720p và khoảng 10 '
                                             'phút. Bài ảnh công khai thành hình khi để Tự động. Trình duyệt lưu '
                                             'một ZIP.')],
                                  'sections': [['Video và ảnh công khai',
                                                'Bài video thành MP4. Khi Facebook tách hình và tiếng, máy chủ '
                                                'ghép chúng thành một tệp. Từ một video mở chỉ lưu một tệp tốt '
                                                'nhất, HD nếu có — không phải cả SD lẫn HD. Bài ảnh thành một tệp '
                                                'mỗi hình. Reels công khai được xử lý như video.',
                                                'Trang không bao giờ đăng nhập Facebook. Bài chỉ cho bạn bè, nhóm '
                                                'kín và nội dung chỉ hiện sau đăng nhập bị bỏ qua. Stories không '
                                                'được hỗ trợ.'],
                                               ['Nhiều liên kết và giới hạn thật',
                                                'Công cụ một liên kết bắt bạn lặp lại từng video. Ở đây danh sách '
                                                'là một việc. Facebook thường từ chối địa chỉ trung tâm dữ liệu. '
                                                'Đó là giới hạn thật, không phải thành công giấu. Lý do hiện trên '
                                                'dòng; đợi rồi chỉ thử lại các liên kết thất bại đôi khi hữu ích. '
                                                'Gửi mật khẩu sẽ không giúp — trang không hỏi và sẽ không dùng.',
                                                'Xem <a href="/facebook-photo-downloader/">ảnh Facebook</a>, <a '
                                                'href="/facebook-to-mp3/">Facebook sang MP3</a>, <a '
                                                'href="/how-to/facebook/">hướng dẫn Facebook hàng loạt</a>.']],
                                  'faq': [('Tôi có cần tài khoản Facebook không?',
                                           'Không. Chỉ những bài mở được mà không đăng nhập mới được lưu.'),
                                          ('Cả SD và HD của một video?',
                                           'Không. Chỉ một tệp tốt nhất được lưu, HD nếu có.'),
                                          ('Nhóm kín hoặc chỉ bạn bè?', 'Không. Trang không đăng nhập.'),
                                          ('YouTube trong cùng ZIP?', 'Có. Dán cả hai và để Tự động hoặc MP4.')]},
        '/twitter-downloader/': {'title': 'Trình tải X (Twitter): bài công khai',
                                 'desc': 'Lưu video thành MP4 hoặc hình thành ảnh từ bài công khai trên X. Dán tối '
                                         'đa 33 liên kết và tải một ZIP.',
                                 'h1': 'Trình tải video X cho <span class="m">bài công khai</span>',
                                 'lead': 'Tải video và hình công khai từ X (trước là Twitter). Dán tối đa 33 liên '
                                         'kết bài và lưu một ZIP.',
                                 'crumb': 'Trình tải X',
                                 'tool': True,
                                 'howto': [('Sao chép liên kết bài',
                                            'Mở bài trên X. Chọn Chia sẻ, rồi Sao chép liên kết. Cả x.com và '
                                            'twitter.com đều dùng được. Bài chỉ chữ không có gì để lưu.'),
                                           ('Dán danh sách',
                                            'Nhấn “Thêm liên kết” cho mỗi bài, hoặc dán nhiều liên kết vào một ô. '
                                            'Để Tự động để giữ cả video và hình trên bài.'),
                                           ('Tải ZIP',
                                            'Nhấn Tải xuống. Video công khai thành MP4 tối đa 720p. Hình thành tệp '
                                            'riêng. Trình duyệt lưu một ZIP.')],
                                 'sections': [['Video và hình',
                                               'Bài video thành MP4. Bài hình, và ảnh đính kèm bài, thành tệp hình '
                                               '— nếu một bài có nhiều ảnh, mỗi ảnh một tệp, theo thứ tự. Âm thanh '
                                               '(MP3) chỉ giữ tiếng video và bỏ hình tĩnh.',
                                               'Trang không vào tài khoản. Hồ sơ được bảo vệ và bài chỉ hiện khi '
                                               'đăng nhập không được lưu. Nếu trình duyệt không mở bài khi chưa có '
                                               'tài khoản, trình tải này cũng không mở được.'],
                                              ['Nhiều bài, một ZIP',
                                               'Dán liên kết các chuỗi hoặc bài bạn cần, không phải cả hồ sơ. '
                                               'Trang này không quét tài khoản. Bài thất bại được liệt kê, các bài '
                                               'khác vẫn xong.',
                                               'Xem <a href="/twitter-photo-downloader/">ảnh X</a>, <a '
                                               'href="/how-to/x/">hướng dẫn X hàng loạt</a>, <a '
                                               'href="/terms/">điều khoản</a>.']],
                                 'faq': [('Cả x.com và twitter.com đều dùng được?',
                                          'Có. Cả hai đều trỏ tới cùng bài công khai và được chấp nhận.'),
                                         ('Nếu bài có nhiều hình?',
                                          'Mỗi hình công khai thành một tệp riêng trong ZIP.'),
                                         ('Từ tài khoản được bảo vệ?', 'Không. Trang không đăng nhập.'),
                                         ('Có trộn Instagram hoặc Reddit?',
                                          'Có. Để Tự động để ảnh vẫn là hình, trong một ZIP.')]},
        '/pinterest-downloader/': {'title': 'Trình tải Pinterest: ghim, ảnh, video',
                                   'desc': 'Tải ghim Pinterest công khai theo lô: ảnh, carousel và video. Dán tối '
                                           'đa 33 liên kết và lưu một ZIP. Không quét bảng.',
                                   'h1': 'Trình tải Pinterest cho <span class="m">nhiều ghim một lúc</span>',
                                   'lead': 'Dán ghim Pinterest công khai — ảnh, carousel hoặc video — tối đa 33, '
                                           'và lưu một ZIP. Liên kết bảng hoặc hồ sơ không tải hết các ghim.',
                                   'crumb': 'Trình tải Pinterest',
                                   'tool': True,
                                   'howto': [('Sao chép liên kết từng ghim',
                                              'Mở ghim công khai và sao chép địa chỉ của ghim, không phải bảng hay '
                                              'hồ sơ.'),
                                             ('Thêm tối đa 33 liên kết',
                                              'Dán vào trình tải. Có thể thêm mạng khác. Để Tự động.'),
                                             ('Tải ZIP',
                                              'Nhấn Tải xuống. Mỗi ghim công khai thành tệp đúng loại: hình, slide '
                                              'hoặc MP4.')],
                                   'sections': [['Ghim, không phải cả bảng',
                                                 'Trang này lưu ghim mở. Tự động giữ ảnh thành hình, video thành '
                                                 'MP4. Âm thanh (MP3) chỉ lấy tiếng của ghim video, 192 kbps. '
                                                 'Bảng, hồ sơ hoặc tìm kiếm không bị quét: hãy sao chép từng ghim '
                                                 'bạn cần, tối đa 33 trên trang miễn phí.',
                                                 'Bạn có thể trộn ghim video với Flickr hoặc YouTube trong một '
                                                 'ZIP. “Công khai” không phải giấy phép đăng lại. Chỉ tải những gì '
                                                 'bạn có quyền lưu.'],
                                                ['Đăng nhập và giới hạn',
                                                 'Trang không vào Pinterest. Nếu Pinterest yêu cầu đăng nhập để '
                                                 'hiện ghim, trang này cũng không mở được. Dòng thất bại vào '
                                                 'failures.txt; phần còn lại tiếp tục.',
                                                 'Xem <a href="/pinterest-video-downloader/">video Pinterest</a>, '
                                                 '<a href="/how-to/pinterest/">hướng dẫn Pinterest hàng '
                                                 'loạt</a>.']],
                                   'faq': [('Cả bảng bằng một liên kết?',
                                            'Không. Thêm liên kết từng ghim mở, tối đa 33 trên trang miễn phí.'),
                                           ('Cả ảnh và video?',
                                            'Có, khi để Tự động. Ảnh vẫn là hình, video là MP4.'),
                                           ('Chỉ lấy tiếng?',
                                            'Có. Chọn Âm thanh (MP3); tiếng được lưu ở 192 kbps.'),
                                           ('Vì sao ghim bị bỏ qua?',
                                            'Ghim có thể riêng tư, đã xóa, hoặc liên kết là của bảng. Đọc dòng đó '
                                            'và failures.txt.')]},
        '/reddit-downloader/': {'title': 'Trình tải Reddit: video, hình, bộ sưu tập',
                                'desc': 'Tải video, hình và slide bộ sưu tập Reddit công khai theo lô. Dán tối đa '
                                        '33 liên kết bài và lưu một ZIP.',
                                'h1': 'Trình tải Reddit cho <span class="m">bài và bộ sưu tập</span>',
                                'lead': 'Lưu video, hình Reddit công khai và từng phần tử bộ sưu tập trong một '
                                        'ZIP, tối đa 33 liên kết, không đăng nhập. Bài chỉ chữ không có tệp.',
                                'crumb': 'Trình tải Reddit',
                                'tool': True,
                                'howto': [('Sao chép từng bài mở',
                                           'Mở bài và sao chép địa chỉ reddit.com (hoặc liên kết ngắn Reddit '
                                           'hiện).'),
                                          ('Dán tối đa 33 liên kết',
                                           'Có thể trộn bộ sưu tập, ảnh đơn, video và mạng khác. Để Tự động.'),
                                          ('Tải ZIP',
                                           'Mỗi hình công khai và mỗi slide bộ sưu tập thành một tệp riêng; video '
                                           'thành MP4.')],
                                'sections': [['Bài có phương tiện, không phải bài chữ',
                                              'Trang này lưu phương tiện của bài Reddit mở. Bộ sưu tập, với Tự '
                                              'động, thành một tệp mỗi phần tử, theo thứ tự. Bài chỉ chữ không có '
                                              'gì để lưu; dòng đó vào failures.txt, phần còn lại hoàn tất.',
                                              'Bạn có thể trộn hình Reddit với Imgur, Flickr hoặc YouTube, tối đa '
                                              '33 trên trang miễn phí. Không cần tài khoản Reddit.'],
                                             ['Trang này không làm gì',
                                              'Trang không đăng nhập Reddit. Trang không đi hết cộng đồng và không '
                                              'lưu bình luận. Nếu bài riêng tư, đã xóa hoặc Reddit yêu cầu đăng '
                                              'nhập, dòng hiện lý do.',
                                              'Xem <a href="/reddit-image-downloader/">hình Reddit</a>, <a '
                                              'href="/how-to/reddit/">hướng dẫn Reddit hàng loạt</a>.']],
                                'faq': [('Tôi có cần tài khoản Reddit không?',
                                         'Không. Chỉ những bài mở được mà không đăng nhập mới được lưu.'),
                                        ('Còn bộ sưu tập?',
                                         'Mỗi hình hoặc video của bộ sưu tập mở thành một tệp riêng, theo thứ tự.'),
                                        ('Nếu bài chỉ có chữ?',
                                         'Không có gì để lưu. Dòng đó vào failures.txt; phần còn lại hoàn tất.'),
                                        ('Có trộn Imgur hoặc YouTube?',
                                         'Có. Để Tự động để mỗi loại tệp được lưu đúng, trong một ZIP.')]},
        '/vimeo-downloader/': {'title': 'Trình tải Vimeo: nhiều video mở một lúc',
                               'desc': 'Tải video Vimeo công khai theo lô. Dán tối đa 33 liên kết và lưu MP4 hoặc '
                                       'MP3 trong một ZIP. Không gồm video có mật khẩu.',
                               'h1': 'Trình tải Vimeo cho <span class="m">danh sách video mở</span>',
                               'lead': 'Dán liên kết Vimeo công khai và lưu MP4, tối đa 720p trên trang miễn phí, '
                                       'trong một ZIP. Video riêng tư hoặc có mật khẩu bị bỏ qua vì trang không '
                                       'đăng nhập.',
                               'crumb': 'Trình tải Vimeo',
                               'tool': True,
                               'howto': [('Sao chép từng liên kết Vimeo mở',
                                          'Mở video công khai và sao chép địa chỉ vimeo.com.'),
                                         ('Dán tối đa 33 liên kết',
                                          'Để định dạng Tự động hoặc Video (MP4). Có thể thêm mạng khác.'),
                                         ('Tải ZIP',
                                          'Nhấn Tải xuống. Mỗi video mở thành MP4, trong giới hạn miễn phí.')],
                               'sections': [['Chỉ video Vimeo mở',
                                             'Trang này lưu video Vimeo công khai. Tự động hoặc MP4 giữ hình. Âm '
                                             'thanh (MP3) trích tiếng ở 192 kbps. Bạn có thể trộn Vimeo với '
                                             'YouTube trong cùng lô, tối đa 33 trên trang miễn phí.',
                                             'Trang không vào Vimeo, nên video riêng tư hoặc có mật khẩu không '
                                             'được lưu.'],
                                            ['Giới hạn và lỗi',
                                             'Video dài hơn gói của bạn (khoảng 10 phút trên trang miễn phí, '
                                             'khoảng 60 với Premium) chỉ bị từ chối trên dòng đó. Nếu Vimeo yêu '
                                             'cầu đăng nhập hoặc mật khẩu, dòng hiện lý do và vào failures.txt; '
                                             'phần còn lại tiếp tục. Hãy lưu ZIP; bản sao trên máy chủ bị xóa '
                                             'khoảng một giờ sau.',
                                             'Xem <a href="/vimeo-to-mp3/">Vimeo sang MP3</a>, <a '
                                             'href="/how-to/vimeo/">hướng dẫn Vimeo hàng loạt</a>.']],
                               'faq': [('Video riêng tư hoặc có mật khẩu?',
                                        'Không. Không có chế độ video riêng tư và cũng không đăng nhập Vimeo.'),
                                       ('Chỉ lấy tiếng?', 'Có. Chọn Âm thanh (MP3), 192 kbps.'),
                                       ('YouTube trong cùng ZIP?', 'Có. Dán cả hai.'),
                                       ('Chất lượng?',
                                        'Tối đa 720p trên trang miễn phí. Premium tối đa 1080p khi nguồn có.')]},
        '/dailymotion-downloader/': {'title': 'Trình tải Dailymotion: video công khai',
                                     'desc': 'Tải video Dailymotion công khai theo lô. Dán tối đa 33 liên kết và '
                                             'lưu một ZIP. Không đăng nhập thường chỉ được 288p.',
                                     'h1': 'Trình tải Dailymotion cho <span class="m">nhiều liên kết mở</span>',
                                     'lead': 'Dán video Dailymotion công khai và lưu trong một ZIP, tối đa 33 liên '
                                             'kết. Không đăng nhập, Dailymotion thường chỉ đưa 288p. Premium không '
                                             'tạo ra nguồn sắc hơn.',
                                     'crumb': 'Trình tải Dailymotion',
                                     'tool': True,
                                     'howto': [('Sao chép từng liên kết mở',
                                                'Mở video Dailymotion công khai và sao chép địa chỉ.'),
                                               ('Dán tối đa 33 liên kết',
                                                'Có thể trộn mạng khác. Để Tự động hoặc MP4.'),
                                               ('Tải ZIP', 'Nhấn Tải xuống. Tệp công khai nhận được sẽ vào ZIP.')],
                                     'sections': [['Chất lượng mà nguồn đưa ra',
                                                   'Không đăng nhập, Dailymotion thường chỉ đưa 288p. Trình tải '
                                                   'này lưu đúng tệp mở đó. Trang miễn phí có thể lên 720p và '
                                                   'Premium lên 1080p, nhưng chỉ khi nguồn có chất lượng đó. '
                                                   'Premium không tạo ra hình sắc hơn.',
                                                   'Âm thanh (MP3) trích tiếng mở ở 192 kbps. Video riêng tư hoặc '
                                                   'cần đăng nhập bị bỏ qua.'],
                                                  ['Danh sách hàng loạt, một ZIP',
                                                   'Bạn có thể trộn Dailymotion với YouTube hoặc Vimeo, tối đa 33 '
                                                   'trên trang miễn phí. Dòng thất bại hiện lý do; phần còn lại '
                                                   'hoàn tất.',
                                                   'Xem <a href="/how-to/dailymotion/">hướng dẫn Dailymotion hàng '
                                                   'loạt</a>, <a href="/mp3-downloader/">trình tải MP3</a>.']],
                                     'faq': [('Vì sao tôi không nhận 1080p?',
                                              'Không đăng nhập, Dailymotion thường chỉ có 288p. Premium không tạo '
                                              'chất lượng tốt hơn nguồn đó.'),
                                             ('Đăng nhập có được chất lượng cao hơn?',
                                              'Trang này không đăng nhập Dailymotion, nên bạn nhận đúng tệp công '
                                              'khai.'),
                                             ('Mạng khác?', 'Có. Một danh sách, một ZIP.'),
                                             ('Chỉ lấy tiếng?', 'Chọn Âm thanh (MP3), 192 kbps.')]},
        '/imgur-downloader/': {'title': 'Trình tải Imgur: hình và album',
                               'desc': 'Tải hình, album và video Imgur công khai theo lô. Dán tối đa 33 liên kết. '
                                       'Mỗi hình trong album mở thành một tệp.',
                               'h1': 'Trình tải Imgur cho <span class="m">hình và album</span>',
                               'lead': 'Lưu hình, video và album Imgur công khai. Mỗi hình công khai trong album '
                                       'mở thành một tệp riêng. Tối đa 33 liên kết, một ZIP.',
                               'crumb': 'Trình tải Imgur',
                               'tool': True,
                               'howto': [('Sao chép từng liên kết Imgur mở',
                                          'Sao chép địa chỉ công khai của hình, video hoặc album.'),
                                         ('Dán tối đa 33 liên kết',
                                          'Album và tệp đơn, cùng mạng khác, có thể chung một danh sách. Để Tự '
                                          'động.'),
                                         ('Tải ZIP',
                                          'Nhấn Tải xuống. Mỗi phần tử của album mở thành một tệp riêng, theo thứ '
                                          'tự.')],
                               'sections': [['Ngoại lệ album: mỗi hình một tệp',
                                             'Với hầu hết trang, liên kết hồ sơ hoặc bảng không duyệt cả bộ sưu '
                                             'tập. Album Imgur là ngoại lệ: một liên kết album công khai tạo một '
                                             'tệp cho mỗi hình hoặc video mở, theo thứ tự. Hình hoặc video đơn '
                                             'thành một tệp.',
                                             'Bạn có thể trộn Imgur với Reddit hoặc Flickr, tối đa 33 trên trang '
                                             'miễn phí. Trang không đăng nhập Imgur, nên mục ẩn hoặc đã xóa bị bỏ '
                                             'qua.'],
                                            ['Giới hạn',
                                             'Âm thanh (MP3) bỏ qua hình tĩnh. Hãy để Tự động cho album hoặc ảnh. '
                                             'ZIP được tạo trong trình duyệt; bản sao trên máy chủ bị xóa khoảng '
                                             'một giờ sau.',
                                             'Xem <a href="/how-to/imgur/">hướng dẫn Imgur hàng loạt</a>, <a '
                                             'href="/reddit-image-downloader/">hình Reddit</a>.']],
                               'faq': [('Một liên kết album có lấy hết hình không?',
                                        'Có, nếu album mở được mà không đăng nhập. Mỗi hình hoặc video công khai '
                                        'thành một tệp riêng.'),
                                       ('Album ẩn?', 'Không. Trang không đăng nhập.'),
                                       ('Có trộn Reddit?', 'Có. Để Tự động, một ZIP.'),
                                       ('Chế độ MP3?', 'Hình tĩnh bị bỏ qua. Dùng Tự động cho ảnh hoặc album.')]},
        '/flickr-downloader/': {'title': 'Trình tải Flickr: ảnh công khai',
                                'desc': 'Tải ảnh Flickr công khai theo lô. Dán tối đa 33 liên kết và lưu hình '
                                        'trong một ZIP. Không quét photostream hay album.',
                                'h1': 'Trình tải Flickr cho <span class="m">ảnh mở</span>',
                                'lead': 'Dán ảnh Flickr công khai và lưu chúng thành hình trong một ZIP, tối đa 33 '
                                        'liên kết. Một liên kết photostream hoặc hồ sơ không lấy hết ảnh.',
                                'crumb': 'Trình tải Flickr',
                                'tool': True,
                                'howto': [('Sao chép liên kết từng ảnh mở',
                                           'Mở ảnh và sao chép địa chỉ flickr.com, không phải bộ hay hồ sơ.'),
                                          ('Thêm tối đa 33 liên kết', 'Có thể trộn mạng khác. Để Tự động.'),
                                          ('Tải ZIP', 'Nhấn Tải xuống. Mỗi ảnh công khai thành một tệp hình.')],
                                'sections': [['Ảnh lẻ, không phải cả luồng',
                                              'Trang này lưu ảnh Flickr mở. Tự động giữ hình. Photostream, album '
                                              'hoặc hồ sơ không bị quét: hãy sao chép từng ảnh bạn cần, tối đa 33 '
                                              'trên trang miễn phí.',
                                              'Âm thanh (MP3) bỏ qua hình tĩnh, nên đừng chọn MP3 cho danh sách '
                                              'ảnh. Bạn có thể trộn Flickr với Imgur hoặc Instagram.'],
                                             ['Quyền và giới hạn',
                                              'Trang không đăng nhập Flickr. Ảnh riêng tư, chỉ bạn bè hoặc chỉ gia '
                                              'đình bị bỏ qua. “Công khai” không có nghĩa giấy phép cho mọi cách '
                                              'dùng. Chỉ lưu những gì bạn có quyền.',
                                              'Xem <a href="/how-to/flickr/">hướng dẫn Flickr hàng loạt</a>, <a '
                                              'href="/imgur-downloader/">Imgur</a>.']],
                                'faq': [('Cả photostream bằng một liên kết?',
                                         'Không. Thêm liên kết từng ảnh mở, tối đa 33 trên trang miễn phí.'),
                                        ('Tôi có cần tài khoản Flickr không?',
                                         'Không. Chỉ những ảnh mở được mà không đăng nhập mới được lưu.'),
                                        ('Chế độ MP3?', 'Hình tĩnh bị bỏ qua. Để Tự động cho ảnh.'),
                                        ('Có trộn Instagram?', 'Có. Tự động, một ZIP.')]},
        '/wikimedia-downloader/': {'title': 'Trình tải Wikimedia: tệp hiện tại',
                                   'desc': 'Tải tệp công khai hiện tại từ Wikimedia Commons và Wikipedia theo lô. '
                                           'Tối đa 33 liên kết. Không gồm bản cũ hay danh mục.',
                                   'h1': 'Trình tải Wikimedia cho <span class="m">các tệp hiện tại</span>',
                                   'lead': 'Dán tệp công khai hiện tại từ Wikimedia Commons hoặc Wikipedia và lưu '
                                           'trong một ZIP, tối đa 33 liên kết. Trang không lấy bản cũ, bài viết '
                                           'hay cả danh mục.',
                                   'crumb': 'Trình tải Wikimedia',
                                   'tool': True,
                                   'howto': [('Sao chép liên kết trang tệp',
                                              'Mở trang tệp hiện tại trên Commons hoặc Wikipedia và sao chép địa '
                                              'chỉ, không phải danh mục hay bài viết.'),
                                             ('Dán tối đa 33 liên kết', 'Có thể trộn mạng khác. Để Tự động.'),
                                             ('Tải ZIP', 'Nhấn Tải xuống. Tệp hiện tại của mỗi liên kết vào ZIP.')],
                                   'sections': [['Tệp hiện tại, không phải lịch sử',
                                                 'Trang này lưu đúng tệp công khai hiện tại mà trang tệp hiện khi '
                                                 'chưa đăng nhập. Trang không lấy bản sửa cũ, và liên kết bài viết '
                                                 'hoặc danh mục không duyệt bộ sưu tập. Hãy dán liên kết từng tệp '
                                                 'bạn cần, tối đa 33 trên trang miễn phí.',
                                                 'Hình thành ảnh; khi có video, Tự động có thể giữ nó thành tệp '
                                                 'video.'],
                                                ['Giấy phép và giới hạn',
                                                 'Nhiều tệp Commons dùng giấy phép tự do, nhưng hãy đọc ghi công '
                                                 'và điều kiện kèm theo. Trang này không làm thay bạn phần giấy '
                                                 'phép. ZIP được tạo trong trình duyệt.',
                                                 'Xem <a href="/how-to/wikimedia/">hướng dẫn Wikimedia hàng '
                                                 'loạt</a>, <a href="/supported-sites/">các trang được hỗ '
                                                 'trợ</a>.']],
                                   'faq': [('Liên kết danh mục có lấy hết tệp không?',
                                            'Không. Thêm liên kết trang của từng tệp bạn cần.'),
                                           ('Bản cũ?',
                                            'Không. Chỉ tệp hiện tại được lưu, không phải các bản sửa cũ.'),
                                           ('Liên kết bài viết?',
                                            'Bài viết không bị quét. Hãy dùng liên kết trang tệp.'),
                                           ('Mạng khác?', 'Có. Tự động, một ZIP.')]}},
 'ar': {'/instagram-downloader/': {'title': 'منزّل Instagram: فيديو وصور وReels',
                                   'desc': 'نزّل فيديوهات وReels وصور وcarousel عامة من Instagram. الصق حتى 33 '
                                           'رابطًا واحفظ ZIP. بلا تسجيل دخول وبلا تثبيت.',
                                   'h1': 'منزّل Instagram لـ<span class="m">عدة روابط دفعة واحدة</span>',
                                   'lead': 'نزّل فيديوهات وReels وصور وشرائح carousel من Instagram. الصق حتى 33 '
                                           'رابطًا عامًا واحفظ ملف ZIP.',
                                   'crumb': 'منزّل Instagram',
                                   'tool': True,
                                   'howto': [('انسخ الرابط',
                                              'افتح Instagram. على Reel أو منشور اضغط أيقونة الطائرة أو النقاط '
                                              'الثلاث ثم انسخ الرابط. يعمل عنوان instagram.com الكامل والرابط '
                                              'المختصر.'),
                                             ('الصق الروابط',
                                              'اضغط «إضافة رابط» لكل منشور، أو الصق عدة روابط في حقل واحد. يتوقف '
                                              'العداد عند 33. اترك «تلقائي» إذا خلطت Reels وصورًا.'),
                                             ('نزّل',
                                              'اضغط تنزيل. يصبح Reel أو الفيديو العام ملف MP4 حتى 720p في الصفحة '
                                              'المجانية. تصبح الصورة صورة، وكل شريحة carousel ملفًا. ثم احفظ '
                                              'ZIP.')],
                                   'sections': [['فيديو وصور وReels وcarousel',
                                                 'يُحفظ منشور الفيديو العام كملف MP4. كثيرًا ما يفصل Instagram '
                                                 'الصورة عن الصوت؛ حينها يدمجهما الخادم في ملف واحد قبل إنشاء ZIP. '
                                                 'تُرفض الفيديوهات الأطول من نحو 10 دقائق في الصفحة المجانية. إن '
                                                 'أردت الصوت فقط فاختر صوت (MP3).',
                                                 'يُحفظ منشور الصور العام كصورة بالحجم الذي يظهر لمن لم يسجّل '
                                                 'الدخول. اترك «تلقائي». يتجاوز MP3 الصور لأن مهمة MP3 صوت فقط. '
                                                 'Reels فيديوهات عمودية قصيرة وتُحفظ كملف MP4 بالشكل نفسه حتى '
                                                 '720p. Stories وHighlights غير مدعومة لأن الموقع لا يسجّل الدخول '
                                                 'إلى Instagram.'],
                                                ['عدة روابط، ملف ZIP واحد',
                                                 'أداة Instagram برابط واحد تجبرك على تكرار الخطوة لكل عنوان. هنا '
                                                 'القائمة مهمة واحدة. يمكنك خلط Reels مع YouTube أو TikTok في '
                                                 'الدفعة نفسها، حتى 33 في الصفحة المجانية. المنشور الخاص أو '
                                                 'المحذوف أو الذي يتطلب تسجيل الدخول يظهر السبب في الصف ويدخل '
                                                 'failures.txt؛ وتكتمل البقية.',
                                                 'يُنشأ ZIP في المتصفح. تُحذف الملفات التي يحتفظ بها الخادم بعد '
                                                 'نحو ساعة من الجاهزية. احفظ فقط ما يحق لك. انظر <a '
                                                 'href="/instagram-reels-downloader/">Reels</a> و<a '
                                                 'href="/instagram-photo-downloader/">الصور</a> و<a '
                                                 'href="/how-to/instagram/">دليل Instagram الجماعي</a>.']],
                                   'faq': [('هل أحتاج حساب Instagram؟',
                                            'لا. تُحفظ فقط المنشورات التي تُفتح بلا تسجيل دخول.'),
                                           ('ماذا عن Stories أو Highlights؟',
                                            'لا. الموقع لا يسجّل الدخول لذلك تُتخطى.'),
                                           ('كيف يُحفظ الـ carousel؟',
                                            'مع «تلقائي» تصبح كل شريحة عامة ملفًا، بالترتيب: الصور صورًا والفيديو '
                                            'MP4.'),
                                           ('هل يمكن خلط شبكات أخرى؟',
                                            'نعم. اترك «تلقائي» لتبقى الصور صورًا والفيديو MP4 في ZIP واحد.')]},
        '/tiktok-downloader/': {'title': 'منزّل TikTok: فيديو غالبًا بلا شعار',
                                'desc': 'نزّل فيديوهات TikTok عامة. ملف المشغّل غالبًا MP4 بلا علامة مائية. الصق '
                                        'حتى 33 رابطًا أو عرض شرائح واحفظ ZIP.',
                                'h1': 'منزّل فيديو TikTok لـ<span class="m">عدة روابط دفعة واحدة</span>',
                                'lead': 'عندما يوفّر TikTok ملف المشغّل ذلك، غالبًا ما يأتي الفيديو بلا علامة '
                                        'مائية. الصق حتى 33 رابطًا واحفظ ZIP من MP4 أو MP3 أو صور العرض.',
                                'crumb': 'منزّل TikTok',
                                'tool': True,
                                'howto': [('اعثر على الفيديو وانسخ الرابط',
                                           'افتح TikTok وشغّل الفيديو الصحيح، ثم مشاركة ثم انسخ الرابط. تعمل '
                                           'الروابط المختصرة مثل vm.tiktok.com والروابط الكاملة.'),
                                          ('الصق الروابط',
                                           'اضغط «إضافة رابط» لكل فيديو، أو الصق عدة روابط في حقل واحد، حتى 33. لا '
                                           'حاجة لكتابة اسم مستخدم أو ربط حساب.'),
                                          ('احفظ الملف',
                                           'اضغط تنزيل. يصبح الفيديو MP4 حتى 720p في الصفحة المجانية. للصوت فقط '
                                           'اختر MP3. تُحفظ عروض الصور كصور مع «تلقائي». ثم نزّل ZIP.')],
                                'sections': [['بلا علامة مائية عندما يكون ملف المشغّل نظيفًا',
                                              'في تطبيق TikTok قد يظهر شعار. ملف المشغّل غالبًا MP4 نظيف. تطلب هذه '
                                              'الأداة ذلك الملف تحديدًا. لا ترسم فوق الشعار ولا تشغّل مزيلًا '
                                              'منفصلًا. إذا أعاد TikTok النسخة ذات الشعار فقط، فذلك الملف الذي '
                                              'تحصل عليه. لا يوجد مفتاح للشعار مقابل النسخة النظيفة.',
                                              'يبقي فيديو (MP4) الصورة والصوت في ملف واحد. يبقي صوت (MP3) الصوت '
                                              'فقط، 192 kbps. الحدود المجانية: نحو 10 دقائق وفيديو 720p. هذا ليس '
                                              'وعدًا بجودة HD بلا حد.'],
                                             ['عروض الصور وعدة روابط',
                                              'بعض منشورات TikTok العامة سلسلة صور لا فيديو. مع «تلقائي» تصبح كل '
                                              'شريحة صورة منفصلة. يتجاوز MP3 الصور الثابتة، لذا اترك «تلقائي» '
                                              'للعروض. Stories غير مدعومة.',
                                              'أداة TikTok وحدها تجبرك على التكرار لكل عنوان. هنا القائمة ZIP '
                                              'واحد، ويمكنك خلط YouTube أو Instagram. انظر <a '
                                              'href="/tiktok-photo-downloader/">صور TikTok</a> و<a '
                                              'href="/tiktok-to-mp3/">TikTok إلى MP3</a> و<a '
                                              'href="/how-to/tiktok/">دليل TikTok الجماعي</a>.']],
                                'faq': [('هل تُزال العلامة المائية دائمًا؟',
                                         'لا. تطلب الصفحة ملف المشغّل، وهو غالبًا نظيف. إذا قدّم TikTok ملفًا '
                                         'بشعار فقط، تحفظ الصفحة ذلك الملف.'),
                                        ('هل يعمل الرابط المختصر vm.tiktok.com؟',
                                         'نعم. يُقبل الرابط المختصر والكامل.'),
                                        ('ماذا عن عرض الصور؟',
                                         'مع «تلقائي» تصبح كل شريحة عامة ملفًا منفصلًا. وضع MP3 يتجاوز الصور.'),
                                        ('هل يمكن خلط مواقع أخرى؟',
                                         'نعم. هذه ليست صفحة لـ TikTok فقط؛ يمكن أن تشترك اثنتا عشرة شبكة في دفعة '
                                         'واحدة.')]},
        '/youtube-downloader/': {'title': 'منزّل YouTube: عدة فيديوهات إلى MP4',
                                 'desc': 'نزّل عدة روابط YouTube دفعة واحدة. احفظ MP4 حتى 720p أو MP3 في ZIP واحد. '
                                         'بلا إضافة. نحو 10 دقائق لكل فيديو في الصفحة المجانية.',
                                 'h1': 'منزّل فيديو YouTube لـ<span class="m">القائمة كلها دفعة واحدة</span>',
                                 'lead': 'نزّل فيديوهات YouTube بصيغة MP4 أو MP3. الصق حتى 33 رابطًا، بما فيها '
                                         'Shorts، واحفظ ملف ZIP.',
                                 'crumb': 'منزّل YouTube',
                                 'tool': True,
                                 'howto': [('انسخ عنوان الفيديو',
                                            'افتح الفيديو على YouTube. اختر مشاركة ثم انسخ الرابط. youtu.be '
                                            'وyoutube.com/watch وyoutube.com/shorts نوع الرابط نفسه هنا.'),
                                           ('الصق القائمة',
                                            'اضغط «إضافة رابط» لكل فيديو، أو الصق عدة روابط في حقل واحد، حتى 33. '
                                            'الرابط إلى فيديو داخل قائمة تشغيل يحفظ ذلك الفيديو فقط، ولا يمرّ على '
                                            'بقية القائمة.'),
                                           ('اختر MP4 أو MP3 ثم نزّل',
                                            'اترك «تلقائي» أو اختر فيديو (MP4) أو صوت (MP3). اضغط تنزيل. عندما '
                                            'تكتمل الصفوف احفظ ZIP. لا تحتاج إضافة متصفح.')],
                                 'sections': [['من YouTube إلى MP4 وMP3',
                                               'كثيرًا ما يفصل YouTube الصورة عن الصوت في بثّين. تدمجهما هذه '
                                               'الأداة في ملف MP4 واحد لتشغيله في مشغّل عادي. في الصفحة المجانية '
                                               'تتوقف الصورة عند 720p. يمكنك اختيار 480p أو 360p لملف أصغر. تُرفض '
                                               'الفيديوهات الأطول من نحو 10 دقائق هنا.',
                                               'للصوت فقط اختر صوت (MP3). يستخرج الخادم الصوت بمعدل 192 kbps '
                                               'ويحتوي ZIP على ملفات MP3. هذا ليس متجر موسيقى، ووسوم الفنان محدودة '
                                               'بما يعرفه المستخرج أصلًا.'],
                                              ['Shorts وقوائم التشغيل والحدود',
                                               'تبقى Shorts عمودية. الصقها مع الفيديوهات العادية في القائمة نفسها. '
                                               'تُتخطى الفيديوهات مقيدة العمر التي تحتاج تسجيل دخول Google — '
                                               'الموقع لا يدخل YouTube أبدًا.',
                                               'منزّل YouTube المعتاد يحفظ فيديو واحدًا ثم تعود للتالي. هنا '
                                               'القائمة مهمة واحدة. يمكن أن يشترك TikTok أو Instagram في ZIP. انظر '
                                               '<a href="/youtube-shorts-downloader/">Shorts</a> و<a '
                                               'href="/youtube-to-mp3/">YouTube إلى MP3</a> و<a '
                                               'href="/how-to/youtube/">دليل YouTube الجماعي</a>.']],
                                 'faq': [('هل يحمّل رابط قائمة التشغيل كل الفيديوهات؟',
                                          'لا. إذا كان الرابط فيديوًا داخل قائمة تشغيل يُحفظ ذلك الفيديو فقط. انسخ '
                                          'كل فيديو تحتاجه، حتى 33 في الصفحة المجانية.'),
                                         ('ما الجودة المجانية؟',
                                          'فيديو حتى 720p (الضلع الأقصر 720 مع Shorts؛ للـ Short العمودي '
                                          '720×1280). Premium حتى 1080p.'),
                                         ('فيديوهات مقيدة العمر؟',
                                          'تُتخطى الفيديوهات التي تتطلب تسجيل دخول Google. الموقع لا يسجّل '
                                          'الدخول.'),
                                         ('هل يمكن خلط شبكات أخرى؟', 'نعم. قائمة واحدة وملف ZIP واحد.')]},
        '/facebook-downloader/': {'title': 'منزّل Facebook: فيديوهات عامة',
                                  'desc': 'نزّل فيديوهات ومنشورات صور Facebook العامة. الصق حتى 33 رابطًا واحفظ '
                                          'ZIP. بلا برامج وبلا تسجيل دخول إلى Facebook.',
                                  'h1': 'منزّل فيديو Facebook لـ<span class="m">المنشورات العامة</span>',
                                  'lead': 'نزّل فيديوهات Facebook العامة كملف MP4 ومنشورات الصور العامة كصور. الصق '
                                          'حتى 33 رابطًا واحفظ ملف ZIP.',
                                  'crumb': 'منزّل Facebook',
                                  'tool': True,
                                  'howto': [('انسخ رابط الفيديو',
                                             'افتح فيديوًا أو منشورًا عامًا على Facebook. اختر مشاركة ثم انسخ '
                                             'الرابط (facebook.com أو fb.watch). إذا ظهر الفيديو فقط بعد تسجيل '
                                             'الدخول، فهذه الصفحة لن تراه أيضًا.'),
                                            ('الصقه مع الروابط الأخرى',
                                             'اضغط «إضافة رابط» لكل منشور، أو الصق عدة روابط في حقل واحد. يمكن أن '
                                             'تقف روابط Facebook بجانب YouTube أو Instagram في الدفعة نفسها.'),
                                            ('نزّل ZIP واحدًا',
                                             'اضغط تنزيل. يصبح الفيديو العام MP4 حتى 720p ونحو 10 دقائق. تصبح '
                                             'منشورات الصور صورًا مع «تلقائي». يحفظ المتصفح ZIP.')],
                                  'sections': [['فيديوهات وصور عامة',
                                                'تصبح منشورات الفيديو MP4. عندما يفصل Facebook الصورة عن الصوت '
                                                'يدمجهما الخادم في ملف واحد. من فيديو مفتوح يُحفظ ملف واحد أفضل، '
                                                'بدقة HD إن وُجدت — لا النسختان معًا. تصبح منشورات الصور ملفًا لكل '
                                                'صورة. تُعامل Reels العامة كفيديو.',
                                                'الموقع لا يسجّل الدخول إلى Facebook أبدًا. تُتخطى منشورات '
                                                'الأصدقاء فقط والمجموعات المغلقة وما يظهر بعد تسجيل الدخول. '
                                                'Stories غير مدعومة.'],
                                               ['عدة روابط وحدود حقيقية',
                                                'أدوات الرابط الواحد تجبرك على التكرار لكل فيديو. هنا القائمة مهمة '
                                                'واحدة. كثيرًا ما يرفض Facebook عناوين مراكز البيانات. هذا حد '
                                                'حقيقي لا نجاح مخفي. يظهر السبب في الصف؛ الانتظار ثم إعادة الروابط '
                                                'الفاشلة فقط قد يساعد أحيانًا. إرسال كلمة المرور لن يفيد — الموقع '
                                                'لا يطلبها ولن يستخدمها.',
                                                'انظر <a href="/facebook-photo-downloader/">صور Facebook</a> و<a '
                                                'href="/facebook-to-mp3/">Facebook إلى MP3</a> و<a '
                                                'href="/how-to/facebook/">دليل Facebook الجماعي</a>.']],
                                  'faq': [('هل أحتاج حساب Facebook؟',
                                           'لا. تُحفظ فقط المنشورات التي تُفتح بلا تسجيل دخول.'),
                                          ('نسختا SD وHD لفيديو واحد؟',
                                           'لا. يُحفظ ملف واحد أفضل، بدقة HD إن وُجدت.'),
                                          ('مجموعة مغلقة أو للأصدقاء فقط؟', 'لا. الموقع لا يسجّل الدخول.'),
                                          ('YouTube في ZIP نفسه؟', 'نعم. الصق الاثنين واترك «تلقائي» أو MP4.')]},
        '/twitter-downloader/': {'title': 'منزّل X (Twitter): منشورات عامة',
                                 'desc': 'احفظ الفيديو كملف MP4 أو الصور كصور من منشورات X العامة. الصق حتى 33 '
                                         'رابطًا ونزّل ZIP.',
                                 'h1': 'منزّل فيديو X لـ<span class="m">المنشورات العامة</span>',
                                 'lead': 'نزّل فيديوهات وصورًا عامة من X (تويتر سابقًا). الصق حتى 33 رابط منشور '
                                         'واحفظ ملف ZIP.',
                                 'crumb': 'منزّل X',
                                 'tool': True,
                                 'howto': [('انسخ رابط المنشور',
                                            'افتح المنشور على X. اختر مشاركة ثم انسخ الرابط. يعمل x.com '
                                            'وtwitter.com. المنشور النصي وحده لا شيء فيه يُحفظ.'),
                                           ('الصق القائمة',
                                            'اضغط «إضافة رابط» لكل منشور، أو الصق عدة روابط في حقل واحد. اترك '
                                            '«تلقائي» للإبقاء على الفيديو والصور معًا.'),
                                           ('نزّل ZIP',
                                            'اضغط تنزيل. يصبح الفيديو العام MP4 حتى 720p. تصبح الصور ملفات منفصلة. '
                                            'يحفظ المتصفح ZIP.')],
                                 'sections': [['فيديو وصور',
                                               'تصبح منشورات الفيديو MP4. منشورات الصور والصور المرفقة تصبح ملفات '
                                               'صور — إن احتوى المنشور عدة صور فكل صورة ملف، بالترتيب. يبقي صوت '
                                               '(MP3) صوت الفيديو فقط ويتجاوز الصور الثابتة.',
                                               'الموقع لا يدخل الحساب. لا تُحفظ الملفات الشخصية المحمية والمنشورات '
                                               'التي تظهر فقط بعد تسجيل الدخول. إذا لم يفتح المتصفح المنشور بلا '
                                               'حساب، فلن تفتحه هذه الأداة أيضًا.'],
                                              ['عدة منشورات، ZIP واحد',
                                               'الصق روابط السلاسل أو المنشورات التي تحتاجها، لا الملف الشخصي كله. '
                                               'هذه الصفحة لا تزحف إلى الحساب. يُدرج المنشور الفاشل وتكتمل البقية.',
                                               'انظر <a href="/twitter-photo-downloader/">صور X</a> و<a '
                                               'href="/how-to/x/">دليل X الجماعي</a> و<a '
                                               'href="/terms/">الشروط</a>.']],
                                 'faq': [('هل يعمل x.com وtwitter.com؟',
                                          'نعم. كلاهما يشير إلى المنشور العام نفسه ويُقبلان.'),
                                         ('إن احتوى المنشور عدة صور؟', 'تصبح كل صورة عامة ملفًا منفصلًا في ZIP.'),
                                         ('من حساب محمي؟', 'لا. الموقع لا يسجّل الدخول.'),
                                         ('هل يمكن خلط Instagram أو Reddit؟',
                                          'نعم. اترك «تلقائي» لتبقى الصور صورًا في ZIP واحد.')]},
        '/pinterest-downloader/': {'title': 'منزّل Pinterest: دبابيس وصور وفيديو',
                                   'desc': 'نزّل دبابيس Pinterest العامة دفعة: صور وcarousel وفيديو. الصق حتى 33 '
                                           'رابطًا واحفظ ZIP. لا زحف إلى اللوحات.',
                                   'h1': 'منزّل Pinterest لـ<span class="m">عدة دبابيس دفعة واحدة</span>',
                                   'lead': 'الصق دبابيس Pinterest العامة — صور أو carousel أو فيديو — حتى 33، '
                                           'واحفظ ZIP. رابط اللوحة أو الملف الشخصي لا يجلب كل الدبابيس.',
                                   'crumb': 'منزّل Pinterest',
                                   'tool': True,
                                   'howto': [('انسخ رابط كل دبوس',
                                              'افتح الدبوس العام وانسخ عنوانه، لا عنوان اللوحة أو الملف الشخصي.'),
                                             ('أضف حتى 33 رابطًا',
                                              'الصقها في الأداة. يمكن إضافة شبكات أخرى. اترك «تلقائي».'),
                                             ('نزّل ZIP',
                                              'اضغط تنزيل. يصبح كل دبوس عام الملف المناسب: صورة أو شريحة أو MP4.')],
                                   'sections': [['دبابيس، لا اللوحة كلها',
                                                 'تحفظ هذه الصفحة الدبابيس المفتوحة. يبقي «تلقائي» الصور صورًا '
                                                 'والفيديو MP4. صوت (MP3) يأخذ صوت دبوس الفيديو فقط، 192 kbps. لا '
                                                 'زحف إلى اللوحات أو الملفات الشخصية أو البحث: انسخ كل دبوس '
                                                 'تحتاجه، حتى 33 في الصفحة المجانية.',
                                                 'يمكنك خلط دبابيس الفيديو مع Flickr أو YouTube في ZIP واحد. «عام» '
                                                 'ليس إذن إعادة نشر. نزّل فقط ما يحق لك حفظه.'],
                                                ['تسجيل الدخول والحدود',
                                                 'الموقع لا يدخل Pinterest. إذا طلب Pinterest تسجيل الدخول لإظهار '
                                                 'الدبوس، فلن تفتحه هذه الصفحة أيضًا. يدخل الصف الفاشل '
                                                 'failures.txt؛ وتستمر البقية.',
                                                 'انظر <a href="/pinterest-video-downloader/">فيديو Pinterest</a> '
                                                 'و<a href="/how-to/pinterest/">دليل Pinterest الجماعي</a>.']],
                                   'faq': [('اللوحة كلها برابط واحد؟',
                                            'لا. أضف رابط كل دبوس مفتوح، حتى 33 في الصفحة المجانية.'),
                                           ('صور وفيديو معًا؟', 'نعم مع «تلقائي». تبقى الصور صورًا والفيديو MP4.'),
                                           ('الصوت فقط؟', 'نعم. اختر صوت (MP3)؛ يُحفظ الصوت بمعدل 192 kbps.'),
                                           ('لماذا تُخطّي دبوس؟',
                                            'قد يكون خاصًا أو محذوفًا، أو كان الرابط للوحة. اقرأ ذلك الصف '
                                            'وfailures.txt.')]},
        '/reddit-downloader/': {'title': 'منزّل Reddit: فيديو وصور ومعارض',
                                'desc': 'نزّل فيديوهات وصور وشرائح معارض Reddit العامة دفعة. الصق حتى 33 رابط '
                                        'منشور واحفظ ZIP.',
                                'h1': 'منزّل Reddit لـ<span class="m">المنشورات والمعارض</span>',
                                'lead': 'احفظ فيديوهات وصور Reddit العامة وكل عنصر في المعرض في ZIP واحد، حتى 33 '
                                        'رابطًا، بلا تسجيل دخول. المنشور النصي لا ملف فيه.',
                                'crumb': 'منزّل Reddit',
                                'tool': True,
                                'howto': [('انسخ كل منشور مفتوح',
                                           'افتح المنشور وانسخ عنوان reddit.com (أو الرابط المختصر الذي يظهره '
                                           'Reddit).'),
                                          ('الصق حتى 33 رابطًا',
                                           'يمكن خلط المعارض والصور المفردة والفيديو وشبكات أخرى. اترك «تلقائي».'),
                                          ('نزّل ZIP',
                                           'تصبح كل صورة عامة وكل شريحة معرض ملفًا منفصلًا؛ والفيديو MP4.')],
                                'sections': [['منشورات الوسائط لا النصوص',
                                              'تحفظ هذه الصفحة وسائط منشورات Reddit المفتوحة. يصبح المعرض، مع '
                                              '«تلقائي»، ملفًا لكل عنصر بالترتيب. المنشور النصي وحده لا شيء فيه '
                                              'يُحفظ؛ يدخل ذلك الصف failures.txt وتكتمل البقية.',
                                              'يمكنك خلط صور Reddit مع Imgur أو Flickr أو YouTube، حتى 33 في '
                                              'الصفحة المجانية. لا يلزم حساب Reddit.'],
                                             ['ما لا تفعله هذه الصفحة',
                                              'الموقع لا يسجّل الدخول إلى Reddit. لا يمرّ على المجتمع كله ولا يحفظ '
                                              'التعليقات. إذا كان المنشور خاصًا أو محذوفًا أو طلب Reddit تسجيل '
                                              'الدخول، يظهر السبب في الصف.',
                                              'انظر <a href="/reddit-image-downloader/">صور Reddit</a> و<a '
                                              'href="/how-to/reddit/">دليل Reddit الجماعي</a>.']],
                                'faq': [('هل أحتاج حساب Reddit؟',
                                         'لا. تُحفظ فقط المنشورات التي تُفتح بلا تسجيل دخول.'),
                                        ('ماذا عن المعرض؟',
                                         'تصبح كل صورة أو فيديو في المعرض المفتوح ملفًا منفصلًا، بالترتيب.'),
                                        ('إن كان المنشور نصًا فقط؟',
                                         'لا شيء يُحفظ. يدخل ذلك الصف failures.txt؛ وتكتمل البقية.'),
                                        ('هل يمكن خلط Imgur أو YouTube؟',
                                         'نعم. اترك «تلقائي» ليُحفظ كل نوع ملف بشكل صحيح في ZIP واحد.')]},
        '/vimeo-downloader/': {'title': 'منزّل Vimeo: عدة فيديوهات مفتوحة دفعة',
                               'desc': 'نزّل فيديوهات Vimeo العامة دفعة. الصق حتى 33 رابطًا واحفظ MP4 أو MP3 في '
                                       'ZIP. لا يشمل فيديوهات بكلمة مرور.',
                               'h1': 'منزّل Vimeo لـ<span class="m">قائمة الفيديوهات المفتوحة</span>',
                               'lead': 'الصق روابط Vimeo العامة واحفظ MP4 حتى 720p في الصفحة المجانية في ZIP. '
                                       'تُتخطى الفيديوهات الخاصة أو المحمية بكلمة مرور لأن الموقع لا يسجّل الدخول.',
                               'crumb': 'منزّل Vimeo',
                               'tool': True,
                               'howto': [('انسخ كل رابط Vimeo مفتوح', 'افتح الفيديو العام وانسخ عنوان vimeo.com.'),
                                         ('الصق حتى 33 رابطًا',
                                          'اترك التنسيق «تلقائي» أو فيديو (MP4). يمكن إضافة شبكات أخرى.'),
                                         ('نزّل ZIP', 'اضغط تنزيل. يصبح كل فيديو مفتوح MP4 ضمن الحدود المجانية.')],
                               'sections': [['فيديوهات Vimeo المفتوحة فقط',
                                             'تحفظ هذه الصفحة فيديوهات Vimeo العامة. يبقي «تلقائي» أو MP4 الصورة. '
                                             'يستخرج صوت (MP3) الصوت بمعدل 192 kbps. يمكنك خلط Vimeo مع YouTube في '
                                             'الدفعة نفسها، حتى 33 في الصفحة المجانية.',
                                             'الموقع لا يدخل Vimeo، لذلك لا تُحفظ الفيديوهات الخاصة أو المحمية '
                                             'بكلمة مرور.'],
                                            ['الحدود والأخطاء',
                                             'الفيديو الأطول من خطتك (نحو 10 دقائق في الصفحة المجانية، ونحو 60 مع '
                                             'Premium) يُرفض في ذلك الصف فقط. إذا طلب Vimeo تسجيل دخول أو كلمة '
                                             'مرور يظهر السبب في الصف ويدخل failures.txt؛ وتستمر بقية المهمة. احفظ '
                                             'ZIP؛ تُحذف نسخ الخادم بعد نحو ساعة.',
                                             'انظر <a href="/vimeo-to-mp3/">Vimeo إلى MP3</a> و<a '
                                             'href="/how-to/vimeo/">دليل Vimeo الجماعي</a>.']],
                               'faq': [('فيديو خاص أو بكلمة مرور؟',
                                        'لا. لا يوجد وضع للفيديو الخاص ولا تسجيل دخول إلى Vimeo.'),
                                       ('الصوت فقط؟', 'نعم. اختر صوت (MP3)، 192 kbps.'),
                                       ('YouTube في ZIP نفسه؟', 'نعم. الصق الاثنين.'),
                                       ('الجودة؟',
                                        'حتى 720p في الصفحة المجانية. Premium حتى 1080p عندما يتوفر في المصدر.')]},
        '/dailymotion-downloader/': {'title': 'منزّل Dailymotion: فيديوهات عامة',
                                     'desc': 'نزّل فيديوهات Dailymotion العامة دفعة. الصق حتى 33 رابطًا واحفظ ZIP. '
                                             'بلا تسجيل دخول غالبًا ما تكون الجودة 288p.',
                                     'h1': 'منزّل Dailymotion لـ<span class="m">عدة روابط مفتوحة</span>',
                                     'lead': 'الصق فيديوهات Dailymotion العامة واحفظها في ZIP، حتى 33 رابطًا. بلا '
                                             'تسجيل دخول غالبًا ما يقدّم Dailymotion 288p فقط. لا تخترع Premium '
                                             'مصدرًا أحدّ.',
                                     'crumb': 'منزّل Dailymotion',
                                     'tool': True,
                                     'howto': [('انسخ كل رابط مفتوح', 'افتح فيديو Dailymotion عامًا وانسخ عنوانه.'),
                                               ('الصق حتى 33 رابطًا', 'يمكن خلط شبكات أخرى. اترك «تلقائي» أو MP4.'),
                                               ('نزّل ZIP',
                                                'اضغط تنزيل. يدخل الملف العام الذي يُحصل عليه إلى ZIP.')],
                                     'sections': [['الجودة التي يقدّمها المصدر',
                                                   'بلا تسجيل دخول غالبًا ما يقدّم Dailymotion 288p فقط. تحفظ هذه '
                                                   'الأداة ذلك الملف المفتوح. يمكن أن تصل الصفحة المجانية إلى 720p '
                                                   'وPremium إلى 1080p، لكن فقط عندما تتوفر تلك الجودة في المصدر. '
                                                   'لا تصنع Premium صورة أحدّ.',
                                                   'يستخرج صوت (MP3) الصوت المفتوح بمعدل 192 kbps. تُتخطى '
                                                   'الفيديوهات الخاصة أو التي تتطلب تسجيل الدخول.'],
                                                  ['قائمة جماعية، ZIP واحد',
                                                   'يمكنك خلط Dailymotion مع YouTube أو Vimeo، حتى 33 في الصفحة '
                                                   'المجانية. يظهر السبب في الصف الفاشل؛ وتكتمل البقية.',
                                                   'انظر <a href="/how-to/dailymotion/">دليل Dailymotion '
                                                   'الجماعي</a> و<a href="/mp3-downloader/">منزّل MP3</a>.']],
                                     'faq': [('لماذا لم أحصل على 1080p؟',
                                              'بلا تسجيل دخول غالبًا ما يتوفر 288p فقط. لا تصنع Premium جودة أفضل '
                                              'من ذلك المصدر.'),
                                             ('هل يعطي تسجيل الدخول جودة أعلى؟',
                                              'هذا الموقع لا يسجّل الدخول إلى Dailymotion، لذلك تحصل على الملف '
                                              'العام نفسه.'),
                                             ('شبكات أخرى؟', 'نعم. قائمة واحدة وملف ZIP واحد.'),
                                             ('الصوت فقط؟', 'اختر صوت (MP3)، 192 kbps.')]},
        '/imgur-downloader/': {'title': 'منزّل Imgur: صور وألبومات',
                               'desc': 'نزّل صور وألبومات وفيديوهات Imgur العامة دفعة. الصق حتى 33 رابطًا. تصبح كل '
                                       'صورة في الألبوم المفتوح ملفًا.',
                               'h1': 'منزّل Imgur لـ<span class="m">الصور والألبومات</span>',
                               'lead': 'احفظ صور وفيديوهات وألبومات Imgur العامة. تصبح كل صورة عامة في الألبوم '
                                       'المفتوح ملفًا منفصلًا. حتى 33 رابطًا، ZIP واحد.',
                               'crumb': 'منزّل Imgur',
                               'tool': True,
                               'howto': [('انسخ كل رابط Imgur مفتوح',
                                          'انسخ العنوان العام للصورة أو الفيديو أو الألبوم.'),
                                         ('الصق حتى 33 رابطًا',
                                          'يمكن أن تشترك الألبومات والملفات المفردة، مع شبكات أخرى، في قائمة '
                                          'واحدة. اترك «تلقائي».'),
                                         ('نزّل ZIP',
                                          'اضغط تنزيل. يصبح كل عنصر في الألبوم المفتوح ملفًا منفصلًا، بالترتيب.')],
                               'sections': [['استثناء الألبوم: كل صورة ملف',
                                             'في معظم المواقع لا يمرّ رابط الملف الشخصي أو اللوحة على المجموعة '
                                             'كلها. ألبوم Imgur استثناء: ينشئ رابط الألبوم العام ملفًا لكل صورة أو '
                                             'فيديو مفتوح، بالترتيب. الصورة أو الفيديو المفرد يصبح ملفًا واحدًا.',
                                             'يمكنك خلط Imgur مع Reddit أو Flickr، حتى 33 في الصفحة المجانية. '
                                             'الموقع لا يسجّل الدخول إلى Imgur، لذلك تُتخطى العناصر المخفية أو '
                                             'المحذوفة.'],
                                            ['الحدود',
                                             'يتجاوز صوت (MP3) الصور الثابتة. اترك «تلقائي» للألبومات أو الصور. '
                                             'يُنشأ ZIP في المتصفح؛ تُحذف نسخ الخادم بعد نحو ساعة.',
                                             'انظر <a href="/how-to/imgur/">دليل Imgur الجماعي</a> و<a '
                                             'href="/reddit-image-downloader/">صور Reddit</a>.']],
                               'faq': [('هل يجلب رابط الألبوم كل الصور؟',
                                        'نعم، إذا فُتح الألبوم بلا تسجيل دخول. تصبح كل صورة أو فيديو عام ملفًا '
                                        'منفصلًا.'),
                                       ('ألبوم مخفي؟', 'لا. الموقع لا يسجّل الدخول.'),
                                       ('هل يمكن خلط Reddit؟', 'نعم. اترك «تلقائي»، ZIP واحد.'),
                                       ('وضع MP3؟', 'تُتخطى الصور الثابتة. استخدم «تلقائي» للصور أو الألبومات.')]},
        '/flickr-downloader/': {'title': 'منزّل Flickr: صور عامة',
                                'desc': 'نزّل صور Flickr العامة دفعة. الصق حتى 33 رابطًا واحفظ الصور في ZIP. لا '
                                        'زحف إلى تدفق الصور أو الألبومات.',
                                'h1': 'منزّل Flickr لـ<span class="m">الصور المفتوحة</span>',
                                'lead': 'الصق صور Flickr العامة واحفظها كصور في ZIP، حتى 33 رابطًا. رابط تدفق '
                                        'الصور أو الملف الشخصي لا يجلب كل الصور.',
                                'crumb': 'منزّل Flickr',
                                'tool': True,
                                'howto': [('انسخ رابط كل صورة مفتوحة',
                                           'افتح الصورة وانسخ عنوان flickr.com، لا المجموعة أو الملف الشخصي.'),
                                          ('أضف حتى 33 رابطًا', 'يمكن خلط شبكات أخرى. اترك «تلقائي».'),
                                          ('نزّل ZIP', 'اضغط تنزيل. تصبح كل صورة عامة ملف صورة.')],
                                'sections': [['صور مفردة، لا التدفق كله',
                                              'تحفظ هذه الصفحة صور Flickr المفتوحة. يبقي «تلقائي» الصورة. لا زحف '
                                              'إلى تدفق الصور أو الألبومات أو الملف الشخصي: انسخ كل صورة تحتاجها، '
                                              'حتى 33 في الصفحة المجانية.',
                                              'يتجاوز صوت (MP3) الصور الثابتة، فلا تختر MP3 لقائمة صور. يمكنك خلط '
                                              'Flickr مع Imgur أو Instagram.'],
                                             ['الحقوق والحدود',
                                              'الموقع لا يسجّل الدخول إلى Flickr. تُتخطى الصور الخاصة أو للأصدقاء '
                                              'فقط أو للعائلة فقط. «عام» لا يعني ترخيصًا لكل استخدام. احفظ فقط ما '
                                              'يحق لك.',
                                              'انظر <a href="/how-to/flickr/">دليل Flickr الجماعي</a> و<a '
                                              'href="/imgur-downloader/">Imgur</a>.']],
                                'faq': [('تدفق الصور كله برابط واحد؟',
                                         'لا. أضف رابط كل صورة مفتوحة، حتى 33 في الصفحة المجانية.'),
                                        ('هل أحتاج حساب Flickr؟', 'لا. تُحفظ فقط الصور التي تُفتح بلا تسجيل دخول.'),
                                        ('وضع MP3؟', 'تُتخطى الصور الثابتة. اترك «تلقائي» للصور.'),
                                        ('هل يمكن خلط Instagram؟', 'نعم. «تلقائي»، ZIP واحد.')]},
        '/wikimedia-downloader/': {'title': 'منزّل Wikimedia: الملفات الحالية',
                                   'desc': 'نزّل الملفات العامة الحالية من Wikimedia Commons وWikipedia دفعة. حتى '
                                           '33 رابطًا. لا يشمل النسخ القديمة أو التصنيفات.',
                                   'h1': 'منزّل Wikimedia لـ<span class="m">الملفات الحالية</span>',
                                   'lead': 'الصق الملفات العامة الحالية من Wikimedia Commons أو Wikipedia واحفظها '
                                           'في ZIP، حتى 33 رابطًا. الصفحة لا تجلب النسخ القديمة أو المقالات أو '
                                           'التصنيف كله.',
                                   'crumb': 'منزّل Wikimedia',
                                   'tool': True,
                                   'howto': [('انسخ رابط صفحة الملف',
                                              'افتح صفحة الملف الحالي على Commons أو Wikipedia وانسخ عنوانها، لا '
                                              'التصنيف أو المقال.'),
                                             ('الصق حتى 33 رابطًا', 'يمكن خلط شبكات أخرى. اترك «تلقائي».'),
                                             ('نزّل ZIP', 'اضغط تنزيل. يدخل الملف الحالي لكل رابط إلى ZIP.')],
                                   'sections': [['الملف الحالي لا التاريخ',
                                                 'تحفظ هذه الصفحة الملف العام الحالي الذي تظهره صفحة الملف بلا '
                                                 'تسجيل دخول. لا تجلب المراجعات القديمة، ولا يمرّ رابط المقال أو '
                                                 'التصنيف على المجموعة. الصق رابط كل ملف تحتاجه، حتى 33 في الصفحة '
                                                 'المجانية.',
                                                 'تصبح الصور صورًا؛ وحيث يتوفر فيديو يمكن أن يبقيه «تلقائي» كملف '
                                                 'فيديو.'],
                                                ['الترخيص والحدود',
                                                 'كثير من ملفات Commons برخص حرة، لكن اقرأ الإسناد والشروط '
                                                 'المرفقة. هذا الموقع لا يؤدي عمل الترخيص نيابة عنك. يُنشأ ZIP في '
                                                 'المتصفح.',
                                                 'انظر <a href="/how-to/wikimedia/">دليل Wikimedia الجماعي</a> و<a '
                                                 'href="/supported-sites/">المواقع المدعومة</a>.']],
                                   'faq': [('هل يجلب رابط التصنيف كل الملفات؟', 'لا. أضف رابط صفحة كل ملف تحتاجه.'),
                                           ('نسخة قديمة؟', 'لا. يُحفظ الملف الحالي فقط، لا المراجعات القديمة.'),
                                           ('رابط المقال؟', 'لا زحف إلى المقال. استخدم رابط صفحة الملف.'),
                                           ('شبكات أخرى؟', 'نعم. «تلقائي»، ZIP واحد.')]}},
 'ja': {'/instagram-downloader/': {'title': 'Instagramダウンローダー：Reelsと写真を一括保存',
                                   'desc': '公開のInstagram '
                                           'Reels、動画、写真、カルーセルを、最大33件まとめてZIPに。Storiesとハイライトは非対応。他のサイトのリンクも同じリストに入れられます。',
                                   'h1': 'Instagramダウンローダーで<span class="m">一度に複数のリンク</span>',
                                   'lead': '公開されているReels、動画、写真、カルーセルのリンクを貼り、1つのZIPで保存します。このサイトはInstagramにログインしないため、非公開アカウント、Stories、ハイライトは対象外です。上の同じツールを使います。',
                                   'crumb': 'Instagramダウンローダー',
                                   'tool': True,
                                   'howto': [('公開投稿のリンクをコピーする', '共有または「リンクをコピー」から、誰でも開けるアドレスを取ります。'),
                                             ('リストを作る', '最大33件。Reelsと写真が混ざるときは「自動（動画または写真）」のままにします。'),
                                             ('ZIPを保存する', '「ダウンロード」を押します。ReelsはMP4、写真は画像、カルーセルの各スライスは別ファイルになります。')],
                                   'sections': [['公開のReels、写真、カルーセル',
                                                 '開ける投稿だけが対象です。非公開、ログイン後だけ見える投稿、Stories、ハイライトはスキップされます。ブラウザでアカウントなしに開けないものは、このツールでも開きません。'],
                                                ['形式と画質',
                                                 '自動は種類に合わせてファイルを分けます。カルーセルは公開スライスごとに、並びのまま保存されます。音声（MP3）は動画の音だけを192 '
                                                 'kbpsで取り、写真はスキップします。無料は動画720p・約10分、Premiumは元にあれば1080p・約60分までですが、非公開はどちらでも開きません。'],
                                                ['他のサイトと同じZIP',
                                                 'YouTube '
                                                 'ShortsやTikTokを同じリストに入れられます。1件ずつのInstagramツールでは、この混ぜ方はできません。']],
                                   'faq': [('Storiesやハイライトは？', 'いいえ。このサイトはログインしません。'),
                                           ('カルーセルは分かれますか？', 'はい。「自動」なら公開スライスごとに、元の順です。'),
                                           ('他のサイトも一緒に？', 'はい。リストは1つ、ZIPも1つです。'),
                                           ('MP3と写真は？', 'MP3は写真をスキップします。写真があるときは自動のままにしてください。')]},
        '/tiktok-downloader/': {'title': 'TikTokダウンローダー：透かしが付かないことが多い',
                                'desc': '公開のTikTok動画やスライドを、最大33件まとめてZIPに。プレイヤーファイルが取れれば、透かしが付かないことが多いです。他のサイトも同じリストに入れられます。',
                                'h1': 'TikTokダウンローダーで<span class="m">一度に複数のリンク</span>',
                                'lead': '公開のTikTok動画やスライドショーのリストを貼り、ZIPで保存します。TikTokがプレイヤー用ファイルを出せば、透かしが付かないことが多いです。1件だけのTikTokツールではありません。上に同じ入力欄があります。',
                                'crumb': 'TikTokダウンローダー',
                                'tool': True,
                                'howto': [('リンクをコピーする', '共有からコピーします。vm.tiktok.comとtiktok.comの両方に対応します。'),
                                          ('リストを貼る', '最大33件。YouTubeなど他のサイトも混ぜられます。'),
                                          ('ZIPを保存する', '「自動」なら動画はMP4、スライドは画像です。「ダウンロード」を押します。')],
                                'sections': [['どのTikTokリンクが使えるか',
                                              '公開の動画と写真スライドが対象です。短縮リンクと通常のリンクの両方を受け付けます。非公開、削除済み、ログインが必要な投稿はスキップされます。Storiesは非対応です。プロフィール1本では全体をたどりません。'],
                                             ['透かしについての説明',
                                              'アプリ上ではロゴが見えることがあります。プレイヤー用のファイルは、きれいなMP4であることが多いです。このツールはそのファイルを取りにいきます。ロゴの上から消す処理はしません。TikTokがロゴ付きだけを返す場合は、それが届きます。きれいな版を必ず出すスイッチはありません。'],
                                             ['スライドと他のサイト',
                                              '自動なら、公開スライドは1枚ずつファイルになります。MP3は静止画をスキップするので、スライドでは自動のままにしてください。無料は720p、約10分、1時間あたり約120件です。InstagramやYouTubeも同じZIPに入れられます。']],
                                'faq': [('必ず透かしなしですか？', 'いいえ。プレイヤーファイルを取りにいき、きれいなことが多いですが、保証はありません。'),
                                        ('スライドショーは？', '「自動」なら、公開スライスごとに別ファイルになります。'),
                                        ('TikTokだけですか？', 'いいえ。12サイトを同じ作業に入れられます。'),
                                        ('Storiesは？', '非対応です。このサイトはログインしません。')]},
        '/youtube-downloader/': {'title': 'YouTubeダウンローダー：動画とShortsを一括保存',
                                 'desc': '公開のYouTube動画とShortsを、最大33件まとめてZIPに。再生リスト全体はたどりません。MP4またはMP3（192 '
                                         'kbps）。他のサイトも同じリストに入れられます。',
                                 'h1': 'YouTubeダウンローダーで<span class="m">一度に複数のリンク</span>',
                                 'lead': '公開の動画やShortsのリストを貼り、1つのZIPで保存します。無料は最大33件、720pです。縦型のShortsは短い辺が上限です（720×1280）。再生リストやチャンネルのリンクでは、中身全体は取りません。上の同じツールです。',
                                 'crumb': 'YouTubeダウンローダー',
                                 'tool': True,
                                 'howto': [('各動画のリンクをコピーする', '共有からコピーします。watch、youtu.be、Shortsは、ここでは同じ種類です。'),
                                           ('リストを作る', '「+ リンクを追加」か、1つの欄に複数のアドレス。再生リストのリンクでは、その1本だけです。'),
                                           ('形式を選んで保存',
                                            '自動またはMP4は映像、音声（MP3）は音だけ（192 kbps）。「ダウンロード」を押してZIPを保存します。')],
                                 'sections': [['使えるYouTubeリンク',
                                               '公開のwatch、youtu.be、youtube.com/shortsが対象です。再生リスト内の1本なら、その動画だけが保存されます。チャンネルや再生リスト全体はたどりません。Googleログインが必要な年齢制限、メンバー限定、非公開はスキップされます。'],
                                              ['画質と長さ、Shorts',
                                               '無料は720pまで。Shortsは縦のまま、上限は短い辺です。Premiumは元にあれば1080pまでです。無料は約10分、Premiumは約60分を超えると、その行だけが拒否されます。より小さいファイルには480pや360pも選べます。映像と音声が分かれている場合、このツールが1つのMP4にまとめます。'],
                                              ['他のサイトと同じ作業',
                                               'TikTokやInstagram、Vimeoを同じZIPに入れられます。写真が混ざるときは自動のままにしてください。MP3は写真をスキップします。']],
                                 'faq': [('再生リストは1本のリンクで？', 'いいえ。必要な各動画のリンクを貼ってください。無料は最大33件です。'),
                                         ('Shortsと長い動画を同じZIPに？', 'はい。Shortsは縦のままです。'),
                                         ('年齢制限のある動画は？', 'Googleログインが必要なものはスキップされます。'),
                                         ('MP3の音質は？', '公開トラックから192 kbpsです。')]},
        '/facebook-downloader/': {'title': 'Facebookダウンローダー：公開動画を1本で保存',
                                  'desc': '公開のFacebook動画や写真を、最大33件まとめてZIPに。動画は最良の1本（HDがあればHD）。非公開やグループ限定は対象外です。',
                                  'h1': 'Facebookダウンローダーで<span class="m">一度に複数のリンク</span>',
                                  'lead': '公開されているFacebookの動画や写真投稿のリストを貼り、ZIPで保存します。ログインしないため、友だち限定や閉じたグループは対象外です。上の同じツールです。',
                                  'crumb': 'Facebookダウンローダー',
                                  'tool': True,
                                  'howto': [('公開リンクをコピーする',
                                             '共有からfacebook.comまたはfb.watchのリンクをコピーします。シークレットウィンドウで、ログインなしに開くか確認してください。'),
                                            ('リストを作る', '最大33件。YouTubeやInstagramも同じ作業に入れられます。'),
                                            ('ZIPを保存する', '「自動」なら動画はMP4、写真は画像です。「ダウンロード」を押します。')],
                                  'sections': [['公開投稿だけ、最良の1本',
                                                '誰でも開ける動画や写真が対象です。公開のReelsは動画として扱います。友だち限定、閉じたグループ、ログイン後だけ見えるものはスキップされます。Storiesは非対応です。公開動画からは1ファイルだけ、最良の画質（HDがあればHD）で保存します。SDとHDの両方ではありません。映像と音声が分かれていれば、サーバーが1つのMP4にまとめます。'],
                                               ['写真と制限、データセンター',
                                                '自動なら写真は画像になります。アルバム1本では全体をたどりません。無料は720p・約10分です。Facebookはデータセンターのアドレスを拒否することが多く、これは実際の制限です。理由は行に出ます。パスワードを入れても開けません。']],
                                  'faq': [('アカウントは必要ですか？', 'いいえ。公開投稿だけが保存されます。'),
                                          ('SDとHDの両方？', 'いいえ。最良の1本です。HDがあればHDです。'),
                                          ('アルバム全体は？', 'いいえ。必要な各投稿のリンクを貼ってください。'),
                                          ('Facebookが止まりやすい理由は？', 'データセンターのアドレスを拒むことが多いです。理由は行に出ます。')]},
        '/twitter-downloader/': {'title': 'X（Twitter）ダウンローダー：動画と写真を一括保存',
                                 'desc': '公開のX（旧Twitter）投稿から、動画と写真を最大33件まとめてZIPに。x.comとtwitter.comの両方に対応。保護されたアカウントは対象外です。',
                                 'h1': 'Xダウンローダーで<span class="m">一度に複数のリンク</span>',
                                 'lead': '公開のX（旧Twitter）投稿のリストを貼り、動画はMP4、写真は画像としてZIPに入れます。保護されたアカウントは開きません。上の同じツールです。',
                                 'crumb': 'Xダウンローダー',
                                 'tool': True,
                                 'howto': [('投稿のリンクをコピーする', '共有からコピーします。x.comとtwitter.comの両方に対応します。'),
                                           ('リストを貼る', '最大33件。動画と写真を残すなら「自動」のままにします。'),
                                           ('ZIPを保存する', '「ダウンロード」を押します。複数枚の写真は、1枚ずつファイルになります。')],
                                 'sections': [['どのXリンクが使えるか',
                                               '公開投稿のx.comとtwitter.comを受け付けます。テキストだけの投稿には保存するファイルがなく、その行はfailures.txtに入ります。保護されたアカウントや、ログイン後だけ見える投稿はスキップされます。'],
                                              ['動画・写真、プロフィールはたどらない',
                                               '動画は無料では720pまでのMP4になります。添付写真は並びのまま別ファイルです。スレッドやプロフィール全体は、リンク1本ではたどりません。必要な投稿を最大33件貼ってください。InstagramやRedditも同じZIPに入れられます。']],
                                 'faq': [('x.comとtwitter.comは？', 'はい、両方です。'),
                                         ('写真が複数ある投稿は？', '公開の各写真が、元の順で別ファイルになります。'),
                                         ('保護されたアカウントは？', 'いいえ。このサイトはログインしません。'),
                                         ('プロフィール全体は？', 'いいえ。必要な各投稿のリンクを貼ってください。')]},
        '/pinterest-downloader/': {'title': 'Pinterestダウンローダー：ピンをまとめて保存',
                                   'desc': '公開のPinterestピン（画像、カルーセル、動画）を最大33件まとめてZIPに。ボードやプロフィール全体はたどりません。',
                                   'h1': 'Pinterestダウンローダーで<span class="m">一度に複数のリンク</span>',
                                   'lead': '公開ピンのリンクを貼り、画像、カルーセルのスライス、または動画をZIPに保存します。ボードやプロフィールのリンクでは、ピン全体は取りません。上の同じツールです。',
                                   'crumb': 'Pinterestダウンローダー',
                                   'tool': True,
                                   'howto': [('各ピンのリンクをコピーする', '公開ピンのページを開きます。ボードやプロフィールではありません。'),
                                             ('リストを作る', '最大33件のピン。他のサイトも混ぜられます。「自動」のままにします。'),
                                             ('ZIPを保存する', '「ダウンロード」を押します。画像は画像、動画はMP4になります。')],
                                   'sections': [['ピン単位で、ボード単位ではない',
                                                 '必要な各ピンのアドレスをコピーしてください。ボード、プロフィール、検索結果はたどりません。Pinterestがログインを求めるピンは、ここでも開きません。'],
                                                ['画像・カルーセル・動画と権利',
                                                 '自動は種類に合わせて保存します。動画ピンは無料では720pまでのMP4です。音だけなら音声（MP3）、192 '
                                                 'kbpsです。カルーセルはスライスごとにファイルになることがあります。「公開ピン」は、再ピンや商用利用の許可そのものではありません。権利があるものだけ保存してください。']],
                                   'faq': [('ボード全体を1本のリンクで？', 'いいえ。各ピンのリンクを貼ってください。'),
                                           ('画像と動画を同じZIPに？', 'はい。「自動」ならできます。'),
                                           ('音だけは？', '音声（MP3）を選んでください。192 kbpsです。'),
                                           ('ログインが必要なピンは？', '開きません。このサイトはPinterestに入りません。')]},
        '/reddit-downloader/': {'title': 'Redditダウンローダー：動画と画像を一括保存',
                                'desc': '公開のReddit動画、画像、ギャラリーを最大33件まとめてZIPに。テキストだけの投稿にはファイルがありません。他のサイトも同じリストに入れられます。',
                                'h1': 'Redditダウンローダーで<span class="m">一度に複数のリンク</span>',
                                'lead': '公開のReddit投稿のリストを貼り、動画、画像、ギャラリーのスライスをZIPに保存します。テキストだけの投稿には保存するファイルがありません。上の同じツールです。',
                                'crumb': 'Redditダウンローダー',
                                'tool': True,
                                'howto': [('投稿のリンクをコピーする', '公開投稿のreddit.comアドレス、またはRedditが出す短縮リンクをコピーします。'),
                                          ('リストを作る', '最大33件。ギャラリーや他のサイトも入れられます。「自動」のままにします。'),
                                          ('ZIPを保存する', '「ダウンロード」を押します。ギャラリーの各スライスは別ファイルになります。')],
                                'sections': [['メディア投稿だけで、コミュニティ全体はたどらない',
                                              '動画、画像、ギャラリーが対象です。テキストだけ、またはリンクだけの投稿にはファイルがなく、その行はfailures.txtに入り、残りは続きます。非公開、削除済み、ログインが必要なものはスキップされます。サブレディットやプロフィール、コメントは、リンク1本では取りません。'],
                                             ['ギャラリーと他のサイト',
                                              '自動なら、公開ギャラリーは画像や動画ごとに、元の順でファイルになります。MP3は静止画をスキップするので、ギャラリーでは自動のままにしてください。ImgurやFlickr、YouTubeも同じZIPに入れられます。']],
                                'faq': [('アカウントは必要ですか？', 'いいえ。公開投稿だけが保存されます。'),
                                        ('ギャラリーは？', '公開の各要素が、元の順で別ファイルになります。'),
                                        ('テキストだけは？', 'ファイルは作られず、その行はfailures.txtに入ります。'),
                                        ('コミュニティ全体は？', 'いいえ。必要な各投稿のリンクを貼ってください。')]},
        '/vimeo-downloader/': {'title': 'Vimeoダウンローダー：公開動画をまとめて保存',
                               'desc': '公開のVimeo動画を最大33件、MP4またはMP3でZIPに。パスワード付きや非公開は対象外です。YouTubeなど他のサイトも同じリストに入れられます。',
                               'h1': 'Vimeoダウンローダーで<span class="m">一度に複数のリンク</span>',
                               'lead': '公開のVimeo動画のリストを貼り、MP4またはMP3をZIPで保存します。パスワード付き、非公開、ログインが必要な動画はスキップされます。上の同じツールです。',
                               'crumb': 'Vimeoダウンローダー',
                               'tool': True,
                               'howto': [('公開のvimeo.comリンクをコピーする', 'ログインなしで再生できる動画のアドレスを取ります。'),
                                         ('リストを作る', '最大33件。YouTubeも同じ作業に入れられます。'),
                                         ('ZIPを保存する', '自動またはMP4は映像、音声（MP3）は音だけ（192 kbps）です。')],
                               'sections': [['公開動画の画質と長さ',
                                             '無料は720p・約10分、Premiumは元にあれば1080p・約60分です。制限を超える長さは、その行だけが拒否されます。このサイトはVimeoにログインしません。'],
                                            ['MP3、他のサイト、権利',
                                             '音声（MP3）は公開トラックを192 '
                                             'kbpsで取り、映像は残しません。フレームの書き出しはありません。VimeoとYouTubeを同じZIPに入れられます。多くの作者はダウンロードを無効にしたり、ライセンスを制限したりします。権利があるものだけ保存してください。']],
                               'faq': [('パスワード付きの動画は？', 'いいえ。パスワードやログインの入力欄はありません。'),
                                       ('MP3の音質は？', '192 kbpsです。'),
                                       ('YouTubeも一緒に？', 'はい。リストは1つ、ZIPも1つです。'),
                                       ('無料の長さは？', '1本あたり約10分です。Premiumは約60分です。')]},
        '/dailymotion-downloader/': {'title': 'Dailymotionダウンローダー：公開動画を一括保存',
                                     'desc': '公開のDailymotion動画を最大33件まとめてZIPに。ログインなしでは288pだけのことが多く、Premiumでもそれ以上の画質は作りません。',
                                     'h1': 'Dailymotionダウンローダーで<span class="m">一度に複数のリンク</span>',
                                     'lead': '公開のDailymotion動画のリストを貼り、ZIPで保存します。ログインなしでは、元が288pだけのことが多いです。Premiumは、その公開ファイルよりシャープな映像は作りません。上の同じツールです。',
                                     'crumb': 'Dailymotionダウンローダー',
                                     'tool': True,
                                     'howto': [('公開リンクをコピーする', 'アカウントなしで開く動画のアドレスを取ります。'),
                                               ('リストを作る', '最大33件。他のサイトも入れられます。'),
                                               ('ZIPを保存する', '「ダウンロード」を押します。取れた公開ファイルがZIPに入ります。')],
                                     'sections': [['元が出す画質だけ',
                                                   'ログインなしのDailymotionは、288pだけのことが多いです。このツールはその公開ファイルを保存します。無料は720p、Premiumは1080pまで上がれますが、元にその画質があるときに限ります。Premiumがより良いソースを作ることはありません。'],
                                                  ['長さ、MP3、他のサイト',
                                                   '非公開やログインが必要な動画はスキップされます。無料は約10分、Premiumは約60分です。音声（MP3）は192 '
                                                   'kbpsです。YouTubeやVimeoも同じZIPに入れられます。']],
                                     'faq': [('なぜ1080pがないのですか？', 'ログインなしでは288pだけのことが多いです。Premiumは、より良いソースを作りません。'),
                                             ('ログインすれば画質は上がりますか？', 'このサイトはログインしません。'),
                                             ('他のサイトも？', 'はい。ZIPは1つです。'),
                                             ('MP3は？', '音声（MP3）を選んでください。192 kbpsです。')]},
        '/imgur-downloader/': {'title': 'Imgurダウンローダー：画像とアルバムを一括保存',
                               'desc': '公開のImgur画像、動画、アルバムを最大33件まとめてZIPに。公開アルバムは例外で、公開画像ごとに1ファイルになります。',
                               'h1': 'Imgurダウンローダーで<span class="m">一度に複数のリンク</span>',
                               'lead': '公開のImgur画像、動画、アルバムを貼り、ZIPで保存します。公開アルバムは例外です。公開されている各画像や動画が、別ファイルになります。上の同じツールです。',
                               'crumb': 'Imgurダウンローダー',
                               'tool': True,
                               'howto': [('画像、動画、またはアルバムのリンクをコピーする', '公開のimgur.comアドレスを取ります。'),
                                         ('リストを作る', '最大33件。RedditやFlickrも入れられます。「自動」のままにします。'),
                                         ('ZIPを保存する', '「ダウンロード」を押します。公開アルバムの各要素は、元の順で別ファイルになります。')],
                               'sections': [['アルバムの例外',
                                             '多くのサイトでは、プロフィールやボードを1本のリンクではたどりません。公開のImgurアルバムは違います。公開アルバムのリンクは、公開されている画像や動画ごとにファイルを作ります。単体の画像や動画は1ファイルです。非表示や削除済みはスキップされます。'],
                                            ['形式と他のサイト',
                                             '自動は種類に合わせます。MP3は静止画をスキップするので、アルバムでは自動のままにしてください。複数のアルバムと単体ファイルを、無料では最大33件の同じ作業に入れられます。RedditやFlickrも混ぜられます。']],
                               'faq': [('アルバムのリンクで全画像が取れますか？', 'はい。ログインなしで開くアルバムならです。'),
                                       ('非表示のアルバムは？', 'いいえ。このサイトはログインしません。'),
                                       ('MP3は？', '画像はスキップされます。「自動」を使ってください。'),
                                       ('Redditも一緒に？', 'はい。「自動」のまま、ZIPは1つです。')]},
        '/flickr-downloader/': {'title': 'Flickrダウンローダー：公開写真をまとめて保存',
                                'desc': '公開のFlickr写真を最大33件まとめてZIPに。フォトストリームやアルバム、プロフィールは、リンク1本ではたどりません。',
                                'h1': 'Flickrダウンローダーで<span class="m">一度に複数のリンク</span>',
                                'lead': '公開のFlickr写真のリンクを貼り、画像をZIPに保存します。フォトストリーム、セット、プロフィールのリンクでは、写真全体は取りません。上の同じツールです。',
                                'crumb': 'Flickrダウンローダー',
                                'tool': True,
                                'howto': [('各写真のリンクをコピーする', '写真のflickr.comアドレスを取ります。セットやプロフィールではありません。'),
                                          ('リストを作る', '最大33件。他のサイトも入れられます。「自動」のままにします。'),
                                          ('ZIPを保存する', '「ダウンロード」を押します。公開の各写真が画像ファイルになります。')],
                                'sections': [['個別の写真だけで、ストリーム全体ではない',
                                              '必要な各写真をコピーしてください。フォトストリーム、アルバム、プロフィールはたどりません。非公開、友だち限定、家族限定は、ログインしないためスキップされます。音声（MP3）は静止画をスキップするので、写真のリストでは選ばないでください。'],
                                             ['ライセンスと他のサイト',
                                              'Flickrの写真にはCreative '
                                              'Commonsのものも、すべての権利を留保するものもあります。ライセンスを読んでください。「公開」だけでは、あらゆる利用が許されるわけではありません。ImgurやInstagramも同じZIPに入れられます。']],
                                'faq': [('フォトストリーム全体は？', 'いいえ。各写真のリンクを貼ってください。'),
                                        ('アカウントは必要ですか？', 'いいえ。公開写真だけが保存されます。'),
                                        ('MP3は？', '画像はスキップされます。「自動」のままにしてください。'),
                                        ('Instagramも一緒に？', 'はい。ZIPは1つです。')]},
        '/wikimedia-downloader/': {'title': 'Wikimediaダウンローダー：現在のファイルを一括保存',
                                   'desc': 'Wikimedia '
                                           'CommonsやWikipediaの、公開されている現在のファイルを最大33件まとめてZIPに。古い版、記事、カテゴリ全体は対象外です。',
                                   'h1': 'Wikimediaダウンローダーで<span class="m">一度に複数のリンク</span>',
                                   'lead': 'CommonsやWikipediaの、現在のファイルページのリンクを貼り、ZIPで保存します。古い版、記事、カテゴリ全体は取りません。上の同じツールです。',
                                   'crumb': 'Wikimediaダウンローダー',
                                   'tool': True,
                                   'howto': [('ファイルページのリンクをコピーする',
                                              'CommonsまたはWikipediaの、現在のファイルページを開きます。カテゴリや記事ではありません。'),
                                             ('リストを作る', '最大33件のファイルリンク。「自動」のままにします。'),
                                             ('ZIPを保存する', '「ダウンロード」を押します。各リンクの現在のファイルが書庫に入ります。')],
                                   'sections': [['現在のファイルだけで、履歴ではない',
                                                 'ファイルページがログインなしで見せるファイルを保存します。古い版は来ません。記事やカテゴリのリンクでは、まとめて中身は取りません。必要な各ファイルページを貼ってください。'],
                                                ['種類とライセンス',
                                                 'Commonsの多くは画像で、画像として保存されます。動画がある場合、自動は動画ファイルのままにできます。多くのファイルは自由なライセンスですが、表示、継承、その他の条件が付くことがあります。このサイトは、ライセンス作業の代行はしません。ファイルページのライセンスを読んでから使ってください。']],
                                   'faq': [('カテゴリのリンクで全ファイルが取れますか？', 'いいえ。各ファイルページのリンクが必要です。'),
                                           ('古い版は？', 'いいえ。現在のファイルだけです。'),
                                           ('記事のリンクは？', '記事の中身はたどりません。'),
                                           ('他のサイトも？', 'はい。「自動」のまま、ZIPは1つです。')]}},
 'ko': {'/instagram-downloader/': {'title': 'Instagram 다운로더: Reels와 사진을 한 번에',
                                   'desc': '공개 Instagram Reels, 동영상, 사진, 캐러셀을 최대 33개까지 ZIP으로 저장하세요. 스토리와 하이라이트는 '
                                           '지원하지 않습니다. 다른 사이트 링크도 같은 목록에 넣을 수 있습니다.',
                                   'h1': 'Instagram 다운로더로 <span class="m">한 번에 여러 링크</span>',
                                   'lead': '공개된 Reels, 동영상, 사진, 캐러셀 링크를 붙여넣고 하나의 ZIP으로 저장합니다. 이 사이트는 Instagram에 '
                                           '로그인하지 않으므로 비공개 계정, 스토리, 하이라이트는 대상이 아닙니다. 위의 같은 도구를 씁니다.',
                                   'crumb': 'Instagram 다운로더',
                                   'tool': True,
                                   'howto': [('공개 게시물 링크를 복사하세요', '공유 또는 "링크 복사"에서 누구나 열 수 있는 주소를 가져옵니다.'),
                                             ('목록을 만드세요', '최대 33개. Reels와 사진이 섞이면 "자동(동영상 또는 사진)"을 유지하세요.'),
                                             ('ZIP을 저장하세요',
                                              '"다운로드"를 누릅니다. Reels는 MP4, 사진은 이미지, 캐러셀의 각 슬라이스는 별도 파일이 됩니다.')],
                                   'sections': [['공개 Reels, 사진, 캐러셀',
                                                 '열 수 있는 게시물만 대상입니다. 비공개, 로그인 후에만 보이는 게시물, 스토리, 하이라이트는 건너뜁니다. '
                                                 '브라우저에서 계정 없이 열리지 않는 것은 이 도구로도 열리지 않습니다.'],
                                                ['형식과 화질',
                                                 '자동은 종류에 맞게 파일을 나눕니다. 캐러셀은 공개 슬라이스마다 원래 순서로 저장됩니다. 오디오(MP3)는 동영상의 '
                                                 '소리만 192 kbps로 꺼내며 사진은 건너뜁니다. 무료는 동영상 720p·약 10분, Premium은 원본이 '
                                                 '있으면 1080p·약 60분까지지만, 비공개는 어느 쪽에서도 열리지 않습니다.'],
                                                ['다른 사이트와 같은 ZIP',
                                                 'YouTube Shorts나 TikTok을 같은 목록에 넣을 수 있습니다. 한 건씩 다루는 Instagram '
                                                 '도구에서는 이렇게 섞을 수 없습니다.']],
                                   'faq': [('스토리나 하이라이트는요?', '아니요. 이 사이트는 로그인하지 않습니다.'),
                                           ('캐러셀은 나뉘나요?', '네. "자동"이면 공개 슬라이스마다 원래 순서입니다.'),
                                           ('다른 사이트도 함께요?', '네. 목록은 하나, ZIP도 하나입니다.'),
                                           ('MP3와 사진은요?', 'MP3는 사진을 건너뜁니다. 사진이 있으면 자동을 유지하세요.')]},
        '/tiktok-downloader/': {'title': 'TikTok 다운로더: 워터마크가 없는 경우가 많음',
                                'desc': '공개 TikTok 동영상이나 슬라이드를 최대 33개까지 ZIP으로 저장하세요. 플레이어 파일을 받으면 워터마크가 없는 경우가 '
                                        '많습니다. 다른 사이트도 같은 목록에 넣을 수 있습니다.',
                                'h1': 'TikTok 다운로더로 <span class="m">한 번에 여러 링크</span>',
                                'lead': '공개 TikTok 동영상이나 슬라이드쇼 목록을 붙여넣고 ZIP으로 저장합니다. TikTok이 플레이어용 파일을 내주면 워터마크가 '
                                        '없는 경우가 많습니다. 한 건만 다루는 TikTok 도구가 아닙니다. 위에 같은 입력란이 있습니다.',
                                'crumb': 'TikTok 다운로더',
                                'tool': True,
                                'howto': [('링크를 복사하세요', '공유에서 복사합니다. vm.tiktok.com과 tiktok.com 모두 됩니다.'),
                                          ('목록을 붙여넣으세요', '최대 33개. YouTube 등 다른 사이트도 섞을 수 있습니다.'),
                                          ('ZIP을 저장하세요', '"자동"이면 동영상은 MP4, 슬라이드는 이미지입니다. "다운로드"를 누릅니다.')],
                                'sections': [['어떤 TikTok 링크가 되나요',
                                              '공개 동영상과 사진 슬라이드가 대상입니다. 짧은 링크와 일반 링크를 모두 받습니다. 비공개, 삭제된 게시물, 로그인이 '
                                              '필요한 게시물은 건너뜁니다. 스토리는 지원하지 않습니다. 프로필 하나만으로는 전체를 따라가지 않습니다.'],
                                             ['워터마크에 대한 설명',
                                              '앱에서는 로고가 보일 수 있습니다. 플레이어용 파일은 깨끗한 MP4인 경우가 많습니다. 이 도구는 그 파일을 가져옵니다. '
                                              '로고 위를 지우는 처리는 하지 않습니다. TikTok이 로고가 있는 파일만 주면 그것이 도착합니다. 깨끗한 버전을 반드시 '
                                              '내보내는 스위치는 없습니다.'],
                                             ['슬라이드와 다른 사이트',
                                              '자동이면 공개 슬라이드는 장마다 파일이 됩니다. MP3는 정지 이미지를 건너뛰므로 슬라이드에서는 자동을 유지하세요. '
                                              '무료는 720p, 약 10분, 시간당 약 120개입니다. Instagram이나 YouTube도 같은 ZIP에 넣을 수 '
                                              '있습니다.']],
                                'faq': [('항상 워터마크가 없나요?', '아니요. 플레이어 파일을 가져오며 깨끗한 경우가 많지만, 보장은 없습니다.'),
                                        ('슬라이드쇼는요?', '"자동"이면 공개 슬라이스마다 별도 파일이 됩니다.'),
                                        ('TikTok만 되나요?', '아니요. 12개 사이트를 같은 작업에 넣을 수 있습니다.'),
                                        ('스토리는요?', '지원하지 않습니다. 이 사이트는 로그인하지 않습니다.')]},
        '/youtube-downloader/': {'title': 'YouTube 다운로더: 동영상과 Shorts를 한 번에',
                                 'desc': '공개 YouTube 동영상과 Shorts를 최대 33개까지 ZIP으로 저장하세요. 재생목록 전체는 따라가지 않습니다. MP4 또는 '
                                         'MP3(192 kbps). 다른 사이트도 같은 목록에 넣을 수 있습니다.',
                                 'h1': 'YouTube 다운로더로 <span class="m">한 번에 여러 링크</span>',
                                 'lead': '공개 동영상이나 Shorts 목록을 붙여넣고 하나의 ZIP으로 저장합니다. 무료는 최대 33개, 720p입니다. 세로 '
                                         'Shorts는 짧은 변이 한도입니다(720×1280). 재생목록이나 채널 링크는 내용 전체를 가져오지 않습니다. 위의 같은 '
                                         '도구입니다.',
                                 'crumb': 'YouTube 다운로더',
                                 'tool': True,
                                 'howto': [('각 동영상 링크를 복사하세요',
                                            '공유에서 복사합니다. watch, youtu.be, Shorts는 여기서 같은 종류입니다.'),
                                           ('목록을 만드세요', '"+ 링크 추가" 또는 한 칸에 여러 주소. 재생목록 링크는 그 한 편만입니다.'),
                                           ('형식을 고르고 저장하세요',
                                            '자동 또는 MP4는 영상, 오디오(MP3)는 소리만(192 kbps). "다운로드"를 눌러 ZIP을 저장합니다.')],
                                 'sections': [['쓸 수 있는 YouTube 링크',
                                               '공개 watch, youtu.be, youtube.com/shorts가 대상입니다. 재생목록 안의 한 편이면 그 '
                                               '동영상만 저장됩니다. 채널이나 재생목록 전체는 따라가지 않습니다. Google 로그인이 필요한 연령 제한, 멤버 전용, '
                                               '비공개는 건너뜁니다.'],
                                              ['화질과 길이, Shorts',
                                               '무료는 720p까지입니다. Shorts는 세로를 유지하며, 한도는 짧은 변입니다. Premium은 원본이 있으면 '
                                               '1080p까지입니다. 무료는 약 10분, Premium은 약 60분을 넘으면 그 행만 거절됩니다. 더 작은 파일은 '
                                               '480p나 360p도 고를 수 있습니다. 영상과 소리가 나뉘어 있으면 이 도구가 하나의 MP4로 합칩니다.'],
                                              ['다른 사이트와 같은 작업',
                                               'TikTok, Instagram, Vimeo를 같은 ZIP에 넣을 수 있습니다. 사진이 섞이면 자동을 유지하세요. '
                                               'MP3는 사진을 건너뜁니다.']],
                                 'faq': [('재생목록을 링크 하나로요?', '아니요. 필요한 각 동영상 링크를 붙여넣으세요. 무료는 최대 33개입니다.'),
                                         ('Shorts와 긴 영상을 같은 ZIP에?', '네. Shorts는 세로를 유지합니다.'),
                                         ('연령 제한 영상은요?', 'Google 로그인이 필요한 것은 건너뜁니다.'),
                                         ('MP3 음질은요?', '공개 트랙에서 192 kbps입니다.')]},
        '/facebook-downloader/': {'title': 'Facebook 다운로더: 공개 동영상을 하나로 저장',
                                  'desc': '공개 Facebook 동영상이나 사진을 최대 33개까지 ZIP으로 저장하세요. 동영상은 가장 좋은 하나(HD가 있으면 HD). '
                                          '비공개나 그룹 전용은 대상이 아닙니다.',
                                  'h1': 'Facebook 다운로더로 <span class="m">한 번에 여러 링크</span>',
                                  'lead': '공개된 Facebook 동영상이나 사진 게시물 목록을 붙여넣고 ZIP으로 저장합니다. 로그인하지 않으므로 친구만 볼 수 있는 '
                                          '글이나 닫힌 그룹은 대상이 아닙니다. 위의 같은 도구입니다.',
                                  'crumb': 'Facebook 다운로더',
                                  'tool': True,
                                  'howto': [('공개 링크를 복사하세요',
                                             '공유에서 facebook.com 또는 fb.watch 링크를 복사합니다. 시크릿 창에서 로그인 없이 열리는지 확인하세요.'),
                                            ('목록을 만드세요', '최대 33개. YouTube나 Instagram도 같은 작업에 넣을 수 있습니다.'),
                                            ('ZIP을 저장하세요', '"자동"이면 동영상은 MP4, 사진은 이미지입니다. "다운로드"를 누릅니다.')],
                                  'sections': [['공개 게시물만, 가장 좋은 하나',
                                                '누구나 열 수 있는 동영상이나 사진이 대상입니다. 공개 Reels는 동영상으로 다룹니다. 친구만, 닫힌 그룹, 로그인 '
                                                '후에만 보이는 것은 건너뜁니다. 스토리는 지원하지 않습니다. 공개 동영상에서는 파일 하나만, 가장 좋은 화질(HD가 '
                                                '있으면 HD)로 저장합니다. SD와 HD 둘 다가 아닙니다. 영상과 소리가 나뉘어 있으면 서버가 하나의 MP4로 '
                                                '합칩니다.'],
                                               ['사진과 한도, 데이터 센터',
                                                '자동이면 사진은 이미지가 됩니다. 앨범 하나만으로는 전체를 따라가지 않습니다. 무료는 720p·약 10분입니다. '
                                                'Facebook은 데이터 센터 주소를 거절하는 경우가 많고, 이는 실제 한도입니다. 이유는 행에 나옵니다. 비밀번호를 '
                                                '넣어도 열리지 않습니다.']],
                                  'faq': [('계정이 필요하나요?', '아니요. 공개 게시물만 저장됩니다.'),
                                          ('SD와 HD 둘 다요?', '아니요. 가장 좋은 하나입니다. HD가 있으면 HD입니다.'),
                                          ('앨범 전체는요?', '아니요. 필요한 각 게시물 링크를 붙여넣으세요.'),
                                          ('Facebook이 자주 멈추는 이유는요?', '데이터 센터 주소를 거절하는 경우가 많습니다. 이유는 행에 나옵니다.')]},
        '/twitter-downloader/': {'title': 'X(Twitter) 다운로더: 동영상과 사진을 한 번에',
                                 'desc': '공개 X(구 Twitter) 게시물에서 동영상과 사진을 최대 33개까지 ZIP으로 저장하세요. x.com과 twitter.com '
                                         '모두 됩니다. 보호된 계정은 대상이 아닙니다.',
                                 'h1': 'X 다운로더로 <span class="m">한 번에 여러 링크</span>',
                                 'lead': '공개 X(구 Twitter) 게시물 목록을 붙여넣고, 동영상은 MP4, 사진은 이미지로 ZIP에 넣습니다. 보호된 계정은 열리지 '
                                         '않습니다. 위의 같은 도구입니다.',
                                 'crumb': 'X 다운로더',
                                 'tool': True,
                                 'howto': [('게시물 링크를 복사하세요', '공유에서 복사합니다. x.com과 twitter.com 모두 됩니다.'),
                                           ('목록을 붙여넣으세요', '최대 33개. 동영상과 사진을 남기려면 "자동"을 유지하세요.'),
                                           ('ZIP을 저장하세요', '"다운로드"를 누릅니다. 사진이 여러 장이면 장마다 파일이 됩니다.')],
                                 'sections': [['어떤 X 링크가 되나요',
                                               '공개 게시물의 x.com과 twitter.com을 받습니다. 텍스트만 있는 게시물에는 저장할 파일이 없고, 그 행은 '
                                               'failures.txt에 들어갑니다. 보호된 계정이나 로그인 후에만 보이는 게시물은 건너뜁니다.'],
                                              ['동영상·사진, 프로필은 따라가지 않음',
                                               '동영상은 무료에서 720p까지의 MP4가 됩니다. 첨부 사진은 순서대로 별도 파일입니다. 스레드나 프로필 전체는 링크 '
                                               '하나만으로 따라가지 않습니다. 필요한 게시물을 최대 33개 붙여넣으세요. Instagram이나 Reddit도 같은 '
                                               'ZIP에 넣을 수 있습니다.']],
                                 'faq': [('x.com과 twitter.com은요?', '네, 둘 다입니다.'),
                                         ('사진이 여러 장인 게시물은요?', '공개된 각 사진이 원래 순서로 별도 파일이 됩니다.'),
                                         ('보호된 계정은요?', '아니요. 이 사이트는 로그인하지 않습니다.'),
                                         ('프로필 전체는요?', '아니요. 필요한 각 게시물 링크를 붙여넣으세요.')]},
        '/pinterest-downloader/': {'title': 'Pinterest 다운로더: 핀을 모아서 저장',
                                   'desc': '공개 Pinterest 핀(이미지, 캐러셀, 동영상)을 최대 33개까지 ZIP으로 저장하세요. 보드나 프로필 전체는 따라가지 '
                                           '않습니다.',
                                   'h1': 'Pinterest 다운로더로 <span class="m">한 번에 여러 링크</span>',
                                   'lead': '공개 핀 링크를 붙여넣고 이미지, 캐러셀 슬라이스, 또는 동영상을 ZIP에 저장합니다. 보드나 프로필 링크는 핀 전체를 '
                                           '가져오지 않습니다. 위의 같은 도구입니다.',
                                   'crumb': 'Pinterest 다운로더',
                                   'tool': True,
                                   'howto': [('각 핀 링크를 복사하세요', '공개 핀 페이지를 엽니다. 보드나 프로필이 아닙니다.'),
                                             ('목록을 만드세요', '최대 33개 핀. 다른 사이트도 섞을 수 있습니다. "자동"을 유지하세요.'),
                                             ('ZIP을 저장하세요', '"다운로드"를 누릅니다. 이미지는 이미지, 동영상은 MP4가 됩니다.')],
                                   'sections': [['핀 단위이며, 보드 단위가 아닙니다',
                                                 '필요한 각 핀 주소를 복사하세요. 보드, 프로필, 검색 결과는 따라가지 않습니다. Pinterest가 로그인을 '
                                                 '요구하는 핀은 여기에서도 열리지 않습니다.'],
                                                ['이미지·캐러셀·동영상과 권리',
                                                 '자동은 종류에 맞게 저장합니다. 동영상 핀은 무료에서 720p까지의 MP4입니다. 소리만이면 오디오(MP3), '
                                                 '192 kbps입니다. 캐러셀은 슬라이스마다 파일이 될 수 있습니다. "공개 핀"은 다시 핀하거나 상업적으로 쓸 '
                                                 '허가 그 자체가 아닙니다. 권리가 있는 것만 저장하세요.']],
                                   'faq': [('보드 전체를 링크 하나로요?', '아니요. 각 핀 링크를 붙여넣으세요.'),
                                           ('이미지와 동영상을 같은 ZIP에?', '네. "자동"이면 됩니다.'),
                                           ('소리만은요?', '오디오(MP3)를 선택하세요. 192 kbps입니다.'),
                                           ('로그인이 필요한 핀은요?', '열리지 않습니다. 이 사이트는 Pinterest에 들어가지 않습니다.')]},
        '/reddit-downloader/': {'title': 'Reddit 다운로더: 동영상과 이미지를 한 번에',
                                'desc': '공개 Reddit 동영상, 이미지, 갤러리를 최대 33개까지 ZIP으로 저장하세요. 텍스트만 있는 게시물에는 파일이 없습니다. 다른 '
                                        '사이트도 같은 목록에 넣을 수 있습니다.',
                                'h1': 'Reddit 다운로더로 <span class="m">한 번에 여러 링크</span>',
                                'lead': '공개 Reddit 게시물 목록을 붙여넣고 동영상, 이미지, 갤러리 슬라이스를 ZIP에 저장합니다. 텍스트만 있는 게시물에는 저장할 '
                                        '파일이 없습니다. 위의 같은 도구입니다.',
                                'crumb': 'Reddit 다운로더',
                                'tool': True,
                                'howto': [('게시물 링크를 복사하세요', '공개 게시물의 reddit.com 주소, 또는 Reddit이 보여주는 짧은 링크를 복사합니다.'),
                                          ('목록을 만드세요', '최대 33개. 갤러리나 다른 사이트도 넣을 수 있습니다. "자동"을 유지하세요.'),
                                          ('ZIP을 저장하세요', '"다운로드"를 누릅니다. 갤러리의 각 슬라이스는 별도 파일이 됩니다.')],
                                'sections': [['미디어 게시물만, 커뮤니티 전체는 따라가지 않음',
                                              '동영상, 이미지, 갤러리가 대상입니다. 텍스트만, 또는 링크만 있는 게시물에는 파일이 없고 그 행은 '
                                              'failures.txt에 들어가며 나머지는 이어집니다. 비공개, 삭제된 것, 로그인이 필요한 것은 건너뜁니다. '
                                              '서브레딧이나 프로필, 댓글은 링크 하나만으로 가져오지 않습니다.'],
                                             ['갤러리와 다른 사이트',
                                              '자동이면 공개 갤러리는 이미지 또는 동영상마다 원래 순서로 파일이 됩니다. MP3는 정지 이미지를 건너뛰므로 갤러리에서는 '
                                              '자동을 유지하세요. Imgur, Flickr, YouTube도 같은 ZIP에 넣을 수 있습니다.']],
                                'faq': [('계정이 필요하나요?', '아니요. 공개 게시물만 저장됩니다.'),
                                        ('갤러리는요?', '공개된 각 항목이 원래 순서로 별도 파일이 됩니다.'),
                                        ('텍스트만은요?', '파일이 만들어지지 않고, 그 행은 failures.txt에 들어갑니다.'),
                                        ('커뮤니티 전체는요?', '아니요. 필요한 각 게시물 링크를 붙여넣으세요.')]},
        '/vimeo-downloader/': {'title': 'Vimeo 다운로더: 공개 동영상을 모아서 저장',
                               'desc': '공개 Vimeo 동영상을 최대 33개까지 MP4 또는 MP3로 ZIP에 저장하세요. 비밀번호가 걸린 영상이나 비공개는 대상이 '
                                       '아닙니다. 다른 사이트도 같은 목록에 넣을 수 있습니다.',
                               'h1': 'Vimeo 다운로더로 <span class="m">한 번에 여러 링크</span>',
                               'lead': '공개 Vimeo 동영상 목록을 붙여넣고 MP4 또는 MP3를 ZIP으로 저장합니다. 비밀번호가 걸린 영상, 비공개, 로그인이 필요한 '
                                       '영상은 건너뜁니다. 위의 같은 도구입니다.',
                               'crumb': 'Vimeo 다운로더',
                               'tool': True,
                               'howto': [('공개 vimeo.com 링크를 복사하세요', '로그인 없이 재생되는 동영상 주소를 가져옵니다.'),
                                         ('목록을 만드세요', '최대 33개. YouTube도 같은 작업에 넣을 수 있습니다.'),
                                         ('ZIP을 저장하세요', '자동 또는 MP4는 영상, 오디오(MP3)는 소리만(192 kbps)입니다.')],
                               'sections': [['공개 동영상의 화질과 길이',
                                             '무료는 720p·약 10분, Premium은 원본이 있으면 1080p·약 60분입니다. 한도를 넘는 길이는 그 행만 '
                                             '거절됩니다. 이 사이트는 Vimeo에 로그인하지 않습니다.'],
                                            ['MP3, 다른 사이트, 권리',
                                             '오디오(MP3)는 공개 트랙을 192 kbps로 꺼내며 영상은 남기지 않습니다. 프레임 내보내기는 없습니다. Vimeo와 '
                                             'YouTube를 같은 ZIP에 넣을 수 있습니다. 많은 작가는 다운로드를 끄거나 라이선스를 제한합니다. 권리가 있는 것만 '
                                             '저장하세요.']],
                               'faq': [('비밀번호가 걸린 영상은요?', '아니요. 비밀번호나 로그인 입력란은 없습니다.'),
                                       ('MP3 음질은요?', '192 kbps입니다.'),
                                       ('YouTube도 함께요?', '네. 목록은 하나, ZIP도 하나입니다.'),
                                       ('무료 길이는요?', '한 편당 약 10분입니다. Premium은 약 60분입니다.')]},
        '/dailymotion-downloader/': {'title': 'Dailymotion 다운로더: 공개 동영상을 한 번에',
                                     'desc': '공개 Dailymotion 동영상을 최대 33개까지 ZIP으로 저장하세요. 로그인 없이는 288p만 나오는 경우가 많고, '
                                             'Premium도 그 이상의 화질은 만들지 않습니다.',
                                     'h1': 'Dailymotion 다운로더로 <span class="m">한 번에 여러 링크</span>',
                                     'lead': '공개 Dailymotion 동영상 목록을 붙여넣고 ZIP으로 저장합니다. 로그인 없이는 원본이 288p만인 경우가 '
                                             '많습니다. Premium은 그 공개 파일보다 선명한 영상을 만들지 않습니다. 위의 같은 도구입니다.',
                                     'crumb': 'Dailymotion 다운로더',
                                     'tool': True,
                                     'howto': [('공개 링크를 복사하세요', '계정 없이 열리는 동영상 주소를 가져옵니다.'),
                                               ('목록을 만드세요', '최대 33개. 다른 사이트도 넣을 수 있습니다.'),
                                               ('ZIP을 저장하세요', '"다운로드"를 누릅니다. 받은 공개 파일이 ZIP에 들어갑니다.')],
                                     'sections': [['원본이 주는 화질만',
                                                   '로그인 없는 Dailymotion은 288p만인 경우가 많습니다. 이 도구는 그 공개 파일을 저장합니다. 무료는 '
                                                   '720p, Premium은 1080p까지 올라갈 수 있지만, 원본에 그 화질이 있을 때만입니다. Premium이 '
                                                   '더 좋은 소스를 만들지는 않습니다.'],
                                                  ['길이, MP3, 다른 사이트',
                                                   '비공개나 로그인이 필요한 영상은 건너뜁니다. 무료는 약 10분, Premium은 약 60분입니다. '
                                                   '오디오(MP3)는 192 kbps입니다. YouTube나 Vimeo도 같은 ZIP에 넣을 수 있습니다.']],
                                     'faq': [('왜 1080p가 없나요?',
                                              '로그인 없이는 288p만인 경우가 많습니다. Premium은 더 좋은 소스를 만들지 않습니다.'),
                                             ('로그인하면 화질이 올라가나요?', '이 사이트는 로그인하지 않습니다.'),
                                             ('다른 사이트도요?', '네. ZIP은 하나입니다.'),
                                             ('MP3는요?', '오디오(MP3)를 선택하세요. 192 kbps입니다.')]},
        '/imgur-downloader/': {'title': 'Imgur 다운로더: 이미지와 앨범을 한 번에',
                               'desc': '공개 Imgur 이미지, 동영상, 앨범을 최대 33개까지 ZIP으로 저장하세요. 공개 앨범은 예외로, 공개 이미지마다 파일 하나가 '
                                       '됩니다.',
                               'h1': 'Imgur 다운로더로 <span class="m">한 번에 여러 링크</span>',
                               'lead': '공개 Imgur 이미지, 동영상, 앨범을 붙여넣고 ZIP으로 저장합니다. 공개 앨범은 예외입니다. 공개된 각 이미지나 동영상이 별도 '
                                       '파일이 됩니다. 위의 같은 도구입니다.',
                               'crumb': 'Imgur 다운로더',
                               'tool': True,
                               'howto': [('이미지, 동영상 또는 앨범 링크를 복사하세요', '공개 imgur.com 주소를 가져옵니다.'),
                                         ('목록을 만드세요', '최대 33개. Reddit이나 Flickr도 넣을 수 있습니다. "자동"을 유지하세요.'),
                                         ('ZIP을 저장하세요', '"다운로드"를 누릅니다. 공개 앨범의 각 항목은 원래 순서로 별도 파일이 됩니다.')],
                               'sections': [['앨범의 예외',
                                             '많은 사이트에서는 프로필이나 보드를 링크 하나만으로 따라가지 않습니다. 공개 Imgur 앨범은 다릅니다. 공개 앨범 링크는 '
                                             '공개된 이미지나 동영상마다 파일을 만듭니다. 단품 이미지나 동영상은 파일 하나입니다. 숨겨지거나 삭제된 것은 건너뜁니다.'],
                                            ['형식과 다른 사이트',
                                             '자동은 종류에 맞춥니다. MP3는 정지 이미지를 건너뛰므로 앨범에서는 자동을 유지하세요. 여러 앨범과 단품 파일을 '
                                             '무료에서는 최대 33개의 같은 작업에 넣을 수 있습니다. Reddit이나 Flickr도 섞을 수 있습니다.']],
                               'faq': [('앨범 링크로 모든 이미지가 오나요?', '네. 로그인 없이 열리는 앨범이라면 그렇습니다.'),
                                       ('숨겨진 앨범은요?', '아니요. 이 사이트는 로그인하지 않습니다.'),
                                       ('MP3는요?', '이미지는 건너뜁니다. "자동"을 쓰세요.'),
                                       ('Reddit도 함께요?', '네. "자동"을 유지하고, ZIP은 하나입니다.')]},
        '/flickr-downloader/': {'title': 'Flickr 다운로더: 공개 사진을 모아서 저장',
                                'desc': '공개 Flickr 사진을 최대 33개까지 ZIP으로 저장하세요. 포토스트림, 앨범, 프로필은 링크 하나만으로 따라가지 않습니다.',
                                'h1': 'Flickr 다운로더로 <span class="m">한 번에 여러 링크</span>',
                                'lead': '공개 Flickr 사진 링크를 붙여넣고 이미지를 ZIP에 저장합니다. 포토스트림, 세트, 프로필 링크는 사진 전체를 가져오지 '
                                        '않습니다. 위의 같은 도구입니다.',
                                'crumb': 'Flickr 다운로더',
                                'tool': True,
                                'howto': [('각 사진 링크를 복사하세요', '사진의 flickr.com 주소를 가져옵니다. 세트나 프로필이 아닙니다.'),
                                          ('목록을 만드세요', '최대 33개. 다른 사이트도 넣을 수 있습니다. "자동"을 유지하세요.'),
                                          ('ZIP을 저장하세요', '"다운로드"를 누릅니다. 공개된 각 사진이 이미지 파일이 됩니다.')],
                                'sections': [['개별 사진만, 스트림 전체가 아님',
                                              '필요한 각 사진을 복사하세요. 포토스트림, 앨범, 프로필은 따라가지 않습니다. 비공개, 친구만, 가족만은 로그인하지 '
                                              '않으므로 건너뜁니다. 오디오(MP3)는 정지 이미지를 건너뛰므로 사진 목록에서는 고르지 마세요.'],
                                             ['라이선스와 다른 사이트',
                                              'Flickr 사진에는 Creative Commons인 것도, 모든 권리를 보유한 것도 있습니다. 라이선스를 읽으세요. '
                                              '"공개"만으로 모든 이용이 허락되는 것은 아닙니다. Imgur나 Instagram도 같은 ZIP에 넣을 수 있습니다.']],
                                'faq': [('포토스트림 전체는요?', '아니요. 각 사진 링크를 붙여넣으세요.'),
                                        ('계정이 필요하나요?', '아니요. 공개 사진만 저장됩니다.'),
                                        ('MP3는요?', '이미지는 건너뜁니다. "자동"을 유지하세요.'),
                                        ('Instagram도 함께요?', '네. ZIP은 하나입니다.')]},
        '/wikimedia-downloader/': {'title': 'Wikimedia 다운로더: 현재 파일을 한 번에',
                                   'desc': 'Wikimedia Commons나 Wikipedia에서 공개된 현재 파일을 최대 33개까지 ZIP으로 저장하세요. 이전 판, '
                                           '문서, 분류 전체는 대상이 아닙니다.',
                                   'h1': 'Wikimedia 다운로더로 <span class="m">한 번에 여러 링크</span>',
                                   'lead': 'Commons나 Wikipedia의 현재 파일 페이지 링크를 붙여넣고 ZIP으로 저장합니다. 이전 판, 문서, 분류 전체는 '
                                           '가져오지 않습니다. 위의 같은 도구입니다.',
                                   'crumb': 'Wikimedia 다운로더',
                                   'tool': True,
                                   'howto': [('파일 페이지 링크를 복사하세요',
                                              'Commons 또는 Wikipedia의 현재 파일 페이지를 엽니다. 분류나 문서가 아닙니다.'),
                                             ('목록을 만드세요', '최대 33개 파일 링크. "자동"을 유지하세요.'),
                                             ('ZIP을 저장하세요', '"다운로드"를 누릅니다. 각 링크의 현재 파일이 보관 파일에 들어갑니다.')],
                                   'sections': [['현재 파일만, 이력이 아님',
                                                 '파일 페이지가 로그인 없이 보여주는 파일을 저장합니다. 이전 판은 오지 않습니다. 문서나 분류 링크는 내용을 '
                                                 '한꺼번에 가져오지 않습니다. 필요한 각 파일 페이지를 붙여넣으세요.'],
                                                ['종류와 라이선스',
                                                 'Commons의 대부분은 이미지이며 이미지로 저장됩니다. 동영상이 있으면 자동은 동영상 파일로 둘 수 있습니다. '
                                                 '많은 파일이 자유 라이선스이지만, 표시, 동일조건, 그 밖의 조건이 붙을 수 있습니다. 이 사이트는 라이선스 작업을 '
                                                 '대신하지 않습니다. 파일 페이지의 라이선스를 읽고 사용하세요.']],
                                   'faq': [('분류 링크로 모든 파일이 오나요?', '아니요. 각 파일 페이지 링크가 필요합니다.'),
                                           ('이전 판은요?', '아니요. 현재 파일만입니다.'),
                                           ('문서 링크는요?', '문서 내용은 따라가지 않습니다.'),
                                           ('다른 사이트도요?', '네. "자동"을 유지하고, ZIP은 하나입니다.')]}},
 'pl': {'/instagram-downloader/': {'title': 'Downloader Instagram: Reels i zdjęcia hurtowo',
                                   'desc': 'Publiczne Reels, filmy, zdjęcia i karuzele z Instagrama, do 33 w '
                                           'ZIP-ie. Stories i Highlights odpadają. Inne serwisy możesz dodać do '
                                           'listy.',
                                   'h1': 'Downloader Instagram do <span class="m">wielu linków naraz</span>',
                                   'lead': 'Wklej publiczne Reels, filmy, zdjęcia i karuzele, potem zapisz jeden '
                                           'ZIP. Strona nie loguje się do Instagrama, więc prywatne konta, Stories '
                                           'i Highlights odpadają. To samo narzędzie jest powyżej.',
                                   'crumb': 'Downloader Instagram',
                                   'tool': True,
                                   'howto': [('Skopiuj publiczny post',
                                              'Z udostępniania albo „Kopiuj link” weź adres, który otworzy każdy.'),
                                             ('Zrób listę',
                                              'Do 33 pozycji. Przy Reels i zdjęciach zostaw „Auto (film lub '
                                              'zdjęcia)”.'),
                                             ('Zapisz ZIP',
                                              'Naciśnij „Pobierz”. Reels to MP4, zdjęcia to obrazy, a każdy slajd '
                                              'karuzeli to osobny plik.')],
                                   'sections': [['Publiczne Reels, zdjęcia i karuzele',
                                                 'Tylko posty, które da się otworzyć. Prywatne, widoczne po '
                                                 'zalogowaniu, Stories i Highlights są pomijane. Czego '
                                                 'przeglądarka nie otworzy bez konta, tego nie otworzy też to '
                                                 'narzędzie.'],
                                                ['Format i jakość',
                                                 'Auto dzieli pliki według rodzaju. Karuzela zapisuje publiczne '
                                                 'slajdy w oryginalnej kolejności. Dźwięk (MP3) bierze tylko '
                                                 'dźwięk filmu w 192 kbps i pomija zdjęcia. Darmowo film ma 720p i '
                                                 'około 10 minut, Premium dochodzi do 1080p i około 60 minut, gdy '
                                                 'jest w źródle, ale prywatnych postów nie otworzy żaden plan.'],
                                                ['Inne serwisy w tym samym ZIP-ie',
                                                 'Możesz dodać YouTube Shorts albo TikToka. Downloader Instagrama '
                                                 'na jeden link tego nie pozwala.']],
                                   'faq': [('Stories albo Highlights?', 'Nie. Strona się nie loguje.'),
                                           ('Czy karuzela się rozdziela?',
                                            'Tak. W Autcie każdy publiczny slajd idzie osobno, w tej samej '
                                            'kolejności.'),
                                           ('Inne serwisy razem?', 'Tak. Jedna lista, jeden ZIP.'),
                                           ('MP3 i zdjęcia?', 'MP3 pomija zdjęcia. Gdy są zdjęcia, zostaw Auto.')]},
        '/tiktok-downloader/': {'title': 'Downloader TikTok: często bez znaku wodnego',
                                'desc': 'Publiczne filmy i slajdy TikToka, do 33 w ZIP-ie. Gdy jest plik '
                                        'odtwarzacza, często bez znaku wodnego. Inne serwisy możesz dodać do '
                                        'listy.',
                                'h1': 'Downloader TikTok do <span class="m">wielu linków naraz</span>',
                                'lead': 'Wklej listę publicznych filmów lub slajdów TikToka i zapisz ZIP. Gdy '
                                        'TikTok oddaje plik odtwarzacza, często nie ma znaku wodnego. To nie jest '
                                        'narzędzie na jeden link. To samo pole jest powyżej.',
                                'crumb': 'Downloader TikTok',
                                'tool': True,
                                'howto': [('Skopiuj link', 'Z udostępniania. Działa vm.tiktok.com i tiktok.com.'),
                                          ('Wklej listę', 'Do 33 pozycji. Możesz dodać YouTube i inne serwisy.'),
                                          ('Zapisz ZIP',
                                           'W Autcie film to MP4, slajd to obraz. Naciśnij „Pobierz”.')],
                                'sections': [['Jakie linki TikToka działają',
                                              'Publiczne filmy i slajdy ze zdjęciami. Krótki i zwykły link są '
                                              'przyjmowane. Prywatne, usunięte albo wymagające logowania są '
                                              'pomijane. Stories nie są obsługiwane. Sam profil nie otwiera całej '
                                              'zawartości.'],
                                             ['Jak jest ze znakiem wodnym',
                                              'W aplikacji logo bywa widoczne. Plik odtwarzacza często jest '
                                              'czystym MP4. To narzędzie bierze właśnie ten plik. Nie zamazuje '
                                              'logo. Jeśli TikTok odda tylko wersję z logo, taką dostaniesz. Nie '
                                              'ma przełącznika „zawsze czysta kopia”.'],
                                             ['Slajdy i inne serwisy',
                                              'W Autcie publiczny slajd to osobny plik na każdą klatkę. MP3 pomija '
                                              'nieruchome zdjęcia, więc przy slajdach zostaw Auto. Darmowo: 720p, '
                                              'około 10 minut, około 120 linków na godzinę. Instagram i YouTube '
                                              'mogą być w tym samym ZIP-ie.']],
                                'faq': [('Zawsze bez znaku wodnego?',
                                         'Nie. Bierzemy plik odtwarzacza, często czysty, ale bez gwarancji.'),
                                        ('Slajdy?', 'W Autcie każdy publiczny slajd to osobny plik.'),
                                        ('Tylko TikTok?', 'Nie. Do jednego zadania możesz dodać 12 serwisów.'),
                                        ('Stories?', 'Nieobsługiwane. Strona się nie loguje.')]},
        '/youtube-downloader/': {'title': 'Downloader YouTube: filmy i Shorts hurtowo',
                                 'desc': 'Publiczne filmy i Shorts z YouTube, do 33 w ZIP-ie. Playlisty strona nie '
                                         'przegląda. MP4 albo MP3 (192 kbps). Inne serwisy możesz dodać do listy.',
                                 'h1': 'Downloader YouTube do <span class="m">wielu linków naraz</span>',
                                 'lead': 'Wklej listę publicznych filmów albo Shorts i zapisz jeden ZIP. Darmowo '
                                         'do 33 pozycji i 720p. Pionowy Short ma limit na krótszym boku '
                                         '(720×1280). Link do playlisty albo kanału nie ściąga całej zawartości. '
                                         'To samo narzędzie jest powyżej.',
                                 'crumb': 'Downloader YouTube',
                                 'tool': True,
                                 'howto': [('Skopiuj link każdego filmu',
                                            'Z udostępniania. watch, youtu.be i Shorts to tu ten sam rodzaj.'),
                                           ('Zrób listę',
                                            '„+ Dodaj link” albo kilka adresów w jednym polu. Link playlisty to '
                                            'tylko ten jeden film.'),
                                           ('Wybierz format i zapisz',
                                            'Auto albo MP4 to obraz, Dźwięk (MP3) to tylko dźwięk (192 kbps). '
                                            'Naciśnij „Pobierz” i zapisz ZIP.')],
                                 'sections': [['Jakie linki YouTube działają',
                                               'Publiczne watch, youtu.be i youtube.com/shorts. Film z playlisty '
                                               'zapisuje tylko ten film. Całego kanału ani playlisty strona nie '
                                               'przegląda. Ograniczenie wieku wymagające logowania Google, treści '
                                               'dla członków i prywatne filmy są pomijane.'],
                                              ['Jakość, długość, Shorts',
                                               'Darmowo do 720p. Shorts zostaje pionowy, limit to krótszy bok. '
                                               'Premium dochodzi do 1080p, gdy jest w źródle. Powyżej około 10 '
                                               'minut za darmo albo około 60 w Premium odrzucany jest tylko ten '
                                               'wiersz. Możesz też wybrać 480p albo 360p. Gdy obraz i dźwięk są '
                                               'osobno, narzędzie składa jeden MP4.'],
                                              ['Inne serwisy w tym samym zadaniu',
                                               'TikTok, Instagram i Vimeo mogą być w tym samym ZIP-ie. Gdy są '
                                               'zdjęcia, zostaw Auto. MP3 pomija zdjęcia.']],
                                 'faq': [('Playlista jednym linkiem?',
                                          'Nie. Wklej link każdego filmu. Darmowo do 33 pozycji.'),
                                         ('Shorts i długi film w jednym ZIP-ie?', 'Tak. Shorts zostaje pionowy.'),
                                         ('Filmy z ograniczeniem wieku?',
                                          'Te, które wymagają logowania Google, są pomijane.'),
                                         ('Jakość MP3?', '192 kbps z publicznej ścieżki.')]},
        '/facebook-downloader/': {'title': 'Downloader Facebook: jeden publiczny film',
                                  'desc': 'Publiczne filmy i zdjęcia z Facebooka, do 33 w ZIP-ie. Film to jeden '
                                          'najlepszy plik (HD, jeśli jest). Treści prywatne i grupowe odpadają.',
                                  'h1': 'Downloader Facebook do <span class="m">wielu linków naraz</span>',
                                  'lead': 'Wklej listę publicznych filmów albo zdjęć z Facebooka i zapisz ZIP. '
                                          'Strona się nie loguje, więc posty tylko dla znajomych i zamknięte grupy '
                                          'odpadają. To samo narzędzie jest powyżej.',
                                  'crumb': 'Downloader Facebook',
                                  'tool': True,
                                  'howto': [('Skopiuj publiczny link',
                                             'Z udostępniania skopiuj facebook.com albo fb.watch. W oknie '
                                             'incognito sprawdź, czy otwiera się bez logowania.'),
                                            ('Zrób listę',
                                             'Do 33 pozycji. YouTube i Instagram mogą być w tym samym zadaniu.'),
                                            ('Zapisz ZIP',
                                             'W Autcie film to MP4, zdjęcie to obraz. Naciśnij „Pobierz”.')],
                                  'sections': [['Tylko publiczne posty, jeden najlepszy plik',
                                                'Działają filmy i zdjęcia, które otworzy każdy. Publiczne Reels są '
                                                'traktowane jak film. Treści tylko dla znajomych, zamknięte grupy '
                                                'i to, co widać po zalogowaniu, są pomijane. Stories nie są '
                                                'obsługiwane. Z publicznego filmu zapisujemy jeden plik, w '
                                                'najlepszej jakości (HD, jeśli jest), nie SD i HD naraz. Gdy obraz '
                                                'i dźwięk są osobno, serwer składa jeden MP4.'],
                                               ['Zdjęcia, limity, centra danych',
                                                'W Autcie zdjęcie zostaje obrazem. Jeden link albumu nie otwiera '
                                                'całości. Darmowo 720p i około 10 minut. Facebook często odrzuca '
                                                'adresy centrów danych i to jest rzeczywisty limit. Powód widać w '
                                                'wierszu. Hasło nic tu nie otworzy.']],
                                  'faq': [('Czy potrzebuję konta?', 'Nie. Zapisują się tylko publiczne posty.'),
                                          ('SD i HD naraz?', 'Nie. Jeden najlepszy plik. HD, jeśli jest.'),
                                          ('Cały album?', 'Nie. Wklej link każdego posta.'),
                                          ('Dlaczego Facebook często się zatrzymuje?',
                                           'Często odrzuca adresy centrów danych. Powód widać w wierszu.')]},
        '/twitter-downloader/': {'title': 'Downloader X (Twitter): filmy i zdjęcia hurtowo',
                                 'desc': 'Filmy i zdjęcia z publicznych postów X (dawniej Twitter), do 33 w '
                                         'ZIP-ie. Działa x.com i twitter.com. Chronione konta odpadają.',
                                 'h1': 'Downloader X do <span class="m">wielu linków naraz</span>',
                                 'lead': 'Wklej listę publicznych postów X (dawniej Twitter). Film trafia do ZIP-a '
                                         'jako MP4, zdjęcie jako obraz. Chronione konta się nie otworzą. To samo '
                                         'narzędzie jest powyżej.',
                                 'crumb': 'Downloader X',
                                 'tool': True,
                                 'howto': [('Skopiuj link posta', 'Z udostępniania. Działa x.com i twitter.com.'),
                                           ('Wklej listę',
                                            'Do 33 pozycji. Żeby zostać przy filmie i zdjęciach, zostaw Auto.'),
                                           ('Zapisz ZIP',
                                            'Naciśnij „Pobierz”. Przy kilku zdjęciach każde to osobny plik.')],
                                 'sections': [['Jakie linki X działają',
                                               'Przyjmujemy x.com i twitter.com publicznych postów. Sam tekst nie '
                                               'daje pliku, ten wiersz trafia do failures.txt. Chronione konta i '
                                               'posty widoczne po zalogowaniu są pomijane.'],
                                              ['Film, zdjęcia, profil nie jest przeglądany',
                                               'Film darmowo to MP4 do 720p. Załączone zdjęcia idą osobno, w tej '
                                               'samej kolejności. Wątku ani całego profilu jeden link nie otwiera. '
                                               'Wklej do 33 potrzebnych postów. Instagram i Reddit mogą być w tym '
                                               'samym ZIP-ie.']],
                                 'faq': [('x.com i twitter.com?', 'Tak, oba.'),
                                         ('Post z wieloma zdjęciami?',
                                          'Każde publiczne zdjęcie to osobny plik, w tej samej kolejności.'),
                                         ('Chronione konto?', 'Nie. Strona się nie loguje.'),
                                         ('Cały profil?', 'Nie. Wklej link każdego potrzebnego posta.')]},
        '/pinterest-downloader/': {'title': 'Downloader Pinterest: zapis pinów hurtowo',
                                   'desc': 'Publiczne piny Pinteresta (obrazy, karuzele, filmy), do 33 w ZIP-ie. '
                                           'Całej tablicy ani profilu strona nie przegląda.',
                                   'h1': 'Downloader Pinterest do <span class="m">wielu linków naraz</span>',
                                   'lead': 'Wklej linki publicznych pinów i zapisz obrazy, slajdy karuzeli albo '
                                           'filmy w ZIP-ie. Link tablicy albo profilu nie ściąga wszystkich pinów. '
                                           'To samo narzędzie jest powyżej.',
                                   'crumb': 'Downloader Pinterest',
                                   'tool': True,
                                   'howto': [('Skopiuj link każdego pina',
                                              'Otwórz stronę publicznego pina, nie tablicy ani profilu.'),
                                             ('Zrób listę', 'Do 33 pinów. Możesz dodać inne serwisy. Zostaw Auto.'),
                                             ('Zapisz ZIP',
                                              'Naciśnij „Pobierz”. Obraz zostaje obrazem, film MP4.')],
                                   'sections': [['Piny, nie cała tablica',
                                                 'Skopiuj adres każdego potrzebnego pina. Tablic, profili i '
                                                 'wyników wyszukiwania strona nie przegląda. Pina, który Pinterest '
                                                 'pokazuje dopiero po zalogowaniu, tu też nie otworzysz.'],
                                                ['Obrazy, karuzele, filmy i prawa',
                                                 'Auto zapisuje według rodzaju. Film darmowo to MP4 do 720p. Sam '
                                                 'dźwięk to Dźwięk (MP3), 192 kbps. Karuzela bywa rozdzielana na '
                                                 'slajdy. „Publiczny pin” to nie zgoda na ponowne pinowanie ani '
                                                 'użytek komercyjny. Zapisuj tylko to, do czego masz prawo.']],
                                   'faq': [('Cała tablica jednym linkiem?', 'Nie. Wklej link każdego pina.'),
                                           ('Obrazy i filmy w jednym ZIP-ie?', 'Tak, w Autcie.'),
                                           ('Tylko dźwięk?', 'Wybierz Dźwięk (MP3), 192 kbps.'),
                                           ('Piny wymagające logowania?',
                                            'Nie otworzą się. Strona nie wchodzi do Pinteresta.')]},
        '/reddit-downloader/': {'title': 'Downloader Reddit: filmy i obrazy hurtowo',
                                'desc': 'Publiczne filmy, obrazy i galerie z Reddita, do 33 w ZIP-ie. Sam tekst '
                                        'nie daje pliku. Inne serwisy możesz dodać do tej samej listy.',
                                'h1': 'Downloader Reddit do <span class="m">wielu linków naraz</span>',
                                'lead': 'Wklej listę publicznych postów z Reddita i zapisz film, obrazy albo '
                                        'slajdy galerii w ZIP-ie. Sam tekst nie daje pliku. To samo narzędzie jest '
                                        'powyżej.',
                                'crumb': 'Downloader Reddit',
                                'tool': True,
                                'howto': [('Skopiuj link posta',
                                           'Weź publiczny adres reddit.com albo krótki link, który pokazuje '
                                           'Reddit.'),
                                          ('Zrób listę',
                                           'Do 33 pozycji. Możesz dodać galerie i inne serwisy. Zostaw Auto.'),
                                          ('Zapisz ZIP',
                                           'Naciśnij „Pobierz”. Każdy slajd galerii to osobny plik.')],
                                'sections': [['Tylko media, nie cała społeczność',
                                              'Działają filmy, obrazy i galerie. Sam tekst albo sam link nie daje '
                                              'pliku: ten wiersz trafia do failures.txt, reszta idzie dalej. '
                                              'Prywatne, usunięte i wymagające logowania są pomijane. Subredditu, '
                                              'profilu ani komentarzy jeden link nie otwiera.'],
                                             ['Galerie i inne serwisy',
                                              'W Autcie publiczna galeria daje plik na każdy obraz albo film, w '
                                              'oryginalnej kolejności. MP3 pomija nieruchome zdjęcia, więc przy '
                                              'galeriach zostaw Auto. Imgur, Flickr i YouTube mogą być w tym samym '
                                              'ZIP-ie.']],
                                'faq': [('Czy potrzebuję konta?', 'Nie. Zapisują się tylko publiczne posty.'),
                                        ('Galeria?',
                                         'Każdy publiczny element to osobny plik, w tej samej kolejności.'),
                                        ('Sam tekst?', 'Plik nie powstaje, wiersz trafia do failures.txt.'),
                                        ('Cała społeczność?', 'Nie. Wklej link każdego posta.')]},
        '/vimeo-downloader/': {'title': 'Downloader Vimeo: publiczne filmy hurtowo',
                               'desc': 'Publiczne filmy Vimeo, do 33 pozycji, MP4 albo MP3 w ZIP-ie. Filmy z '
                                       'hasłem i prywatne odpadają. Inne serwisy możesz dodać do listy.',
                               'h1': 'Downloader Vimeo do <span class="m">wielu linków naraz</span>',
                               'lead': 'Wklej listę publicznych filmów Vimeo i zapisz MP4 albo MP3 w ZIP-ie. Filmy '
                                       'z hasłem, prywatne i wymagające logowania są pomijane. To samo narzędzie '
                                       'jest powyżej.',
                               'crumb': 'Downloader Vimeo',
                               'tool': True,
                               'howto': [('Skopiuj publiczny link vimeo.com',
                                          'Weź adres filmu, który gra bez logowania.'),
                                         ('Zrób listę', 'Do 33 pozycji. YouTube może być w tym samym zadaniu.'),
                                         ('Zapisz ZIP',
                                          'Auto albo MP4 to obraz, Dźwięk (MP3) to tylko dźwięk (192 kbps).')],
                               'sections': [['Jakość i długość publicznych filmów',
                                             'Darmowo 720p i około 10 minut, Premium 1080p i około 60 minut, gdy '
                                             'jest w źródle. Dłuższy film odrzuca tylko ten wiersz. Strona nie '
                                             'loguje się do Vimeo.'],
                                            ['MP3, inne serwisy, prawa',
                                             'Dźwięk (MP3) wyciąga publiczną ścieżkę w 192 kbps i nie zostawia '
                                             'obrazu. Klatek nie eksportujemy. Vimeo i YouTube mogą być w jednym '
                                             'ZIP-ie. Wielu autorów wyłącza pobieranie albo ogranicza licencję. '
                                             'Zapisuj tylko to, do czego masz prawo.']],
                               'faq': [('Film z hasłem?', 'Nie. Nie ma pola na hasło ani logowanie.'),
                                       ('Jakość MP3?', '192 kbps.'),
                                       ('YouTube razem?', 'Tak. Jedna lista, jeden ZIP.'),
                                       ('Darmowa długość?', 'Około 10 minut na film. Premium około 60.')]},
        '/dailymotion-downloader/': {'title': 'Downloader Dailymotion: publiczne filmy hurtowo',
                                     'desc': 'Publiczne filmy Dailymotion, do 33 w ZIP-ie. Bez logowania często '
                                             'jest tylko 288p, a Premium ostrego źródła nie wymyśla.',
                                     'h1': 'Downloader Dailymotion do <span class="m">wielu linków naraz</span>',
                                     'lead': 'Wklej listę publicznych filmów Dailymotion i zapisz ZIP. Bez '
                                             'logowania źródło często daje tylko 288p. Premium nie zrobi ostrego '
                                             'obrazu ponad ten publiczny plik. To samo narzędzie jest powyżej.',
                                     'crumb': 'Downloader Dailymotion',
                                     'tool': True,
                                     'howto': [('Skopiuj publiczny link',
                                                'Weź adres filmu, który otwiera się bez konta.'),
                                               ('Zrób listę', 'Do 33 pozycji. Możesz dodać inne serwisy.'),
                                               ('Zapisz ZIP',
                                                'Naciśnij „Pobierz”. Do ZIP-a trafia otrzymany publiczny plik.')],
                                     'sections': [['Tylko jakość ze źródła',
                                                   'Bez logowania Dailymotion często daje tylko 288p. To narzędzie '
                                                   'zapisuje ten publiczny plik. Darmowo można dojść do 720p, w '
                                                   'Premium do 1080p, ale tylko gdy taka jakość jest w źródle. '
                                                   'Premium lepszego źródła nie tworzy.'],
                                                  ['Długość, MP3, inne serwisy',
                                                   'Prywatne i wymagające logowania filmy są pomijane. Darmowo '
                                                   'około 10 minut, Premium około 60. Dźwięk (MP3) to 192 kbps. '
                                                   'YouTube i Vimeo mogą być w tym samym ZIP-ie.']],
                                     'faq': [('Dlaczego nie ma 1080p?',
                                              'Bez logowania często jest tylko 288p. Premium lepszego źródła nie '
                                              'tworzy.'),
                                             ('Czy logowanie podniesie jakość?', 'Ta strona się nie loguje.'),
                                             ('Inne serwisy?', 'Tak. Jeden ZIP.'),
                                             ('MP3?', 'Wybierz Dźwięk (MP3), 192 kbps.')]},
        '/imgur-downloader/': {'title': 'Downloader Imgur: obrazy i albumy hurtowo',
                               'desc': 'Publiczne obrazy, filmy i albumy Imgura, do 33 w ZIP-ie. Publiczny album '
                                       'to wyjątek: jeden plik na każde publiczne zdjęcie.',
                               'h1': 'Downloader Imgur do <span class="m">wielu linków naraz</span>',
                               'lead': 'Wklej publiczne obrazy, filmy albo albumy Imgura i zapisz ZIP. Publiczny '
                                       'album jest wyjątkiem: każde publiczne zdjęcie albo film to osobny plik. To '
                                       'samo narzędzie jest powyżej.',
                               'crumb': 'Downloader Imgur',
                               'tool': True,
                               'howto': [('Skopiuj link obrazu, filmu albo albumu',
                                          'Weź publiczny adres imgur.com.'),
                                         ('Zrób listę',
                                          'Do 33 pozycji. Możesz dodać Reddita albo Flickra. Zostaw Auto.'),
                                         ('Zapisz ZIP',
                                          'Naciśnij „Pobierz”. Elementy publicznego albumu idą osobno, w tej samej '
                                          'kolejności.')],
                               'sections': [['Wyjątek albumu',
                                             'W większości serwisów profil albo tablica nie otwiera się jednym '
                                             'linkiem. Publiczny album Imgura jest inny: link albumu daje plik na '
                                             'każde publiczne zdjęcie albo film. Pojedynczy obraz albo film to '
                                             'jeden plik. Ukryte i usunięte elementy są pomijane.'],
                                            ['Format i inne serwisy',
                                             'Auto dobiera typ. MP3 pomija nieruchome zdjęcia, więc przy albumach '
                                             'zostaw Auto. Kilka albumów i pojedynczych plików możesz wrzucić do '
                                             'jednego zadania, darmowo do 33 linków. Reddit i Flickr też można '
                                             'dodać.']],
                               'faq': [('Czy link albumu da wszystkie zdjęcia?',
                                        'Tak, jeśli album otwiera się bez logowania.'),
                                       ('Ukryty album?', 'Nie. Strona się nie loguje.'),
                                       ('MP3?', 'Zdjęcia są pomijane. Użyj Auta.'),
                                       ('Reddit razem?', 'Tak. Zostaw Auto, jeden ZIP.')]},
        '/flickr-downloader/': {'title': 'Downloader Flickr: publiczne zdjęcia hurtowo',
                                'desc': 'Publiczne zdjęcia Flickra, do 33 w ZIP-ie. Photostreamu, albumu ani '
                                        'profilu jeden link nie otwiera.',
                                'h1': 'Downloader Flickr do <span class="m">wielu linków naraz</span>',
                                'lead': 'Wklej linki publicznych zdjęć Flickra i zapisz obrazy w ZIP-ie. Link '
                                        'photostreamu, zestawu albo profilu nie ściąga wszystkich zdjęć. To samo '
                                        'narzędzie jest powyżej.',
                                'crumb': 'Downloader Flickr',
                                'tool': True,
                                'howto': [('Skopiuj link każdego zdjęcia',
                                           'Weź adres flickr.com zdjęcia, nie zestawu ani profilu.'),
                                          ('Zrób listę', 'Do 33 pozycji. Możesz dodać inne serwisy. Zostaw Auto.'),
                                          ('Zapisz ZIP',
                                           'Naciśnij „Pobierz”. Każde publiczne zdjęcie to plik obrazu.')],
                                'sections': [['Pojedyncze zdjęcia, nie cały strumień',
                                              'Skopiuj każde potrzebne zdjęcie. Photostreamu, albumu ani profilu '
                                              'strona nie przegląda. Prywatne, tylko dla znajomych i tylko dla '
                                              'rodziny są pomijane, bo strona się nie loguje. Dźwięk (MP3) pomija '
                                              'nieruchome zdjęcia, więc przy liście zdjęć go nie wybieraj.'],
                                             ['Licencja i inne serwisy',
                                              'Na Flickrze są zdjęcia Creative Commons i takie, które zachowują '
                                              'wszystkie prawa. Przeczytaj licencję. „Publiczne” samo w sobie nie '
                                              'zezwala na każdy użytek. Imgur i Instagram mogą być w tym samym '
                                              'ZIP-ie.']],
                                'faq': [('Cały photostream?', 'Nie. Wklej link każdego zdjęcia.'),
                                        ('Czy potrzebuję konta?', 'Nie. Zapisują się tylko publiczne zdjęcia.'),
                                        ('MP3?', 'Zdjęcia są pomijane. Zostaw Auto.'),
                                        ('Instagram razem?', 'Tak. Jeden ZIP.')]},
        '/wikimedia-downloader/': {'title': 'Downloader Wikimedia: bieżące pliki hurtowo',
                                   'desc': 'Bieżące publiczne pliki z Wikimedia Commons albo Wikipedii, do 33 w '
                                           'ZIP-ie. Stare wersje, artykuły i całe kategorie odpadają.',
                                   'h1': 'Downloader Wikimedia do <span class="m">wielu linków naraz</span>',
                                   'lead': 'Wklej linki bieżących stron plików na Commons albo Wikipedii i zapisz '
                                           'ZIP. Starych wersji, artykułów i całych kategorii strona nie pobiera. '
                                           'To samo narzędzie jest powyżej.',
                                   'crumb': 'Downloader Wikimedia',
                                   'tool': True,
                                   'howto': [('Skopiuj link strony pliku',
                                              'Otwórz bieżącą stronę pliku na Commons albo Wikipedii, nie '
                                              'kategorię ani artykuł.'),
                                             ('Zrób listę', 'Do 33 linków plików. Zostaw Auto.'),
                                             ('Zapisz ZIP',
                                              'Naciśnij „Pobierz”. Bieżący plik z każdego linku trafia do '
                                              'archiwum.')],
                                   'sections': [['Tylko bieżący plik, nie historia',
                                                 'Zapisujemy plik, który strona pliku pokazuje bez logowania. '
                                                 'Stare wersje nie przychodzą. Link artykułu albo kategorii nie '
                                                 'otwiera całej zawartości. Wklej każdą potrzebną stronę pliku.'],
                                                ['Rodzaj i licencja',
                                                 'Większość plików Commons to obrazy i tak są zapisywane. Gdy jest '
                                                 'film, Auto może zostawić plik wideo. Wiele plików ma wolną '
                                                 'licencję, ale bywa wymóg oznaczenia, share-alike i inne warunki. '
                                                 'Ta strona nie załatwia licencji za Ciebie. Przeczytaj licencję '
                                                 'na stronie pliku, zanim użyjesz pliku.']],
                                   'faq': [('Czy link kategorii da wszystkie pliki?',
                                            'Nie. Potrzebny jest link każdej strony pliku.'),
                                           ('Stara wersja?', 'Nie. Tylko bieżący plik.'),
                                           ('Link artykułu?', 'Treści artykułu strona nie przegląda.'),
                                           ('Inne serwisy?', 'Tak. Zostaw Auto, jeden ZIP.')]}},
 'nl': {'/instagram-downloader/': {'title': 'Instagram-downloader: Reels, foto’s en carrousels',
                                   'desc': 'Openbare Reels, video’s, foto’s en carrousels, tot 33 in een ZIP. '
                                           'Stories en Highlights vallen af. Andere sites kun je aan dezelfde '
                                           'lijst toevoegen.',
                                   'h1': 'Instagram-downloader voor <span class="m">meerdere links tegelijk</span>',
                                   'lead': 'Plak openbare Reels, video’s, foto’s en carrousels en sla één ZIP op. '
                                           'De site logt niet in op Instagram, dus privé-accounts, Stories en '
                                           'Highlights vallen af. Hetzelfde hulpmiddel staat hierboven.',
                                   'crumb': 'Instagram-downloader',
                                   'tool': True,
                                   'howto': [('Kopieer een openbare Instagram-link',
                                              'Kopieer het adres van een openbare Reel, post, foto of carrousel. '
                                              'Een profiellink haalt niet alle posts op.'),
                                             ('Zet de links in de lijst',
                                              'Druk op “+ Link toevoegen” of plak meerdere adressen in één veld, '
                                              'tot 33 op de gratis site.'),
                                             ('Download de ZIP',
                                              'Laat “Auto (video of foto’s)” staan, druk op “Downloaden” en bewaar '
                                              'het archief in de browser.')],
                                   'sections': [['Wat je van Instagram kunt bewaren',
                                                 'Openbare Reels, video’s, foto’s en carrousels. Een carrousel '
                                                 'geeft een bestand per openbare dia. Stories en Highlights worden '
                                                 'niet ondersteund, omdat de site niet inlogt. Privé-accounts en '
                                                 'content alleen voor volgers vallen ook af.'],
                                                ['Bulk, niet één link per keer',
                                                 'Tot 33 Instagram-links vormen één taak, en je kunt YouTube, '
                                                 'TikTok of andere ondersteunde sites in dezelfde lijst zetten. '
                                                 'Geslaagde bestanden komen in één ZIP; een mislukte rij staat in '
                                                 'failures.txt.'],
                                                ['Kwaliteit, formaat en limieten',
                                                 'Gratis tot 720p en ongeveer 10 minuten. Kies Audio (MP3) alleen '
                                                 'als je het openbare spoor van een video wilt; stilstaande foto’s '
                                                 'en dia’s worden dan overgeslagen. Laat Auto aan als de lijst '
                                                 'foto’s bevat. Premium verhoogt het aantal, 1080p en de duur; zie '
                                                 'de prijzen.']],
                                   'faq': [('Werken Stories of Highlights?',
                                            'Nee. De site logt niet in, dus die opent ze niet.'),
                                           ('En een heel profiel?',
                                            'Nee. Plak de link van elke post die je nodig hebt.'),
                                           ('Carrousel: één bestand of meer?', 'Eén bestand per openbare dia.'),
                                           ('Kan ik andere sites mengen?', 'Ja. Ze komen in dezelfde ZIP.')]},
        '/tiktok-downloader/': {'title': 'TikTok-downloader: vaak zonder watermerk',
                                'desc': 'Openbare TikTok-video’s en dia’s, tot 33 in een ZIP. Als er een '
                                        'afspeelbestand is, vaak zonder watermerk. Andere sites kun je aan de '
                                        'lijst toevoegen.',
                                'h1': 'TikTok-downloader voor <span class="m">meerdere links tegelijk</span>',
                                'lead': 'Plak een lijst openbare TikTok-video’s of dia’s en sla de ZIP op. Als '
                                        'TikTok een afspeelbestand geeft, zit er vaak geen watermerk op. Dit is '
                                        'geen tool voor één link. Hetzelfde veld staat hierboven.',
                                'crumb': 'TikTok-downloader',
                                'tool': True,
                                'howto': [('Kopieer een openbare TikTok-link',
                                           'Kopieer het adres van een openbare video of fotodia. Een profiel- of '
                                           'collectielink haalt niet alles op.'),
                                          ('Maak een lijst',
                                           'Tot 33 items op de gratis site. Je mag andere sites in dezelfde lijst '
                                           'zetten.'),
                                          ('Bewaar de ZIP',
                                           'Laat Auto staan of kies Video (MP4) of Audio (MP3), druk op '
                                           '“Downloaden” en sla het archief op.')],
                                'sections': [['Vaak zonder watermerk, als het afspeelbestand er is',
                                              'Als TikTok een afspeelbestand teruggeeft, komt de video vaak zonder '
                                              'watermerk in de ZIP. Dat is geen garantie voor elk item: als alleen '
                                              'een versie met watermerk publiek beschikbaar is, kan dat het '
                                              'bestand zijn dat je krijgt.'],
                                             ['Video’s en fotodia’s',
                                              'Openbare video’s worden MP4. Openbare fotoposts geven een '
                                              'afbeelding per dia. Audio (MP3) haalt het openbare spoor van een '
                                              'video als 192 kbps en slaat stilstaande dia’s over. Bij een lijst '
                                              'met foto’s laat je Auto aan.'],
                                             ['Limieten en wat afvalt',
                                              'Gratis 33 links, 720p en ongeveer 10 minuten. Privévideo’s en '
                                              'content die een account nodig heeft, vallen af. Een mislukte rij '
                                              'blijft zichtbaar; de rest gaat de ZIP in.']],
                                'faq': [('Is het bestand altijd zonder watermerk?',
                                         'Vaak wel, als er een afspeelbestand is. Het is geen garantie voor elke '
                                         'link.'),
                                        ('Fotodia’s ook?', 'Ja, in Auto. Elk openbaar beeld wordt een bestand.'),
                                        ('En een heel profiel?', 'Nee. Plak elke video- of diapost apart.'),
                                        ('Andere sites in dezelfde ZIP?',
                                         'Ja. Laat Auto aan als er foto’s bij zitten.')]},
        '/youtube-downloader/': {'title': 'YouTube-downloader: video’s en Shorts in bulk',
                                 'desc': 'Openbare YouTube-video’s en Shorts, tot 33, als MP4 of MP3 in een ZIP. '
                                         'Een playlistlink opent niet de hele lijst. Andere sites kun je '
                                         'toevoegen.',
                                 'h1': 'YouTube-downloader voor <span class="m">meerdere video’s tegelijk</span>',
                                 'lead': 'Plak openbare YouTube-video’s en Shorts, tot 33 op de gratis site, en '
                                         'download één ZIP. Een link naar een afspeellijst of kanaal loopt niet de '
                                         'hele collectie af. Hetzelfde hulpmiddel staat hierboven.',
                                 'crumb': 'YouTube-downloader',
                                 'tool': True,
                                 'howto': [('Kopieer de videolink',
                                            'Kopieer het adres van een openbare video of Short. Plak niet alleen '
                                            'de afspeellijst of het kanaal als je alle items wilt.'),
                                           ('Zet tot 33 links in de lijst',
                                            'Gebruik “+ Link toevoegen” of plak meerdere adressen in één veld. '
                                            'Andere sites mogen in dezelfde lijst.'),
                                           ('Kies MP4 of MP3 en download',
                                            'Laat Auto of Video (MP4) staan, of kies Audio (MP3) voor 192 kbps, en '
                                            'druk op “Downloaden”.')],
                                 'sections': [['Video’s en Shorts, geen hele afspeellijst',
                                               'Elke openbare video of Short heeft een eigen link in de lijst. Een '
                                               'playlist- of kanaallink opent niet alle items. Shorts vallen onder '
                                               'dezelfde 720p-limiet op de korte zijde: een verticale Short is tot '
                                               '720×1280.'],
                                              ['MP4 of MP3',
                                               'Auto of Video (MP4) bewaart de video. Audio (MP3) haalt het '
                                               'openbare spoor als 192 kbps. Gratis tot 720p en ongeveer 10 '
                                               'minuten; Premium tot 1080p als de bron dat heeft, en ongeveer 60 '
                                               'minuten.'],
                                              ['Wat de site overslaat',
                                               'Privévideo’s, betaalde content en video’s met een '
                                               'leeftijdsbeperking die een Google-aanmelding vragen, worden '
                                               'overgeslagen. De reden staat in de rij en in failures.txt. '
                                               'Ongeveer een uur na de ZIP verdwijnt de serverkopie.']],
                                 'faq': [('Opent één playlistlink alle video’s?',
                                          'Nee. Plak de link van elke video die je nodig hebt.'),
                                         ('Ook Shorts?',
                                          'Ja. De 720p-limiet geldt op de korte zijde, dus 720×1280 verticaal.'),
                                         ('Leeftijdsbeperking?',
                                          'Als er een Google-aanmelding nodig is, wordt de rij overgeslagen.'),
                                         ('Kan ik Instagram ernaast zetten?', 'Ja. Eén ZIP voor de hele lijst.')]},
        '/facebook-downloader/': {'title': 'Facebook-downloader: één bestand per video',
                                  'desc': 'Openbare Facebook-video’s: één best bestand (HD als het er is), tot 33 '
                                          'in een ZIP. Privé- en groepsberichten vallen af. Andere sites kun je '
                                          'mengen.',
                                  'h1': 'Facebook-downloader voor <span class="m">meerdere links tegelijk</span>',
                                  'lead': 'Plak openbare Facebook-video’s of foto’s en sla één ZIP op. Bij een '
                                          'video bewaart de site één best bestand, HD als dat publiek beschikbaar '
                                          'is, niet apart SD en HD. Hetzelfde hulpmiddel staat hierboven.',
                                  'crumb': 'Facebook-downloader',
                                  'tool': True,
                                  'howto': [('Kopieer een openbare Facebook-link',
                                             'Kopieer het adres van een openbare video of foto. Groeps- of '
                                             'privélinks die een aanmelding vragen, vallen af.'),
                                            ('Maak een lijst',
                                             'Tot 33 items op de gratis site. Andere netwerken mogen in dezelfde '
                                             'lijst.'),
                                            ('Download de ZIP',
                                             'Laat Auto staan, druk op “Downloaden” en bewaar het archief in de '
                                             'browser.')],
                                  'sections': [['Eén best bestand, geen dubbele kwaliteiten',
                                                'Bij een openbare Facebook-video slaat de site één bestand op: de '
                                                'beste publieke versie, HD als die er is. Je krijgt niet apart SD '
                                                'en HD van dezelfde post.'],
                                               ['Foto’s en wat afvalt',
                                                'Openbare foto’s worden als afbeelding bewaard. Privéberichten, '
                                                'content alleen voor vrienden en veel groepsberichten die een '
                                                'account nodig hebben, opent de site niet, omdat ze niet inlogt. '
                                                'Stories en Highlights ook niet.'],
                                               ['Bulk en limieten',
                                                'Gratis 33 links, 720p en ongeveer 10 minuten. Geslaagde bestanden '
                                                'gaan naar één ZIP, samen met items van andere sites in dezelfde '
                                                'lijst. Een mislukte rij blijft in failures.txt staan.']],
                                  'faq': [('Krijg ik SD en HD allebei?',
                                           'Nee. Eén best bestand, HD als het publiek beschikbaar is.'),
                                          ('Werken groepsvideo’s?',
                                           'Alleen als de link zonder aanmelding openbaar is. Anders valt de rij '
                                           'af.'),
                                          ('Foto’s ook?', 'Ja, openbare foto’s in Auto.'),
                                          ('Stories?', 'Nee. Geen enkel plan opent Stories of Highlights.')]},
        '/twitter-downloader/': {'title': 'X-downloader: video’s en foto’s uit posts',
                                 'desc': 'Video’s en foto’s uit openbare posts op X, tot 33 in een ZIP. x.com en '
                                         'twitter.com werken allebei. Een profiel loopt de site niet af.',
                                 'h1': 'X-downloader voor <span class="m">meerdere posts tegelijk</span>',
                                 'lead': 'Plak openbare posts van X (x.com of twitter.com) met video of foto en '
                                         'sla één ZIP op. Een profiellink haalt niet alle posts op. Hetzelfde '
                                         'hulpmiddel staat hierboven.',
                                 'crumb': 'X-downloader',
                                 'tool': True,
                                 'howto': [('Kopieer de postlink',
                                            'Kopieer het adres van een openbare post met video of foto, van x.com '
                                            'of twitter.com.'),
                                           ('Zet de links in de lijst',
                                            'Tot 33 op de gratis site. Andere sites mogen ernaast.'),
                                           ('Bewaar de ZIP',
                                            'Laat Auto staan en druk op “Downloaden”. Elk openbaar medium wordt '
                                            'een bestand.')],
                                 'sections': [['x.com en twitter.com',
                                               'Beide domeinen werken voor openbare posts. De site logt niet in, '
                                               'dus beschermde accounts en posts die alleen voor volgers zichtbaar '
                                               'zijn, vallen af.'],
                                              ['Video’s, foto’s en meerdere beelden',
                                               'Een post met video wordt MP4. Foto’s worden afbeeldingen. Als een '
                                               'openbare post meerdere beelden heeft, geeft Auto een bestand per '
                                               'openbaar beeld. Alleen tekst levert geen bestand op.'],
                                              ['Bulk in één ZIP',
                                               'Tot 33 links vormen één taak. Je kunt YouTube, Instagram of Reddit '
                                               'in dezelfde lijst zetten. Mislukte rijen staan in failures.txt; de '
                                               'rest gaat naar het archief.']],
                                 'faq': [('Werkt twitter.com nog?', 'Ja. Ook x.com.'),
                                         ('Een heel profiel?', 'Nee. Plak elke post apart.'),
                                         ('Alleen tekst?',
                                          'Dan komt er geen mediabestand. De reden staat in de rij.'),
                                         ('MP3 van een video?',
                                          'Ja, kies Audio (MP3) voor het openbare spoor, 192 kbps.')]},
        '/pinterest-downloader/': {'title': 'Pinterest-downloader: pins in één ZIP',
                                   'desc': 'Openbare Pinterest-pins: afbeeldingen, carrousels en video’s, tot 33 '
                                           'in een ZIP. Een heel bord loopt de site niet af. Andere sites kun je '
                                           'mengen.',
                                   'h1': 'Pinterest-downloader voor <span class="m">meerdere pins tegelijk</span>',
                                   'lead': 'Plak openbare pins en sla afbeeldingen, carrousels of video’s op in '
                                           'één ZIP. Een link naar een heel bord of profiel loopt niet de '
                                           'collectie af. Hetzelfde hulpmiddel staat hierboven.',
                                   'crumb': 'Pinterest-downloader',
                                   'tool': True,
                                   'howto': [('Kopieer de pinlink',
                                              'Kopieer het adres van een openbare pin, niet alleen het bord of '
                                              'profiel.'),
                                             ('Maak een lijst',
                                              'Tot 33 pins op de gratis site, eventueel gemengd met andere sites.'),
                                             ('Download de ZIP',
                                              'Laat Auto staan, druk op “Downloaden” en bewaar het archief.')],
                                   'sections': [['Pins, geen hele borden',
                                                 'Elke pin heeft een eigen link. Een bord- of profiellink opent '
                                                 'niet alle pins. Plak elke pin die je nodig hebt.'],
                                                ['Afbeeldingen, carrousels en video’s',
                                                 'Een stilstaande pin wordt een afbeelding. Een carrousel geeft '
                                                 'een bestand per openbare dia. Een pin met video kan in Auto als '
                                                 'video binnenkomen. Audio (MP3) is alleen zinvol bij een video '
                                                 'met een openbaar spoor.'],
                                                ['Bulk en limieten',
                                                 'Gratis 33 links tegelijk. Geslaagde bestanden komen in één ZIP, '
                                                 'ook als de lijst andere netwerken bevat. Een mislukte rij, '
                                                 'bijvoorbeeld een privé-pin, staat in failures.txt.']],
                                   'faq': [('Opent één bordlink alle pins?', 'Nee. Plak elke pin apart.'),
                                           ('Ook video-pins?', 'Ja, in Auto als de video openbaar is.'),
                                           ('Carrousel?', 'Eén bestand per openbare dia.'),
                                           ('Andere sites ernaast?', 'Ja. Eén ZIP.')]},
        '/reddit-downloader/': {'title': 'Reddit-downloader: video’s, beelden en galerijen',
                                'desc': 'Openbare Reddit-video’s, afbeeldingen en galerijen, tot 33 in een ZIP. '
                                        'Alleen tekst levert geen bestand op. Andere sites kun je toevoegen.',
                                'h1': 'Reddit-downloader voor <span class="m">meerdere posts tegelijk</span>',
                                'lead': 'Plak openbare Reddit-posts met video, afbeelding of galerij en sla één '
                                        'ZIP op. Een post met alleen tekst geeft geen bestand. Hetzelfde '
                                        'hulpmiddel staat hierboven.',
                                'crumb': 'Reddit-downloader',
                                'tool': True,
                                'howto': [('Kopieer de postlink',
                                           'Kopieer het adres van een openbare post met media, niet alleen de '
                                           'subreddit-startpagina.'),
                                          ('Zet de links in de lijst',
                                           'Tot 33 op de gratis site. Andere netwerken mogen in dezelfde lijst.'),
                                          ('Bewaar de ZIP',
                                           'Laat Auto staan en druk op “Downloaden”. Tekstposts zonder media '
                                           'mislukken bewust.')],
                                'sections': [['Media ja, alleen tekst nee',
                                              'Openbare video’s, afbeeldingen en galerijen worden bestanden. Een '
                                              'post met alleen tekst of een link zonder openbaar mediabestand '
                                              'levert niets op; de reden staat in de rij.'],
                                             ['Galerijen en gemengde lijsten',
                                              'Een openbare galerij geeft een bestand per openbaar beeld. Je kunt '
                                              'Instagram, YouTube of TikTok in dezelfde lijst zetten; alles wat '
                                              'lukt, komt in één ZIP.'],
                                             ['Wat afvalt',
                                              'Privé- of quarantaineposts die een account nodig hebben, opent de '
                                              'site niet. Gratis 33 links, 720p en ongeveer 10 minuten voor video. '
                                              'Mislukte rijen staan in failures.txt.']],
                                'faq': [('Werkt een tekstpost?', 'Nee. Er moet openbare media in de post zitten.'),
                                        ('Een hele subreddit?', 'Nee. Plak elke post apart.'),
                                        ('Galerij: meerdere bestanden?', 'Ja, één per openbaar beeld.'),
                                        ('MP3?',
                                         'Bij een video met openbaar spoor, als je Audio (MP3) kiest. Laat Auto '
                                         'aan bij foto’s.')]},
        '/vimeo-downloader/': {'title': 'Vimeo-downloader: openbare video’s als MP4 of MP3',
                               'desc': 'Openbare Vimeo-video’s, tot 33, als MP4 of MP3 in een ZIP. Video’s met een '
                                       'wachtwoord vallen af. Andere sites kun je aan de lijst toevoegen.',
                               'h1': 'Vimeo-downloader voor <span class="m">meerdere video’s tegelijk</span>',
                               'lead': 'Plak openbare Vimeo-video’s en sla ze op als MP4 of als MP3 van 192 kbps. '
                                       'Video’s met een wachtwoord of privé-instelling vallen af. Hetzelfde '
                                       'hulpmiddel staat hierboven.',
                               'crumb': 'Vimeo-downloader',
                               'tool': True,
                               'howto': [('Kopieer de openbare Vimeo-link',
                                          'Kopieer het adres van een video die zonder wachtwoord openbaar is.'),
                                         ('Maak een lijst',
                                          'Tot 33 op de gratis site. Andere sites mogen ernaast.'),
                                         ('Kies MP4 of MP3',
                                          'Laat Auto of Video (MP4) staan, of kies Audio (MP3), en druk op '
                                          '“Downloaden”.')],
                               'sections': [['Alleen openbaar, geen wachtwoord',
                                             'De site logt niet in en vult geen wachtwoord in. Privévideo’s, '
                                             'teamvideo’s en alles achter een wachtwoord vallen af. De reden staat '
                                             'in de rij.'],
                                            ['MP4 en MP3',
                                             'Auto of Video (MP4) bewaart de video. Audio (MP3) haalt het openbare '
                                             'spoor als 192 kbps. Gratis tot 720p en ongeveer 10 minuten; Premium '
                                             'tot 1080p als de bron dat heeft.'],
                                            ['Bulk in één ZIP',
                                             'Tot 33 Vimeo-links, eventueel gemengd met YouTube of andere '
                                             'ondersteunde sites, vormen één taak. Ongeveer een uur na de ZIP '
                                             'wordt de serverkopie verwijderd.']],
                               'faq': [('Werkt een video met wachtwoord?', 'Nee. De site vult geen wachtwoord in.'),
                                       ('Ook MP3?', 'Ja, Audio (MP3) op 192 kbps van het openbare spoor.'),
                                       ('Een heel kanaal?', 'Nee. Plak elke videolink apart.'),
                                       ('Andere sites ernaast?', 'Ja. Eén ZIP.')]},
        '/dailymotion-downloader/': {'title': 'Dailymotion-downloader: openbare video’s in bulk',
                                     'desc': 'Openbare Dailymotion-video’s, tot 33 in een ZIP. Zonder aanmelding '
                                             'vaak alleen 288p; Premium verzint geen scherpere bron. Andere sites '
                                             'kun je mengen.',
                                     'h1': 'Dailymotion-downloader voor <span class="m">meerdere video’s '
                                           'tegelijk</span>',
                                     'lead': 'Plak openbare Dailymotion-video’s en sla ze op in één ZIP. Zonder '
                                             'aanmelding geeft de bron vaak alleen 288p, en Premium maakt daar '
                                             'geen 1080p van. Hetzelfde hulpmiddel staat hierboven.',
                                     'crumb': 'Dailymotion-downloader',
                                     'tool': True,
                                     'howto': [('Kopieer de openbare videolink',
                                                'Kopieer het adres van een Dailymotion-video die zonder account '
                                                'zichtbaar is.'),
                                               ('Zet de links in de lijst',
                                                'Tot 33 op de gratis site, eventueel met andere netwerken.'),
                                               ('Download de ZIP',
                                                'Laat Auto of Video (MP4) staan, of kies Audio (MP3), en druk op '
                                                '“Downloaden”.')],
                                     'sections': [['Kwaliteit volgt de openbare bron',
                                                   'Zonder aanmelding geeft Dailymotion vaak alleen 288p. Premium '
                                                   'verhoogt de sitelimiet naar 1080p, maar verzint geen scherpere '
                                                   'beelden dan wat de openbare bron aanbiedt. Reken dus niet op '
                                                   'Full HD als de bron 288p is.'],
                                                  ['Wat je wel en niet krijgt',
                                                   'Openbare video’s kunnen als MP4 of als MP3 van 192 kbps. '
                                                   'Privévideo’s en content die een Dailymotion-account nodig '
                                                   'heeft, vallen af, omdat de site niet inlogt.'],
                                                  ['Bulk en limieten',
                                                   'Gratis 33 links en ongeveer 10 minuten. Een mislukte rij stopt '
                                                   'de rest niet. Geslaagde bestanden, ook van andere sites in '
                                                   'dezelfde lijst, komen in één ZIP.']],
                                     'faq': [('Krijg ik 1080p met Premium?',
                                              'Alleen als de openbare bron dat al heeft. Vaak is het zonder '
                                              'aanmelding 288p.'),
                                             ('Ook MP3?', 'Ja, van het openbare spoor, 192 kbps.'),
                                             ('Een heel kanaal?', 'Nee. Plak elke video apart.'),
                                             ('Andere sites in dezelfde lijst?', 'Ja.')]},
        '/imgur-downloader/': {'title': 'Imgur-downloader: beelden, video’s en albums',
                               'desc': 'Openbare Imgur-beelden, video’s en albums, tot 33 in een ZIP. Een openbaar '
                                       'album is de uitzondering: één bestand per openbare foto.',
                               'h1': 'Imgur-downloader voor <span class="m">meerdere links tegelijk</span>',
                               'lead': 'Plak openbare Imgur-beelden, video’s of albums en sla één ZIP op. Een '
                                       'openbaar album is de uitzondering op deze site: je krijgt één bestand per '
                                       'openbare afbeelding. Hetzelfde hulpmiddel staat hierboven.',
                               'crumb': 'Imgur-downloader',
                               'tool': True,
                               'howto': [('Kopieer de Imgur-link',
                                          'Kopieer het adres van een openbaar beeld, een video of een openbaar '
                                          'album.'),
                                         ('Maak een lijst',
                                          'Tot 33 links op de gratis site. Andere sites mogen ernaast.'),
                                         ('Download de ZIP',
                                          'Laat Auto staan en druk op “Downloaden”. Bij een album komen de '
                                          'openbare beelden als aparte bestanden.')],
                               'sections': [['De uitzondering: een openbaar album',
                                             'Een playlist, bord, profiel of fotostream loopt deze site niet als '
                                             'collectie af. Een openbaar Imgur-album wel: je krijgt één bestand '
                                             'per openbare afbeelding in dat album. Verborgen of verwijderde items '
                                             'in het album vallen af.'],
                                            ['Losse beelden en video’s',
                                             'Een enkele openbare afbeelding wordt één bestand. Een openbare '
                                             'Imgur-video kan als video binnenkomen. Audio (MP3) is alleen zinvol '
                                             'als er een openbaar geluidsspoor is; bij stilstaande beelden laat je '
                                             'Auto aan.'],
                                            ['Bulk met andere sites',
                                             'Je kunt Imgur-links naast Instagram of Reddit zetten. Alles wat '
                                             'lukt, komt in één ZIP. Ongeveer een uur na de ZIP verdwijnt de '
                                             'serverkopie.']],
                               'faq': [('Geeft een album meerdere bestanden?',
                                        'Ja, één per openbare afbeelding in dat album.'),
                                       ('Ook verborgen albums?', 'Nee. Alleen wat zonder aanmelding openbaar is.'),
                                       ('Video’s ook?', 'Ja, als de Imgur-link een openbare video is.'),
                                       ('Andere sites ernaast?', 'Ja. Eén ZIP.')]},
        '/flickr-downloader/': {'title': 'Flickr-downloader: losse openbare foto’s',
                                'desc': 'Losse openbare Flickr-foto’s, tot 33 in een ZIP. Een fotostream of heel '
                                        'album opent één link niet. Andere sites kun je toevoegen.',
                                'h1': 'Flickr-downloader voor <span class="m">meerdere foto’s tegelijk</span>',
                                'lead': 'Plak links van losse openbare Flickr-foto’s en sla ze op in één ZIP. Een '
                                        'fotostream, album of profiel loopt de site niet als collectie af. '
                                        'Hetzelfde hulpmiddel staat hierboven.',
                                'crumb': 'Flickr-downloader',
                                'tool': True,
                                'howto': [('Kopieer de fotolink',
                                           'Open de pagina van één openbare foto en kopieer dat adres, niet de '
                                           'fotostream.'),
                                          ('Zet tot 33 foto’s in de lijst',
                                           'Elke foto is een eigen rij. Andere sites mogen in dezelfde lijst.'),
                                          ('Bewaar de ZIP',
                                           'Laat Auto staan, druk op “Downloaden” en sla de afbeeldingen op.')],
                                'sections': [['Eén foto per link, geen fotostream',
                                              'De site opent het huidige openbare beeldbestand van die fotopagina. '
                                              'Een link naar een fotostream, album of profiel haalt niet alle '
                                              'foto’s op. Plak elke foto die je nodig hebt.'],
                                             ['Alleen wat zonder account zichtbaar is',
                                              'Privéfoto’s, familie- of vriendencirkels en content die een '
                                              'Flickr-aanmelding vraagt, vallen af. De reden staat in de rij en in '
                                              'failures.txt.'],
                                             ['Bulk en rechten',
                                              'Tot 33 links vormen één ZIP, eventueel gemengd met Wikimedia of '
                                              'Instagram. Veel Flickr-foto’s hebben een eigen licentie; deze site '
                                              'lost de licentie niet voor je op. Lees de voorwaarden op de '
                                              'fotopagina.']],
                                'faq': [('Opent een albumlink alle foto’s?', 'Nee. Plak elke fotopagina apart.'),
                                        ('En de fotostream?', 'Die wordt niet als collectie afgelopen.'),
                                        ('Ook video’s op Flickr?',
                                         'Als de link een openbaar videobestand is, kan Auto dat bewaren. Bij '
                                         'foto’s laat je Auto aan.'),
                                        ('Andere sites ernaast?', 'Ja.')]},
        '/wikimedia-downloader/': {'title': 'Wikimedia-downloader: alleen het huidige bestand',
                                   'desc': 'Het huidige openbare bestand van Wikimedia Commons of Wikipedia, tot '
                                           '33 in een ZIP. Oude versies, artikelen en categorieën vallen af.',
                                   'h1': 'Wikimedia-downloader voor <span class="m">meerdere bestanden '
                                         'tegelijk</span>',
                                   'lead': 'Plak links van huidige bestandspagina’s op Commons of Wikipedia en sla '
                                           'één ZIP op. Oude versies, artikelen en hele categorieën worden niet '
                                           'opgehaald. Hetzelfde hulpmiddel staat hierboven.',
                                   'crumb': 'Wikimedia-downloader',
                                   'tool': True,
                                   'howto': [('Kopieer de huidige bestandslink',
                                              'Open de huidige bestandspagina op Commons of Wikipedia, niet een '
                                              'categorie of artikel.'),
                                             ('Maak een lijst', 'Tot 33 bestandslinks. Laat Auto staan.'),
                                             ('Download de ZIP',
                                              'Druk op “Downloaden”. Van elke link komt het huidige bestand in het '
                                              'archief.')],
                                   'sections': [['Alleen het huidige bestand, geen geschiedenis',
                                                 'We bewaren het bestand dat de bestandspagina zonder aanmelding '
                                                 'toont. Oude revisies komen niet mee. Een artikel- of '
                                                 'categorielink opent niet de hele inhoud. Plak elke '
                                                 'bestandspagina die je nodig hebt.'],
                                                ['Afbeeldingen en video’s',
                                                 'De meeste Commons-bestanden zijn afbeeldingen en worden zo '
                                                 'opgeslagen. Als het een video is, kan Auto een videobestand '
                                                 'bewaren.'],
                                                ['Licentie en vermelding',
                                                 'Veel bestanden hebben een vrije licentie, maar er kunnen eisen '
                                                 'zijn voor naamsvermelding, share-alike of andere voorwaarden. '
                                                 'Deze site regelt de licentie niet voor je. Lees de licentie op '
                                                 'de bestandspagina voordat je het bestand gebruikt.']],
                                   'faq': [('Geeft een categorielink alle bestanden?',
                                            'Nee. Je hebt de link van elke bestandspagina nodig.'),
                                           ('Een oude versie?', 'Nee. Alleen het huidige bestand.'),
                                           ('Een artikellink?', 'De artikeltekst loopt de site niet af.'),
                                           ('Andere sites ernaast?', 'Ja. Laat Auto aan, één ZIP.')]}}}
