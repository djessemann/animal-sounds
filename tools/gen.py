import base64,json,html,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
G=json.load(open(f'{R}/src/sound-settings.json'))
order=['dog','cat','cow','pig','sheep','rooster','duck','frog','owl','cardinal','bluejay','chickadee','robin','crow','dove','loon','turkey','horse','bear','elephant','cricket','bee','whale','dolphin']
# Ring color per animal. Each photo's pastel background is a tint of its ring color (see build_images.py),
# so the color belongs to the animal, not to its position in the grid.
P,B,G_,V,O,T='#FF9EB5','#7CC8F2','#8FDDB0','#C6A6F5','#FFB880','#6FD3D0'
RING={'dog':P,'cat':B,'cow':G_,'pig':V,'sheep':O,'rooster':T,'duck':P,'frog':B,'owl':G_,'cardinal':V,'bluejay':O,'chickadee':T,
      'robin':P,'crow':B,'dove':G_,'loon':V,'turkey':O,'horse':T,'bear':B,'bee':G_,'elephant':V,'whale':O,'dolphin':T,'cricket':P}
items=[]
for i,k in enumerate(order):
    img=base64.b64encode(open(f'{R}/assets/images/{k}.webp','rb').read()).decode()
    snd=base64.b64encode(open(f'{R}/assets/audio/{k}.mp3','rb').read()).decode()
    items.append({'k':k,'i':img,'s':snd,'g':G[k]['gain'],'o':G[k]['off'],'c':RING[k]})
credits_snd=[
 ("Dog, rooster","ESC-50 dataset (K. J. Piczak), Freesound clips 191687, 154957","CC BY 3.0"),
 ("Cat, cow, pig, sheep, frog","ESC-50 dataset (K. J. Piczak), Freesound clips 214759, 16568, 253084, 119161, 15689","CC BY-NC 3.0"),
 ("Duck","Patrik Åberg, xeno-canto XC196991","CC BY-NC-SA 4.0"),
 ("Owl","Jarrod Swackhamer, xeno-canto XC520429","CC BY-NC-SA 4.0"),
 ("Cardinal","Martin St-Michel, xeno-canto XC179316","CC BY-NC-SA 4.0"),
 ("Blue jay","Ryan O'Donnell, xeno-canto XC116374","CC BY-NC-SA 3.0"),
 ("Chickadee","Peter Boesman, xeno-canto XC323050","CC BY-NC-ND 4.0"),
 ("Robin","Brian Hendrix, xeno-canto XC464766","CC BY-NC-SA 4.0"),
 ("Crow","Nathan Pieplow, xeno-canto XC114554","CC BY-NC-SA 3.0"),
 ("Mourning dove","Paul Marvin, xeno-canto XC153652","CC BY-NC-SA 3.0"),
 ("Loon","Bruce Lagerquist, xeno-canto XC436665","CC BY-NC-SA 4.0"),
 ("Turkey","Phil Brown, xeno-canto XC433074","CC BY-NC-SA 4.0"),
 ("Horse","craigsmith, Freesound 437110 (Perfect Horse Whinny)","CC0"),
 ("Cricket","CGEffex, Freesound 102576 (Close persp. cricket chirping)","CC BY 3.0"),
 ("Bear","Shizhao, Wikimedia Commons: Bear growl.ogg","CC BY 3.0"),
 ("Bee","Mysid, Wikimedia Commons: Bombus buzz.ogg","Public domain"),
 ("Elephant","தகவலுழவன், Wikimedia Commons: Elephant voice - trumpeting.ogg","CC0"),
 ("Humpback whale","Spyrogumas, Wikimedia Commons","Public domain"),
 ("Dolphin","NOAA Fisheries, striped dolphin recording (filtered)","Public domain"),
]
credits_img=[
 ("Dog","Djmirko, Commons: YellowLabradorLooking_new.jpg","CC BY-SA 3.0"),
 ("Cat","Alvesgaspar, Commons: Cat_November_2010-1a.jpg","CC BY-SA 3.0"),
 ("Cow","Keith Weller/USDA, Commons: Cow_female_black_white.jpg","Public domain"),
 ("Pig","kallerna, Commons: Pig_farm_Vampula_1.jpg","CC BY-SA 4.0"),
 ("Sheep","Keith Weller/USDA, Commons: Flock_of_sheep.jpg","Public domain"),
 ("Rooster","Francesco Veronesi, Commons: Red_Junglefowl_-_Thailand.jpg","CC BY-SA 2.0"),
 ("Duck","Richard Bartz, Commons: Anas_platyrhynchos_male_female_quadrat.jpg","CC BY-SA 2.5"),
 ("Frog","Charlie Jackson, Commons: Red-eyed_Leaf_Frog_(49661076226).jpg","CC BY 2.0"),
 ("Owl","Greg Hume, Commons: Bubo_virginianus_06.jpg","CC BY-SA 3.0"),
 ("Cardinal","USFWS, Commons: Cardinal.jpg","Public domain"),
 ("Blue jay","Mdf, Commons: Cyanocitta-cristata-004.jpg","CC BY-SA 3.0"),
 ("Chickadee","Mdf, Commons: Poecile-atricapilla-001.jpg","CC BY-SA 3.0"),
 ("Robin","Commons: Turdus-migratorius-002.jpg","CC BY-SA 3.0"),
 ("Crow","Commons: Corvus-brachyrhynchos-001.jpg","CC BY-SA 3.0"),
 ("Mourning dove","naturespicsonline.com, Commons: Mourning_Dove_2006.jpg","CC BY-SA 2.5"),
 ("Loon","John Picken, Commons: Gavia_immer_-Minocqua,_Wisconsin,_USA_-swimming-8.jpg","CC BY 2.0"),
 ("Turkey","Riki7, Commons: Gall-dindi.jpg","Public domain"),
 ("Horse","Dori, Commons: Horse_headshot_4397.jpg","CC BY-SA 3.0 US"),
 ("Cricket (great green bush-cricket)","Олег Кудров (Oleg Kudrov), iNaturalist photo 151154153","CC BY 4.0"),
 ("Bear","Yathin S Krishnappa, Commons: 2010-kodiak-bear-1.jpg","CC BY-SA 3.0"),
 ("Bee","Ivar Leidus, Commons: Bombus_lapidarius_-_Melilotus_officinalis_-_Tallinn.jpg","CC BY-SA 4.0"),
 ("Elephant","Yathin S Krishnappa, Commons: Elephas_maximus_(Bandipur).jpg","CC BY-SA 3.0"),
 ("Dolphin","Wanax01, Commons: Stenella_coeruleoalba_Ligurian_Sea_02_-_brighter.jpg (cutout via Pelagica)","CC BY-SA 4.0"),
 ("Whale","Unknown author, Commons: Humpback_Whale_underwater_shot.jpg (cutout via Pelagica)","Public domain"),
]
def rows(lst): return ''.join(f'<li><b>{html.escape(a)}</b> — {html.escape(b)} · {html.escape(c)}</li>' for a,b,c in lst)
credits=f'<h2>Sounds</h2><ul>{rows(credits_snd)}</ul><h2>Photos</h2><ul>{rows(credits_img)}</ul><p>Sound clips trimmed and faded (except the ND-licensed one). Photos cropped and cut out from their backgrounds. Title font: Space Mono (SIL Open Font License). License texts: creativecommons.org/licenses</p>'
tiles=''.join(f'<button class="t" data-i="{n}" style="--c:{it["c"]}" aria-label="{it["k"]}"><img src="data:image/webp;base64,{it["i"]}" alt="" draggable="false"></button>' for n,it in enumerate(items))
data=json.dumps([[it['s'],it['g'],it['o']] for it in items])
NAMES={'bluejay':'blue jay','dove':'mourning dove','bee':'bumblebee','whale':'humpback whale'}
names=json.dumps([NAMES.get(k,k) for k in order],ensure_ascii=False)
tpl=open(f'{R}/src/template.html').read()
out=tpl.replace('%%TILES%%',tiles).replace('%%DATA%%',data).replace('%%CREDITS%%',credits).replace('%%NAMES%%',names)
open(f'{R}/index.html','w').write(out)
print(len(out)//1024,'KB')
