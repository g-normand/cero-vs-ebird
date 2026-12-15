from openpyxl import load_workbook
from bs4 import BeautifulSoup
import requests
from datetime import datetime

CERO = {'x': 'confirmed', 'nb': 'non breeding', 'in': 'introduced', 'ex':'extinct', 'e': 'endemic',  'ex/v': 'extinct/vagrant',
'x/nb': 'confirmed + non breeding', 'v': 'vagrant', 'un': 'unconfirmed', 'un(i)' : 'introduced not breeding'}
simple = False

scientific_names = {}
scientific_names['Brown Skua'] = 'Stercorarius antarcticus'
scientific_names['Scarlet-fronted Parakeet'] = 'Psittacara wagleri'
scientific_names['Hooded Warbler'] = 'Setophaga citrina'
scientific_names['White-booted Racket-tail'] = 'Ocreatus underwoodii'
scientific_names['Peruvian Racket-tail'] = 'Ocreatus peruanus'
scientific_names['Mallard'] = ''
scientific_names['Red Junglefowl'] = ''

ebird_link = {}
ebird_link['Puna Snipe'] = 'https://ebird.org/species/punsni1'
ebird_link['Blue Noddy'] = 'https://ebird.org/species/bugnod'
ebird_link['Ashy Storm Petrel'] = 'https://ebird.org/species/asspet'
ebird_link['Southern Fulmar'] = 'https://ebird.org/species/souful1'
ebird_link['Mottled Petrel'] = 'https://ebird.org/species/motpet'
ebird_link['Green-tailed Goldenthroat'] = 'https://ebird.org/species/grtgol1'
ebird_link['Rufous-crested Coquette'] = 'https://ebird.org/species/ruccoq1'
ebird_link['Blue-tufted Starthroat'] = 'https://ebird.org/species/bltsta2'
ebird_link['Sapphire-spangled Emerald'] = 'https://ebird.org/species/saseme1'
ebird_link['Rufous-thighed Kite'] = 'https://ebird.org/species/rutkit1'
ebird_link['Tui Parakeet'] = 'https://ebird.org/species/tuipar1'
ebird_link['Rusty-faced Parrot'] = 'https://ebird.org/species/rufpar2'
ebird_link['Bay Hornero'] = 'https://ebird.org/species/pabhor2'
ebird_link['Tree Swallow'] = 'https://ebird.org/species/treswa'
ebird_link['Southern Yellowthroat'] = 'https://ebird.org/species/masyel5'
ebird_link['Cinereous Finch'] = 'https://ebird.org/species/ciwfin1'
ebird_link['Stripe-backed Bittern'] = 'https://ebird.org/species/stbbit1'
ebird_link['Brown-crested Flycatcher'] = 'https://ebird.org/species/bncfly'
ebird_link['Booted Racket-tail'] = ''
ebird_link['Wattled Curassow'] = 'https://ebird.org/species/watcur1'
ebird_link['Pavonine Cuckoo'] = 'https://ebird.org/species/pavcuc1'
ebird_link['Piping Plover'] = 'https://ebird.org/species/pipplo'
ebird_link['Black-browed Albatross'] = 'https://ebird.org/species/bkbalb'
ebird_link['Ashy Storm Petrel'] = 'https://ebird.org/species/asspet'
ebird_link['Southern Giant Petrel'] = 'https://ebird.org/species/angpet1'
ebird_link['Northern Giant Petrel'] = 'https://ebird.org/species/norgip1'
ebird_link['Juan Fernandez Petrel'] = 'https://ebird.org/species/jufpet'
ebird_link['Stripe-backed Bittern'] = 'https://ebird.org/species/stbbit1'
ebird_link['Spot-tailed Nightjar'] = 'https://ebird.org/species/sptnig1'
ebird_link['Nacunda Nighthawk'] = 'https://ebird.org/species/nacnig1'
ebird_link['Green-tailed Goldenthroat'] = 'https://ebird.org/species/grtgol1'
ebird_link['Turquoise-throated Puffleg'] = 'https://ebird.org/species/tutpuf1'
ebird_link['Rufous-crested Coquette'] = 'https://ebird.org/species/ruccoq1'
ebird_link['Sapphire-spangled Emerald'] = 'https://ebird.org/species/saseme1'
ebird_link['White-chinned Sapphire'] = 'https://ebird.org/species/whcsap1'
ebird_link['Splendid Woodpecker'] = 'https://ebird.org/species/crbwoo4'
ebird_link['Tui Parakeet'] = 'https://ebird.org/species/tuipar1'
ebird_link['Rusty-faced Parrot'] = 'https://ebird.org/species/rufpar2'
ebird_link['Pompadour Cotinga'] = 'https://ebird.org/species/pomcot1'
ebird_link['Brown-crested Flycatcher'] = 'https://ebird.org/species/bncfly'
ebird_link["Jelski's Black Tyrant"] = 'https://ebird.org/species/andtyr3'
ebird_link['Bar-bellied Woodcreeper'] = 'https://ebird.org/species/babwoo1'
ebird_link['Curve-billed Scythebill'] = 'https://ebird.org/species/cubscy1'
ebird_link['Bay Hornero'] = 'https://ebird.org/species/pabhor2'
ebird_link['Pale-legged Hornero'] = 'https://ebird.org/species/palhor3'
ebird_link['Western Warbling Vireo?'] = 'https://ebird.org/species/eawvir1'
ebird_link['Tree Swallow'] = 'https://ebird.org/species/treswa'
ebird_link['Grasshopper Sparrow'] = 'https://ebird.org/species/graspa'
ebird_link['Ovenbird'] = 'https://ebird.org/species/ovenbi1'
ebird_link['Southern Yellowthroat'] = 'https://ebird.org/species/masyel5'
ebird_link['Cinereous Finch'] = 'https://ebird.org/species/ciwfin1'
ebird_link['Western Hemispingus'] = 'https://ebird.org/species/bkehem3'
ebird_link['Piura Hemispingus'] = 'https://ebird.org/species/bkehem1'


def verify_cero_comments(english_name):

    if english_name in  ['Maranon Pigeon', 'Sharp-tailed Sandpiper', 'Red-tailed Tropicbird']:
        return 'no confiable sin documentación'
    if english_name in ['Black Turnstone', 'Black-footed Albatross', "Gould's Petrel", 'Cape Gannet', 'Cedar Waxwing', 'Red-billed Ground Cuckoo']:
        return 'es el mismo único registro que justifica tener esta especie en la lista de Ecuador'
    if english_name in ['Brownish Elaenia', 'Piura Chat-Tyrant']:
        return 'este registro irá en el reporte 8'
    if english_name == 'Mississippi Kite':
        return 'Primer registro en 2026!'
    if english_name in ['American Black Swift', 'Roseate Tern', 'Black-collared Swallow', 'White-tailed Tropicbird', 'Eastern Olivaceous Flatbill',
                        'White-eyed Vireo', 'Yellow-throated Warbler', 'Pearly-breasted Conebill', 'Yellow-rumped Warbler']:
        return 'Nuevo en 2026'
    if english_name == 'Chilean Skua':
        return "este registro está publicado en el reporte 3. No cambia el estatus 'un' porque no tiene documentación"
    
    if english_name in ['Eastern Meadowlark', 'White-headed Marsh Tyrant']:
            return 'ya le escribí al observador para que envíe su registro para el reporte 8'
    if english_name == 'Kermadec Petrel':
        return 'excelente registro. No tengo idea cómo contactar al observador para incluirlo en el reporte 8'
    
    if english_name == 'Flesh-footed Shearwater':
        return 'registro no aceptado por CERO por falta de información para excluir otras posibles especies'
    if english_name == 'Grey Seedeater':
        return 'hay otro registro de Dusan que está en revisión para el reporte 8; contactaré al observador para que permita incluir también este'
    if english_name == 'South Polar Skua':
        return 'la única foto es demasiado pobre para confirmar; el registro de todos modos está en evaluación para el próximo reporte: https://ebird.org/checklist/S145221574'
    if english_name == 'Blue-billed White Tern':
        return 'hay otros registros de las mismas fechas que tienen fotos; he contactado a los observadores para que envíen sus registros a CERO para incluir en el reporte 8'
    return ''


def extract_cero_data():
    wb = load_workbook("data/ecuador_lista-solo-master-final_2026_v1-1.xlsx")
    ws = wb.active  # or wb["Sheet1"]
    cero_data = {}
    cero_unconfirmed = {}
    cero_introduced = {}
    nb_row = 0
    for row in ws.iter_rows(min_row=2):
        nb_row += 1
        english_name = row[2].value   # Column C (English Name AviList)
        scientific_name = row[3].value # Column D
        value = row[4].value # Column E
    
        if english_name is not None:
            if simple:
                cero_data[english_name] = dict(value=CERO[value], nb_row=nb_row)
            else:
                cero_data[english_name] = dict(
                  english_name=english_name,
                  scientific_name=scientific_name,
                  url='',
                  value=CERO[value],checklist='',
                  nb_row=nb_row)
    
            if value == 'un':
                value = verify_cero_comments(english_name)
                cero_unconfirmed[english_name] = dict(value=value, 
                  scientific_name=scientific_name, nb_row=nb_row, english_name=english_name)
            if value == 'in':
                value = verify_cero_comments(english_name)
                cero_introduced[english_name] = dict(value=value, 
                  scientific_name=scientific_name, nb_row=nb_row, english_name=english_name)
    return cero_data, cero_unconfirmed, cero_introduced

def replace_with_cero_names(html):

    html = html.replace('Gray', 'Grey')
    html = html.replace('gray', 'grey')
    html = html.replace('ñ', 'n')
    html = html.replace('-Owl', ' Owl')
    html = html.replace('Whistling-Duck', 'Whistling Duck')
    html = html.replace('Golden-Plover', 'Golden Plover')
    html = html.replace('Water-Tyrant', 'Water Tyrant')
    html = html.replace('Pygmy-Tyrant', 'Pygmy Tyrant')
    html = html.replace('Bush-Tyrant', 'Bush Tyrant')
    html = html.replace('Bristle-Tyrant', 'Bristle Tyrant')
    html = html.replace('Black-Tyrant', 'Black Tyrant')
    html = html.replace('Ground-Tyrant', 'Ground Tyrant')
    html = html.replace('Scrub-Tyrant', 'Scrub Tyrant')
    html = html.replace('Scrub-Flycatcher', 'Scrub Flycatcher')
    html = html.replace('Beardless-Tyrannulet', 'Beardless Tyrannulet')
    html = html.replace('Storm-Petrel', 'Storm Petrel')
    html = html.replace('Diving-Petrel', 'Diving Petrel')
    html = html.replace('Ground-Cuckoo', 'Ground Cuckoo')
    html = html.replace('Tree-Finch', 'Tree Finch')
    html = html.replace('Seed-Finch', 'Seed Finch')
    html = html.replace('Ground-Finch', 'Ground Finch')
    html = html.replace('Cactus-Finch', 'Cactus Finch')
    html = html.replace('Yellow-Finch', 'Yellow Finch')
    html = html.replace('Barred-Woodcreeper', 'Barred Woodcreeper')
    html = html.replace('Wood-', 'Wood ')
    html = html.replace('Striolated-Puffbird', 'Striolated Puffbird')
    html = html.replace('Plain-Xenops', 'Plain Xenops')
    html = html.replace('Warbling-Antbird', 'Warbling Antbird')
    html = html.replace('Slaty-Antshrike', 'Slaty Antshrike')
    html = html.replace('Streaked-Antwren', 'Streaked Antwren')
    html = html.replace('Tiger-Heron', 'Tiger Heron')
    html = html.replace('Mountain-Toucan', 'Mountain Toucan')
    html = html.replace('Emerald-Toucan', 'Emerald Toucan')
    html = html.replace('Forest-Falcon', 'Forest Falcon')

    #Name changes
    html = html.replace('Rock Pigeon', 'Rock Dove')
    html = html.replace('Amazonian Violaceous Trogon', 'Amazonian Trogon')
    html = html.replace('Gartered Violaceous Trogon', 'Gartered Trogon')
    html = html.replace('Cliff Swallow', 'American Cliff Swallow')
    html = html.replace('White Ibis', 'American White Ibis')
    html = html.replace('Andean Duck', 'Ruddy Duck')
    html = html.replace('South American Leaftosser', 'Dusky Leaftosser')
    html = html.replace('Cinnamon Manakin-Tyrant', 'Cinnamon Neopipo')
    html = html.replace('Scrub Nightjar', "Anthony's Nightjar")
    html = html.replace('Common Pauraque', 'Pauraque')
    html = html.replace('Dusky-cheeked Foliage-gleaner', 'Bamboo Foliage-gleaner')
    html = html.replace('Black-tailed Flycatcher', 'Black-tailed Myiobius')
    html = html.replace('Whiskered Flycatcher', 'Whiskered Myiobius')
    html = html.replace('Sulphur-rumped Flycatcher', 'Sulphur-rumped Myiobius')
    html = html.replace('Tawny-breasted Flycatcher', 'Tawny-breasted Myiobius')
    html = html.replace('Mangrove Yellow Warbler', 'Mangrove Warbler')
    html = html.replace('Ecuadorian Tapaculo', 'El Oro Tapaculo')
    html = html.replace('Little Sunangel', 'Flame-throated Sunangel')
    html = html.replace('Blue-tailed Trogon', 'Choco Trogon')
    html = html.replace('Deep-blue Flowerpiercer', 'Golden-eyed Flowerpiercer')
    html = html.replace("Zimmer's Antbird", 'Northern Chestnut-tailed Antbird')
    html = html.replace('Leymebamba Antpitta', 'Rufous-breasted Antpitta')
    html = html.replace('Galapagos Rail', 'Galapagos Crake')
    html = html.replace('Western Cattle-Egret', 'Western Cattle Egret')
    html = html.replace('Tumbes Chat-Tyrant', 'Tumbes Tyrant')
    html = html.replace('Silvery Tanager', 'Silver-backed Tanager')
    html = html.replace('Green-throated Tanager', 'Straw-backed Tanager')
    html = html.replace('Common Squirrel-Cuckoo', 'Common Squirrel Cuckoo')
    html = html.replace('Peruvian Pigeon', 'Maranon Pigeon')
    html = html.replace("Sharpe's Wren", 'Sepia-brown Wren')
    html = html.replace('Black-necked Red-Cotinga', 'Black-necked Red Cotinga')
    html = html.replace('Blue-throated Piping-Guan', 'Blue-throated Piping Guan')
    html = html.replace('Slate-crowned Antpitta', 'Slaty-crowned Antpitta')
    html = html.replace('Short-billed Chlorospingus', 'Yellow-whiskered Chlorospingus')
    html = html.replace('Black-bellied Plover', 'Grey Plover')
    html = html.replace('Brown Booby', 'Cocos Booby')
    html = html.replace('Red-crowned Ant-Tanager', 'Red-crowned Ant Tanager')
    html = html.replace('Peruvian Screech Owl', 'West Peruvian Screech Owl')
    html = html.replace('Fulvous-dotted Treerunner', 'Star-chested Treerunner')
    html = html.replace("Parkinson's Petrel", 'Black Petrel')
    html = html.replace('Plain-capped Ground Tyrant', 'Paramo Ground Tyrant')
    html = html.replace('Tit-like Dacnis', 'Streaked Dacnis')
    html = html.replace('Scaly-breasted Wren', 'Southern Nightingale-Wren')
    html = html.replace('Orange-crowned Manakin', 'Orange-crested Manakin')
    html = html.replace('Northern Giant-Hummingbird', 'Northern Giant Hummingbird')
    html = html.replace('Red-crested Finch', 'Red Pileated Finch')
    html = html.replace('Lemon-bellied Tufted-Flycatcher', 'Lemon-bellied Tufted Flycatcher')
    html = html.replace('Northern Yellow Warbler', 'American Yellow Warbler')
    html = html.replace('Solitary Black Cacique', 'Solitary Cacique')
    html = html.replace('Peruvian Pygmy Owl', 'Pacific Pygmy Owl')
    html = html.replace('Bank Swallow', 'Sand Martin')
    html = html.replace('Slate-colored Coot', 'Andean Coot')
    html = html.replace('Black Swift', 'American Black Swift')
    html = html.replace('Grey-hooded Gull', 'Grey-headed Gull')
    html = html.replace('Wedge-tailed Grass-Finch', 'Wedge-tailed Grass Finch')
    html = html.replace('Long-billed Gnatwren', 'Trilling Gnatwren')
    html = html.replace('Blue-billed White-Tern', 'Blue-billed White Tern')
    html = html.replace('Golden-bellied Euphonia', 'White-lored Euphonia')
    html = html.replace('Chestnut-bellied Chat-Tyrant', 'Slaty-backed Chat-Tyrant')
    html = html.replace('Northern Slaty Brushfinch', 'Slaty Brushfinch')
    html = html.replace('Espanola Ground Finch', 'Espanola Cactus Finch')
    html = html.replace('White-necked Parakeet', 'White-breasted Parakeet')
    return html
    
    

def verify_ebird_comments(english_name, value):

    if english_name in  ['Brown Skua']:
        return 'Nuevo para Ecuador'
    if english_name in ['White-booted Racket-tail', 'Peruvian Racket-tail']:
        return '1 especie en CERO (Booted Racket-tail)'
    if english_name in ['Hooded Warbler']:
        return 'Rechazado por el CERO'
    if english_name == 'Scarlet-fronted Parakeet':
        return 'Escapado?'
    if english_name == 'White-winged Parakeet':
        return 'hay datos no naturalizados (a averiguar)'
    return value


def extract_ebird_observations():
    ebird_data = {}
    ebird_checklists = {}
    with open('data/Bird_List_EC.html', encoding='utf-8') as f:
        html = f.read()

    html = replace_with_cero_names(html)
    soup = BeautifulSoup(html, 'html.parser')
    nb_row = 0

    for li in soup.find_all('li', class_='BirdList-list-list-item'):
        nb_row += 1
        time_tag = li.find('time')
        is_sensitive = li.find('button', class_='Sensitive-badge') is not None
        if (time_tag and time_tag.has_attr('datetime')) or is_sensitive:
            ebird_id = li.get('id')
            english_name = li.find('span', class_='Species-common').get_text(strip=True)
            checklist = ''
            if 'sp.' in english_name or '/' in english_name or '(hybrid)' in english_name or 'undescribed' in english_name:
                continue
            is_exotic = li.find('svg', class_='Icon--exoticEscapee') is not None
            if is_exotic:
                continue
            is_provisional = li.find('svg', class_='Icon--exoticProvisional') is not None
            is_naturalized = li.find('svg', class_='Icon--exoticNaturalized') is not None
           
            if is_provisional:
                value = f'dato ebird (PROVISIONAL)'
            elif is_naturalized:
                value = f'dato ebird (NATURALIZED)'
            elif time_tag:
                checklist = li.find('div', class_='Obs-date').find('a').get('href')
                ebird_checklists[english_name] = checklist
                value = f'dato en ebird ({datetime.strptime(time_tag["datetime"], "%Y-%m-%d %H:%M")})'
            else:
                value = 'dato en ebird'

            value = verify_ebird_comments(english_name, value)
            if simple:
                ebird_data[english_name] = dict(value=value, nb_row=nb_row)
            else:
                ebird_data[english_name] = dict(english_name=english_name,
                				url=f'https://ebird.org/species/{ebird_id}',
                				value=value,
                				checklist=checklist,
                				nb_row=nb_row)

    if len(ebird_data) == 0:
        raise ValueError("ebird_data can't be null")
    return ebird_data, ebird_checklists

ebird_data, ebird_checklists = extract_ebird_observations()
cero_data, cero_unconfirmed, cero_introduced = extract_cero_data()

only_in_ebird = {k: ebird_data[k] for k in ebird_data.keys() - cero_data.keys()}
only_in_cero = {k: cero_data[k] for k in cero_data.keys() - ebird_data.keys()}


def print_data(source, data):
    print(f"{source},{data['scientific_name']},{data['english_name']},{data['url']},{data['value']},{data['checklist']}")



print(f'ONLY IN EBIRD ({len(only_in_ebird)})')
for english_name, value in sorted(only_in_ebird.items(), key=lambda item: item[1]['nb_row']):
    if simple:
        print(english_name, ' : ', ebird_data[english_name])
    else:
        ebird_data[english_name]['scientific_name'] = scientific_names[english_name]
        print_data('ebird', ebird_data[english_name])

print('')
print(f'ONLY IN CERO ({len(only_in_cero)})')
for english_name, value in sorted(only_in_cero.items(), key=lambda item: item[1]['nb_row']):
    if simple:
        print(english_name, ':', value)
    else:
        cero_data[english_name]['url'] = ebird_link[english_name]
        print_data('cero', cero_data[english_name])

print('')
print(f'___ INTRODUCED IN THE CERO LIST__({len(cero_introduced)})')
for english_name, species in sorted(cero_introduced.items(),
                                            key=lambda item: item[1]['nb_row']):
    if simple:
        print(english_name, ' : ', ebird_data[english_name])
    else:
        if english_name in ebird_data:
           species['url'] = ebird_data[english_name]['url']
           species['checklist'] = ebird_data[english_name]['checklist']
           species['value'] = ebird_data[english_name]['value']
        else:
           species['url'] = ebird_link[english_name]
           species['checklist'] = ''
        print_data('introduced', species)

print('')
print(f'___UNCONFIRMED IN THE CERO LIST__ ({len(cero_unconfirmed)})')
for english_name, species in sorted(cero_unconfirmed.items(),
                                   key=lambda item: item[1]['nb_row']):
    if simple:
        print(english_name, ' ; ', ebird_data[english_name] if english_name in ebird_data else 'NO DATA',' ; ', ebird_checklists[english_name] if english_name in ebird_checklists else 'NO DATA')
    else:
        if english_name in ebird_data:
           species['url'] = ebird_data[english_name]['url']
           species['checklist'] = ebird_data[english_name]['checklist']
        else:
           species['url'] = ebird_link[english_name]
           species['checklist'] = ''
        print_data('unconfirmed', species)
