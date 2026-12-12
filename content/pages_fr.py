# Pages de contenu françaises de cartoonify.me (voir PAGES_SPEC.md).
# Public visé : France, Belgique, Suisse, Québec. L’app est en anglais : libellés d’interface et noms de styles en anglais.
# Règles : pas de prix, de notes, de chiffres ou d’avis inventés ; aucune affiliation à un studio ou une marque.

PAGES = [
dict(key="anime", kind="k1", lang="fr", path="/fr/styles/style-anime/",
     title="Photo style manga et anime : se transformer en personnage anime",
     desc="Transformez votre photo en personnage de style anime ou manga avec l’IA : à quoi ressemble le style, quelle photo choisir et comment le créer dans l’app.",
     h1="Transformer sa photo en style anime",
     intro="Grands yeux, traits nets et couleurs lumineuses : le style Anime fait de votre portrait un héros de manga. Voici comment obtenir un résultat qui vous ressemble encore.",
     img="anime",
     body="""<h2>À quoi ressemble le style Anime</h2>
<p>Le style Anime de Cartoonify Me reprend les codes de l’animation japonaise telle qu’on la connaît dans les séries et les mangas : des yeux agrandis et très expressifs, un nez et une bouche simplifiés, des cheveux dessinés en mèches bien découpées et une peau aux ombres franches. Les couleurs sont vives, les contours propres, et l’arrière-plan prend souvent un aspect peint.</p>
<p>Ce qui fait la force du style, c’est qu’il garde vos signes distinctifs : coupe de cheveux, lunettes, barbe, forme du visage. Vous restez reconnaissable, mais comme si vous sortiez d’un générique de série animée.</p>
<h2>Pour quoi l’utiliser</h2>
<ul>
<li><b>Photo de profil</b> sur les réseaux sociaux, les forums ou les messageries : un visage lisible même en petit.</li>
<li><b>Avatar gaming</b> ou pour une chaîne de streaming.</li>
<li><b>Cadeau</b> pour un ami fan de manga, à condition qu’il soit d’accord pour que vous utilisiez sa photo.</li>
<li><b>Couverture ou illustration</b> pour un post, une story ou une carte d’invitation.</li>
</ul>
<h2>Quelle photo choisir</h2>
<ol class="checks">
<li><b>Un portrait de face ou de trois quarts.</b> Le style insiste sur les yeux : ils doivent être bien visibles, sans lunettes de soleil.</li>
<li><b>Une lumière douce.</b> Une fenêtre en face de vous suffit ; les ombres dures deviennent des taches sombres.</li>
<li><b>Un fond simple.</b> L’IA le redessine, mais un décor chargé détourne l’attention de votre visage.</li>
<li><b>Une expression marquée.</b> Un grand sourire ou un air déterminé passent très bien en anime.</li>
<li><b>Une seule personne.</b> Pour une photo de groupe, chaque personne doit avoir donné son accord.</li>
</ol>
<h2>Combiner Anime et Character Persona</h2>
<p>Le style Anime se marie très bien avec les personnages proposés dans Character Persona. <b>Superhero</b> donne une affiche de héros d’action, <b>Angel</b> une version lumineuse et douce, <b>Vampire</b> une ambiance de série fantastique, et <b>Robot</b> un look de science-fiction. Si vous préférez rester vous-même, laissez <b>None</b>.</p>
<h2>Créer votre version anime dans l’app</h2>
<ol>
<li>Ouvrez Cartoonify Me et touchez <b>Add Your Photo</b>.</li>
<li>Dans <b>Cartoon Style</b>, sélectionnez <b>Anime</b>.</li>
<li>Choisissez éventuellement un personnage dans <b>Character Persona</b>.</li>
<li>Réglez <b>Number of Images</b> : plusieurs images donnent des variantes de pose et d’expression parmi lesquelles choisir.</li>
<li>Touchez <b>Create Cartoon</b>, puis enregistrez votre préférée avec Save ou toute la série avec Save All.</li>
</ol>
<h2>Anime ou Cartoon ?</h2>
<p>Si vous hésitez, comparez les deux sur la même photo. Le style Anime affine les traits et agrandit les yeux, tandis que le style Cartoon arrondit les formes et exagère les expressions façon dessin animé occidental. Le premier est souvent plus flatteur, le second plus drôle. Notre guide anime ou cartoon détaille les différences.</p>
<h2>Erreurs fréquentes à éviter</h2>
<p>Les photos prises de très près avec la caméra frontale déforment le nez et le front, ce que le style Anime accentue. Les filtres beauté lissent trop la peau et effacent les repères du visage. Enfin, une photo où vous regardez ailleurs donne souvent un regard flou ou mal placé : regardez l’objectif, et le personnage vous regardera aussi.</p>""",
     faq=[("Est-ce que je reste reconnaissable en style anime ?", "En général oui : l’IA garde la coiffure, la forme du visage et les accessoires comme les lunettes. Les résultats varient selon la photo, d’où l’intérêt de créer plusieurs images."),
          ("Puis-je transformer la photo de quelqu’un d’autre ?", "Seulement avec son accord. Pour un enfant, c’est un parent ou un tuteur qui décide."),
          ("Faut-il une photo de profil ou de face ?", "De face ou de trois quarts, avec les yeux bien visibles. Un profil strict donne des résultats moins réguliers.")],
     related=["cartoon", "anime-vs-cartoon", "profile-picture"]),

dict(key="cartoon", kind="k1", lang="fr", path="/fr/styles/style-cartoon/",
     title="Transformer une photo en dessin animé : le style Cartoon",
     desc="Le style Cartoon de Cartoonify Me transforme votre photo en personnage de dessin animé expressif. Rendu, usages, photos idéales et étapes dans l’app.",
     h1="Le style Cartoon : votre photo en personnage de dessin animé",
     intro="C’est le style le plus classique de l’app : des formes arrondies, des couleurs franches et une expression exagérée. Idéal pour se voir en héros de dessin animé.",
     img="cartoon",
     body="""<h2>À quoi ressemble le style Cartoon</h2>
<p>Le style Cartoon transforme votre photo en personnage de dessin animé tel qu’on l’imagine spontanément : une tête un peu plus grande que nature, des yeux ronds, un sourire élargi, des contours bien noirs et des couleurs pleines, sans textures compliquées. Les traits sont simplifiés, mais les détails qui font votre personnalité sont accentués : une frange, des taches de rousseur, un sourire en coin.</p>
<p>Le résultat a un côté joyeux et accessible qui plaît à tout le monde, des enfants aux collègues de bureau.</p>
<h2>Les meilleurs usages</h2>
<ul>
<li><b>Photo de profil</b> pour WhatsApp, Instagram, LinkedIn version décontractée ou un compte professionnel créatif.</li>
<li><b>Caricature cadeau</b> pour un anniversaire, un départ en retraite ou un pot de départ.</li>
<li><b>Illustration de contenu</b> : miniature de vidéo, bannière, carte de vœux.</li>
<li><b>Mascotte personnelle</b> pour un blog ou une petite activité.</li>
</ul>
<h2>Quelle photo donne le meilleur dessin animé</h2>
<ol class="checks">
<li><b>Une expression franche.</b> Le style amplifie les émotions : un rire, un clin d’œil ou une grimace donnent un personnage plein de vie.</li>
<li><b>Le visage bien cadré.</b> Un portrait du buste ou plus serré fonctionne mieux qu’une photo de loin.</li>
<li><b>Une bonne lumière.</b> Évitez le contre-jour, qui assombrit le visage.</li>
<li><b>Des vêtements identifiables.</b> Une couleur ou un motif marqué se retrouve dans le dessin et aide à vous reconnaître.</li>
</ol>
<h2>Ajouter un personnage</h2>
<p>Le style Cartoon est une base parfaite pour les Character Persona. Avec <b>Zombie</b>, vous obtenez un monstre plus drôle qu’effrayant, idéal pour Halloween. <b>Superhero</b> fait de vous le héros d’un dessin animé du samedi matin, et <b>Robot</b> vous donne des pièces métalliques et des boulons. Le choix <b>Random</b> est amusant si vous créez plusieurs images d’un coup : chaque image peut vous surprendre.</p>
<h2>Les étapes dans l’app</h2>
<ol>
<li>Touchez <b>Add Your Photo</b> et choisissez votre portrait.</li>
<li>Dans <b>Cartoon Style</b>, sélectionnez <b>Cartoon</b>.</li>
<li>Choisissez un personnage ou laissez <b>None</b>.</li>
<li>Réglez <b>Number of Images</b> entre 1 et 10.</li>
<li>Touchez <b>Create Cartoon</b>, faites défiler les résultats et touchez <b>Save</b> ou <b>Share</b>.</li>
</ol>
<h2>Cartoon, Anime ou Yellow Family ?</h2>
<p>Ces trois styles sont souvent comparés. Cartoon est le plus polyvalent. Anime est plus fin et plus « beau ». Yellow Family est plus comique, avec une peau jaune et un univers de sitcom animée. Si votre objectif est de faire rire, testez les trois avec Cartoonify Me sur la même photo et gardez celui qui provoque la meilleure réaction.</p>
<h2>Bon à savoir</h2>
<p>Les résultats de l’IA varient d’une photo à l’autre et d’une image à l’autre. C’est pourquoi il vaut la peine de créer plusieurs images et de choisir la meilleure. Vous retrouvez toutes vos créations dans <b>Cartoon History</b>, avec la date et le style utilisé.</p>
<h2>Erreurs fréquentes à éviter</h2>
<p>Une photo trop sérieuse donne un dessin animé un peu figé : le style a besoin d’émotion. Une photo prise de loin, où le visage est minuscule, perd la ressemblance. Et un décor très chargé détourne l’attention du personnage. Si le premier essai ne vous convainc pas, changez de photo avant de changer de style.</p>""",
     faq=[("Quelle différence entre le style Cartoon et le style Anime ?", "Cartoon arrondit les formes et exagère les expressions ; Anime affine les traits et agrandit les yeux. Le premier est plus comique, le second plus stylisé."),
          ("Puis-je faire une caricature cadeau avec ce style ?", "Oui, c’est l’un de ses usages les plus courants. Utilisez une photo de la personne avec son accord, et créez plusieurs images pour choisir la plus réussie."),
          ("Le résultat est-il en haute qualité ?", "L’app enregistre des images PNG en haute qualité, dans plusieurs formats d’image.")],
     related=["anime", "cartoon-portrait-gift", "yellow-family"]),

dict(key="clay", kind="k1", lang="fr", path="/fr/styles/style-pate-a-modeler/",
     title="Photo en pâte à modeler : le style Clay",
     desc="Transformez votre photo en figurine de pâte à modeler avec le style Clay : rendu, idées d’usage, photos qui marchent le mieux et étapes dans Cartoonify Me.",
     h1="Le style Clay : votre portrait en pâte à modeler",
     intro="Avec le style Clay, votre visage semble modelé à la main, comme un personnage de film d’animation image par image. Un rendu chaleureux, drôle et étonnamment ressemblant.",
     img="clay",
     body="""<h2>À quoi ressemble le style Clay</h2>
<p>Le style Clay donne à votre portrait l’aspect d’une figurine en pâte à modeler : des volumes doux et arrondis, une surface légèrement mate, parfois de petites traces de doigts, et des yeux souvent ronds et brillants. L’éclairage rappelle celui d’un petit studio de tournage, avec des ombres douces qui soulignent le relief.</p>
<p>Contrairement aux styles dessinés, Clay travaille en volume. Votre nez, vos joues et votre coiffure deviennent de vraies formes, ce qui rend le résultat très tactile.</p>
<h2>Pour quoi l’utiliser</h2>
<ul>
<li><b>Photo de profil originale</b> qui se démarque des avatars dessinés.</li>
<li><b>Carte de vœux ou faire-part</b> : le côté artisanal se prête bien aux fêtes.</li>
<li><b>Portrait de famille</b> où chacun devient une petite figurine, avec l’accord de tous.</li>
<li><b>Contenu pour les réseaux sociaux</b> : le rendu « fait main » attire l’œil dans un fil d’actualité.</li>
</ul>
<h2>Les photos qui marchent le mieux</h2>
<ol class="checks">
<li><b>Une lumière diffuse.</b> Le style crée ses propres ombres ; une lumière douce lui laisse le champ libre.</li>
<li><b>Un visage expressif.</b> La pâte à modeler adore les grands sourires et les sourcils levés.</li>
<li><b>Une coiffure visible.</b> Les cheveux deviennent une forme sculptée : mieux vaut qu’ils ne soient pas coupés par le cadre.</li>
<li><b>Peu d’accessoires fins.</b> Les bijoux très délicats ou les motifs serrés sont simplifiés.</li>
</ol>
<h2>Clay et Character Persona</h2>
<p>Le volume de la pâte à modeler rend certains personnages particulièrement réussis. <b>Zombie</b> donne un petit monstre attachant, <b>Vampire</b> une figurine de film d’Halloween, et <b>Robot</b> un personnage de science-fiction rétro. Pour une carte de Noël, <b>Angel</b> fonctionne très bien.</p>
<h2>Créer une photo en pâte à modeler</h2>
<ol>
<li>Dans Cartoonify Me, touchez <b>Add Your Photo</b>.</li>
<li>Ouvrez <b>Cartoon Style</b> et choisissez <b>Clay</b> (touchez <b>Show All</b> s’il n’apparaît pas tout de suite).</li>
<li>Ajoutez un personnage dans <b>Character Persona</b> si vous le souhaitez.</li>
<li>Réglez <b>Number of Images</b>, puis touchez <b>Create Cartoon</b>.</li>
<li>Comparez les résultats et enregistrez vos favoris avec <b>Save</b> ou <b>Save All</b>.</li>
</ol>
<h2>Clay ou Toy ?</h2>
<p>Les deux styles donnent un objet en trois dimensions. Clay ressemble à une matière souple et modelée à la main, avec un rendu doux. Toy évoque plutôt un jouet en plastique ou en vinyle, plus lisse et plus brillant. Si vous aimez le côté artisanal, choisissez Clay ; si vous voulez une figurine de collection, essayez Toy.</p>
<h2>Bon à savoir</h2>
<p>Comme pour tous les styles, chaque image est un peu différente. Créer plusieurs images vous laisse choisir l’expression qui vous ressemble le plus. Vos créations restent dans <b>Cartoon History</b>.</p>
<h2>Idées de mise en scène</h2>
<p>La pâte à modeler se prête aux petites histoires : une série de portraits de toute la famille pour une carte de fin d’année, un « making-of » où vous montrez la photo d’origine puis sa version modelée, ou un personnage récurrent pour illustrer vos publications. En gardant le même style et le même cadrage d’une photo à l’autre, vous obtenez une collection cohérente, comme les personnages d’un même film.</p>""",
     faq=[("Le style Clay fonctionne-t-il avec des photos de groupe ?", "Il peut, mais un portrait individuel donne un résultat plus net. Pour un groupe, chaque personne doit être d’accord."),
          ("Pourquoi mon portrait Clay paraît-il plus rond que moi ?", "C’est le principe du style : la pâte à modeler arrondit les volumes. Essayez plusieurs images pour trouver la plus ressemblante."),
          ("Quelle différence avec le style Toy ?", "Clay imite une matière modelée à la main, mate et douce ; Toy ressemble à un jouet en plastique plus lisse.")],
     related=["toy", "cartoon-portrait-gift", "social-media-content"]),

dict(key="gothic", kind="k1", lang="fr", path="/fr/styles/style-gothique/",
     title="Photo style gothique : portrait cartoon sombre et élégant",
     desc="Le style Gothic transforme votre photo en portrait cartoon sombre et élégant. Ambiance, usages, choix de la photo, personnages Vampire et étapes dans l’app.",
     h1="Le style Gothic : un portrait cartoon sombre et élégant",
     intro="Teintes nocturnes, contrastes forts et atmosphère mystérieuse : le style Gothic donne à votre portrait une élégance sombre. Parfait pour Halloween, mais pas seulement.",
     img="gothic",
     body="""<h2>À quoi ressemble le style Gothic</h2>
<p>Le style Gothic plonge votre portrait dans une ambiance sombre et raffinée : une palette de noirs, de violets, de bordeaux et de gris froids, une peau souvent pâle, des yeux soulignés et des contrastes marqués. Les décors évoquent volontiers la nuit, les vieilles pierres ou les tissus lourds. Le résultat reste un dessin, mais avec une atmosphère de conte fantastique.</p>
<p>C’est un style qui assume le mystère : il convient aussi bien aux amateurs d’esthétique gothique qu’à ceux qui veulent simplement un portrait plus dramatique.</p>
<h2>Pour quoi l’utiliser</h2>
<ul>
<li><b>Halloween</b> : photo de profil de saison, invitation à une soirée costumée.</li>
<li><b>Avatar</b> pour un jeu de rôle, un serveur de discussion ou un pseudo de streaming.</li>
<li><b>Illustration</b> pour une playlist, une couverture de nouvelle ou un post sur un livre fantastique.</li>
<li><b>Portrait cadeau</b> pour un ami amateur de romans gothiques ou de films fantastiques.</li>
</ul>
<h2>Quelle photo choisir</h2>
<ol class="checks">
<li><b>Une expression sérieuse ou énigmatique.</b> Un regard fixe ou un léger sourire en coin s’accordent mieux avec l’ambiance qu’un grand éclat de rire.</li>
<li><b>Un éclairage latéral doux.</b> Une lumière venant d’un côté crée déjà du relief que le style accentue.</li>
<li><b>Des vêtements sombres.</b> Ils ne sont pas obligatoires, mais renforcent la cohérence du résultat.</li>
<li><b>Le visage bien net.</b> Les détails des yeux et des cheveux font tout le charme du style.</li>
</ol>
<h2>Gothic et Character Persona</h2>
<p>C’est le style idéal pour le personnage <b>Vampire</b> : le mariage des deux donne un portrait de comte ou de comtesse de la nuit. <b>Zombie</b> ajoute une touche horrifique, et <b>Angel</b> crée un contraste intéressant, entre lumière et obscurité. Pour un rendu plus sobre, gardez <b>None</b> : le style seul suffit à installer l’ambiance.</p>
<h2>Créer un portrait gothique dans l’app</h2>
<ol>
<li>Ouvrez Cartoonify Me et touchez <b>Add Your Photo</b>.</li>
<li>Dans <b>Cartoon Style</b>, touchez <b>Show All</b> et choisissez <b>Gothic</b>.</li>
<li>Sélectionnez <b>Vampire</b> ou un autre personnage dans <b>Character Persona</b>, ou laissez <b>None</b>.</li>
<li>Réglez <b>Number of Images</b>, puis touchez <b>Create Cartoon</b>.</li>
<li>Parcourez les résultats et enregistrez avec <b>Save</b>, ou partagez avec <b>Share</b>.</li>
</ol>
<h2>Gothic, Sketch ou Graphic Novel ?</h2>
<p>Ces trois styles peuvent donner des résultats sombres. Gothic mise sur l’atmosphère et la couleur. Graphic Novel insiste sur l’encrage et le découpage façon bande dessinée adulte. Sketch reste un dessin au crayon, plus neutre. Pour une ambiance d’Halloween ou de film fantastique, Gothic est le plus direct.</p>
<h2>À garder en tête</h2>
<p>Les résultats de l’IA varient selon la photo. Si un portrait vous paraît trop sombre, essayez une photo plus lumineuse ou créez plusieurs images pour comparer. Et comme toujours, n’utilisez que vos propres photos ou celles de personnes qui ont donné leur accord.</p>
<h2>Idées de mise en scène</h2>
<p>Pour une soirée costumée, créez une série Gothic de tous les invités qui le souhaitent et utilisez-la sur l’invitation. Pour un compte consacré aux romans fantastiques, gardez le même portrait sombre comme signature. Et pour Halloween, alternez Gothic avec None, puis avec Vampire, pour montrer la transformation étape par étape.</p>""",
     faq=[("Le style Gothic est-il effrayant ?", "Pas forcément : il est surtout sombre et élégant. Pour un résultat plus effrayant, ajoutez le personnage Zombie ou Vampire."),
          ("Quel personnage associer au style Gothic ?", "Vampire est le choix le plus naturel. Angel donne un contraste lumière-obscurité intéressant."),
          ("Puis-je l’utiliser pour une photo de profil d’Halloween ?", "Oui, c’est l’un de ses meilleurs usages. Un portrait serré sur le visage reste lisible même en petit format.")],
     related=["character-personas", "graphic-novel", "gaming-avatar"]),

dict(key="graphic-novel", kind="k1", lang="fr", path="/fr/styles/style-roman-graphique/",
     title="Photo style BD et roman graphique : le style Graphic Novel",
     desc="Transformez votre photo en case de bande dessinée avec le style Graphic Novel : encrage, ombres, usages, photos idéales et étapes dans Cartoonify Me.",
     h1="Le style Graphic Novel : votre photo en case de bande dessinée",
     intro="Encrage marqué, ombres franches et couleurs travaillées : le style Graphic Novel fait de votre photo une planche de roman graphique. Un rendu plus adulte et plus cinématographique que le cartoon classique.",
     img="graphic-novel",
     body="""<h2>À quoi ressemble le style Graphic Novel</h2>
<p>Le style Graphic Novel s’inspire des codes de la bande dessinée pour adultes et du roman graphique. Les contours sont tracés à l’encre, avec des épaisseurs variables ; les ombres sont des aplats noirs ou des hachures ; les couleurs sont plus nuancées que dans un dessin animé, parfois sourdes, parfois très contrastées. Les proportions restent réalistes : on ne vous agrandit pas les yeux, on vous dessine.</p>
<p>Le résultat ressemble à une case extraite d’un album, avec un vrai sens de la mise en scène.</p>
<h2>Pour quoi l’utiliser</h2>
<ul>
<li><b>Photo de profil sérieuse mais originale</b>, y compris dans un contexte professionnel créatif.</li>
<li><b>Visuel pour un post ou une vidéo</b> qui raconte une histoire.</li>
<li><b>Portrait cadeau</b> pour un lecteur de BD.</li>
<li><b>Avatar de jeu de rôle</b> ou de personnage d’enquête.</li>
</ul>
<h2>Quelle photo choisir</h2>
<ol class="checks">
<li><b>Une lumière avec du caractère.</b> Une lumière latérale ou une fin de journée crée des ombres que le style transforme en beaux aplats d’encre.</li>
<li><b>Un cadrage cinéma.</b> Un portrait de trois quarts ou une photo en buste avec un peu de décor donne une vraie case de BD.</li>
<li><b>Une expression naturelle.</b> Le style est réaliste : un regard concentré ou un sourire discret lui vont bien.</li>
<li><b>Une image nette.</b> L’encrage suit les contours de la photo ; le flou les rend imprécis.</li>
</ol>
<h2>Graphic Novel et Character Persona</h2>
<p>Le style se prête aux personnages qui racontent quelque chose. <b>Superhero</b> donne une couverture de comics, <b>Vampire</b> une planche de récit fantastique, <b>Zombie</b> une scène de survie, et <b>Robot</b> une ambiance de science-fiction. Avec <b>None</b>, vous obtenez un portrait de héros de polar ou de récit du quotidien.</p>
<h2>Créer votre case de BD</h2>
<ol>
<li>Dans Cartoonify Me, touchez <b>Add Your Photo</b>.</li>
<li>Dans <b>Cartoon Style</b>, touchez <b>Show All</b> puis <b>Graphic Novel</b>.</li>
<li>Choisissez un personnage dans <b>Character Persona</b> si vous le souhaitez.</li>
<li>Réglez <b>Number of Images</b>, puis touchez <b>Create Cartoon</b>.</li>
<li>Enregistrez votre case préférée avec <b>Save</b>, ou toute la série avec <b>Save All</b>.</li>
</ol>
<h2>Créer une mini-histoire</h2>
<p>Comme l’app peut produire jusqu’à 10 images à la fois, vous pouvez vous servir de plusieurs résultats pour composer une petite planche : trois ou quatre cases avec des expressions différentes, assemblées ensuite dans votre outil de montage préféré. Ajoutez des bulles et vous avez une BD personnelle à partager.</p>
<h2>Graphic Novel, Sketch ou Cartoon ?</h2>
<p>Graphic Novel est réaliste et encré, avec des couleurs. Sketch reste au crayon, plus léger et souvent monochrome. Cartoon exagère les traits pour faire sourire. Si vous cherchez une photo style BD sérieuse, Graphic Novel est le bon choix.</p>
<h2>Erreurs fréquentes à éviter</h2>
<p>Une photo plate, prise au flash de face, donne peu d’ombres à encrer et un résultat terne. Une photo trop sombre, à l’inverse, devient une masse noire. Visez l’entre-deux : une lumière qui sculpte le visage d’un côté, et un décor qui raconte quelque chose sans voler la vedette.</p>""",
     faq=[("Le style Graphic Novel est-il en couleur ?", "Oui, en général, avec des couleurs plus nuancées qu’un dessin animé et des ombres marquées à l’encre. Les résultats varient selon la photo."),
          ("Puis-je créer une vraie planche de BD ?", "L’app crée des images séparées. Vous pouvez en assembler plusieurs dans un outil de montage pour composer une planche."),
          ("Quelle différence avec le style Sketch ?", "Sketch imite un dessin au crayon, léger et souvent sans couleur ; Graphic Novel est encré et coloré comme une bande dessinée.")],
     related=["sketch", "gothic", "social-media-content"]),

dict(key="block-style", kind="k1", lang="fr", path="/fr/styles/style-briques/",
     title="Photo en figurine de briques : le style Block Style",
     desc="Le style Block Style transforme votre photo en petite figurine de briques à assembler. Rendu, usages, choix de la photo et étapes dans Cartoonify Me.",
     h1="Le style Block Style : devenez une figurine en briques",
     intro="Tête cylindrique, mains en pince et sourire imprimé : le style Block Style fait de vous une petite figurine de jeu de construction. Un rendu ludique qui amuse petits et grands.",
     img="block-style",
     body="""<h2>À quoi ressemble le style Block Style</h2>
<p>Le style Block Style est inspiré des figurines de jeux de briques à assembler : un corps rigide et articulé, une tête simple aux traits imprimés, des cheveux qui ressemblent à une pièce que l’on clipse et des couleurs plastiques bien franches. Le décor prend souvent lui aussi l’aspect d’un petit monde en briques.</p>
<p>Malgré la simplification extrême, l’IA garde vos repères : couleur et forme de la coiffure, barbe, lunettes, couleur des vêtements. C’est ce qui rend le résultat si drôle : on se reconnaît immédiatement en version jouet.</p>
<p>Le style est propre à l’app : il ne s’agit pas d’un produit officiel et Cartoonify Me n’est affilié à aucune marque de jouets.</p>
<h2>Pour quoi l’utiliser</h2>
<ul>
<li><b>Photo de profil ludique</b>, très lisible même en petit.</li>
<li><b>Cadeau</b> pour un passionné de construction ou un enfant, avec l’accord d’un parent pour la photo.</li>
<li><b>Invitation d’anniversaire</b> sur le thème des briques.</li>
<li><b>Portrait d’équipe</b> amusant pour une présentation ou un intranet, si chacun est d’accord.</li>
</ul>
<h2>Quelle photo choisir</h2>
<ol class="checks">
<li><b>Le haut du corps visible.</b> Le style transforme aussi la tenue : un cadrage en buste donne une figurine plus complète.</li>
<li><b>Des vêtements colorés.</b> Les couleurs unies passent très bien en plastique.</li>
<li><b>Une coiffure nette.</b> Elle devient la « pièce cheveux » de la figurine.</li>
<li><b>Un accessoire caractéristique.</b> Casquette, lunettes, casque audio : ils aident à vous reconnaître.</li>
</ol>
<h2>Block Style et Character Persona</h2>
<p>Les personnages donnent des figurines à thème. <b>Robot</b> crée un petit androïde en briques, <b>Superhero</b> une figurine de héros avec cape, <b>Zombie</b> et <b>Vampire</b> un set spécial Halloween, et <b>Angel</b> une figurine avec ailes et auréole. En créant plusieurs images avec <b>Random</b>, vous pouvez constituer une petite collection.</p>
<h2>Créer votre figurine dans l’app</h2>
<ol>
<li>Ouvrez Cartoonify Me et touchez <b>Add Your Photo</b>.</li>
<li>Dans <b>Cartoon Style</b>, touchez <b>Show All</b> et choisissez <b>Block Style</b>.</li>
<li>Ajoutez un personnage dans <b>Character Persona</b> si vous le souhaitez.</li>
<li>Réglez <b>Number of Images</b>, puis touchez <b>Create Cartoon</b>.</li>
<li>Enregistrez vos figurines avec <b>Save</b> ou <b>Save All</b>.</li>
</ol>
<h2>Block Style, Voxel Art ou Toy ?</h2>
<p>Ces trois styles transforment votre portrait en objet. Block Style donne une figurine de jeu de construction. Voxel Art reconstruit l’image en petits cubes, comme un monde de jeu vidéo. Toy produit un jouet ou une figurine de collection plus arrondi. Pour un cadeau à un fan de briques, Block Style est le plus évident ; pour un gamer, Voxel Art.</p>
<h2>Bon à savoir</h2>
<p>Les résultats de l’IA varient : selon la photo, la figurine sera plus ou moins détaillée. Créer plusieurs images permet de choisir la plus réussie. Toutes vos créations sont dans <b>Cartoon History</b>.</p>
<h2>Idée de présentation</h2>
<p>Pour un anniversaire sur le thème des briques, créez une figurine de chaque invité qui le souhaite et utilisez-les sur les cartons d’invitation ou les étiquettes de place. Gardez le même cadrage pour toutes les photos : vous obtiendrez une série de figurines homogène, comme une petite collection.</p>""",
     faq=[("Est-ce une figurine officielle d’une marque de jouets ?", "Non. Block Style est un style propre à l’app ; Cartoonify Me n’est affilié à aucune marque."),
          ("Puis-je créer une figurine pour un enfant ?", "Oui, si un parent ou un tuteur a choisi d’utiliser la photo. Un portrait en buste, souriant et coloré donne le meilleur résultat."),
          ("Quelle différence avec Voxel Art ?", "Block Style crée une figurine articulée ; Voxel Art reconstruit toute l’image en petits cubes, comme dans un jeu vidéo.")],
     related=["voxel-art", "toy", "cartoon-portrait-gift"]),

dict(key="emoji-style", kind="k1", lang="fr", path="/fr/styles/style-emoji/",
     title="Transformer une photo en emoji : le style Emoji Style",
     desc="Créez votre propre emoji à partir d’une photo avec le style Emoji Style : rendu, usages en messagerie, photos expressives et étapes dans Cartoonify Me.",
     h1="Le style Emoji Style : votre visage en emoji",
     intro="Un visage rond, brillant et ultra-expressif : le style Emoji Style transforme votre photo en emoji personnel. Parfait pour réagir dans les discussions avec votre propre tête.",
     img="emoji-style",
     body="""<h2>À quoi ressemble le style Emoji Style</h2>
<p>Le style Emoji Style simplifie votre visage au maximum pour en faire une petite icône : une tête arrondie, des traits épurés, des couleurs vives et un léger effet de volume brillant. L’expression est le cœur du résultat. Un sourire devient un grand sourire, un clin d’œil devient un clin d’œil appuyé, un air surpris devient franchement stupéfait.</p>
<p>Vos signes distinctifs, comme la coiffure, la couleur des cheveux, les lunettes ou la barbe, sont conservés pour que l’emoji soit bien le vôtre.</p>
<h2>Pour quoi l’utiliser</h2>
<ul>
<li><b>Réactions en messagerie</b> : envoyez votre propre tête plutôt qu’un emoji standard.</li>
<li><b>Photo de profil minimaliste</b>, lisible même en très petit format.</li>
<li><b>Signature visuelle</b> pour un blog, une newsletter ou une présentation.</li>
<li><b>Jeu entre amis</b> : chacun crée son emoji pour le groupe, avec l’accord de tous.</li>
</ul>
<h2>Une photo expressive avant tout</h2>
<ol class="checks">
<li><b>Exagérez l’expression.</b> Rire, bouder, faire un clin d’œil : plus l’émotion est claire, plus l’emoji est réussi.</li>
<li><b>Cadrez serré.</b> Le style ne garde presque que la tête : un gros plan sur le visage suffit.</li>
<li><b>De face.</b> Un emoji se lit de face ; les profils marchent moins bien.</li>
<li><b>Une lumière régulière.</b> Elle évite les ombres que le style transformerait en taches.</li>
</ol>
<h2>Créer une série d’emojis</h2>
<p>Pour avoir un vrai jeu de réactions, prenez plusieurs photos avec des expressions différentes : content, surpris, fatigué, amoureux, fâché. Créez ensuite un emoji pour chacune. Le réglage <b>Number of Images</b> vous donne en plus plusieurs variantes de chaque expression pour garder la meilleure.</p>
<h2>Emoji Style et Character Persona</h2>
<p>Les personnages ajoutent des emojis à thème : <b>Zombie</b> et <b>Vampire</b> pour Halloween, <b>Angel</b> pour un message gentil, <b>Robot</b> pour répondre « bien reçu » avec humour, <b>Superhero</b> pour annoncer une victoire.</p>
<h2>Les étapes dans l’app</h2>
<ol>
<li>Dans Cartoonify Me, touchez <b>Add Your Photo</b> et choisissez votre gros plan.</li>
<li>Dans <b>Cartoon Style</b>, touchez <b>Show All</b> puis <b>Emoji Style</b>.</li>
<li>Choisissez un personnage ou laissez <b>None</b>.</li>
<li>Réglez <b>Number of Images</b> et touchez <b>Create Cartoon</b>.</li>
<li>Enregistrez avec <b>Save</b> ou envoyez directement avec <b>Share</b>.</li>
</ol>
<h2>Emoji Style ou Minimalist ?</h2>
<p>Les deux styles simplifient beaucoup. Emoji Style garde du volume, de la brillance et une émotion appuyée : c’est une icône de discussion. Minimalist réduit l’image à quelques formes et couleurs plates : c’est plutôt une illustration graphique, plus sobre. Pour réagir dans un groupe, choisissez Emoji Style.</p>
<p>Comme toujours, les résultats de l’IA varient d’une photo à l’autre ; plusieurs essais permettent de trouver l’emoji qui vous ressemble le plus.</p>
<h2>Erreurs fréquentes à éviter</h2>
<p>Un visage neutre donne un emoji sans intérêt : forcez l’expression. Un cadrage trop large rend la tête minuscule. Et les accessoires qui cachent le visage, comme une capuche ou une main, se transforment mal. Gardez l’essentiel : votre tête, une émotion claire et une lumière régulière.</p>""",
     faq=[("Puis-je utiliser mon emoji comme autocollant dans les messageries ?", "L’app enregistre une image PNG que vous pouvez envoyer comme photo. La transformer en autocollant dépend de votre messagerie et d’autres outils."),
          ("Comment obtenir plusieurs expressions ?", "Prenez une photo par expression et créez un emoji pour chacune. Plusieurs images par création donnent aussi des variantes."),
          ("Faut-il une photo du visage entier ?", "Oui, de face et en gros plan. Le style garde surtout la tête.")],
     related=["minimalist", "social-media-content", "profile-picture"]),

dict(key="voxel-art", kind="k1", lang="fr", path="/fr/styles/style-voxel/",
     title="Photo en voxel art : votre portrait en petits cubes 3D",
     desc="Le style Voxel Art reconstruit votre photo en petits cubes 3D, façon jeu vidéo. Rendu, usages pour gamers, choix de la photo et étapes dans Cartoonify Me.",
     h1="Le style Voxel Art : votre portrait en petits cubes",
     intro="Avec le style Voxel Art, votre photo est reconstruite cube par cube, comme un personnage de jeu vidéo en 3D. Le style préféré des gamers pour un avatar qui a du caractère.",
     img="voxel-art",
     body="""<h2>À quoi ressemble le style Voxel Art</h2>
<p>Un voxel, c’est un pixel en trois dimensions : un petit cube. Le style Voxel Art reconstruit votre portrait, et souvent son décor, avec ces cubes. Le visage devient une forme anguleuse, les cheveux des blocs empilés, les couleurs des aplats nets sur chaque face. Le rendu est inspiré des jeux vidéo construits en blocs, avec leur charme rétro et leur aspect de monde à assembler.</p>
<p>Malgré la géométrie, l’IA conserve les couleurs de vos cheveux, de votre peau et de vos vêtements, ainsi que les accessoires marquants. On se reconnaît, en version personnage jouable.</p>
<h2>Pour quoi l’utiliser</h2>
<ul>
<li><b>Avatar gaming</b> pour un profil de joueur, un serveur de discussion ou une chaîne de streaming.</li>
<li><b>Miniature de vidéo</b> pour du contenu jeu vidéo.</li>
<li><b>Cadeau</b> pour un ami qui passe ses soirées à construire des mondes.</li>
<li><b>Visuel d’équipe</b> pour un groupe de joueurs, si chacun est d’accord.</li>
</ul>
<h2>Quelle photo choisir</h2>
<ol class="checks">
<li><b>Des couleurs bien distinctes.</b> Un sweat rouge, des cheveux bruns, un fond bleu : chaque couleur devient un groupe de cubes lisible.</li>
<li><b>Une silhouette simple.</b> Les détails très fins disparaissent ; les formes nettes restent.</li>
<li><b>Le buste ou le corps entier.</b> Le style fonctionne bien avec un peu de corps, comme un vrai personnage de jeu.</li>
<li><b>Un accessoire fort.</b> Casque audio, casquette ou lunettes se traduisent bien en blocs.</li>
</ol>
<h2>Voxel Art et Character Persona</h2>
<p>Les personnages donnent des « skins » de jeu. <b>Zombie</b> crée un monstre en blocs, <b>Robot</b> un golem mécanique, <b>Superhero</b> un héros pixellisé en relief, <b>Vampire</b> un personnage de donjon. Avec <b>Random</b> et plusieurs images, vous obtenez une petite collection de skins à comparer.</p>
<h2>Créer votre avatar voxel</h2>
<ol>
<li>Ouvrez Cartoonify Me et touchez <b>Add Your Photo</b>.</li>
<li>Dans <b>Cartoon Style</b>, touchez <b>Show All</b> puis <b>Voxel Art</b>.</li>
<li>Choisissez un personnage dans <b>Character Persona</b> si vous voulez une skin à thème.</li>
<li>Réglez <b>Number of Images</b> et touchez <b>Create Cartoon</b>.</li>
<li>Gardez la meilleure avec <b>Save</b>, ou toutes avec <b>Save All</b>.</li>
</ol>
<h2>Voxel Art ou Pixel Art ?</h2>
<p>Les deux styles parlent aux joueurs, mais pas de la même manière. Pixel Art reste en deux dimensions, avec de petits carrés comme dans les jeux des années 8 et 16 bits. Voxel Art ajoute le relief : on voit les faces des cubes, la lumière, la profondeur. Pour une icône de profil très petite, Pixel Art est plus lisible ; pour une image plus spectaculaire, Voxel Art.</p>
<h2>Bon à savoir</h2>
<p>Le style est propre à l’app et n’est lié à aucun jeu ni éditeur. Les résultats de l’IA varient : créer plusieurs images permet de choisir le personnage le plus réussi.</p>
<h2>Erreurs fréquentes à éviter</h2>
<p>Les photos sombres ou aux couleurs ternes donnent des cubes difficiles à distinguer. Les motifs très fins, comme les rayures serrées, se transforment en bruit. Et une photo prise de loin fait disparaître le visage dans la masse de blocs. Préférez une photo lumineuse, des couleurs franches et un cadrage assez serré.</p>""",
     faq=[("Puis-je importer mon avatar voxel dans un jeu ?", "L’app crée une image PNG, pas un modèle 3D ni une skin de jeu. Vous pouvez l’utiliser comme photo de profil ou visuel."),
          ("Voxel Art ou Block Style pour un gamer ?", "Voxel Art pour un look de jeu vidéo en cubes ; Block Style pour une figurine de jeu de construction."),
          ("Le style est-il lié à un jeu précis ?", "Non. Voxel Art est un style propre à l’app ; Cartoonify Me n’est affilié à aucun jeu ni éditeur.")],
     related=["pixel-art", "gaming-avatar", "block-style"]),

dict(key="minimalist", kind="k1", lang="fr", path="/fr/styles/style-minimaliste/",
     title="Portrait minimaliste à partir d’une photo : style Minimalist",
     desc="Le style Minimalist réduit votre photo à quelques formes et couleurs : un portrait épuré et moderne. Usages, choix de la photo et étapes dans Cartoonify Me.",
     h1="Le style Minimalist : un portrait épuré à partir de votre photo",
     intro="Quelques formes, peu de couleurs, aucun détail inutile : le style Minimalist fait de votre photo une illustration moderne et élégante. Idéal pour un profil professionnel qui sort de l’ordinaire.",
     img="minimalist",
     body="""<h2>À quoi ressemble le style Minimalist</h2>
<p>Le style Minimalist garde l’essentiel de votre portrait et supprime le reste. Le visage est souvent dessiné avec très peu de traits, parfois sans yeux détaillés ; les cheveux deviennent une forme pleine ; les couleurs se limitent à une petite palette harmonieuse ; le fond est uni ou presque. Le résultat ressemble à une illustration éditoriale ou à une affiche graphique.</p>
<p>C’est la silhouette, la coiffure et les couleurs qui vous rendent reconnaissable. Paradoxalement, moins il y a de détails, plus ces éléments ressortent.</p>
<h2>Pour quoi l’utiliser</h2>
<ul>
<li><b>Photo de profil professionnelle originale</b> : réseaux professionnels, signature d’e-mail, page « À propos ».</li>
<li><b>Identité visuelle</b> pour un indépendant ou un créateur de contenu.</li>
<li><b>Illustration murale</b> ou carte élégante, à imprimer.</li>
<li><b>Avatar discret</b> pour ceux qui ne veulent pas montrer tous les traits de leur visage.</li>
</ul>
<h2>Quelle photo choisir</h2>
<ol class="checks">
<li><b>Une silhouette lisible.</b> Une coiffure caractéristique et une posture nette font tout le travail.</li>
<li><b>Peu de couleurs.</b> Une tenue unie et un fond simple donnent une palette harmonieuse.</li>
<li><b>Un cadrage aéré.</b> Un portrait en buste avec un peu d’espace autour rend bien en illustration.</li>
<li><b>Pas de motifs chargés.</b> Ils seront simplifiés et peuvent brouiller la composition.</li>
</ol>
<h2>Minimalist et Character Persona</h2>
<p>Le style étant très épuré, les personnages se lisent surtout par un détail : des ailes pour <b>Angel</b>, une cape pour <b>Superhero</b>, des crocs pour <b>Vampire</b>, une antenne pour <b>Robot</b>. Pour un usage professionnel, laissez <b>None</b>.</p>
<h2>Créer un portrait minimaliste</h2>
<ol>
<li>Dans Cartoonify Me, touchez <b>Add Your Photo</b>.</li>
<li>Ouvrez <b>Cartoon Style</b>, touchez <b>Show All</b> et choisissez <b>Minimalist</b>.</li>
<li>Gardez <b>None</b> dans Character Persona pour un rendu sobre.</li>
<li>Réglez <b>Number of Images</b>, puis touchez <b>Create Cartoon</b>.</li>
<li>Enregistrez avec <b>Save</b> et, si l’app le propose, choisissez le format d’image adapté à votre usage.</li>
</ol>
<h2>Minimalist, Paper Cutout ou Emoji Style ?</h2>
<p>Minimalist mise sur l’élégance graphique et les aplats. Paper Cutout garde des formes simples, mais avec la texture du papier découpé et des ombres de superposition. Emoji Style simplifie aussi, mais avec du volume et une émotion très appuyée. Pour un profil sérieux, Minimalist est le plus sûr.</p>
<h2>Bon à savoir</h2>
<p>Les résultats de l’IA varient d’une image à l’autre : certaines versions garderont plus de traits, d’autres presque aucun. Créer plusieurs images vous permet de choisir le bon niveau de simplification. Toutes vos créations restent dans <b>Cartoon History</b>.</p>
<h2>Idées de mise en scène</h2>
<p>Le style Minimalist fonctionne très bien en série : une même équipe dessinée avec la même palette, une page « À propos » où chaque portrait partage le même fond uni, ou une carte de visite où votre portrait épuré remplace la photo. La sobriété du style donne une identité visuelle cohérente sans effort de mise en page.</p>
<p>Astuce : si vous voulez une palette précise, choisissez une photo dont les couleurs s’en rapprochent déjà, par exemple une tenue et un fond dans deux teintes qui s’accordent.</p>""",
     faq=[("Le style Minimalist convient-il à un profil professionnel ?", "Oui, c’est l’un des plus sobres de l’app. Gardez Character Persona sur None et choisissez une photo en buste avec une tenue unie."),
          ("Pourquoi mon portrait n’a-t-il presque pas de traits ?", "C’est le principe du style. Créez plusieurs images si vous voulez une version qui garde davantage de détails."),
          ("Puis-je l’imprimer ?", "L’app enregistre des PNG en haute qualité. Le rendu à l’impression dépend du format et de la taille choisis.")],
     related=["paper-cutout", "profile-picture", "emoji-style"]),

dict(key="pixel-art", kind="k1", lang="fr", path="/fr/styles/pixel-art/",
     title="Photo en pixel art : votre avatar rétro 8 bits",
     desc="Transformez votre photo en pixel art rétro avec le style Pixel Art : rendu 8 et 16 bits, usages pour avatar gaming, photos idéales et étapes dans l’app.",
     h1="Le style Pixel Art : votre photo en personnage rétro",
     intro="De gros pixels carrés et une palette limitée : le style Pixel Art transforme votre portrait en héros de jeu vidéo rétro. Un avatar qui reste lisible même minuscule.",
     img="pixel-art",
     body="""<h2>À quoi ressemble le style Pixel Art</h2>
<p>Le pixel art est l’esthétique des premiers jeux vidéo : une image construite avec des carrés bien visibles et un nombre réduit de couleurs. Le style Pixel Art de Cartoonify Me redessine votre portrait de cette manière. Le visage est simplifié en quelques blocs, les ombres deviennent des aplats, les contours sont nets et souvent soulignés d’un pixel sombre.</p>
<p>Le résultat évoque les jeux des années 8 et 16 bits, mais il garde vos repères : coiffure, couleur de cheveux, lunettes, barbe, couleur de vos vêtements.</p>
<h2>Pour quoi l’utiliser</h2>
<ul>
<li><b>Avatar gaming</b> : profils de joueur, serveurs de discussion, plateformes de streaming.</li>
<li><b>Photo de profil rétro</b> qui reste lisible en très petit format.</li>
<li><b>Visuel de site ou de portfolio</b> pour un développeur ou un créateur indépendant.</li>
<li><b>Cadeau</b> pour un nostalgique des consoles d’antan.</li>
</ul>
<h2>Quelle photo choisir</h2>
<ol class="checks">
<li><b>Un gros plan ou un buste.</b> Avec peu de pixels, le visage doit occuper une grande partie de l’image.</li>
<li><b>Des contrastes clairs.</b> Cheveux foncés sur fond clair, ou l’inverse : la silhouette reste lisible.</li>
<li><b>Des couleurs franches.</b> La palette est limitée ; les couleurs vives sont mieux conservées.</li>
<li><b>Une lumière régulière.</b> Les dégradés d’ombre se transforment en paliers de couleur : mieux vaut qu’ils soient doux.</li>
</ol>
<h2>Pixel Art et Character Persona</h2>
<p>Les personnages donnent des sprites de jeu. <b>Robot</b> crée un personnage de jeu de science-fiction, <b>Zombie</b> un ennemi de jeu d’arcade, <b>Superhero</b> un héros de jeu de plateforme, <b>Angel</b> un personnage de jeu de rôle. Avec <b>Random</b> et plusieurs images, vous obtenez toute une galerie de personnages.</p>
<h2>Créer votre avatar pixel art</h2>
<ol>
<li>Ouvrez Cartoonify Me et touchez <b>Add Your Photo</b>.</li>
<li>Dans <b>Cartoon Style</b>, choisissez <b>Pixel Art</b> (touchez <b>Show All</b> si besoin).</li>
<li>Ajoutez un personnage dans <b>Character Persona</b>, ou laissez <b>None</b>.</li>
<li>Réglez <b>Number of Images</b> et touchez <b>Create Cartoon</b>.</li>
<li>Enregistrez votre préféré avec <b>Save</b> ou partagez-le avec <b>Share</b>.</li>
</ol>
<h2>Pixel Art ou Voxel Art ?</h2>
<p>Pixel Art est en deux dimensions, avec des carrés plats et un rendu de sprite. Voxel Art passe à la 3D, avec des cubes, de la lumière et de la profondeur. Pour une icône de profil minuscule, Pixel Art est plus lisible ; pour une image plus spectaculaire, Voxel Art impressionne davantage.</p>
<h2>Astuce pour une photo de profil</h2>
<p>Les plateformes affichent souvent les avatars dans un cercle. Choisissez une version où votre visage est bien centré, avec un peu de marge autour, pour que le recadrage ne coupe pas la coiffure. Les résultats de l’IA varient : créer plusieurs images vous donne le choix.</p>
<h2>Erreurs fréquentes à éviter</h2>
<p>Les photos à faible contraste, comme des cheveux foncés sur un fond sombre, donnent un avatar où la silhouette disparaît. Les cadrages larges rendent le visage trop petit pour quelques pixels. Et les photos de nuit, bruitées, produisent des taches parasites. Une photo de jour, en gros plan, est la plus sûre.</p>""",
     faq=[("Le pixel art est-il lisible en petite taille ?", "C’est justement sa force : les formes simples et les contrastes nets restent lisibles même dans une petite pastille de profil."),
          ("Puis-je utiliser l’image dans mon propre jeu ?", "L’app crée une image PNG fixe, pas un sprite animé. Vous pouvez l’utiliser comme portrait ou visuel."),
          ("Quelle photo donne le meilleur pixel art ?", "Un gros plan net, bien contrasté, avec des couleurs franches.")],
     related=["voxel-art", "gaming-avatar", "emoji-style"]),

dict(key="yellow-family", kind="k1", lang="fr", path="/fr/styles/style-famille-jaune/",
     title="Se transformer en personnage jaune de sitcom animée : Yellow Family",
     desc="Le style Yellow Family fait de votre photo un personnage à la peau jaune de sitcom animée. Rendu, idées de cadeaux, photos de famille et étapes dans l’app.",
     h1="Le style Yellow Family : votre famille en sitcom animée",
     intro="Peau jaune, grands yeux ronds et humour de série du dimanche soir : le style Yellow Family transforme votre photo en personnage de sitcom animée. Le style le plus drôle de l’app pour les photos de famille.",
     img="yellow-family",
     body="""<h2>À quoi ressemble le style Yellow Family</h2>
<p>Le style Yellow Family est inspiré des sitcoms animées classiques dont les personnages ont la peau jaune vif. On y retrouve des traits simples et ronds, des yeux globuleux, un trait de contour régulier, des couleurs plates et un décor de banlieue tranquille, de salon ou de cuisine. Le résultat a tout de suite un air comique et familier.</p>
<p>Il s’agit d’un style propre à l’app, sans lien avec une série ou un studio : vous ne devenez pas un personnage existant, mais une version jaune et dessinée de vous-même. Coiffure, lunettes, barbe et vêtements restent les vôtres.</p>
<h2>Pour quoi l’utiliser</h2>
<ul>
<li><b>Portrait de famille humoristique</b> pour une carte de vœux ou un album, avec l’accord de chacun.</li>
<li><b>Caricature cadeau</b> pour un anniversaire, un pot de départ ou un mariage.</li>
<li><b>Photo de profil drôle</b> qui fait sourire dès le premier coup d’œil.</li>
<li><b>Contenu pour les réseaux sociaux</b> : avant/après, présentation d’équipe, mème personnel.</li>
</ul>
<h2>Quelle photo choisir</h2>
<ol class="checks">
<li><b>Une scène du quotidien.</b> Une photo dans le canapé, en cuisine ou au jardin colle à l’esprit sitcom.</li>
<li><b>Des expressions marquées.</b> Un air exaspéré ou un fou rire font tout le sel du style.</li>
<li><b>Des visages bien visibles.</b> Sur une photo de groupe, évitez les personnes de dos ou trop petites.</li>
<li><b>L’accord de tous.</b> Chaque personne sur la photo doit être d’accord ; pour les enfants, un parent ou tuteur décide.</li>
</ol>
<h2>Yellow Family et Character Persona</h2>
<p>Les personnages créent des « épisodes spéciaux ». <b>Zombie</b> et <b>Vampire</b> donnent un épisode d’Halloween, <b>Superhero</b> un épisode où le voisin se découvre des super-pouvoirs, <b>Robot</b> un épisode de science-fiction. <b>Angel</b> se prête bien à une carte de Noël.</p>
<h2>Créer votre version Yellow Family</h2>
<ol>
<li>Dans Cartoonify Me, touchez <b>Add Your Photo</b>.</li>
<li>Dans <b>Cartoon Style</b>, touchez <b>Show All</b> et choisissez <b>Yellow Family</b>.</li>
<li>Ajoutez un personnage dans <b>Character Persona</b> si vous voulez un épisode à thème.</li>
<li>Réglez <b>Number of Images</b> et touchez <b>Create Cartoon</b>.</li>
<li>Enregistrez avec <b>Save</b> ou partagez directement avec <b>Share</b>.</li>
</ol>
<h2>Yellow Family ou Cartoon ?</h2>
<p>Les deux styles sont drôles. Cartoon est plus polyvalent et coloré, avec des expressions exagérées dans un univers de dessin animé général. Yellow Family a une identité très précise : la peau jaune et l’ambiance de comédie familiale. Si la photo raconte un moment de vie en famille ou entre amis, Yellow Family fait mouche.</p>
<h2>Bon à savoir</h2>
<p>Les résultats de l’IA varient selon la photo, surtout pour les groupes. Créez plusieurs images pour choisir celle où chacun est le plus reconnaissable. Vos créations restent dans <b>Cartoon History</b>.</p>
<h2>Idée de carte de vœux</h2>
<p>Prenez une photo de famille dans le salon, chacun dans une attitude typique : l’un au téléphone, l’autre avec une tasse, le chien sur le canapé. Transformée en Yellow Family, elle devient une scène de générique de sitcom. Ajoutez un message de fin d’année et envoyez-la à vos proches.</p>""",
     faq=[("Vais-je ressembler à un personnage d’une série existante ?", "Non. Yellow Family est un style propre à l’app ; vous devenez une version dessinée de vous-même. Cartoonify Me n’est affilié à aucune série ni aucun studio."),
          ("Puis-je transformer une photo de famille ?", "Oui, si chaque personne est d’accord, et un parent ou tuteur pour les enfants. Des visages bien visibles donnent un meilleur résultat."),
          ("Quel usage pour ce style ?", "Cartes de vœux, caricatures cadeaux, photos de profil drôles et contenus humoristiques.")],
     related=["cartoon", "cartoon-portrait-gift", "character-personas"]),

dict(key="sketch", kind="k1", lang="fr", path="/fr/styles/dessin-crayon/",
     title="Transformer une photo en dessin au crayon : le style Sketch",
     desc="Le style Sketch transforme votre photo en dessin au crayon : traits, hachures, usages en cadeau ou profil, photos idéales et étapes dans Cartoonify Me.",
     h1="Le style Sketch : votre photo en dessin au crayon",
     intro="Traits de crayon, hachures et papier clair : le style Sketch donne à votre photo l’allure d’un croquis fait à la main. Un rendu sobre et intemporel.",
     img="sketch",
     body="""<h2>À quoi ressemble le style Sketch</h2>
<p>Le style Sketch redessine votre portrait comme un croquis : des traits de crayon plus ou moins appuyés, des ombres en hachures ou en estompe, un fond de papier clair. Le rendu est souvent monochrome ou presque, avec parfois une touche de couleur discrète. On sent la main du dessinateur, avec des lignes de construction et des contours pas toujours fermés.</p>
<p>Comme les proportions restent proches de la photo, le résultat est très ressemblant. C’est le style le plus « portrait d’artiste » de l’app.</p>
<h2>Pour quoi l’utiliser</h2>
<ul>
<li><b>Cadeau élégant</b> : un portrait dessiné à encadrer pour un proche, avec son accord.</li>
<li><b>Photo de profil sobre</b>, y compris dans un contexte professionnel.</li>
<li><b>Carte de remerciement, faire-part ou invitation</b> au ton raffiné.</li>
<li><b>Illustration de carnet</b> : voyage, souvenirs, journal personnel.</li>
</ul>
<h2>Quelle photo choisir</h2>
<ol class="checks">
<li><b>Une lumière directionnelle douce.</b> Une fenêtre sur le côté crée des ombres que le crayon traduit en belles hachures.</li>
<li><b>Une photo très nette.</b> Le style suit les détails : regard, cheveux, plis du vêtement.</li>
<li><b>Un fond dégagé.</b> Il se fond dans le papier et met le visage en valeur.</li>
<li><b>Une expression naturelle.</b> Un regard calme ou un sourire léger passent particulièrement bien au crayon.</li>
</ol>
<h2>Sketch et Character Persona</h2>
<p>Le crayon donne aux personnages un air de carnet de croquis de film. <b>Vampire</b> ressemble à une étude de personnage de roman fantastique, <b>Robot</b> à un dessin de conception, <b>Angel</b> à une illustration classique. Pour un portrait cadeau, <b>None</b> reste le choix le plus élégant.</p>
<h2>Créer un dessin au crayon dans l’app</h2>
<ol>
<li>Ouvrez Cartoonify Me et touchez <b>Add Your Photo</b>.</li>
<li>Dans <b>Cartoon Style</b>, touchez <b>Show All</b> puis <b>Sketch</b>.</li>
<li>Laissez <b>None</b> dans Character Persona ou choisissez un personnage.</li>
<li>Réglez <b>Number of Images</b> et touchez <b>Create Cartoon</b>.</li>
<li>Enregistrez le croquis préféré avec <b>Save</b>.</li>
</ol>
<h2>Sketch avec l’app ou avec notre filtre gratuit ?</h2>
<p>Notre filtre cartoon gratuit propose aussi un mode Croquis. Il fonctionne différemment : il détecte les contours de votre photo et les trace, sans redessiner l’image. Le style Sketch de l’app, lui, utilise l’IA pour réinterpréter le portrait comme le ferait un dessinateur, avec des hachures et des traits de construction. Le filtre est pratique pour un essai rapide ; l’app donne un vrai dessin.</p>
<h2>Sketch, Graphic Novel ou Watercolor ?</h2>
<p>Sketch reste au crayon, léger et souvent sans couleur. Graphic Novel ajoute l’encre et la couleur d’une bande dessinée. Watercolor apporte des couleurs douces et des taches d’eau. Pour un portrait classique à encadrer, Sketch et Watercolor sont les plus intemporels.</p>
<p>Les résultats de l’IA varient d’une photo à l’autre : créez plusieurs images pour choisir celle dont le trait vous plaît le plus.</p>
<h2>Idée de présentation</h2>
<p>Un portrait Sketch se présente bien imprimé sur un papier légèrement texturé, dans un cadre simple avec un large passe-partout blanc. Pour un cadeau, vous pouvez aussi créer plusieurs croquis de la même personne avec des expressions différentes et les réunir sur une seule planche, comme une page de carnet d’artiste.</p>""",
     faq=[("Le style Sketch est-il en noir et blanc ?", "Le plus souvent, oui, ou avec très peu de couleur. Les résultats varient selon la photo."),
          ("Quelle différence avec le mode Croquis du filtre gratuit ?", "Le filtre trace les contours de la photo existante dans votre navigateur ; le style Sketch de l’app redessine le portrait avec l’IA."),
          ("Puis-je encadrer le résultat ?", "Oui, l’app enregistre des PNG en haute qualité. Le rendu dépend de la taille d’impression choisie.")],
     related=["watercolor", "graphic-novel", "cartoon-portrait-gift"]),

dict(key="paper-cutout", kind="k1", lang="fr", path="/fr/styles/papier-decoupe/",
     title="Photo en papier découpé : le style Paper Cutout",
     desc="Le style Paper Cutout transforme votre photo en collage de papier découpé, avec textures et ombres. Rendu, usages, photos idéales et étapes dans l’app.",
     h1="Le style Paper Cutout : votre portrait en papier découpé",
     intro="Des formes découpées aux ciseaux, des papiers colorés superposés et de petites ombres portées : le style Paper Cutout donne à votre photo un charme artisanal. Un rendu tendre et original.",
     img="paper-cutout",
     body="""<h2>À quoi ressemble le style Paper Cutout</h2>
<p>Le style Paper Cutout est inspiré de l’animation en papier de construction découpé : chaque élément de votre portrait devient une forme de papier coloré, légèrement irrégulière, posée sur une autre. On voit la texture des fibres, les bords pas tout à fait droits et de petites ombres entre les couches, qui donnent du relief. Les couleurs sont souvent franches et mates.</p>
<p>Le visage est simplifié en quelques formes, mais votre coiffure, vos lunettes et la couleur de vos vêtements restent reconnaissables.</p>
<h2>Pour quoi l’utiliser</h2>
<ul>
<li><b>Carte de vœux ou d’anniversaire</b> à l’esprit fait main.</li>
<li><b>Photo de profil douce et originale</b>, différente des avatars dessinés.</li>
<li><b>Illustration pour un projet créatif</b> : affiche d’atelier, blog de loisirs créatifs, newsletter.</li>
<li><b>Portrait d’enfant pour un album</b>, si un parent ou tuteur a décidé d’utiliser la photo.</li>
</ul>
<h2>Quelle photo choisir</h2>
<ol class="checks">
<li><b>Des formes simples.</b> Une coiffure nette et une tenue unie donnent de belles pièces de papier.</li>
<li><b>Des couleurs franches.</b> Elles deviennent autant de feuilles colorées.</li>
<li><b>Un fond peu chargé.</b> Il sera lui aussi découpé ; un décor simple garde la composition lisible.</li>
<li><b>Un visage bien éclairé.</b> Les ombres de la photo se mélangent sinon à celles des couches de papier.</li>
</ol>
<h2>Paper Cutout et Character Persona</h2>
<p>Les personnages donnent des scènes de théâtre de papier. <b>Angel</b> avec ses ailes découpées est parfait pour une carte de Noël, <b>Robot</b> devient un assemblage de formes géométriques, <b>Zombie</b> et <b>Vampire</b> font de jolies décorations d’Halloween. <b>Superhero</b> donne un héros de livre pour enfants.</p>
<h2>Créer un portrait en papier découpé</h2>
<ol>
<li>Dans Cartoonify Me, touchez <b>Add Your Photo</b>.</li>
<li>Dans <b>Cartoon Style</b>, touchez <b>Show All</b> puis <b>Paper Cutout</b>.</li>
<li>Choisissez un personnage ou laissez <b>None</b>.</li>
<li>Réglez <b>Number of Images</b> et touchez <b>Create Cartoon</b>.</li>
<li>Enregistrez avec <b>Save</b> ou toute la série avec <b>Save All</b>.</li>
</ol>
<h2>Paper Cutout, Minimalist ou Clay ?</h2>
<p>Paper Cutout et Minimalist simplifient tous deux le portrait en formes. Minimalist reste plat et graphique ; Paper Cutout ajoute la texture du papier et le relief des couches superposées. Clay, enfin, passe au vrai volume avec la pâte à modeler. Si vous aimez le côté artisanal mais léger, Paper Cutout est le bon compromis.</p>
<h2>Bon à savoir</h2>
<p>Le style est propre à l’app et n’est lié à aucune série ni aucun studio. Les résultats de l’IA varient : créer plusieurs images vous permet de choisir la composition la plus réussie.</p>
<h2>Erreurs fréquentes à éviter</h2>
<p>Les photos très détaillées, avec beaucoup d’objets, donnent un collage confus : le style a besoin de formes simples. Les tenues à motifs serrés deviennent des taches. Et une photo sombre rend les couleurs du papier ternes. Choisissez une photo lumineuse, avec peu d’éléments et des couleurs bien distinctes.</p>
<p>Pour une carte, pensez à laisser un peu d’espace autour du visage : il servira à ajouter un message sans couvrir le portrait.</p>""",
     faq=[("Le résultat est-il un vrai collage ?", "Non, c’est une image numérique qui imite le papier découpé, avec textures et ombres. Vous pouvez l’imprimer pour une carte."),
          ("Quelle photo donne le meilleur papier découpé ?", "Un portrait simple, bien éclairé, avec des couleurs franches et un fond peu chargé."),
          ("Quelle différence avec Minimalist ?", "Minimalist est plat et graphique ; Paper Cutout ajoute la texture du papier et le relief des couches.")],
     related=["minimalist", "clay", "cartoon-portrait-gift"]),

dict(key="toy", kind="k1", lang="fr", path="/fr/styles/style-jouet/",
     title="Transformer sa photo en figurine jouet : le style Toy",
     desc="Le style Toy fait de votre photo une figurine de collection ou un jouet en plastique. Rendu, idées cadeaux, photos idéales et étapes dans Cartoonify Me.",
     h1="Le style Toy : devenez une figurine de collection",
     intro="Surface lisse, couleurs brillantes et proportions mignonnes : le style Toy fait de vous un jouet ou une figurine de collection. Un rendu en 3D qui amuse autant qu’il surprend.",
     img="toy",
     body="""<h2>À quoi ressemble le style Toy</h2>
<p>Le style Toy transforme votre portrait en objet : une figurine en plastique ou en vinyle, avec une tête souvent un peu plus grande que le corps, des yeux simplifiés, une surface lisse et brillante et un éclairage de photo produit. On a parfois l’impression de voir un jouet posé sur une étagère ou présenté dans sa boîte.</p>
<p>Vos traits reconnaissables, comme la coiffure, les lunettes ou la couleur de vos vêtements, sont transposés sur la figurine.</p>
<h2>Pour quoi l’utiliser</h2>
<ul>
<li><b>Cadeau drôle</b> : la figurine d’un collègue, d’un parrain ou d’un ami, avec son accord.</li>
<li><b>Photo de profil mignonne</b> et très lisible.</li>
<li><b>Contenu pour les réseaux sociaux</b> : « ma version jouet », annonce d’anniversaire, présentation d’équipe.</li>
<li><b>Mascotte</b> pour un petit projet ou une boutique en ligne.</li>
</ul>
<h2>Quelle photo choisir</h2>
<ol class="checks">
<li><b>Un portrait en buste ou en pied.</b> Une figurine a un corps : en montrer un peu donne un jouet complet.</li>
<li><b>Une tenue caractéristique.</b> Uniforme de travail, maillot de sport, tenue préférée : elle devient l’habit de la figurine.</li>
<li><b>Des accessoires.</b> Casquette, sac, instrument, raquette : ils deviennent les accessoires du jouet.</li>
<li><b>Une lumière douce.</b> Le style ajoute sa propre brillance de plastique.</li>
</ol>
<h2>Toy et Character Persona</h2>
<p>Les personnages créent des éditions spéciales : <b>Superhero</b> donne une figurine de héros d’action, <b>Robot</b> un jouet mécanique, <b>Vampire</b> et <b>Zombie</b> une série d’Halloween, <b>Angel</b> une figurine de fête. Avec <b>Random</b> et plusieurs images, vous obtenez une vraie collection.</p>
<h2>Créer votre figurine dans l’app</h2>
<ol>
<li>Ouvrez Cartoonify Me et touchez <b>Add Your Photo</b>.</li>
<li>Dans <b>Cartoon Style</b>, touchez <b>Show All</b> puis <b>Toy</b>.</li>
<li>Choisissez un personnage dans <b>Character Persona</b> ou laissez <b>None</b>.</li>
<li>Réglez <b>Number of Images</b> et touchez <b>Create Cartoon</b>.</li>
<li>Enregistrez votre figurine avec <b>Save</b>, ou partagez-la avec <b>Share</b>.</li>
</ol>
<h2>Toy, Clay ou Block Style ?</h2>
<p>Les trois styles font de vous un objet. Toy imite le plastique ou le vinyle lisse d’une figurine de collection. Clay imite une matière modelée à la main, plus mate et plus douce. Block Style donne une figurine articulée de jeu de construction. Pour un cadeau mignon, Toy est souvent le plus apprécié.</p>
<h2>Bon à savoir</h2>
<p>L’app crée une image, pas un objet réel : si vous voulez une vraie figurine imprimée, il faudra passer par un autre service. Les résultats de l’IA varient selon la photo ; créer plusieurs images vous permet de choisir le jouet le plus réussi.</p>
<h2>Idée de présentation</h2>
<p>Pour un pot de départ ou un anniversaire, présentez la figurine comme un jouet de collection : imprimez-la au centre d’une carte, ajoutez le nom de la personne et une « fiche technique » humoristique (pouvoir spécial, accessoire fétiche, phrase culte). Une série de figurines de toute l’équipe, avec l’accord de chacun, fait aussi une belle affiche de souvenir.</p>
<p>Gardez le même cadrage et le même style pour toutes les photos : la collection paraîtra plus homogène.</p>""",
     faq=[("Puis-je commander une vraie figurine ?", "Non, Cartoonify Me crée des images PNG. Pour un objet physique, il faut passer par un autre service."),
          ("Quelle photo donne la meilleure figurine ?", "Un portrait en buste ou en pied, avec une tenue et des accessoires caractéristiques."),
          ("Quelle différence avec le style Clay ?", "Toy est lisse et brillant comme du plastique ; Clay est mat et modelé comme de la pâte.")],
     related=["clay", "block-style", "cartoon-portrait-gift"]),

dict(key="watercolor", kind="k1", lang="fr", path="/fr/styles/aquarelle/",
     title="Transformer une photo en aquarelle : portrait style peinture",
     desc="Le style Watercolor transforme votre photo en portrait à l’aquarelle : couleurs douces, taches d’eau, usages cadeaux, photos idéales et étapes dans l’app.",
     h1="Le style Watercolor : votre photo en portrait à l’aquarelle",
     intro="Couleurs qui se fondent, bords qui diffusent et blanc du papier : le style Watercolor fait de votre photo une aquarelle délicate. Le style le plus doux de l’app.",
     img="watercolor",
     body="""<h2>À quoi ressemble le style Watercolor</h2>
<p>Le style Watercolor réinterprète votre portrait comme une peinture à l’eau : des couleurs transparentes posées par couches, des dégradés qui se mélangent, des bords qui diffusent légèrement et des zones laissées blanches comme sur un vrai papier. Les contours sont parfois soulignés d’un trait fin, parfois absents. Le résultat est lumineux, poétique et très doux.</p>
<p>Les proportions restent naturelles, ce qui rend le portrait ressemblant tout en lui donnant un air d’illustration de livre.</p>
<h2>Pour quoi l’utiliser</h2>
<ul>
<li><b>Portrait cadeau</b> à imprimer et encadrer : fête des mères, mariage, anniversaire, avec l’accord de la personne.</li>
<li><b>Faire-part et cartes</b> : naissance, mariage, remerciements.</li>
<li><b>Photo de profil douce</b> pour un compte créatif.</li>
<li><b>Souvenir de voyage</b> : un portrait devant un paysage, comme dans un carnet.</li>
</ul>
<h2>Quelle photo choisir</h2>
<ol class="checks">
<li><b>Une lumière naturelle et douce.</b> La lumière du jour, à l’ombre ou près d’une fenêtre, donne les plus belles transparences.</li>
<li><b>Des couleurs harmonieuses.</b> Des tons pastel ou naturels se prêtent mieux à l’aquarelle que des couleurs fluo.</li>
<li><b>Un arrière-plan agréable.</b> Fleurs, mer, jardin : le style transforme le décor en fond peint.</li>
<li><b>Une photo nette.</b> Même si le rendu est doux, le regard doit rester précis.</li>
</ol>
<h2>Watercolor et Character Persona</h2>
<p><b>Angel</b> s’accorde naturellement avec l’aquarelle, pour une image lumineuse et presque féerique. <b>Vampire</b> donne une illustration de conte sombre aux teintes délavées. Pour un portrait cadeau classique, gardez <b>None</b>.</p>
<h2>Créer une aquarelle dans l’app</h2>
<ol>
<li>Dans Cartoonify Me, touchez <b>Add Your Photo</b>.</li>
<li>Dans <b>Cartoon Style</b>, touchez <b>Show All</b> puis <b>Watercolor</b>.</li>
<li>Laissez <b>None</b> ou choisissez un personnage dans <b>Character Persona</b>.</li>
<li>Réglez <b>Number of Images</b> et touchez <b>Create Cartoon</b>.</li>
<li>Enregistrez votre aquarelle préférée avec <b>Save</b>.</li>
</ol>
<h2>Préparer une impression</h2>
<p>Pour encadrer votre portrait, choisissez une version où le visage est bien centré et où les bords ne coupent pas la coiffure. L’app enregistre des PNG en haute qualité dans plusieurs formats d’image : choisissez celui qui correspond à votre cadre. Le rendu final dépend aussi de l’imprimante et du papier ; un papier mat met en valeur l’effet aquarelle.</p>
<h2>Watercolor ou Sketch ?</h2>
<p>Ce sont les deux styles les plus « artistiques » de l’app. Sketch mise sur le trait du crayon, souvent sans couleur ; Watercolor mise sur la couleur et la transparence. Pour un portrait de mariage ou de naissance, Watercolor est souvent plus chaleureux ; pour un portrait sobre, Sketch. Les résultats de l’IA varient : créez plusieurs images pour comparer.</p>
<h2>Erreurs fréquentes à éviter</h2>
<p>Les photos très contrastées ou prises au flash donnent une aquarelle dure, loin de la douceur recherchée. Les couleurs fluo se marient mal avec la transparence. Et les arrière-plans encombrés deviennent des taches confuses. Une photo de fin de journée, en lumière douce, avec un fond naturel, donne souvent le plus bel effet.</p>""",
     faq=[("Puis-je imprimer mon portrait aquarelle ?", "Oui, l’app enregistre des PNG en haute qualité. Le rendu dépend de la taille, de l’imprimante et du papier."),
          ("Quelle photo donne la plus belle aquarelle ?", "Une photo nette en lumière naturelle douce, avec des couleurs harmonieuses et un joli arrière-plan."),
          ("Quel personnage associer à Watercolor ?", "Angel donne une image lumineuse et féerique ; None reste le meilleur choix pour un portrait cadeau classique.")],
     related=["sketch", "cartoon-portrait-gift", "best-photo-for-cartoon"]),

dict(key="profile-picture", kind="k2", lang="fr", path="/fr/idees/photo-de-profil-cartoon/",
     title="Photo de profil cartoon : créer un avatar à partir de sa photo",
     desc="Comment créer une photo de profil cartoon ou un avatar à partir de votre photo : quel style selon le réseau, cadrage pour le cercle et étapes dans l’app.",
     h1="Créer une photo de profil cartoon à partir de votre photo",
     intro="Une photo de profil cartoon se remarque dans une liste de contacts tout en restant reconnaissable. Voici comment choisir le style et le cadrage selon l’endroit où elle sera affichée.",
     img="cartoon",
     body="""<h2>Pourquoi une photo de profil cartoon</h2>
<p>Une photo de profil est vue partout en tout petit : dans une liste de discussions, sous un commentaire, dans un fil d’actualité. Une version cartoon de votre visage a deux avantages. Elle se distingue des photos classiques, et elle reste lisible même en miniature, parce que les formes sont simplifiées et les contours marqués. Certains l’apprécient aussi parce qu’elle montre un peu moins de détails de leur vrai visage.</p>
<h2>Quel style pour quel endroit</h2>
<div class="table-scroll"><table>
<tr><th>Usage</th><th>Styles conseillés</th><th>Pourquoi</th></tr>
<tr><td>Messageries et réseaux personnels</td><td>Cartoon, Anime, Emoji Style</td><td>Expressifs, chaleureux, lisibles en petit</td></tr>
<tr><td>Réseau professionnel, signature d’e-mail</td><td>Minimalist, Sketch, Watercolor</td><td>Sobres, élégants, ressemblants</td></tr>
<tr><td>Jeux en ligne et streaming</td><td>Pixel Art, Voxel Art, Block Style</td><td>Univers de jeu, forte identité</td></tr>
<tr><td>Profil humoristique</td><td>Yellow Family, Clay, Toy</td><td>Font sourire dès le premier coup d’œil</td></tr>
<tr><td>Halloween ou profil de saison</td><td>Gothic avec Vampire ou Zombie</td><td>Ambiance immédiate</td></tr>
</table></div>
<h2>Bien cadrer pour le cercle</h2>
<p>La plupart des plateformes recadrent la photo de profil en cercle. Ce qui compte :</p>
<ol class="checks">
<li><b>Le visage au centre.</b> Choisissez une image où votre tête est centrée, avec un peu d’espace au-dessus des cheveux.</li>
<li><b>Un cadrage serré.</b> Le visage doit occuper une bonne partie de l’image : en petit, les détails du décor disparaissent.</li>
<li><b>Un fond contrasté.</b> Une coiffure foncée sur fond clair, ou l’inverse, reste lisible.</li>
<li><b>Le bon format.</b> L’app propose plusieurs formats d’image ; un format carré se prête le mieux aux photos de profil.</li>
</ol>
<h2>Partir de la bonne photo</h2>
<p>Pour une photo de profil, utilisez un portrait de face ou de trois quarts, net, bien éclairé, avec une seule personne. Le sourire aide : la plupart des styles l’accentuent, ce qui donne un avatar plus sympathique. Évitez les lunettes de soleil et les casquettes qui cachent le regard.</p>
<h2>Créer votre avatar dans l’app</h2>
<ol>
<li>Dans Cartoonify Me, touchez <b>Add Your Photo</b> et choisissez votre portrait.</li>
<li>Dans <b>Cartoon Style</b>, choisissez le style adapté à votre usage (touchez <b>Show All</b> pour voir les 16).</li>
<li>Laissez <b>None</b> dans Character Persona pour un avatar fidèle, ou choisissez un personnage pour un profil plus ludique.</li>
<li>Réglez <b>Number of Images</b> sur plusieurs images pour avoir le choix.</li>
<li>Touchez <b>Create Cartoon</b>, faites défiler les résultats et enregistrez le meilleur avec <b>Save</b>.</li>
</ol>
<h2>Plusieurs profils, plusieurs styles</h2>
<p>Rien ne vous oblige à utiliser la même image partout. Vous pouvez garder une version Minimalist pour votre profil professionnel, une version Anime pour vos réseaux personnels et une version Pixel Art pour vos jeux. En créant plusieurs images à partir de la même photo, vous gardez une cohérence : on vous reconnaît d’un profil à l’autre.</p>
<h2>Un mot sur l’honnêteté</h2>
<p>Sur un site de rencontre ou un réseau professionnel, une photo cartoon peut être vue comme un choix de style, mais certaines plateformes demandent une vraie photo. Vérifiez leurs règles, et n’utilisez jamais la photo de quelqu’un d’autre pour créer votre avatar.</p>""",
     faq=[("Quel style choisir pour une photo de profil professionnelle ?", "Minimalist, Sketch ou Watercolor, avec Character Persona sur None : ils restent sobres et ressemblants."),
          ("Quel format pour une photo de profil ?", "Un format carré, avec le visage centré et un peu de marge autour, résiste le mieux au recadrage en cercle."),
          ("Puis-je utiliser un avatar cartoon partout ?", "Sur la plupart des réseaux, oui. Certaines plateformes demandent une vraie photo : vérifiez leurs règles.")],
     related=["anime", "minimalist", "best-photo-for-cartoon"]),

dict(key="gaming-avatar", kind="k2", lang="fr", path="/fr/idees/avatar-gaming/",
     title="Avatar gaming à partir de sa photo : pixel art, voxel et plus",
     desc="Créez un avatar gaming à partir de votre photo : styles Pixel Art, Voxel Art, Block Style, Anime, personnages Robot ou Zombie, cadrage et étapes dans l’app.",
     h1="Créer un avatar gaming à partir de votre photo",
     intro="Un bon avatar de joueur se reconnaît au premier coup d’œil dans une liste d’amis ou sur un écran de stream. Voici comment transformer votre photo en personnage de jeu qui vous ressemble.",
     img="pixel-art",
     body="""<h2>Ce qui fait un bon avatar gaming</h2>
<p>Dans les jeux, les serveurs de discussion et les plateformes de streaming, l’avatar s’affiche souvent minuscule, sur fond sombre, à côté d’un pseudo. Il doit donc être <b>lisible</b> (formes simples, bon contraste), <b>reconnaissable</b> (une couleur ou un accessoire qui vous identifie) et <b>dans l’univers</b> de votre communauté. Une photo réelle remplit rarement ces trois critères ; une version cartoon, oui.</p>
<h2>Les styles qui parlent aux joueurs</h2>
<ul>
<li><b>Pixel Art</b> : l’esthétique des jeux rétro, très lisible en petit. Idéal pour une icône de profil.</li>
<li><b>Voxel Art</b> : votre portrait en cubes 3D, parfait pour une bannière ou une miniature de vidéo.</li>
<li><b>Block Style</b> : une figurine de jeu de construction, drôle et immédiatement identifiable.</li>
<li><b>Anime</b> : pour les joueurs de jeux de rôle japonais et les communautés de fans d’animation.</li>
<li><b>Gothic</b> : pour les jeux d’horreur, de vampires ou de donjons.</li>
<li><b>Graphic Novel</b> : pour un rendu de personnage de jeu narratif, plus réaliste.</li>
</ul>
<h2>Ajouter une classe à votre personnage</h2>
<p>Les Character Persona fonctionnent comme des classes de jeu de rôle. <b>Robot</b> pour un profil de science-fiction, <b>Zombie</b> pour les fans de jeux de survie, <b>Vampire</b> pour les amateurs de jeux sombres, <b>Superhero</b> pour un héros d’action, <b>Angel</b> pour un personnage de soutien. Avec <b>Random</b> et plusieurs images, vous tirez des personnages au sort, comme dans un écran de sélection.</p>
<h2>Préparer la photo</h2>
<ol class="checks">
<li><b>Votre tenue de joueur.</b> Casque audio, sweat de votre équipe, casquette : ce sont vos signes distinctifs.</li>
<li><b>Une expression de jeu.</b> Concentration, victoire, défi : elle donne du caractère à l’avatar.</li>
<li><b>Un éclairage correct.</b> Évitez la lumière bleue de l’écran seule ; ajoutez une lampe ou placez-vous face à une fenêtre.</li>
<li><b>Un cadrage serré.</b> Pour une icône, le visage doit remplir l’image.</li>
</ol>
<h2>Créer votre avatar dans l’app</h2>
<ol>
<li>Dans Cartoonify Me, touchez <b>Add Your Photo</b>.</li>
<li>Dans <b>Cartoon Style</b>, choisissez Pixel Art, Voxel Art ou un autre style (touchez <b>Show All</b>).</li>
<li>Choisissez votre « classe » dans <b>Character Persona</b>.</li>
<li>Réglez <b>Number of Images</b> sur plusieurs images.</li>
<li>Touchez <b>Create Cartoon</b>, puis <b>Save All</b> pour garder toute la série.</li>
</ol>
<h2>Un avatar par plateforme</h2>
<p>Créez une petite série cohérente : une icône Pixel Art pour votre profil, une image Voxel Art plus large pour votre bannière, une version Zombie pour Halloween. Comme toutes partent de la même photo, votre communauté vous reconnaît partout. Retrouvez-les à tout moment dans <b>Cartoon History</b>.</p>
<h2>Bon à savoir</h2>
<p>L’app crée des images fixes en PNG : ce ne sont pas des skins importables dans un jeu ni des modèles 3D. Les styles sont propres à l’app et ne sont liés à aucun jeu ni éditeur. Vérifiez aussi les règles de chaque plateforme sur les images de profil.</p>
<p>Enfin, pensez à la cohérence avec votre pseudo : un pseudo sombre s’accorde avec Gothic ou Vampire, un pseudo de science-fiction avec Robot et Voxel Art.</p>""",
     faq=[("Quel style pour un avatar de serveur de discussion ?", "Pixel Art reste le plus lisible en petite taille. Voxel Art et Block Style sont plus spectaculaires en grand."),
          ("Puis-je utiliser l’avatar comme skin dans un jeu ?", "Non, l’app crée une image PNG, pas une skin ni un modèle 3D. Elle sert de photo de profil ou de visuel."),
          ("Comment obtenir plusieurs personnages ?", "Choisissez Random dans Character Persona et réglez Number of Images sur plusieurs images.")],
     related=["pixel-art", "voxel-art", "character-personas"]),

dict(key="cartoon-portrait-gift", kind="k2", lang="fr", path="/fr/idees/caricature-cadeau/",
     title="Caricature cadeau à partir d’une photo : idées et conseils",
     desc="Offrez une caricature ou un portrait cartoon à partir d’une photo : idées selon l’occasion, style à choisir, accord de la personne, impression et étapes.",
     h1="Une caricature cadeau à partir d’une photo",
     intro="Un portrait cartoon personnalisé fait un cadeau drôle ou touchant, selon le style choisi. Voici des idées par occasion et les points à vérifier avant d’imprimer.",
     img="watercolor",
     body="""<h2>Pourquoi offrir un portrait cartoon</h2>
<p>Un portrait dessiné à partir d’une photo est un cadeau personnel par définition : il n’existe qu’en un exemplaire, il parle de la personne et il peut être drôle, tendre ou élégant. Avec une app, vous pouvez essayer plusieurs styles avant de choisir, ce qui évite le risque d’un portrait commandé qui ne plaît pas.</p>
<h2>Idées selon l’occasion</h2>
<div class="table-scroll"><table>
<tr><th>Occasion</th><th>Styles conseillés</th><th>Idée de support</th></tr>
<tr><td>Anniversaire d’un ami</td><td>Cartoon, Yellow Family, Toy</td><td>Carte, affiche, fond d’écran</td></tr>
<tr><td>Pot de départ ou retraite</td><td>Cartoon, Block Style, Clay</td><td>Carte signée par l’équipe</td></tr>
<tr><td>Mariage, fête des mères ou des pères</td><td>Watercolor, Sketch</td><td>Tirage encadré</td></tr>
<tr><td>Fan de jeux vidéo</td><td>Pixel Art, Voxel Art</td><td>Affiche, fond d’écran</td></tr>
<tr><td>Fan de manga</td><td>Anime</td><td>Poster, carte</td></tr>
<tr><td>Noël ou Halloween</td><td>Clay, Paper Cutout, Gothic</td><td>Carte de vœux, invitation</td></tr>
</table></div>
<h2>L’accord avant tout</h2>
<p>Un cadeau surprise est tentant, mais la photo appartient à la personne qu’elle représente. Utilisez une photo qu’elle a déjà partagée avec vous et dont elle accepterait l’usage, ou demandez discrètement à un proche. Pour une photo d’enfant, c’est un parent ou un tuteur qui décide. Et évitez les styles moqueurs si vous n’êtes pas sûr de l’humour de la personne : une caricature doit faire rire avec elle, pas d’elle.</p>
<h2>Choisir la bonne photo</h2>
<ol class="checks">
<li><b>Une photo où la personne se plaît.</b> Si elle n’aime pas la photo d’origine, elle aimera rarement le portrait.</li>
<li><b>Un visage net et bien éclairé.</b> C’est la base de la ressemblance.</li>
<li><b>Un détail qui la caractérise.</b> Lunettes, coiffure, tenue fétiche, animal de compagnie à côté d’elle.</li>
<li><b>Une seule personne, ou un groupe bien visible</b> pour un portrait de couple ou de famille.</li>
</ol>
<h2>Créer le portrait dans l’app</h2>
<ol>
<li>Dans Cartoonify Me, touchez <b>Add Your Photo</b>.</li>
<li>Dans <b>Cartoon Style</b>, choisissez le style selon l’occasion.</li>
<li>Ajoutez un personnage si cela colle à la personne : <b>Superhero</b> pour un parent « héros du quotidien », <b>Angel</b> pour une carte de Noël.</li>
<li>Réglez <b>Number of Images</b> sur plusieurs images et touchez <b>Create Cartoon</b>.</li>
<li>Comparez, puis enregistrez la meilleure avec <b>Save</b>.</li>
</ol>
<h2>Imprimer et présenter</h2>
<p>L’app enregistre des PNG en haute qualité, dans plusieurs formats d’image. Choisissez le format selon le cadre ou la carte prévus, et vérifiez que le visage n’est pas trop près du bord. Pour un grand tirage, faites d’abord un essai en petit. Vous pouvez aussi ajouter un texte, une date ou un message dans un outil de mise en page avant d’imprimer.</p>
<h2>Un cadeau numérique aussi</h2>
<p>Un portrait cartoon peut s’offrir sans impression : envoyez-le avec <b>Share</b> le jour de l’anniversaire, proposez-le comme nouvelle photo de profil, ou créez une petite série dans plusieurs styles pour laisser la personne choisir.</p>
<p>Dernier conseil : gardez une copie de l’image dans votre photothèque et dans <b>Cartoon History</b>, au cas où il faudrait la réimprimer ou la renvoyer.</p>""",
     faq=[("Puis-je faire une caricature sans demander à la personne ?", "Mieux vaut avoir son accord, ou celui d’un parent ou tuteur pour un enfant. Utilisez une photo qu’elle a déjà partagée avec vous."),
          ("Quel style pour un cadeau à encadrer ?", "Watercolor et Sketch sont les plus intemporels. Cartoon et Toy conviennent mieux à un cadeau drôle."),
          ("La qualité suffit-elle pour imprimer ?", "L’app enregistre des PNG en haute qualité. Faites un essai en petit avant un grand tirage.")],
     related=["watercolor", "yellow-family", "best-photo-for-cartoon"]),

dict(key="social-media-content", kind="k2", lang="fr", path="/fr/idees/contenu-reseaux-sociaux/",
     title="Photos cartoon pour les réseaux sociaux : idées de contenu",
     desc="Idées de contenus cartoon pour les réseaux sociaux à partir de vos photos : carrousels de styles, avant/après, séries à thème, formats et étapes dans l’app.",
     h1="Des photos cartoon pour vos réseaux sociaux",
     intro="Une même photo déclinée en plusieurs styles cartoon donne des contenus faciles à produire et qui attirent l’œil. Voici des idées concrètes et la méthode pour les créer.",
     img="clay",
     body="""<h2>Pourquoi le cartoon fonctionne sur les réseaux</h2>
<p>Dans un fil d’actualité, une image cartoon se distingue des photos classiques : couleurs franches, formes simples, univers reconnaissable. Elle se prête aussi au jeu : on compare les styles, on vote pour son préféré, on reconnaît ses amis. Pour un créateur, c’est un moyen de produire beaucoup de visuels cohérents à partir d’une seule photo.</p>
<h2>Idées de contenus</h2>
<ol class="checks">
<li><b>Le carrousel « quel style me va ? »</b> Une photo, cinq ou six styles (Anime, Clay, Pixel Art, Watercolor, Gothic…), et vous demandez à vos abonnés de voter.</li>
<li><b>L’avant/après.</b> Votre photo d’origine puis sa version cartoon. Simple et efficace, à condition d’utiliser votre propre photo.</li>
<li><b>La série à thème.</b> Une semaine Halloween avec les personnages Zombie, Vampire et le style Gothic ; une semaine de Noël avec Angel et Paper Cutout.</li>
<li><b>La présentation d’équipe.</b> Chaque membre en version Toy ou Block Style, avec l’accord de chacun.</li>
<li><b>La mascotte de marque.</b> Votre portrait dans un style fixe, réutilisé sur tous vos visuels.</li>
<li><b>Le défi entre amis.</b> Chacun publie sa version dans le même style et tague les autres.</li>
</ol>
<h2>Choisir le format</h2>
<p>L’app propose plusieurs formats d’image. Avant de créer, pensez à l’endroit où l’image sera publiée : carré pour un post classique, vertical pour une story ou une vidéo courte, horizontal pour une bannière ou une miniature. Un bon format dès le départ évite les recadrages qui coupent la tête.</p>
<h2>Produire une série rapidement</h2>
<ol>
<li>Dans Cartoonify Me, touchez <b>Add Your Photo</b>.</li>
<li>Dans <b>Cartoon Style</b>, choisissez un premier style.</li>
<li>Ajoutez un personnage dans <b>Character Persona</b> si la série a un thème.</li>
<li>Réglez <b>Number of Images</b> jusqu’à 10 et touchez <b>Create Cartoon</b>.</li>
<li>Touchez <b>Save All</b> pour enregistrer toute la série, puis recommencez avec un autre style.</li>
</ol>
<p>Votre <b>Cartoon History</b> garde la date, l’heure et le style de chaque création : pratique pour retrouver un visuel et le réutiliser.</p>
<h2>Règles à respecter</h2>
<ul>
<li><b>Vos photos ou celles de personnes d’accord.</b> Ne publiez pas la version cartoon de quelqu’un sans son accord, et jamais celle d’un enfant sans décision d’un parent ou tuteur.</li>
<li><b>Pas de personnalités.</b> Ne transformez pas la photo d’une personne connue pour la publier.</li>
<li><b>Transparence.</b> Si votre contenu est sponsorisé ou si la plateforme demande de signaler les images générées par IA, faites-le.</li>
<li><b>Pas de fausse affiliation.</b> Les styles de l’app ne sont liés à aucun studio ni aucune marque ; ne laissez pas entendre le contraire.</li>
</ul>
<h2>Mesurer ce qui marche</h2>
<p>Essayez plusieurs styles sur quelques semaines et regardez lesquels suscitent le plus de réactions chez vos abonnés. Le style qui fonctionne le mieux peut devenir votre signature visuelle.</p>
<p>Gardez aussi une trace de ce que vous avez créé : <b>Cartoon History</b> vous permet de retrouver un style qui a bien marché et de le réutiliser plus tard avec une nouvelle photo.</p>""",
     faq=[("Puis-je utiliser les images pour un compte professionnel ?", "Vérifiez les conditions d’utilisation de l’app et les règles de la plateforme. N’utilisez que vos photos ou celles de personnes d’accord."),
          ("Comment créer un carrousel de styles ?", "Utilisez la même photo dans plusieurs styles, enregistrez chaque série avec Save All, puis assemblez le carrousel dans votre réseau social."),
          ("Faut-il indiquer que l’image est générée par IA ?", "Certaines plateformes le demandent. Suivez leurs règles ; la transparence ne nuit jamais.")],
     related=["character-personas", "emoji-style", "how-to-cartoonify-yourself"]),

dict(key="character-personas", kind="k2", lang="fr", path="/fr/idees/personnages-persona/",
     title="Se transformer en robot, zombie, vampire ou ange avec l’IA",
     desc="Les Character Persona de Cartoonify Me : devenez Robot, Zombie, Vampire, Superhero ou Angel. Combinaisons avec les styles, photos idéales et étapes.",
     h1="Devenir robot, zombie, vampire ou ange : les Character Persona",
     intro="Un style change le dessin, un personnage change votre rôle. Avec les Character Persona, vous pouvez devenir robot, zombie, vampire, super-héros ou ange dans n’importe quel style.",
     img="gothic",
     body="""<h2>Ce que sont les Character Persona</h2>
<p>Sur l’écran d’accueil de Cartoonify Me, sous le choix du style, une rangée de puces <b>Character Persona</b> permet d’ajouter un personnage à votre transformation. L’app propose notamment <b>None</b> (vous restez vous-même), <b>Random</b> (surprise), <b>Robot</b>, <b>Zombie</b> et <b>Vampire</b> ; la fiche de l’App Store mentionne aussi <b>Superhero</b> et <b>Angel</b>. Le personnage s’ajoute au style : vous pouvez être un vampire en aquarelle ou un robot en pâte à modeler.</p>
<h2>Les personnages et leurs meilleurs styles</h2>
<div class="table-scroll"><table>
<tr><th>Persona</th><th>Ce qu’il ajoute</th><th>Styles qui vont bien</th></tr>
<tr><td>Robot</td><td>Pièces métalliques, circuits, look de science-fiction</td><td>Pixel Art, Voxel Art, Clay, Graphic Novel</td></tr>
<tr><td>Zombie</td><td>Teint verdâtre, air fatigué, ambiance horreur</td><td>Cartoon, Clay, Voxel Art</td></tr>
<tr><td>Vampire</td><td>Pâleur, crocs, élégance nocturne</td><td>Gothic, Anime, Watercolor</td></tr>
<tr><td>Superhero</td><td>Costume, cape, pose de héros</td><td>Graphic Novel, Toy, Cartoon</td></tr>
<tr><td>Angel</td><td>Ailes, auréole, lumière douce</td><td>Watercolor, Paper Cutout, Clay</td></tr>
<tr><td>Random</td><td>Un personnage choisi par l’app</td><td>Tous, surtout avec plusieurs images</td></tr>
</table></div>
<h2>Idées d’utilisation</h2>
<ul>
<li><b>Halloween</b> : photo de profil Zombie ou Vampire, invitations de soirée costumée.</li>
<li><b>Noël</b> : carte de vœux avec toute la famille en Angel, avec l’accord de chacun.</li>
<li><b>Avatar gaming</b> : le personnage joue le rôle d’une classe de jeu.</li>
<li><b>Cadeau</b> : un parent en Superhero pour la fête des pères ou des mères.</li>
<li><b>Contenu de réseaux sociaux</b> : une série « moi en cinq personnages ».</li>
</ul>
<h2>Quelle photo pour un personnage</h2>
<ol class="checks">
<li><b>Le visage bien visible.</b> Le personnage modifie la tenue et l’ambiance ; votre visage reste le repère.</li>
<li><b>Un cadrage en buste.</b> Ailes, cape ou armure ont besoin d’un peu de place autour de vous.</li>
<li><b>Une expression adaptée.</b> Un air sérieux pour Vampire, un sourire pour Angel, une pose fière pour Superhero.</li>
<li><b>Un fond simple.</b> L’app peut le transformer en décor à thème.</li>
</ol>
<h2>Les étapes dans l’app</h2>
<ol>
<li>Touchez <b>Add Your Photo</b> et choisissez votre portrait.</li>
<li>Choisissez un style dans <b>Cartoon Style</b>.</li>
<li>Touchez un personnage dans la rangée <b>Character Persona</b>.</li>
<li>Réglez <b>Number of Images</b> : avec Random, chaque image peut donner un personnage différent.</li>
<li>Touchez <b>Create Cartoon</b>, puis <b>Save</b>, <b>Share</b> ou <b>Save All</b>.</li>
</ol>
<h2>Quand choisir None</h2>
<p>Pour une photo de profil professionnelle, un portrait cadeau classique ou un avatar fidèle, gardez <b>None</b> : l’app applique seulement le style, sans changer votre rôle. Les personnages sont faits pour s’amuser, raconter une histoire ou marquer une occasion.</p>
<p>Les résultats de l’IA varient selon la photo et le style ; créez plusieurs images pour trouver le personnage le plus réussi.</p>
<h2>Créer une série complète</h2>
<p>Pour une publication « moi en cinq personnages », gardez la même photo et le même style, puis changez seulement le personnage d’une création à l’autre : None, Robot, Zombie, Vampire, Angel. Les différences ressortent beaucoup mieux quand tout le reste est identique. Retrouvez ensuite toute la série dans <b>Cartoon History</b> pour l’assembler en carrousel.</p>""",
     faq=[("Quels personnages propose l’app ?", "Notamment None, Random, Robot, Zombie et Vampire ; la fiche App Store mentionne aussi Superhero et Angel."),
          ("Peut-on combiner un personnage avec n’importe quel style ?", "Oui, le personnage s’ajoute au style choisi dans Cartoon Style."),
          ("Que fait l’option Random ?", "L’app choisit un personnage pour vous. Avec plusieurs images, vous pouvez obtenir des personnages différents.")],
     related=["gothic", "gaming-avatar", "social-media-content"]),

dict(key="how-to-cartoonify-yourself", kind="k3", lang="fr", path="/fr/guides/transformer-photo-en-dessin-anime/",
     title="Comment transformer une photo en dessin animé : le guide",
     desc="Guide pas à pas pour transformer une photo en dessin animé avec l’IA : choisir la photo, le style et le personnage, créer plusieurs images, enregistrer.",
     h1="Comment transformer une photo en dessin animé",
     intro="Transformer une photo en dessin animé prend quelques minutes quand on sait quoi choisir. Ce guide reprend chaque étape, de la photo de départ à l’image enregistrée.",
     img="cartoon",
     body="""<h2>Deux façons de « cartooniser » une photo</h2>
<p>Il existe deux grandes approches. Les <b>filtres</b> classiques simplifient les couleurs et tracent les contours de la photo existante : rapide, mais la photo reste la même image, avec la même pose et les mêmes proportions. Les <b>outils d’IA</b>, comme Cartoonify Me, redessinent l’image dans un style donné : ils peuvent agrandir les yeux, modeler le visage, reconstruire le décor ou vous déguiser. Notre filtre cartoon gratuit permet de tester la première approche ; ce guide porte sur la seconde.</p>
<h2>Étape 1 : choisir la bonne photo</h2>
<ol class="checks">
<li><b>Nette</b>, sans flou de bougé.</li>
<li><b>Bien éclairée</b>, de préférence en lumière naturelle douce.</li>
<li><b>Le visage visible</b>, de face ou de trois quarts, sans lunettes de soleil.</li>
<li><b>Une seule personne</b>, ou un groupe dont chacun est d’accord.</li>
<li><b>Votre photo</b>, ou celle d’une personne qui a donné son accord ; pour un enfant, un parent ou tuteur décide.</li>
</ol>
<p>Notre guide sur la meilleure photo pour un cartoon détaille chaque point.</p>
<h2>Étape 2 : ajouter la photo</h2>
<p>Ouvrez Cartoonify Me et touchez <b>Add Your Photo</b> sur l’écran d’accueil, puis choisissez l’image dans votre photothèque.</p>
<h2>Étape 3 : choisir un style</h2>
<p>Dans <b>Cartoon Style</b>, faites défiler les styles proposés ou touchez <b>Show All</b> pour voir la grille complète des 16 styles. Quelques repères :</p>
<ul>
<li>Pour un rendu flatteur : <b>Anime</b>, <b>Watercolor</b>, <b>Sketch</b>.</li>
<li>Pour faire rire : <b>Cartoon</b>, <b>Yellow Family</b>, <b>Clay</b>, <b>Toy</b>.</li>
<li>Pour les joueurs : <b>Pixel Art</b>, <b>Voxel Art</b>, <b>Block Style</b>.</li>
<li>Pour un rendu graphique : <b>Minimalist</b>, <b>Paper Cutout</b>, <b>Emoji Style</b>.</li>
<li>Pour une ambiance : <b>Gothic</b>, <b>Graphic Novel</b>.</li>
<li>Pour vous laisser surprendre : <b>Random</b>.</li>
</ul>
<p>Si vous hésitez, notre quiz « quel style cartoon êtes-vous ? » vous propose un point de départ.</p>
<h2>Étape 4 : ajouter un personnage (facultatif)</h2>
<p>La rangée <b>Character Persona</b> permet de devenir Robot, Zombie, Vampire, Superhero ou Angel, ou de laisser l’app choisir avec Random. Gardez <b>None</b> pour rester vous-même.</p>
<h2>Étape 5 : choisir le nombre d’images</h2>
<p>Le réglage <b>Number of Images</b> va de 1 à 10. Les résultats de l’IA varient d’une image à l’autre : plusieurs images vous donnent le choix de l’expression et du cadrage. Touchez ensuite <b>Create Cartoon</b>.</p>
<h2>Étape 6 : comparer, enregistrer, partager</h2>
<p>L’écran <b>Your Cartoon Transformations</b> affiche vos résultats en carrousel (par exemple « Image 7 of 10 »). Touchez <b>Save</b> pour l’image affichée, <b>Save All</b> pour toute la série, ou <b>Share</b> pour l’envoyer. <b>Create More Cartoons</b> vous ramène au début pour essayer un autre style. Toutes vos créations restent dans <b>Cartoon History</b>, avec la date, l’heure et le style.</p>
<h2>Si le résultat ne vous plaît pas</h2>
<ul>
<li>Essayez une autre photo, plus nette ou mieux éclairée.</li>
<li>Créez plus d’images pour avoir davantage de variantes.</li>
<li>Changez de style : un visage qui passe mal en Anime peut être parfait en Clay.</li>
<li>Retirez le personnage si le résultat s’éloigne trop de vous.</li>
</ul>""",
     faq=[("Combien de temps faut-il pour transformer une photo ?", "Le temps de traitement varie. Le plus long est souvent de choisir le style : créez plusieurs images pour comparer d’un coup."),
          ("Faut-il savoir dessiner ?", "Non. Vous choisissez une photo, un style et éventuellement un personnage ; l’IA se charge du dessin."),
          ("Puis-je transformer la même photo dans plusieurs styles ?", "Oui. Après une création, touchez Create More Cartoons et choisissez un autre style.")],
     related=["best-photo-for-cartoon", "cartoon", "anime-vs-cartoon"]),

dict(key="best-photo-for-cartoon", kind="k3", lang="fr", path="/fr/guides/meilleure-photo-pour-cartoon/",
     title="Quelle photo choisir pour un cartoon réussi : 8 conseils",
     desc="Les conseils pour choisir ou prendre la photo idéale avant de la transformer en dessin animé : lumière, cadrage, expression, fond, netteté et accord.",
     h1="Quelle photo choisir pour un cartoon réussi",
     intro="La photo de départ fait la moitié du résultat. Avec une image nette, bien éclairée et bien cadrée, l’IA garde votre ressemblance et soigne les détails.",
     img="anime",
     body="""<h2>Pourquoi la photo compte autant</h2>
<p>Une IA de cartoonisation part de ce qu’elle voit : la forme de votre visage, vos yeux, votre coiffure, vos couleurs. Si ces informations sont floues, cachées ou noyées dans l’ombre, elle doit deviner, et le résultat ressemble moins à vous. Quelques réglages simples avant de prendre ou de choisir la photo changent tout.</p>
<h2>Les 8 points à vérifier</h2>
<ol class="checks">
<li><b>La netteté.</b> Évitez le flou de bougé et les photos très zoomées. Une photo prise avec l’appareil principal du téléphone, bien tenu, est idéale.</li>
<li><b>La lumière.</b> Une lumière naturelle et douce, face à une fenêtre ou à l’ombre en extérieur. Évitez le contre-jour et le soleil de midi qui crée des ombres dures sous les yeux.</li>
<li><b>Le visage visible.</b> De face ou de trois quarts, sans lunettes de soleil, sans main devant la bouche, sans cheveux sur les yeux.</li>
<li><b>Le cadrage.</b> En buste pour la plupart des styles ; en gros plan pour Emoji Style ou Pixel Art ; plus large pour Toy ou Block Style qui transforment aussi le corps.</li>
<li><b>L’expression.</b> La plupart des styles accentuent les émotions : un vrai sourire donne un personnage chaleureux, un air sérieux convient mieux à Gothic ou Graphic Novel.</li>
<li><b>Le fond.</b> Un fond simple met le visage en valeur ; un décor peut être intéressant pour Watercolor ou Yellow Family, à condition qu’il ne soit pas encombré.</li>
<li><b>Pas de filtres.</b> Les filtres beauté et les effets lourds faussent la peau et les couleurs ; partez d’une photo naturelle.</li>
<li><b>L’accord.</b> Votre propre photo, ou celle d’une personne qui a accepté ; pour un enfant, un parent ou tuteur décide. Pas de photos de personnalités.</li>
</ol>
<h2>Selfie ou photo prise par quelqu’un ?</h2>
<p>Un selfie fonctionne, surtout pour les styles centrés sur le visage. Mais l’objectif grand-angle de la caméra frontale, tenu de près, déforme légèrement le nez et le front. Tendez bien le bras, ou demandez à quelqu’un de vous prendre en photo à un ou deux mètres avec l’appareil principal.</p>
<h2>Les cas difficiles</h2>
<ul>
<li><b>Photos de groupe</b> : plus il y a de personnes, plus chaque visage est petit. Pour un portrait de groupe, choisissez une photo où tout le monde est proche et bien visible.</li>
<li><b>Photos anciennes</b> : une photo scannée peut marcher si elle est nette ; recadrez autour du visage.</li>
<li><b>Photos de nuit</b> : le bruit numérique et les lumières colorées perturbent le résultat. Préférez une photo de jour.</li>
<li><b>Lunettes à verres épais ou reflets</b> : les reflets peuvent cacher les yeux. Inclinez légèrement la tête.</li>
</ul>
<h2>Tester plusieurs photos</h2>
<p>Dans Cartoonify Me, la manière la plus simple de trouver la bonne photo est de comparer. Créez quelques images avec deux ou trois photos différentes dans le même style, puis gardez la meilleure. Le réglage <b>Number of Images</b> vous donne en plus plusieurs variantes de chaque photo. Toutes vos créations restent dans <b>Cartoon History</b>, avec le style utilisé.</p>
<h2>Avant de choisir le style</h2>
<p>Certaines photos conviennent mieux à certains styles : une photo lumineuse en extérieur pour Watercolor, une lumière latérale pour Sketch et Graphic Novel, un gros plan expressif pour Emoji Style. Nos pages de styles précisent pour chacun la photo idéale.</p>""",
     faq=[("Un selfie suffit-il ?", "Oui, s’il est net et bien éclairé. Tendez le bras ou faites-vous prendre en photo pour éviter la déformation de la caméra frontale."),
          ("Peut-on utiliser une photo de groupe ?", "Oui, si chacun est d’accord et que les visages sont bien visibles. Un portrait individuel donne un résultat plus net."),
          ("Faut-il retirer ses lunettes ?", "Non, elles font souvent partie de votre ressemblance. Évitez seulement les lunettes de soleil et les reflets forts.")],
     related=["how-to-cartoonify-yourself", "profile-picture", "ai-cartoon-privacy-tips"]),

dict(key="anime-vs-cartoon", kind="k3", lang="fr", path="/fr/guides/anime-ou-cartoon/",
     title="Anime ou cartoon : quelle différence et quel style choisir ?",
     desc="Anime ou cartoon pour votre photo ? Différences de traits, de proportions, de couleurs et d’expressions, avec les usages de chacun et comment les comparer.",
     h1="Anime ou cartoon : quel style choisir pour votre photo ?",
     intro="Anime et cartoon sont les deux styles les plus demandés pour transformer une photo en dessin. Ils ne racontent pourtant pas la même chose : voici comment les distinguer et choisir.",
     img="anime",
     body="""<h2>Deux traditions du dessin animé</h2>
<p>Le mot <b>anime</b> désigne l’animation japonaise et son esthétique, proche du manga : des personnages élancés, de grands yeux détaillés, des cheveux en mèches, des émotions exprimées par des codes visuels précis. Le mot <b>cartoon</b> désigne plutôt le dessin animé occidental : des formes rondes et élastiques, des expressions exagérées, un humour visuel. Dans Cartoonify Me, ces deux traditions correspondent aux styles <b>Anime</b> et <b>Cartoon</b>.</p>
<h2>Les différences en un coup d’œil</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Anime</th><th>Cartoon</th></tr>
<tr><td>Proportions</td><td>Plutôt élancées, visage fin</td><td>Tête souvent agrandie, formes arrondies</td></tr>
<tr><td>Yeux</td><td>Grands, détaillés, avec reflets</td><td>Ronds, simples, très expressifs</td></tr>
<tr><td>Cheveux</td><td>Mèches découpées, effets de mouvement</td><td>Masses simples, formes graphiques</td></tr>
<tr><td>Couleurs</td><td>Lumineuses, ombres franches</td><td>Aplats vifs, peu d’ombres</td></tr>
<tr><td>Ton</td><td>Héroïque, romantique, cool</td><td>Drôle, chaleureux, décalé</td></tr>
</table></div>
<h2>Quand choisir Anime</h2>
<ul>
<li>Vous voulez un portrait <b>flatteur</b> et stylisé.</li>
<li>Vous cherchez une <b>photo de profil</b> qui reste élégante.</li>
<li>Votre communauté aime le manga, les jeux de rôle japonais ou les séries animées.</li>
<li>Vous combinez avec des personnages comme <b>Vampire</b>, <b>Angel</b> ou <b>Superhero</b> pour une ambiance d’épopée.</li>
</ul>
<h2>Quand choisir Cartoon</h2>
<ul>
<li>Vous voulez faire <b>sourire</b> : caricature cadeau, carte d’anniversaire, pot de départ.</li>
<li>Votre photo a une <b>expression forte</b>, que le style va amplifier.</li>
<li>Vous voulez un rendu <b>accessible à tous</b>, des enfants aux collègues.</li>
<li>Vous combinez avec <b>Zombie</b> ou <b>Robot</b> pour un résultat plus drôle qu’effrayant.</li>
</ul>
<h2>Quelle photo pour chacun</h2>
<p>Pour Anime, privilégiez un portrait de face ou de trois quarts où les yeux sont bien visibles, avec une lumière douce. Pour Cartoon, cherchez surtout une expression marquée : un rire, un clin d’œil, un air surpris. Dans les deux cas, une photo nette, bien éclairée, avec une seule personne, donne le meilleur résultat.</p>
<h2>Comparer sur votre propre photo</h2>
<p>Le plus simple reste d’essayer les deux :</p>
<ol>
<li>Dans l’app, touchez <b>Add Your Photo</b>.</li>
<li>Choisissez <b>Anime</b> dans Cartoon Style, réglez <b>Number of Images</b> sur quelques images et touchez <b>Create Cartoon</b>.</li>
<li>Touchez <b>Create More Cartoons</b>, gardez la même photo et choisissez <b>Cartoon</b>.</li>
<li>Comparez les deux séries dans <b>Cartoon History</b>.</li>
</ol>
<h2>Et les autres styles ?</h2>
<p>Si aucun des deux ne vous convient, regardez du côté de <b>Graphic Novel</b> (plus réaliste et encré), de <b>Yellow Family</b> (plus comique encore) ou de <b>Clay</b> (en volume). Les résultats de l’IA varient d’une photo à l’autre : la meilleure façon de choisir reste toujours de comparer.</p>
<h2>Le cas des enfants et des groupes</h2>
<p>Pour un portrait d’enfant, décidé par un parent ou un tuteur, le style Cartoon donne souvent un résultat tendre et drôle, tandis que l’Anime peut le faire paraître plus âgé. Pour un groupe, le Cartoon unifie bien les personnages ; l’Anime demande des visages bien visibles pour que chacun reste reconnaissable.</p>""",
     faq=[("Quelle est la principale différence entre anime et cartoon ?", "L’anime affine le visage et agrandit les yeux de façon détaillée ; le cartoon arrondit les formes et exagère les expressions pour faire sourire."),
          ("Quel style est le plus ressemblant ?", "Cela dépend de la photo. L’Anime garde souvent mieux la finesse des traits, le Cartoon les expressions. Comparez les deux sur votre photo."),
          ("Peut-on combiner les deux ?", "Pas dans une même image, mais vous pouvez créer une série dans chaque style à partir de la même photo.")],
     related=["anime", "cartoon", "how-to-cartoonify-yourself"]),

dict(key="ai-cartoon-privacy-tips", kind="k3", lang="fr", path="/fr/guides/confidentialite-photos-ia/",
     title="Photo cartoon par IA : conseils de confidentialité et d’accord",
     desc="Transformer une photo en cartoon avec l’IA sans risque : choisir les photos à importer, accord des personnes, photos d’enfants, partage et réglages utiles.",
     h1="Photos cartoon et IA : protéger votre vie privée",
     intro="Avant d’importer une photo dans une app d’IA, quelques réflexes simples protègent votre vie privée et celle des autres. Voici les points à vérifier, avant et après la création.",
     img="sketch",
     body="""<h2>Ce qui se passe avec votre photo</h2>
<p>Quand vous créez un cartoon avec Cartoonify Me, votre photo est traitée pour créer le cartoon. Pour savoir précisément quelles données sont utilisées, comment et combien de temps, lisez la politique de confidentialité de l’app, accessible depuis ce site. C’est une bonne habitude avec toute app d’IA : la politique de confidentialité est le seul document qui fait foi.</p>
<h2>Avant d’importer une photo</h2>
<ol class="checks">
<li><b>Choisissez une photo neutre.</b> Évitez les images où apparaissent votre adresse, une plaque d’immatriculation, un badge professionnel, des documents ou l’écran d’un ordinateur.</li>
<li><b>Recadrez si besoin.</b> Si la photo contient d’autres personnes ou des éléments privés, recadrez autour de votre visage avant de l’importer.</li>
<li><b>Vérifiez les métadonnées.</b> Les photos de téléphone peuvent contenir la localisation. Les réglages de partage de votre téléphone permettent souvent de la retirer.</li>
<li><b>Pas de photos intimes.</b> Ne transformez que des photos que vous seriez à l’aise de montrer.</li>
</ol>
<h2>Les photos des autres</h2>
<p>Votre visage vous appartient, celui des autres aussi. Ne transformez la photo de quelqu’un qu’avec son accord, même pour un cadeau ou une blague. Pour une photo de groupe, chaque personne doit être d’accord. N’utilisez jamais la photo d’une personnalité ou d’un inconnu, et ne créez pas d’image qui pourrait faire croire qu’une personne a fait ou dit quelque chose.</p>
<h2>Les photos d’enfants</h2>
<p>Pour un enfant, c’est un parent ou un tuteur qui décide. Même avec son accord, réfléchissez avant de publier : une version cartoon reste reconnaissable, et une image partagée publiquement est difficile à retirer. Pour un album de famille ou une carte envoyée à des proches, un partage privé est souvent plus adapté.</p>
<h2>Après la création</h2>
<ul>
<li><b>Choisissez où vous enregistrez.</b> <b>Save</b> et <b>Save All</b> placent les images dans votre photothèque ; vérifiez si celle-ci est synchronisée ou partagée.</li>
<li><b>Partagez de façon ciblée.</b> <b>Share</b> permet d’envoyer une image à une personne précise plutôt que de la publier.</li>
<li><b>Faites le tri.</b> Votre <b>Cartoon History</b> garde vos créations ; supprimez ce que vous ne voulez plus conserver, selon les options de l’app.</li>
<li><b>Gardez votre photo d’origine en lieu sûr.</b> C’est elle qui contient le plus d’informations.</li>
</ul>
<h2>Publier un cartoon en ligne</h2>
<p>Une photo de profil cartoon montre moins de détails qu’une vraie photo, mais elle reste un portrait reconnaissable. Sur les réseaux, vérifiez qui peut voir votre photo de profil et vos publications. Si une plateforme demande d’indiquer les images générées par IA, suivez ses règles.</p>
<h2>Le filtre gratuit de ce site</h2>
<p>Si vous voulez simplement tester un effet cartoon sans envoyer votre photo, notre filtre cartoon gratuit fonctionne entièrement dans votre navigateur : la photo ne quitte pas votre appareil. Il ne remplace pas les styles IA de l’app, mais c’est une option quand la confidentialité prime.</p>
<p>En résumé : importez des photos neutres, uniquement les vôtres ou celles de personnes d’accord, partagez de façon ciblée et lisez la politique de confidentialité.</p>""",
     faq=[("Ma photo est-elle envoyée quelque part ?", "Dans l’app, votre photo est traitée pour créer le cartoon ; les détails figurent dans la politique de confidentialité. Le filtre gratuit de ce site, lui, fonctionne dans votre navigateur sans envoyer la photo."),
          ("Puis-je transformer la photo d’un ami ?", "Oui, avec son accord. Pour un enfant, c’est un parent ou un tuteur qui décide."),
          ("Comment éviter de partager ma localisation ?", "Retirez la localisation de la photo avec les réglages de partage de votre téléphone avant de l’importer, et recadrez les éléments privés.")],
     related=["best-photo-for-cartoon", "how-to-cartoonify-yourself", "profile-picture"]),
]
