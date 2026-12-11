import random
import json
from pathlib import Path
p=Path(__file__).parent
# 35 useful starter terms per language; second half turns them into contextual phrase lessons.
base={
'en':('Inglês','🇬🇧','en-US',['hello|olá','goodbye|adeus','please|por favor','thank you|obrigado','yes|sim','no|não','friend|amigo','family|família','mother|mãe','father|pai','brother|irmão','sister|irmã','today|hoje','tomorrow|amanhã','yesterday|ontem','morning|manhã','night|noite','water|água','bread|pão','rice|arroz','apple|maçã','food|comida','shop|loja','street|rua','left|esquerda','right|direita','airport|aeroporto','ticket|bilhete','hotel|hotel','help|ajuda','study|estudar','work|trabalhar','book|livro','music|música','happy|feliz']),
'fr':('Francês','🇫🇷','fr-FR',['bonjour|olá / bom dia','au revoir|adeus','s\'il vous plaît|por favor','merci|obrigado','oui|sim','non|não','ami|amigo','famille|família','mère|mãe','père|pai','frère|irmão','sœur|irmã','aujourd\'hui|hoje','demain|amanhã','hier|ontem','matin|manhã','nuit|noite','eau|água','pain|pão','riz|arroz','pomme|maçã','nourriture|comida','magasin|loja','rue|rua','gauche|esquerda','droite|direita','aéroport|aeroporto','billet|bilhete','hôtel|hotel','aide|ajuda','étudier|estudar','travailler|trabalhar','livre|livro','musique|música','heureux|feliz']),
'es':('Espanhol','🇪🇸','es-ES',['hola|olá','adiós|adeus','por favor|por favor','gracias|obrigado','sí|sim','no|não','amigo|amigo','familia|família','madre|mãe','padre|pai','hermano|irmão','hermana|irmã','hoy|hoje','mañana|amanhã','ayer|ontem','mañana (por la mañana)|manhã','noche|noite','agua|água','pan|pão','arroz|arroz','manzana|maçã','comida|comida','tienda|loja','calle|rua','izquierda|esquerda','derecha|direita','aeropuerto|aeroporto','billete|bilhete','hotel|hotel','ayuda|ajuda','estudiar|estudar','trabajar|trabalhar','libro|livro','música|música','feliz|feliz'])}
units={
'en':['Primeiros passos','Pessoas e apresentações','Rotina e tempo','Comida e compras','Lugares e direções','Viagens','Conversação','Trabalho e estudo','Opiniões e planos','Desafios avançados'],
'fr':['Les bases','Se présenter','La vie quotidienne','La nourriture','En ville','Les voyages','La conversation','Les études et le travail','Les idées et les projets','Défis avancés'],
'es':['Primeros pasos','Personas y presentaciones','Rutina y tiempo','Comida y compras','Lugares y direcciones','Viajes','Conversación','Trabajo y estudio','Opiniones y planes','Retos avanzados']}
# Carefully authored sentence frames for each language.
frames={
'en':('I need','Preciso de'), 'fr':('J’ai besoin de','Preciso de'), 'es':('Necesito','Preciso de')}
translations={'en':{'hello':'Hello, how are you?','goodbye':'Goodbye, see you tomorrow.','please':'Please, help me.','thank you':'Thank you very much.','yes':'Yes, I understand.','no':'No, I don’t know.','friend':'He is my friend.','family':'My family is here.','mother':'My mother is kind.','father':'My father works.','brother':'My brother is here.','sister':'My sister is happy.','today':'Today is a good day.','tomorrow':'See you tomorrow.','yesterday':'I studied yesterday.','morning':'Good morning!','night':'Good night.','water':'I drink water.','bread':'I want bread.','rice':'We eat rice.','apple':'The apple is red.','food':'The food is good.','shop':'The shop is open.','street':'The street is busy.','left':'Turn left.','right':'Turn right.','airport':'I am at the airport.','ticket':'I have a ticket.','hotel':'The hotel is nice.','help':'Can you help me?','study':'I study every day.','work':'I work here.','book':'This is my book.','music':'I like music.','happy':'I am happy.'},
'fr':{'hello':'Bonjour, comment ça va ?','goodbye':'Au revoir, à demain.','please':'Aidez-moi, s’il vous plaît.','thank you':'Merci beaucoup.','yes':'Oui, je comprends.','no':'Non, je ne sais pas.','friend':'C’est mon ami.','family':'Ma famille est ici.','mother':'Ma mère est gentille.','father':'Mon père travaille.','brother':'Mon frère est ici.','sister':'Ma sœur est heureuse.','today':'Aujourd’hui, c’est une belle journée.','tomorrow':'À demain.','yesterday':'J’ai étudié hier.','morning':'Bonjour !','night':'Bonne nuit.','water':'Je bois de l’eau.','bread':'Je veux du pain.','rice':'Nous mangeons du riz.','apple':'La pomme est rouge.','food':'La nourriture est bonne.','shop':'Le magasin est ouvert.','street':'La rue est animée.','left':'Tournez à gauche.','right':'Tournez à droite.','airport':'Je suis à l’aéroport.','ticket':'J’ai un billet.','hotel':'L’hôtel est agréable.','help':'Tu peux m’aider ?','study':'J’étudie chaque jour.','work':'Je travaille ici.','book':'C’est mon livre.','music':'J’aime la musique.','happy':'Je suis heureux.'},
'es':{'hello':'Hola, ¿cómo estás?','goodbye':'Adiós, hasta mañana.','please':'Ayúdame, por favor.','thank you':'Muchas gracias.','yes':'Sí, entiendo.','no':'No lo sé.','friend':'Él es mi amigo.','family':'Mi familia está aquí.','mother':'Mi madre es amable.','father':'Mi padre trabaja.','brother':'Mi hermano está aquí.','sister':'Mi hermana está feliz.','today':'Hoy es un buen día.','tomorrow':'Hasta mañana.','yesterday':'Estudié ayer.','morning':'¡Buenos días!','night':'Buenas noches.','water':'Bebo agua.','bread':'Quiero pan.','rice':'Comemos arroz.','apple':'La manzana es roja.','food':'La comida está buena.','shop':'La tienda está abierta.','street':'La calle está llena.','left':'Gira a la izquierda.','right':'Gira a la derecha.','airport':'Estoy en el aeropuerto.','ticket':'Tengo un billete.','hotel':'El hotel es agradable.','help':'¿Puedes ayudarme?','study':'Estudio todos los días.','work':'Trabajo aquí.','book':'Este es mi libro.','music':'Me gusta la música.','happy':'Estoy feliz.'}}
# distractor pool from PT meanings
allpt=[x.split('|')[1] for x in base['en'][3]]
obj={'languages':{},'lessons':[]}
for code,(name,flag,voice,items) in base.items():
    obj['languages'][code]={'name':name,'flag':flag,'voice':voice,'units':units[code]}
    pairs=[x.split('|') for x in items]
    for i,(term,meaning) in enumerate(pairs):
        for phase in range(2):
            idx=i+phase*35
            if phase==0:
                display=term; sentence=translations[code].get(term,term); prompt='O que significa esta palavra?'; typ='Vocabulário'
                correct=meaning
            else:
                verb,ptverb=frames[code]
                display=verb+term
                sentence=translations[code].get(term,term)
                prompt='Escolhe a tradução correta da instrução.';typ='Expressão e frase'
                correct=ptverb+meaning
            # Three answer options, generated from other Portuguese meanings; phrase distractors share the same frame.
            other=[pairs[(i+j+1)%len(pairs)][1] for j in range(1,4)]
            opts=[correct]+([ptverb+x for x in other[:2]] if phase else other[:2])
            rng=random.Random(idx+ord(code[0]));rng.shuffle(opts)
            obj['lessons'].append({'id':f'{code}-{idx+1:03d}','lang':code,'unit':idx//7+1,'term':display,'meaning':correct,'sentence':sentence,'prompt':prompt,'type':typ,'options':opts,'correct':opts.index(correct)})
assert len(obj['lessons'])==210
(p/'lessons.js').write_text('window.SKILLUP_DATA='+json.dumps(obj,ensure_ascii=False,separators=(',',':'))+';',encoding='utf-8')
