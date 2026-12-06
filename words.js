// ninocod word lists, written from scratch for this project (not copied from any game).
// Packs: en/ar have "classic", "field" and "night"; fr/es have "classic".
// A custom pack (words the host types) is merged on top when packId === "custom".

const PACKS = {
en: {
classic: [
"anchor","apple","archer","arrow","baker","balloon","bamboo","banana","basket","beach",
"beetle","bicycle","blender","boat","bottle","bridge","broom","bucket","butter","button",
"cactus","candle","cannon","carpet","carrot","castle","cave","celery","chair","cheese",
"cherry","chimney","circus","cloud","clover","coffee","comet","compass","cookie","cricket",
"crown","dagger","desert","diamond","dolphin","donkey","dragon","drum","eagle","engine",
"falcon","feather","festival","flame","flute","forest","fountain","garden","garlic","ginger",
"glacier","glove","guitar","hammer","harbor","helmet","honey","hornet","island","jacket",
"jungle","kangaroo","kettle","keyboard","ladder","lantern","lemon","lizard","magnet","marble",
"market","meadow","mirror","monkey","mountain","muffin","needle","night","oasis","onion",
"orange","orchard","otter","oven","panda","parrot","peacock","pepper","piano","pillow",
"pirate","pizza","planet","plumber","pocket","pumpkin","pyramid","rabbit","rainbow","river",
"rocket","saddle","sailor","salmon","sandal","saxophone","scissors","shadow","shell","sheriff",
"shovel","spider","spoon","squirrel","stadium","storm","subway","sunset","sword","teapot",
"temple","tiger","toaster","tornado","tower","tractor","trumpet","tulip","turtle","umbrella",
"unicorn","violin","volcano","waffle","walnut","whale","wheel","window","wizard","zebra"
],
field: [
"actor","airport","album","alley","ambulance","anvil","apron","arena","attic","avalanche",
"badge","baggage","balcony","bandage","banquet","barrel","basil","battery","beacon","bedroom",
"beehive","bell","bench","billboard","blanket","bonfire","bookshelf","boots","bow","bracelet",
"brain","brick","broomstick","brooch","bubble","buffet","bungalow","bunker","burrito","cabin",
"cable","cafeteria","camel","camera","campfire","canal","canoe","canyon","caramel","caravan",
"cardboard","carnival","carousel","cashier","cathedral","cauliflower","cellar","cemetery","chandelier","chariot",
"checkpoint","chest","chili","cinema","cinnamon","citizen","cliff","clinic","clock","closet",
"coconut","coffin","coin","college","colony","concert","condor","container","copper","coral",
"corridor","cottage","cotton","cowboy","crater","crayon","crescent","crocodile","cruise","crystal",
"cupboard","curtain","cyclone","daffodil","dairy","dam","dancer","dart","deck","dentist"
],
night: [
"alarm","almanac","antenna","arcade","ashtray","awning","bakery","ballad","bandana","banner",
"barber","basement","bass","bathtub","bazaar","billiards","biscuit","blizzard","boardwalk","bookshop",
"boulevard","brewery","briefcase","brochure","bronco","bubblegum","buckle","bulletin","cabaret","calypso",
"camper","candlelight","canopy","capitol","carton","cascade","cassette","cauldron","cavern","ceiling",
"cello","chalet","chapel","charcoal","chauffeur","chestnut","chisel","chorus","cider","cigar",
"clarinet","cloak","cobweb","cocktail","coliseum","confetti","cork","cornfield","courier","courtyard",
"creek","crest","crimson","croissant","crossroads","crowbar","crumb","cupcake","cyclist","dashboard",
"daylight","delicatessen","denim","depot","dessert","dial","diesel","diner","disco","dock",
"domino","donut","doorway","dormitory","dough","downtown","dragonfly","drainpipe","dresser","driftwood",
"drumstick","dungeon","dustpan","dynamo","earring","easel","eclipse","elevator","ember","emerald",
"escalator","espresso","evening","expressway","fabric","factory","fairground","fanfare","farmhouse","ferry",
"fiddle","figurine","film","fireplace","firework","fjord","flashlight","floorboard","flour","foghorn",
"folder","footbridge","footprint","foxglove","freckle","freezer","freight","frost","fudge","furnace",
"gadget","gallery","garage","gargoyle","gaslight","gazebo","geyser","gingerbread","gladiator","glasshouse",
"glitter","globe","goggles","gondola","gooseberry","gramophone","granary","gravel","greenhouse","greyhound",
"grill","grimoire","gutter","gyroscope","hacksaw","hammock","handbag","harmonica","harp","harpoon",
"hatch","haystack","headlight","hearth","hedgehog","hermit","highway","hinge","holly","honeycomb",
"hoodie","hook","horizon","horseshoe","hostel","hourglass","houseboat","hubcap","hutch","iceberg",
"igloo","incense","inkwell","inn","iron","ivy","jackhammer","jade","jamboree","jasmine",
"jellybean","jigsaw","jockey","joystick","junkyard","kaleidoscope","kayak","kazoo","kernel","kerosene",
"lamppost","latch","lava","ledger","lens","lever","lighthouse","lime","locket","loft",
"lorry","lumber"
]
},
ar: {
classic: [
"مرساة","تفاحة","رامي","سهم","خباز","بالون","خيزران","موز","سلة","شاطئ",
"خنفساء","عجلة","خلاط","مركب","زجاجة","كوبري","مقشة","جردل","زبدة","زرار",
"صبار","شمعة","مدفع","سجادة","جزر","قلعة","كهف","كرفس","كرسي","جبنة",
"كرز","مدخنة","سيرك","سحابة","برسيم","قهوة","مذنب","بوصلة","بسكوت","جدجد",
"تاج","خنجر","صحراء","ماس","دولفين","حمار","تنين","طبلة","نسر","محرك",
"صقر","ريشة","مهرجان","نار","ناي","غابة","نافورة","جنينة","ثوم","زنجبيل",
"جليد","جوانتي","جيتار","شاكوش","مينا","خوذة","عسل","دبور","جزيرة","جاكيت",
"أدغال","كنغر","براد","كيبورد","سلم","فانوس","لمون","سحلية","مغناطيس","رخام",
"سوق","مرج","مراية","قرد","جبل","مافن","إبرة","ليل","واحة","بصل",
"برتقال","بستان","قندس","فرن","باندا","ببغاء","طاووس","فلفل","بيانو","مخدة",
"قرصان","بيتزا","كوكب","سباك","جيب","يقطين","هرم","أرنب","قوس قزح","نهر",
"صاروخ","سرج","بحار","سلمون","صندل","ساكسفون","مقص","ظل","صدفة","عمدة",
"مجرفة","عنكبوت","معلقة","سنجاب","استاد","عاصفة","مترو","غروب","سيف","إبريق",
"معبد","نمر","توستر","إعصار","برج","جرار","بوق","توليب","سلحفاة","شمسية",
"وحيد القرن","كمان","بركان","وافل","جوز","حوت","عجل","شباك","ساحر","حمار وحشي"
],
field: [
"ممثل","مطار","ألبوم","زقاق","إسعاف","سندان","مريلة","حلبة","علية","سيل",
"شارة","حقائب","بلكونة","ضمادة","وليمة","برميل","ريحان","بطارية","منارة","غرفة نوم",
"خلية نحل","جرس","دكة","لوحة إعلانات","بطانية","مشعل","رف كتب","جزمة","قوس","إسورة",
"مخ","طوب","عصا","بروش","فقاعة","بوفيه","كوخ","مخبأ","طاقية","كابينة",
"كابل","كافتيريا","جمل","كاميرا","قناة","قارب","واد","كراميل","قافلة","كرتون",
"كرنفال","دوارة","كاشير","كاتدرائية","قرنبيط","قبو","مقبرة","ثريا","عربة حرب","صدر",
"شطة","سينما","قرفة","مواطن","منحدر","عيادة","ساعة","دولاب","جوز الهند","تابوت",
"عملة","كلية","مستعمرة","حفلة","بجعة","حاوية","نحاس","مرجان","ممر","بيت ريفي",
"قطن","راعي بقر","فوهة","قلم تلوين","هلال","تمساح","رحلة بحرية","بلور","خزانة","ستارة",
"زوبعة","نرجس","ألبان","سد","راقصة","نبلة","سطح","طبيب أسنان","غسالة","حصالة"
],
night: [
"مفتاح","خريطة","مرآة","صندوق","دفتر","حقيبة","نظارة","قبعة","حزام","حذاء",
"جورب","قميص","معطف","وشاح","قفاز","خاتم","سوار","عقد","وسادة","ملاءة",
"طاولة","رف","سرير","مصباح","مروحة","مدفأة","سلك","شاحن","هاتف","راديو",
"تلفاز","مكبر","سماعة","ميكروفون","لوحة","فرشاة","ألوان","مسطرة","ممحاة","دبوس",
"خيط","قماش","صوف","حرير","جلد","خشب","حديد","زجاج","طين","رمل",
"حصى","صخر","وادي","بحيرة","شلال","بحر","ميناء","شراع","شبكة","صنارة",
"طعم","سمكة","دلفين","أخطبوط","لؤلؤة","نجم","قمر","شمس","مطر","ثلج",
"برق","رعد","ضباب","نسيم","نخلة","تمرة","زيتون","تين","عنب","رمان",
"مشمش","خوخ","كمثرى","فراولة","بطيخ","شمام","يوسفي","جوافة","مانجو","أناناس",
"لوز","فستق","بندق","سمسم","لبن","جبن","دقيق","خبز","كعك","بسكويت",
"شوكولاتة","سكر","ملح","كمون","زعتر","نعناع","شاي","عصير","رماد","فحم",
"حطب","قداحة","كوب","صحن","شوكة","طنجرة","مقلاة","غلاية","صينية","منديل",
"ممسحة","دلو","مكنسة","حبل","شرفة","سقف","جدار","نافذة","باب"
]
},
fr: {
classic: [
"ancre","avion","bateau","bougie","boussole","cactus","canard","carotte","chapeau","château",
"cheval","citron","clé","coquillage","crayon","cuillère","dauphin","désert","diamant","drapeau",
"échelle","éléphant","étoile","fenêtre","fleur","forêt","fourchette","fromage","gant","guitare",
"hérisson","horloge","île","jardin","laitue","lampe","lune","maison","marteau","montagne",
"nuage","oiseau","orange","pain","parapluie","pinceau","plage","plume","poisson","pomme",
"pont","porte","potiron","poussin","pyramide","raisin","renard","rivière","rocher","roue",
"sable","savon","serpent","soleil","souris","table","tasse","tigre","tomate","tortue",
"train","tulipe","vache","verre","village","voiture","voyage","abeille","aiguille","arbre",
"assiette","bague","balai","ballon","banane","barque","bassin","bêche","biberon","bicyclette",
"boîte","botte","bouchon","brique","brosse","cabane","cadeau","café","camion","canapé",
"carte","ceinture","cerise","chaise","champignon","chandelle","chanson","chaussette","chemise","cheminée",
"chèvre","chien","ciel","ciseaux","cloche","cochon","colline","coq","coquille","corde",
"corne","coton","couteau","cravate","croissant","cygne","dé","doigt","écharpe","éclair",
"école","écureuil","église","épée","escalier","feuille","flamme","flûte","fontaine","fraise",
"framboise","fusée","gare","gâteau","gazon","glace","gomme","goutte","graine","grenouille",
"grille","harpe","herbe","hiver","huile","image","jupe","laine","lettre","lit",
"livre","loup","machine","main","maïs","marché","miel","miroir","moulin","mur",
"musique","neige","nid","noix","oie","olive","or","oreille","ours","paille",
"palais","panier","papier","pêche","peinture","pelle","pendule","perle","pierre","pin",
"pince","pistolet","pluie","poire","poivre","pompe","poule","poupée","prix","radis",
"radeau","règle","reine","renne","requin","rideau","riz","robot","roche","rose",
"ruban","sac","safran","salade","sel","singe","soir","soldat","sourcil","sucre",
"thé","timbre","tombe","tonneau","torche","tour","trottoir","vallée","vapeur","vent",
"veste","viande","ville","visage","voile","voix","wagon","yaourt","zèbre"
]
},
es: {
classic: [
"aguja","abeja","agua","águila","ajedrez","alambre","algodón","altavoz","anillo","araña",
"árbol","arco","arena","armario","arroz","ascensor","asiento","avión","azúcar","ballena",
"banco","bandera","barco","barro","bastón","basura","bebé","bicicleta","blusa","bola",
"bolsa","bomba","bota","botella","brazo","buho","burro","caballo","cabeza","cabra",
"cactus","caja","calcetín","calle","cama","camisa","camión","campana","canasta","cangrejo",
"cara","carbón","carpeta","carta","casa","castillo","cebolla","ceja","cereza","cerdo",
"cesta","chaqueta","chimenea","cinta","cinturón","círculo","ciudad","cocina","codo","collar",
"cometa","conejo","corazón","corbata","corona","cuchara","cuchillo","cuerda","cuerpo","cueva",
"cuna","dedo","delfín","diente","disco","dragón","ducha","elefante","embudo","escalera",
"escoba","escuela","espada","espejo","estrella","estufa","falda","faro","fiesta","firma",
"flauta","flor","foco","fresa","fuego","fuente","galleta","gallo","gato","girasol",
"globo","goma","gota","guitarra","gusano","helado","hielo","hierba","hoja","hongo",
"hueso","huevo","iglesia","imán","isla","jabón","jamón","jardín","jarra","jaula",
"jinete","joya","juego","jugo","lago","lámpara","lana","lápiz","leche","lechuga",
"leña","lengua","león","libro","limón","luna","llave","lluvia","madera","maíz",
"maleta","mano","manzana","mapa","mar","máscara","médico","mesa","miel","molino",
"moneda","mono","montaña","mosca","mundo","muro","música","nariz","naranja","nave",
"nido","nieve","nube","nuez","oído","ojo","ola","olla","oreja","oro",
"oso","oveja","paja","pájaro","palacio","palma","pan","pantalla","pañuelo","papel",
"paraguas","pared","pelo","pelota","pera","perro","pescado","piedra","piel","pierna",
"pimiento","pintura","piña","pipa","pirata","piso","planta","plato","playa","pluma",
"pollo","puente","puerta","puerto","pulpo","queso","radio","rama","rana","ratón",
"rayo","reloj","remo","rey","río","roca","rodilla","rosa","rueda","sal",
"sandía","sangre","silla","sol","sombra","sombrero","sopa","sueño","taza","techo",
"tela","teléfono","tijera","tigre","tinta","tomate","torre","tortuga","tren","trigo",
"trueno","uva","vaca","valla","vela","ventana","verdura","vestido","viento","vino",
"violín","volcán","zapato","zanahoria","zorro","zumo"
]
}
};

function wcShuffle(a){ for(let i=a.length-1;i>0;i--){ const j=Math.floor(Math.random()*(i+1)); [a[i],a[j]]=[a[j],a[i]]; } return a; }

// Merge the chosen packs for a language, dedupe case-insensitively, shuffle, take 25.
function wordSetFor(lang, packId, custom){
  const packs = PACKS[lang] || PACKS.en;
  if(packId==="custom" && custom && custom.length>=25) return wcShuffle(custom.slice()).slice(0,25);
  const ids = packId==="all" ? Object.keys(packs) : [packs[packId] ? packId : "classic"];
  const seen = new Set(), out = [];
  for(const id of ids){
    for(const w of packs[id]){
      const k = w.toLowerCase();
      if(!seen.has(k)){ seen.add(k); out.push(w); }
    }
  }
  return wcShuffle(out).slice(0, 25);
}
