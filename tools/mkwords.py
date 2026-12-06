import re, json

src = open('/downloads/ninocod-v3/ui-v2/words.js', encoding='utf-8').read()
blocks = {}
for m in re.finditer(r'\n(en|ar): \{', src):
    lang = m.group(1); i = m.end(); depth = 1
    while depth > 0:
        ch = src[i]
        if ch == '{': depth += 1
        elif ch == '}': depth -= 1
        i += 1
    blocks[lang] = src[m.end():i-1]
packs = {}
for lang, body in blocks.items():
    packs[lang] = {}
    for pm in re.finditer(r'(\w+): \[(.*?)\]', body, re.S):
        packs[lang][pm.group(1)] = re.findall(r'"([^"]+)"', pm.group(2))
print({k: {p: len(v) for p, v in d.items()} for k, d in packs.items()})

EN_NIGHT = """alarm alley almanac antenna arcade ashtray awning bakery ballad bandana banner barber basement bass bathtub bazaar billiards biscuit blizzard boardwalk bookshop boulevard brewery briefcase brochure bronco bubblegum buckle bulletin cabaret calypso camper candlelight canopy capitol carton cascade cassette cauldron cavern ceiling cello chalet chapel charcoal chauffeur chestnut chisel chorus cider cigar clarinet cloak cobweb cocktail coliseum confetti cork cornfield courier courtyard creek crest crimson croissant crossroads crowbar crumb cupcake cyclist dashboard daylight delicatessen denim depot dessert dial diesel diner disco dock domino donut doorway dormitory dough downtown dragonfly drainpipe dresser driftwood drumstick dungeon dustpan dynamo earring easel eclipse elevator ember emerald escalator espresso evening expressway fabric factory fairground fanfare farmhouse ferry fiddle figurine film fireplace firework fjord flashlight floorboard flour foghorn folder footbridge footprint foxglove freckle freezer freight frost fudge furnace gadget gallery garage gargoyle gaslight gazebo geyser gingerbread gladiator glasshouse glitter globe goggles gondola gooseberry gramophone granary gravel greenhouse greyhound grill grimoire gutter gyroscope hacksaw hammock handbag harmonica harp harpoon hatch haystack headlight hearth hedgehog hermit highway hinge holly honeycomb hoodie hook horizon horseshoe hostel hourglass houseboat hubcap hutch iceberg igloo incense inkwell inn iron ivy jackhammer jade jamboree jasmine jellybean jigsaw jockey joystick junkyard kaleidoscope kayak kazoo kernel kerosene lamppost lantern latch lava ledger lens lever lighthouse lime locket loft lorry lumber"""

AR_NIGHT = """فانوس سلم مفتاح خريطة مرآة صندوق شمعة دفتر حقيبة نظارة قبعة حزام حذاء جورب قميص معطف وشاح قفاز خاتم سوار عقد تاج وسادة ملاءة سجادة طاولة رف خزانة سرير مصباح مروحة مدفأة سلك شاحن هاتف راديو تلفاز مكبر سماعة ميكروفون لوحة فرشاة ألوان مقص مسطرة ممحاة دبوس خيط إبرة قماش صوف قطن حرير جلد خشب حديد نحاس زجاج رخام طين رمل حصى صخر جبل وادي نهر بحيرة شلال بحر جزيرة شاطئ ميناء شراع شبكة صنارة طعم سمكة حوت دلفين سلحفاة أخطبوط مرجان صدفة لؤلؤة نجم قمر شمس سحابة مطر ثلج برق رعد قوس ضباب نسيم عاصفة صحراء نخلة تمرة زيتون تين عنب رمان مشمش خوخ كمثرى فراولة بطيخ شمام برتقال يوسفي جوافة مانجو أناناس جوز لوز فستق بندق سمسم عسل لبن جبن دقيق خبز كعك بسكويت شوكولاتة سكر ملح فلفل كمون زعتر نعناع ريحان شاي عصير نار رماد فحم حطب قداحة كوب صحن شوكة معلقة إبريق طنجرة مقلاة غلاية صينية منديل ممسحة دلو مكنسة حبل شرفة سقف جدار نافذة باب"""

FR = """ancre avion bateau bougie boussole cactus canard carotte chapeau château cheval citron clé coquillage crayon cuillère dauphin désert diamant drapeau échelle éléphant étoile fenêtre fleur forêt fourchette fromage gant guitare hérisson horloge île jardin laitue lampe lune maison marteau montagne nuage oiseau orange pain parapluie pinceau plage plume poisson pomme pont porte potiron poussin pyramide raisin renard rivière rocher roue sable savon serpent soleil souris table tasse tigre tomate tortue train tulipe vache verre village voiture voyage abeille aiguille arbre assiette bague balai ballon banane barque bassin bêche biberon bicyclette boîte botte bouchon brique brosse cabane cadeau café camion canapé carte ceinture cerise chaise champignon chandelle chanson chaussette chemise cheminée chèvre chien ciel ciseaux cloche cochon colline coq coquille corde corne coton couteau cravate croissant cygne dé doigt écharpe éclair école écureuil église épée escalier feuille flamme flûte fontaine fraise framboise fusée gare gâteau gazon glace gomme goutte graine grenouille grille harpe herbe hiver huile image jupe laine lettre lit livre loup machine main maïs marché miel miroir moulin mur musique neige nid noix oie olive or oreille ours paille palais panier papier pêche peinture pelle pendule perle pierre pin pince pistolet pluie poire poivre pompe poule poupée prix radis radeau règle reine renne requin rideau riz robot roche rose ruban sac safran salade sel singe soir soldat sourcil sucre thé timbre tombe tonneau torche tour trottoir vallée vapeur vent veste viande ville visage voile voix wagon yaourt zèbre"""

ES = """aguja abeja agua águila ajedrez alambre algodón altavoz anillo araña árbol arco arena armario arroz ascensor asiento avión azúcar ballena banco bandera barco barro bastón basura bebé bicicleta blusa bola bolsa bomba bota botella brazo buho burro caballo cabeza cabra cactus caja calcetín calle cama camisa camión campana canasta cangrejo cara carbón carpeta carta casa castillo cebolla ceja cereza cerdo cesta chaqueta chimenea cinta cinturón círculo ciudad cocina codo collar cometa conejo corazón corbata corona cuchara cuchillo cuerda cuerpo cueva cuna dedo delfín diente disco dragón ducha elefante embudo escalera escoba escuela espada espejo estrella estufa falda faro fiesta firma flauta flor foco fresa fuego fuente galleta gallo gato girasol globo goma gota guitarra gusano helado hielo hierba hoja hongo hueso huevo iglesia imán isla jabón jamón jardín jarra jaula jinete joya juego jugo lago lámpara lana lápiz leche lechuga leña lengua león libro limón luna llave lluvia madera maíz maleta mano manzana mapa mar máscara médico mesa miel molino moneda mono montaña mosca mundo muro música nariz naranja nave nido nieve nube nuez oído ojo ola olla oreja oro oso oveja paja pájaro palacio palma pan pantalla pañuelo papel paraguas pared pelo pelota pera perro pescado piedra piel pierna pimiento pintura piña pipa pirata piso planta plato playa pluma pollo puente puerta puerto pulpo queso radio rama rana ratón rayo reloj remo rey río roca rodilla rosa rueda sal sandía sangre silla sol sombra sombrero sopa sueño taza techo tela teléfono tijera tigre tinta tomate torre tortuga tren trigo trueno uva vaca valla vela ventana verdura vestido viento vino violín volcán zapato zanahoria zorro zumo"""

NEW = {
    "en": {"night": EN_NIGHT},
    "ar": {"night": AR_NIGHT},
    "fr": {"classic": FR},
    "es": {"classic": ES},
}

out = {}
for lang in ("en", "ar", "fr", "es"):
    out[lang] = dict(packs.get(lang, {}))
for lang, ps in NEW.items():
    existing = set()
    for v in out.get(lang, {}).values():
        for w in v:
            existing.add(w.strip().lower())
    for name, blob in ps.items():
        words = []
        for w in blob.split():
            w = w.strip()
            if not w:
                continue
            k = w.lower()
            if k in existing:
                continue
            existing.add(k)
            words.append(w)
        out.setdefault(lang, {})[name] = words
        print(lang, name, len(words))

def fmt(pack):
    lines = []
    for i in range(0, len(pack), 10):
        lines.append(",".join(json.dumps(w, ensure_ascii=False) for w in pack[i:i + 10]))
    return "[\n" + ",\n".join(lines) + "\n]"

parts = []
for lang, d in out.items():
    ps = [f"{name}: {fmt(arr)}" for name, arr in d.items()]
    parts.append(lang + ": {\n" + ",\n".join(ps) + "\n}")

tail = src[src.index("function wcShuffle"):]
head = ('// ninocod word lists, written from scratch for this project (not copied from any game).\n'
        '// Packs: en/ar have "classic", "field" and "night"; fr/es have "classic".\n'
        '// A custom pack (words the host types) is merged on top when packId === "custom".\n\n'
        'const PACKS = {\n' + ",\n".join(parts) + "\n};\n\n")
open('/downloads/ninocod-v3/ui-v2/words.js', 'w', encoding='utf-8').write(head + tail)
print("written")
