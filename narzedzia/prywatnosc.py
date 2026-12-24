# Buduje gulpy/prywatnosc.html: polityka prywatności w 8 językach na jednym adresie.
# Uruchom: python3 narzedzia/prywatnosc.py   (z katalogu głównego repozytorium)
# Wersja polska jest wiążąca. Zmieniając treść, zmień ją we wszystkich językach i datę DATA.
import html, pathlib

DATA = {'pl': '22 grudnia 2026 r.', 'en': '22 December 2026', 'de': '22. Dezember 2026', 'es': '22 de diciembre de 2026',
        'fr': '22 décembre 2026', 'zh': '2026年12月22日', 'th': '22 ธันวาคม 2569', 'ja': '2026年12月22日'}
NAMES = [('en', 'English'), ('pl', 'Polski'), ('de', 'Deutsch'), ('es', 'Español'), ('fr', 'Français'),
         ('zh', '中文'), ('th', 'ไทย'), ('ja', '日本語')]
HL = {'zh': 'zh-CN'}
MAIL = '<a href="mailto:contact@smallcupgames.com">contact@smallcupgames.com</a>'

# {G} = polityka prywatności Google, {P} = jak Google używa danych z aplikacji partnerów
T = {
'pl': dict(
  game='Gulpy: mała czarna dziura', title='Polityka prywatności', since='Obowiązuje od', pick='Język',
  intro='Grę Gulpy: mała czarna dziura (dalej „gra”) tworzy Small Cup Games, niezależny twórca gier z Polski. Ta strona wyjaśnia, jakie informacje gra przetwarza.',
  s=[
   ('Krótko', ['Gra jest darmowa i zawiera reklamy. Nie wymaga konta ani logowania, a my nie prowadzimy własnych serwerów z danymi graczy. Dane mogą przetwarzać nasi dostawcy: Google AdMob (reklamy), Google Play (pobieranie, zakupy) i Google Play Games (rankingi). Zgodę na reklamy dopasowane do Ciebie możesz dać albo odmówić i w każdej chwili ją zmienić.',
               'Niektóre wersje testowe nie mają jeszcze reklam, zakupów ani rankingów. Wtedy dane opisane w tych częściach nie są przetwarzane.']),
   ('Co gra zapisuje na Twoim telefonie', [['rekordy i wyniki partii,', 'postęp w trybie historii (gwiazdki, gwiezdny pył, moce),', 'ustawienia (muzyka, efekty dźwiękowe, wibracje, język),', 'informację o zakupie i Twoje wybory dotyczące zgody na reklamy.'],
               'Te dane zostają na urządzeniu i nie mamy do nich dostępu. Usuniesz je, odinstalowując grę albo czyszcząc jej dane w ustawieniach Androida.']),
   ('Reklamy (Google AdMob)', ['Gra wyświetla reklamy z sieci Google AdMob: reklamę za nagrodę, którą sam wybierasz, żeby dostać drugą szansę, i czasem reklamę pełnoekranową między partiami. Nigdy w trakcie gry.',
               'Do wyświetlania reklam AdMob może przetwarzać identyfikator reklamowy urządzenia, adres IP, przybliżoną lokalizację wynikającą z adresu IP, informacje o urządzeniu i o tym, jak reagujesz na reklamy. Przy pierwszym uruchomieniu w Europejskim Obszarze Gospodarczym, Wielkiej Brytanii i Szwajcarii zobaczysz okno zgody. Jeśli nie zgodzisz się na reklamy spersonalizowane, nadal możesz grać, a reklamy będą ogólne. Swój wybór zmienisz w ustawieniach gry.',
               'Identyfikator reklamowy możesz też zresetować albo usunąć w ustawieniach telefonu (zwykle Google → Reklamy albo Prywatność → Reklamy). Szczegóły: <a href="{P}">jak Google wykorzystuje dane z aplikacji partnerów</a>.']),
   ('Zakup „Postaw małą czarną”', ['Jednorazowy zakup wyłącza reklamy. Płatność obsługuje Google Play. Nie widzimy Twoich danych płatniczych. Dostajemy tylko potwierdzenie zakupu, dzięki któremu zakup da się przywrócić na nowym telefonie.']),
   ('Rankingi (Google Play Games)', ['Jeśli zalogujesz się do Google Play Games, Twój wynik i nazwa gracza z Play Games trafią do rankingu widocznego dla innych graczy. Logowanie nie jest wymagane. Bez niego gra działa normalnie, tylko bez rankingu.']),
   ('Statystyki gry', ['Żeby poprawiać grę, możemy zbierać anonimowe statystyki, np. ile partii dziennie się rozgrywa i czy gracze wracają następnego dnia. Nie przypisujemy ich do Twojego imienia ani adresu. Zanim włączymy taką funkcję, dopiszemy tu nazwę narzędzia.']),
   ('Google Play', ['Grę pobierasz z Google Play. Google przetwarza przy tym dane zgodnie z własną <a href="{G}">polityką prywatności</a>, np. dane o instalacji i raporty awarii, które udostępnia twórcom w postaci zbiorczej.']),
   ('Twoje prawa', ['Zgodnie z RODO możesz poprosić o dostęp do danych, ich poprawienie lub usunięcie, ograniczenie przetwarzania, a także wycofać zgodę w dowolnej chwili. Masz też prawo złożyć skargę do Prezesa Urzędu Ochrony Danych Osobowych. Ponieważ nie mamy własnych serwerów z danymi graczy, w sprawie danych reklamowych i Play Games najszybciej pomoże Ci Google, ale chętnie odpowiemy na każde pytanie.']),
   ('Dzieci', ['Gra jest przeznaczona dla osób w wieku od 13 lat i nie jest skierowana do dzieci. Nie zbieramy świadomie danych dzieci.']),
   ('Zmiany', ['Gdy zmienimy sposób przetwarzania danych, zaktualizujemy tę stronę i datę na górze przed wydaniem takiej wersji.']),
   ('Kontakt', ['Pytania o prywatność: ' + MAIL]),
  ],
  lang_note='Ta polityka jest dostępna w kilku językach. Wersja polska jest wersją wiążącą.'),

'en': dict(
  game='Gulpy: Little Black Hole', title='Privacy policy', since='Effective', pick='Language',
  intro='Gulpy: Little Black Hole (the “game”) is made by Small Cup Games, an independent game developer from Poland. This page explains what information the game processes.',
  s=[
   ('In short', ['The game is free and contains ads. It needs no account or sign-in, and we run no servers of our own with player data. Data may be processed by our providers: Google AdMob (ads), Google Play (downloads, purchases) and Google Play Games (leaderboards). You can agree to or refuse personalised ads and change your choice at any time.',
                 'Some test versions do not have ads, purchases or leaderboards yet. In that case the data described in those sections is not processed.']),
   ('What the game stores on your phone', [['high scores and game results,', 'story mode progress (stars, stardust, powers),', 'settings (music, sound effects, vibration, language),', 'your purchase status and your ad consent choices.'],
                 'This data stays on your device and we cannot access it. You can delete it by uninstalling the game or clearing its data in Android settings.']),
   ('Ads (Google AdMob)', ['The game shows ads from the Google AdMob network: a rewarded ad that you choose to watch for a second chance, and sometimes a full-screen ad between games. Never during play.',
                 'To show ads, AdMob may process your device’s advertising ID, IP address, approximate location derived from it, device information and how you interact with ads. On first launch in the European Economic Area, the UK and Switzerland you will see a consent form. If you refuse personalised ads, you can still play and will see non-personalised ads. You can change your choice in the game’s settings.',
                 'You can also reset or delete your advertising ID in your phone’s settings (usually Google → Ads or Privacy → Ads). Details: <a href="{P}">how Google uses data from partner apps</a>.']),
   ('The “Buy Gulpy a coffee” purchase', ['A one-time purchase removes ads. Payment is handled by Google Play. We never see your payment details. We only receive a purchase confirmation, which lets you restore the purchase on a new phone.']),
   ('Leaderboards (Google Play Games)', ['If you sign in to Google Play Games, your score and Play Games player name appear on a leaderboard that other players can see. Signing in is optional. Without it the game works normally, just without the leaderboard.']),
   ('Game statistics', ['To improve the game we may collect anonymous statistics, for example how many games are played per day and whether players come back the next day. We do not link them to your name or address. Before we turn this on, we will name the tool here.']),
   ('Google Play', ['You download the game from Google Play. Google processes data under its own <a href="{G}">privacy policy</a>, for example installation data and crash reports, which it shares with developers in aggregated form.']),
   ('Your rights', ['Under the GDPR you can ask for access to, correction or deletion of your data, restrict processing, and withdraw consent at any time. You can also complain to the Polish data protection authority (Prezes Urzędu Ochrony Danych Osobowych) or to the authority in your country. As we run no servers with player data, Google can help fastest with ad and Play Games data, but we are happy to answer any question.']),
   ('Children', ['The game is intended for players aged 13 and over and is not directed at children. We do not knowingly collect data from children.']),
   ('Changes', ['If we change how data is processed, we will update this page and the date at the top before releasing that version.']),
   ('Contact', ['Privacy questions: ' + MAIL]),
  ],
  lang_note='This policy is available in several languages. If they differ, the Polish version prevails.'),

'de': dict(
  game='Gulpy: Kleines Schwarzes Loch', title='Datenschutzerklärung', since='Gültig ab', pick='Sprache',
  intro='Gulpy: Kleines Schwarzes Loch (das „Spiel“) wird von Small Cup Games entwickelt, einem unabhängigen Spieleentwickler aus Polen. Diese Seite erklärt, welche Informationen das Spiel verarbeitet.',
  s=[
   ('Kurz gesagt', ['Das Spiel ist kostenlos und enthält Werbung. Es braucht kein Konto und keine Anmeldung, und wir betreiben keine eigenen Server mit Spielerdaten. Daten können von unseren Anbietern verarbeitet werden: Google AdMob (Werbung), Google Play (Download, Käufe) und Google Play Games (Bestenlisten). Personalisierter Werbung kannst du zustimmen oder sie ablehnen und deine Wahl jederzeit ändern.',
                    'Manche Testversionen haben noch keine Werbung, Käufe oder Bestenlisten. Dann werden die in diesen Abschnitten beschriebenen Daten nicht verarbeitet.']),
   ('Was das Spiel auf deinem Handy speichert', [['Rekorde und Spielergebnisse,', 'Fortschritt im Story-Modus (Sterne, Sternenstaub, Kräfte),', 'Einstellungen (Musik, Soundeffekte, Vibration, Sprache),', 'deinen Kaufstatus und deine Einwilligungen zur Werbung.'],
                    'Diese Daten bleiben auf deinem Gerät, wir haben keinen Zugriff darauf. Du löschst sie, indem du das Spiel deinstallierst oder seine Daten in den Android-Einstellungen löschst.']),
   ('Werbung (Google AdMob)', ['Das Spiel zeigt Werbung aus dem Google-AdMob-Netzwerk: eine Belohnungswerbung, die du freiwillig ansiehst, um eine zweite Chance zu bekommen, und manchmal eine Vollbildwerbung zwischen den Runden. Nie während des Spiels.',
                    'Um Werbung anzuzeigen, kann AdMob die Werbe-ID deines Geräts, die IP-Adresse, den daraus abgeleiteten ungefähren Standort, Geräteinformationen und deine Reaktionen auf Werbung verarbeiten. Beim ersten Start im Europäischen Wirtschaftsraum, im Vereinigten Königreich und in der Schweiz siehst du ein Einwilligungsfenster. Lehnst du personalisierte Werbung ab, kannst du trotzdem spielen und siehst nicht personalisierte Werbung. Deine Wahl änderst du in den Einstellungen des Spiels.',
                    'Die Werbe-ID kannst du auch in den Einstellungen deines Handys zurücksetzen oder löschen (meist Google → Werbung oder Datenschutz → Werbung). Details: <a href="{P}">wie Google Daten aus Partner-Apps nutzt</a>.']),
   ('Der Kauf „Spendier Gulpy einen Kaffee“', ['Ein einmaliger Kauf entfernt die Werbung. Die Zahlung wickelt Google Play ab. Deine Zahlungsdaten sehen wir nie. Wir erhalten nur eine Kaufbestätigung, mit der du den Kauf auf einem neuen Handy wiederherstellen kannst.']),
   ('Bestenlisten (Google Play Games)', ['Wenn du dich bei Google Play Games anmeldest, erscheinen dein Ergebnis und dein Play-Games-Spielername in einer Bestenliste, die andere Spieler sehen. Die Anmeldung ist freiwillig. Ohne sie funktioniert das Spiel normal, nur ohne Bestenliste.']),
   ('Spielstatistiken', ['Um das Spiel zu verbessern, können wir anonyme Statistiken erheben, zum Beispiel wie viele Runden pro Tag gespielt werden und ob Spieler am nächsten Tag zurückkommen. Wir verknüpfen sie nicht mit deinem Namen oder deiner Adresse. Bevor wir das einschalten, nennen wir hier das Werkzeug.']),
   ('Google Play', ['Du lädst das Spiel über Google Play herunter. Google verarbeitet dabei Daten nach seiner eigenen <a href="{G}">Datenschutzerklärung</a>, zum Beispiel Installationsdaten und Absturzberichte, die Google Entwicklern zusammengefasst bereitstellt.']),
   ('Deine Rechte', ['Nach der DSGVO kannst du Auskunft über deine Daten, ihre Berichtigung oder Löschung und die Einschränkung der Verarbeitung verlangen und deine Einwilligung jederzeit widerrufen. Du kannst dich auch bei der polnischen Datenschutzbehörde (Prezes Urzędu Ochrony Danych Osobowych) oder der Behörde in deinem Land beschweren. Da wir keine Server mit Spielerdaten betreiben, hilft dir bei Werbe- und Play-Games-Daten Google am schnellsten, aber wir beantworten gern jede Frage.']),
   ('Kinder', ['Das Spiel ist für Spieler ab 13 Jahren gedacht und richtet sich nicht an Kinder. Wir erheben wissentlich keine Daten von Kindern.']),
   ('Änderungen', ['Wenn wir die Datenverarbeitung ändern, aktualisieren wir diese Seite und das Datum oben, bevor wir eine solche Version veröffentlichen.']),
   ('Kontakt', ['Fragen zum Datenschutz: ' + MAIL]),
  ],
  lang_note='Diese Erklärung gibt es in mehreren Sprachen. Bei Abweichungen gilt die polnische Fassung.'),

'es': dict(
  game='Gulpy: Pequeño Agujero Negro', title='Política de privacidad', since='Vigente desde el', pick='Idioma',
  intro='Gulpy: Pequeño Agujero Negro (el «juego») lo crea Small Cup Games, un desarrollador independiente de juegos de Polonia. Esta página explica qué información trata el juego.',
  s=[
   ('En resumen', ['El juego es gratuito y contiene anuncios. No necesita cuenta ni inicio de sesión, y no tenemos servidores propios con datos de jugadores. Nuestros proveedores pueden tratar datos: Google AdMob (anuncios), Google Play (descargas, compras) y Google Play Games (clasificaciones). Puedes aceptar o rechazar los anuncios personalizados y cambiar tu elección en cualquier momento.',
                   'Algunas versiones de prueba aún no tienen anuncios, compras ni clasificaciones. En ese caso no se tratan los datos descritos en esas secciones.']),
   ('Qué guarda el juego en tu teléfono', [['récords y resultados de partidas,', 'progreso del modo historia (estrellas, polvo estelar, poderes),', 'ajustes (música, efectos de sonido, vibración, idioma),', 'el estado de tu compra y tus elecciones de consentimiento de anuncios.'],
                   'Estos datos se quedan en tu dispositivo y no tenemos acceso a ellos. Los borras desinstalando el juego o borrando sus datos en los ajustes de Android.']),
   ('Anuncios (Google AdMob)', ['El juego muestra anuncios de la red Google AdMob: un anuncio con recompensa que tú eliges ver para conseguir una segunda oportunidad y, a veces, un anuncio a pantalla completa entre partidas. Nunca durante el juego.',
                   'Para mostrar anuncios, AdMob puede tratar el identificador de publicidad del dispositivo, la dirección IP, la ubicación aproximada derivada de ella, información del dispositivo y cómo interactúas con los anuncios. En el primer inicio en el Espacio Económico Europeo, el Reino Unido y Suiza verás una ventana de consentimiento. Si rechazas los anuncios personalizados, puedes seguir jugando y verás anuncios no personalizados. Puedes cambiar tu elección en los ajustes del juego.',
                   'También puedes restablecer o eliminar tu identificador de publicidad en los ajustes del teléfono (normalmente Google → Anuncios o Privacidad → Anuncios). Más información: <a href="{P}">cómo usa Google los datos de las aplicaciones asociadas</a>.']),
   ('La compra «Invita a Gulpy a un café»', ['Una compra única elimina los anuncios. El pago lo gestiona Google Play. Nunca vemos tus datos de pago. Solo recibimos una confirmación de compra que te permite restaurarla en un teléfono nuevo.']),
   ('Clasificaciones (Google Play Games)', ['Si inicias sesión en Google Play Games, tu puntuación y tu nombre de jugador de Play Games aparecerán en una clasificación visible para otros jugadores. Iniciar sesión es opcional. Sin ello el juego funciona con normalidad, solo que sin clasificación.']),
   ('Estadísticas del juego', ['Para mejorar el juego podemos recoger estadísticas anónimas, por ejemplo cuántas partidas se juegan al día y si los jugadores vuelven al día siguiente. No las vinculamos a tu nombre ni a tu dirección. Antes de activarlo, indicaremos aquí el nombre de la herramienta.']),
   ('Google Play', ['Descargas el juego desde Google Play. Google trata datos según su propia <a href="{G}">política de privacidad</a>, por ejemplo datos de instalación e informes de errores, que comparte con los desarrolladores de forma agregada.']),
   ('Tus derechos', ['Según el RGPD puedes solicitar el acceso a tus datos, su rectificación o supresión y la limitación del tratamiento, y retirar tu consentimiento en cualquier momento. También puedes reclamar ante la autoridad polaca de protección de datos (Prezes Urzędu Ochrony Danych Osobowych) o ante la de tu país. Como no tenemos servidores con datos de jugadores, para los datos de anuncios y de Play Games Google te ayudará más rápido, pero responderemos con gusto a cualquier pregunta.']),
   ('Menores', ['El juego está pensado para jugadores a partir de 13 años y no está dirigido a niños. No recogemos conscientemente datos de niños.']),
   ('Cambios', ['Si cambiamos la forma de tratar los datos, actualizaremos esta página y la fecha de arriba antes de publicar esa versión.']),
   ('Contacto', ['Preguntas sobre privacidad: ' + MAIL]),
  ],
  lang_note='Esta política está disponible en varios idiomas. En caso de diferencias, prevalece la versión polaca.'),

'fr': dict(
  game='Gulpy : Petit Trou Noir', title='Politique de confidentialité', since='En vigueur depuis le', pick='Langue',
  intro='Gulpy : Petit Trou Noir (le « jeu ») est créé par Small Cup Games, un développeur de jeux indépendant basé en Pologne. Cette page explique quelles informations le jeu traite.',
  s=[
   ('En bref', ['Le jeu est gratuit et contient des publicités. Il ne demande ni compte ni connexion, et nous n’avons pas de serveurs à nous contenant des données de joueurs. Des données peuvent être traitées par nos prestataires : Google AdMob (publicités), Google Play (téléchargement, achats) et Google Play Games (classements). Vous pouvez accepter ou refuser les publicités personnalisées et modifier votre choix à tout moment.',
                'Certaines versions de test n’ont pas encore de publicités, d’achats ni de classements. Dans ce cas, les données décrites dans ces sections ne sont pas traitées.']),
   ('Ce que le jeu enregistre sur votre téléphone', [['records et résultats des parties,', 'progression du mode histoire (étoiles, poussière d’étoiles, pouvoirs),', 'réglages (musique, effets sonores, vibrations, langue),', 'l’état de votre achat et vos choix de consentement aux publicités.'],
                'Ces données restent sur votre appareil et nous n’y avons pas accès. Vous les supprimez en désinstallant le jeu ou en effaçant ses données dans les paramètres Android.']),
   ('Publicités (Google AdMob)', ['Le jeu affiche des publicités du réseau Google AdMob : une publicité avec récompense que vous choisissez de regarder pour obtenir une seconde chance et, parfois, une publicité plein écran entre deux parties. Jamais pendant le jeu.',
                'Pour afficher des publicités, AdMob peut traiter l’identifiant publicitaire de l’appareil, l’adresse IP, la localisation approximative qui en découle, des informations sur l’appareil et vos interactions avec les publicités. Au premier lancement dans l’Espace économique européen, au Royaume-Uni et en Suisse, une fenêtre de consentement s’affiche. Si vous refusez les publicités personnalisées, vous pouvez toujours jouer et verrez des publicités non personnalisées. Vous pouvez modifier votre choix dans les réglages du jeu.',
                'Vous pouvez aussi réinitialiser ou supprimer votre identifiant publicitaire dans les paramètres du téléphone (en général Google → Annonces ou Confidentialité → Annonces). Détails : <a href="{P}">comment Google utilise les données des applications partenaires</a>.']),
   ('L’achat « Offre un café à Gulpy »', ['Un achat unique supprime les publicités. Le paiement est géré par Google Play. Nous ne voyons jamais vos données de paiement. Nous recevons seulement une confirmation d’achat, qui permet de restaurer l’achat sur un nouveau téléphone.']),
   ('Classements (Google Play Games)', ['Si vous vous connectez à Google Play Games, votre score et votre nom de joueur Play Games apparaissent dans un classement visible par les autres joueurs. La connexion est facultative. Sans elle, le jeu fonctionne normalement, simplement sans classement.']),
   ('Statistiques du jeu', ['Pour améliorer le jeu, nous pouvons collecter des statistiques anonymes, par exemple le nombre de parties jouées par jour et si les joueurs reviennent le lendemain. Nous ne les associons ni à votre nom ni à votre adresse. Avant d’activer cette fonction, nous indiquerons ici le nom de l’outil.']),
   ('Google Play', ['Vous téléchargez le jeu sur Google Play. Google traite alors des données selon sa propre <a href="{G}">politique de confidentialité</a>, par exemple des données d’installation et des rapports de plantage, qu’il partage avec les développeurs sous forme agrégée.']),
   ('Vos droits', ['Conformément au RGPD, vous pouvez demander l’accès à vos données, leur rectification ou leur effacement et la limitation du traitement, et retirer votre consentement à tout moment. Vous pouvez aussi déposer une plainte auprès de l’autorité polonaise de protection des données (Prezes Urzędu Ochrony Danych Osobowych) ou de celle de votre pays. Comme nous n’avons pas de serveurs contenant des données de joueurs, Google pourra vous aider plus vite pour les données publicitaires et Play Games, mais nous répondrons volontiers à toute question.']),
   ('Enfants', ['Le jeu est destiné aux joueurs de 13 ans et plus et ne s’adresse pas aux enfants. Nous ne collectons pas sciemment de données d’enfants.']),
   ('Modifications', ['Si nous modifions la façon dont les données sont traitées, nous mettrons à jour cette page et la date en haut avant de publier cette version.']),
   ('Contact', ['Questions sur la confidentialité : ' + MAIL]),
  ],
  lang_note='Cette politique existe en plusieurs langues. En cas de divergence, la version polonaise fait foi.'),

'zh': dict(
  game='Gulpy：小黑洞', title='隐私政策', since='生效日期：', pick='语言',
  intro='《Gulpy：小黑洞》（以下简称“本游戏”）由来自波兰的独立游戏开发者 Small Cup Games 制作。本页面说明本游戏会处理哪些信息。',
  s=[
   ('简要说明', ['本游戏免费并含有广告。无需注册账号或登录，我们也没有存放玩家数据的自有服务器。以下服务提供商可能会处理数据：Google AdMob（广告）、Google Play（下载、购买）和 Google Play 游戏（排行榜）。你可以同意或拒绝个性化广告，并可随时更改选择。',
             '部分测试版本尚未包含广告、购买或排行榜。在这种情况下，不会处理相关部分所述的数据。']),
   ('本游戏在你手机上保存的内容', [['最高分和每局成绩；', '故事模式进度（星星、星尘、能力）；', '设置（音乐、音效、振动、语言）；', '你的购买状态以及广告同意选择。'],
             '这些数据只保存在你的设备上，我们无法访问。卸载游戏或在 Android 设置中清除游戏数据即可删除。']),
   ('广告（Google AdMob）', ['本游戏展示来自 Google AdMob 网络的广告：你可以自愿观看激励广告以获得第二次机会，有时也会在两局之间展示全屏广告。游戏进行中绝不展示广告。',
             '为展示广告，AdMob 可能会处理设备的广告标识符、IP 地址、据此推断的大致位置、设备信息以及你与广告的互动情况。在欧洲经济区、英国和瑞士首次启动游戏时，你会看到同意窗口。如果你拒绝个性化广告，仍可正常游戏，并会看到非个性化广告。你可以在游戏设置中更改选择。',
             '你也可以在手机设置中重置或删除广告标识符（通常位于 Google → 广告，或 隐私 → 广告）。详情请见：<a href="{P}">Google 如何使用合作伙伴应用中的数据</a>。']),
   ('“请 Gulpy 喝杯咖啡”购买项', ['一次性购买即可移除广告。付款由 Google Play 处理，我们看不到你的支付信息。我们只会收到购买确认，以便你在新手机上恢复购买。']),
   ('排行榜（Google Play 游戏）', ['如果你登录 Google Play 游戏，你的分数和 Play 游戏玩家名称会显示在其他玩家可见的排行榜上。登录并非必需；不登录时游戏照常运行，只是没有排行榜。']),
   ('游戏统计', ['为改进游戏，我们可能会收集匿名统计数据，例如每天进行多少局游戏、玩家第二天是否回来。我们不会将其与你的姓名或地址关联。启用该功能前，我们会在此注明所用工具的名称。']),
   ('Google Play', ['你通过 Google Play 下载本游戏。Google 会依据其自身的<a href="{G}">隐私政策</a>处理数据，例如安装数据和崩溃报告，并以汇总形式提供给开发者。']),
   ('你的权利', ['根据欧盟《通用数据保护条例》（GDPR），你可以要求访问、更正或删除你的数据，限制处理，并可随时撤回同意。你也可以向波兰数据保护机构（Prezes Urzędu Ochrony Danych Osobowych）或你所在国家的主管机构投诉。由于我们没有存放玩家数据的服务器，关于广告和 Play 游戏数据，Google 能最快帮到你，但我们也乐意回答任何问题。']),
   ('儿童', ['本游戏面向 13 岁及以上的玩家，并非针对儿童。我们不会有意收集儿童的数据。']),
   ('变更', ['如果我们改变数据处理方式，会在发布相应版本之前更新本页面及顶部日期。']),
   ('联系我们', ['隐私相关问题：' + MAIL]),
  ],
  lang_note='本政策提供多种语言版本。如各版本之间存在差异，以波兰语版本为准。'),

'th': dict(
  game='Gulpy: หลุมดำจิ๋ว', title='นโยบายความเป็นส่วนตัว', since='มีผลตั้งแต่วันที่', pick='ภาษา',
  intro='เกม Gulpy: หลุมดำจิ๋ว (ต่อไปเรียกว่า “เกม”) สร้างโดย Small Cup Games ผู้พัฒนาเกมอิสระจากประเทศโปแลนด์ หน้านี้อธิบายว่าเกมประมวลผลข้อมูลใดบ้าง',
  s=[
   ('โดยสรุป', ['เกมนี้เล่นฟรีและมีโฆษณา ไม่ต้องสร้างบัญชีหรือเข้าสู่ระบบ และเราไม่มีเซิร์ฟเวอร์ของเราเองที่เก็บข้อมูลผู้เล่น ข้อมูลอาจถูกประมวลผลโดยผู้ให้บริการของเรา ได้แก่ Google AdMob (โฆษณา) Google Play (การดาวน์โหลด การซื้อ) และ Google Play Games (กระดานคะแนน) คุณเลือกยินยอมหรือปฏิเสธโฆษณาที่ปรับให้เหมาะกับคุณได้ และเปลี่ยนการเลือกได้ทุกเมื่อ',
              'บางเวอร์ชันทดสอบยังไม่มีโฆษณา การซื้อ หรือกระดานคะแนน ในกรณีนั้นจะไม่มีการประมวลผลข้อมูลที่อธิบายไว้ในส่วนเหล่านั้น']),
   ('สิ่งที่เกมบันทึกไว้ในโทรศัพท์ของคุณ', [['สถิติสูงสุดและผลการเล่นแต่ละตา', 'ความคืบหน้าในโหมดเนื้อเรื่อง (ดาว ฝุ่นดาว พลังพิเศษ)', 'การตั้งค่า (เพลง เสียงประกอบ การสั่น ภาษา)', 'สถานะการซื้อและการเลือกยินยอมเรื่องโฆษณาของคุณ'],
              'ข้อมูลเหล่านี้อยู่ในอุปกรณ์ของคุณเท่านั้น และเราเข้าถึงไม่ได้ คุณลบได้โดยถอนการติดตั้งเกม หรือล้างข้อมูลของเกมในการตั้งค่า Android']),
   ('โฆษณา (Google AdMob)', ['เกมแสดงโฆษณาจากเครือข่าย Google AdMob ได้แก่ โฆษณาแบบมีรางวัลที่คุณเลือกดูเองเพื่อรับโอกาสครั้งที่สอง และบางครั้งเป็นโฆษณาเต็มหน้าจอระหว่างตา ไม่มีโฆษณาระหว่างกำลังเล่นเด็ดขาด',
              'เพื่อแสดงโฆษณา AdMob อาจประมวลผลรหัสโฆษณาของอุปกรณ์ ที่อยู่ IP ตำแหน่งโดยประมาณที่ได้จากที่อยู่ IP ข้อมูลอุปกรณ์ และการโต้ตอบของคุณกับโฆษณา เมื่อเปิดเกมครั้งแรกในเขตเศรษฐกิจยุโรป สหราชอาณาจักร และสวิตเซอร์แลนด์ คุณจะเห็นหน้าต่างขอความยินยอม หากคุณปฏิเสธโฆษณาที่ปรับให้เหมาะกับคุณ คุณยังเล่นได้ตามปกติและจะเห็นโฆษณาทั่วไป คุณเปลี่ยนการเลือกได้ในการตั้งค่าของเกม',
              'คุณยังรีเซ็ตหรือลบรหัสโฆษณาได้ในการตั้งค่าโทรศัพท์ (โดยทั่วไปคือ Google → โฆษณา หรือ ความเป็นส่วนตัว → โฆษณา) รายละเอียด: <a href="{P}">Google ใช้ข้อมูลจากแอปของพาร์ทเนอร์อย่างไร</a>']),
   ('การซื้อ “เลี้ยงกาแฟ Gulpy”', ['การซื้อครั้งเดียวจะปิดโฆษณาทั้งหมด การชำระเงินดำเนินการโดย Google Play เราไม่เห็นข้อมูลการชำระเงินของคุณ เราได้รับเพียงการยืนยันการซื้อ ซึ่งช่วยให้คุณกู้คืนการซื้อในโทรศัพท์เครื่องใหม่ได้']),
   ('กระดานคะแนน (Google Play Games)', ['หากคุณเข้าสู่ระบบ Google Play Games คะแนนและชื่อผู้เล่น Play Games ของคุณจะปรากฏในกระดานคะแนนที่ผู้เล่นคนอื่นมองเห็น การเข้าสู่ระบบไม่บังคับ หากไม่เข้าสู่ระบบ เกมยังเล่นได้ตามปกติเพียงแต่ไม่มีกระดานคะแนน']),
   ('สถิติของเกม', ['เพื่อปรับปรุงเกม เราอาจเก็บสถิติแบบไม่ระบุตัวตน เช่น จำนวนตาที่เล่นต่อวัน และผู้เล่นกลับมาเล่นในวันถัดไปหรือไม่ เราไม่เชื่อมโยงข้อมูลนี้กับชื่อหรือที่อยู่ของคุณ ก่อนเปิดใช้ฟังก์ชันนี้ เราจะระบุชื่อเครื่องมือไว้ที่นี่']),
   ('Google Play', ['คุณดาวน์โหลดเกมจาก Google Play ซึ่ง Google จะประมวลผลข้อมูลตาม<a href="{G}">นโยบายความเป็นส่วนตัว</a>ของตนเอง เช่น ข้อมูลการติดตั้งและรายงานข้อขัดข้อง ซึ่งให้แก่นักพัฒนาในรูปแบบข้อมูลรวม']),
   ('สิทธิของคุณ', ['ตามกฎหมาย GDPR ของสหภาพยุโรป คุณขอเข้าถึง แก้ไข หรือลบข้อมูลของคุณ ขอจำกัดการประมวลผล และถอนความยินยอมได้ทุกเมื่อ คุณยังร้องเรียนต่อหน่วยงานคุ้มครองข้อมูลของโปแลนด์ (Prezes Urzędu Ochrony Danych Osobowych) หรือหน่วยงานในประเทศของคุณได้ เนื่องจากเราไม่มีเซิร์ฟเวอร์ที่เก็บข้อมูลผู้เล่น สำหรับข้อมูลโฆษณาและ Play Games ทาง Google จะช่วยคุณได้เร็วที่สุด แต่เรายินดีตอบทุกคำถาม']),
   ('เด็ก', ['เกมนี้เหมาะสำหรับผู้เล่นอายุ 13 ปีขึ้นไป และไม่ได้มุ่งเป้าไปที่เด็ก เราไม่เก็บข้อมูลของเด็กโดยเจตนา']),
   ('การเปลี่ยนแปลง', ['หากเราเปลี่ยนวิธีประมวลผลข้อมูล เราจะอัปเดตหน้านี้และวันที่ด้านบนก่อนเผยแพร่เวอร์ชันนั้น']),
   ('ติดต่อ', ['คำถามเรื่องความเป็นส่วนตัว: ' + MAIL]),
  ],
  lang_note='นโยบายนี้มีหลายภาษา หากฉบับแปลแตกต่างกัน ให้ถือฉบับภาษาโปแลนด์เป็นหลัก'),

'ja': dict(
  game='Gulpy：ちいさなブラックホール', title='プライバシーポリシー', since='施行日：', pick='言語',
  intro='「Gulpy：ちいさなブラックホール」（以下「本ゲーム」）は、ポーランドの独立系ゲーム開発者 Small Cup Games が制作しています。このページでは、本ゲームが扱う情報について説明します。',
  s=[
   ('概要', ['本ゲームは無料で、広告を含みます。アカウント登録やログインは不要で、プレイヤーのデータを保存する自社サーバーはありません。データは次の提供事業者によって処理される場合があります：Google AdMob（広告）、Google Play（ダウンロード、購入）、Google Play ゲーム（ランキング）。パーソナライズ広告への同意・拒否はいつでも変更できます。',
            '一部のテスト版には、広告・購入・ランキングがまだありません。その場合、該当する項目で説明しているデータは処理されません。']),
   ('本ゲームがスマートフォンに保存する情報', [['ハイスコアとプレイ結果', 'ストーリーモードの進行状況（星、星くず、パワー）', '設定（音楽、効果音、振動、言語）', '購入状況と広告に関する同意の選択'],
            'これらのデータは端末内にのみ保存され、私たちはアクセスできません。ゲームをアンインストールするか、Android の設定でゲームのデータを消去すると削除されます。']),
   ('広告（Google AdMob）', ['本ゲームでは Google AdMob ネットワークの広告を表示します。セカンドチャンスを得るために自分で選んで見るリワード広告と、ときどきプレイの合間に表示される全画面広告です。プレイ中には表示しません。',
            '広告を表示するため、AdMob は端末の広告 ID、IP アドレス、そこから推定されるおおよその位置、端末情報、広告への反応を処理することがあります。欧州経済領域、英国、スイスで初めて起動すると、同意画面が表示されます。パーソナライズ広告を拒否してもプレイでき、パーソナライズされていない広告が表示されます。選択はゲームの設定で変更できます。',
            '広告 ID は、スマートフォンの設定（通常は Google → 広告、または プライバシー → 広告）でリセットまたは削除することもできます。詳細：<a href="{P}">Google によるパートナー アプリのデータの使用について</a>。']),
   ('購入「Gulpyにコーヒーをおごる」', ['一度の購入で広告が表示されなくなります。支払いは Google Play が処理し、私たちがお支払い情報を見ることはありません。受け取るのは購入確認のみで、新しいスマートフォンで購入を復元するために使われます。']),
   ('ランキング（Google Play ゲーム）', ['Google Play ゲームにログインすると、スコアと Play ゲームのプレイヤー名が、他のプレイヤーにも見えるランキングに表示されます。ログインは任意です。ログインしなくても、ランキングがないだけで通常どおり遊べます。']),
   ('ゲームの統計', ['ゲームの改善のため、1日のプレイ回数や翌日にまた遊びに来たかどうかなど、匿名の統計を収集することがあります。氏名や住所とは結び付けません。この機能を有効にする前に、使用するツールの名前をここに記載します。']),
   ('Google Play', ['本ゲームは Google Play からダウンロードします。その際 Google は独自の<a href="{G}">プライバシー ポリシー</a>に従ってデータを処理します（例：インストールデータやクラッシュレポート。開発者には集計された形で提供されます）。']),
   ('あなたの権利', ['EU の一般データ保護規則（GDPR）に基づき、データへのアクセス、訂正、削除、処理の制限を求めることができ、同意はいつでも撤回できます。ポーランドのデータ保護機関（Prezes Urzędu Ochrony Danych Osobowych）またはお住まいの国の機関に苦情を申し立てることもできます。プレイヤーのデータを保存するサーバーはないため、広告や Play ゲームのデータについては Google がもっとも早く対応できますが、ご質問には喜んでお答えします。']),
   ('お子さまについて', ['本ゲームは13歳以上のプレイヤーを対象としており、子ども向けではありません。子どものデータを意図的に収集することはありません。']),
   ('変更', ['データの扱いを変更する場合は、そのバージョンを公開する前に、このページと上部の日付を更新します。']),
   ('お問い合わせ', ['プライバシーに関するご質問：' + MAIL]),
  ],
  lang_note='本ポリシーは複数の言語で提供しています。内容に相違がある場合は、ポーランド語版が優先されます。'),
}

def block(x):
    if isinstance(x, list):
        return '<ul>\n' + '\n'.join(f'  <li>{i}</li>' for i in x) + '\n</ul>'
    return f'<p>{x}</p>'

def article(c):
    t = T[c]; hl = HL.get(c, c)
    G = f'https://policies.google.com/privacy?hl={hl}'; P = f'https://policies.google.com/technologies/partner-sites?hl={hl}'
    lang = 'zh-Hans' if c == 'zh' else c
    out = [f'<article class="pol" data-lang="{c}" lang="{lang}">',
           f'<h1>{html.escape(t["game"])}<br>{html.escape(t["title"])}</h1>',
           f'<p class="data">{t["since"]} {DATA[c]}</p>', f'<p>{t["intro"]}</p>']
    for h, items in t['s']:
        out.append(f'<h2>{html.escape(h)}</h2>')
        out += [block(i).replace('{G}', G).replace('{P}', P) for i in items]
    out.append(f'<p class="data">{t["lang_note"]}</p>')
    out.append('</article>')
    return '\n'.join(out)

opts = ''.join(f'<option value="{c}">{n}</option>' for c, n in NAMES)
titles = {c: f'{T[c]["game"].split("：")[0].split(":")[0].strip()}: {T[c]["title"]}' for c in T}
order = [c for c, _ in NAMES]
page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="canonical" href="https://smallcupgames.com/gulpy/prywatnosc.html">
<link rel="icon" href="img/ikona.png" type="image/png">
<title>Gulpy: Privacy policy</title>
<style>
  body {{ margin: 0; background: #1c0a14; color: #fff4ea; font: 17px/1.6 system-ui, -apple-system, "Segoe UI", Roboto, "Noto Sans", "Noto Sans SC", "Noto Sans JP", "Noto Sans Thai", sans-serif; }}
  main {{ max-width: 720px; margin: 0 auto; padding: 28px 22px 60px; }}
  .top {{ display: flex; justify-content: space-between; align-items: center; gap: 12px; flex-wrap: wrap; }}
  h1 {{ font-size: 30px; line-height: 1.25; margin: 26px 0 6px; }}
  h2 {{ font-size: 21px; margin: 32px 0 8px; color: #ffc15a; }}
  p, li {{ color: #f3e3d6; }}
  [lang="th"] p, [lang="th"] li {{ line-height: 1.85; }}
  a {{ color: #ffc15a; }}
  .data {{ color: #b9a39a; font-size: 15px; }}
  select {{ background: #2a1220; color: #fff4ea; border: 1px solid #4a2a35; border-radius: 10px; padding: 7px 10px; font: inherit; font-size: 15px; }}
  .pol + .pol {{ border-top: 1px solid #4a2a35; margin-top: 48px; }}
  .js .pol {{ display: none; }} .js .pol.on {{ display: block; border: 0; margin: 0; }}
</style>
<script>document.documentElement.className = 'js';</script>
</head>
<body>
<main>
<div class="top">
  <p class="data"><a href="../index.html">← Small Cup Games</a> · <a href="index.html">Gulpy</a></p>
  <select id="lang" aria-label="Language">{opts}</select>
</div>
{chr(10).join(article(c) for c in order)}
</main>
<script>
(function () {{
  var KEY = 'scg-lang', T = {titles!r};
  var arts = document.querySelectorAll('.pol'), codes = [], s = document.getElementById('lang');
  arts.forEach(function (a) {{ codes.push(a.dataset.lang); }});
  function detect() {{
    var q = (location.hash || '').slice(1); if (codes.indexOf(q) >= 0) return q;
    try {{ var v = localStorage.getItem(KEY); if (codes.indexOf(v) >= 0) return v; }} catch (e) {{}}
    var list = navigator.languages || [navigator.language || 'en'];
    for (var i = 0; i < list.length; i++) {{ var c = String(list[i]).toLowerCase().slice(0, 2); if (codes.indexOf(c) >= 0) return c; }}
    return 'en';
  }}
  function set(c) {{
    arts.forEach(function (a) {{ a.classList.toggle('on', a.dataset.lang === c); }});
    document.documentElement.lang = c === 'zh' ? 'zh-Hans' : c;
    document.title = T[c]; s.value = c;
    try {{ localStorage.setItem(KEY, c); }} catch (e) {{}}
  }}
  s.addEventListener('change', function () {{ set(s.value); window.scrollTo(0, 0); }});
  set(detect());
}})();
</script>
</body>
</html>
'''
pathlib.Path('gulpy/prywatnosc.html').write_text(page, encoding='utf-8')
print('gulpy/prywatnosc.html', len(page))
