# cero-vs-ebird

Comparison between CERO records (https://ceroecuador.wordpress.com/lista-oficial/) and eBird records (https://ebird.org/region/EC/bird-list)

Inspired by <a href="https://github.com/Zoziologie">Zoziologie</a> web apps :)

# Installation

```
git clone git@github.com:g-normand/cero-vs-ebird.git
cd cero-vs-ebird
make pip
make diff_cero_and_ebird
npm install
npm run dev

sed -i 's/[api_key]//g' data/Bird_List_EC.html
```

EBIRD VS CERO:
```
1/ Get eBird list 
https://ebird.org/region/EC/bird-list
=> Save as data/Bird_List_EC.html

2/ Get data & change CSV
make diff_cero_and_ebird

3/ Run script
npm run processSpecies

4/ Modify body
gedit src/components/SpeciesCategory.vue 

5/ Deploy
make deploy
```
