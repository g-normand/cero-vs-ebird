<template>
<b-container fluid class="h-100 bg-light overflow-auto" id="specieslist">
  <b-row class="h-100">
    <b-col class="h-100 col-xs-12 md-9 col-lg-9 d-flex flex-column py-2">
       <b-card v-if="category.name">
        <b-card-body>
          <h3> {{ category.name }} ({{ category_list.length }})</h3>
          <b-table id="species_table"
            hover             
            responsive
            :fields="[
              { key: 'english_name', label: 'Especie', sortable: true },
              { key: 'scientific_name', label: 'Nombre cientifico', sortable: true },
              { key: 'notes', label: 'Nota', sortable: true },
              { key: 'ebird_checklist', label: 'Checklist', sortable: true },
            ]"
            :items="category_list"
            :per-page="perPage"
            :current-page="currentPage"
          >
            <template #cell(ebird_checklist)="sp">
              <b-link
                :href="sp.item.ebird_checklist" 
                target="_blank"
              >
                {{ sp.value }}
              </b-link>
           </template>
            <template #cell(english_name)="sp">
              <b-link
                :href="sp.item.species_code + '/EC'" 
                target="_blank"
              >
                {{ sp.value }}
              </b-link>
            </template>
            <template #cell(notes)="sp">
              <div v-html="sp.item.notes"></div>
            </template>
          </b-table>
           <b-pagination
              v-if="category_list.length > 50"
              v-model="currentPage"
              :total-rows="category_list.length"
              :per-page="perPage"
              align="center"
              class="my-2"
            />
        </b-card-body>
      </b-card>
      <b-card fluid class="h-100 bg-light" v-if="!category.name">
        <h3>CERO data vs eBird data</h3>
        La lista oficial de CERO se encuentra aquí : <a href="https://ceroecuador.wordpress.com/lista-oficial/">https://ceroecuador.wordpress.com/lista-oficial/</a>. <br />
        Este es el listado oficial de aves del Ecuador y comprende 1746 especies (1699 confirmadas, 47 no documentadas) hasta noviembre de 2026.<br />
        <br />
        El listado de eBird es <a href="https://ebird.org/region/EC/bird-list">https://ebird.org/region/EC/bird-list</a> (1713 especies para el 9 de diciembre 2026 : 1710 + 3 "provisional")<br />
        Por favor, seleccione una categoría.<br />
        <b>HISTORICO</b>
        <ul>
          <li>9 de diciembre 2026: Usando la lista oficial de CERO de 2026</li>
          <li>8 de noviembre 2026 : 1713 especies : Eastern Olivaceous Flatbill, Roseate Tern, Brown Skua, Yellow-throated Warbler y Mississippi Kite</li>
          <li>27 de octubre 2026 : Cambios taxonomicos en eBird => +2 especies (Beardless-Tyrannulet, Willet)</li>
          <li>3 de agosto 2026 : 1706 especies : White-tailed Tropicbird, Hooded Warbler, Brown Booby y Red-billed Ground-Cuckoo</li>
          <li>15 de abril 2026 : Primera version de la app con 1702 especies en eBird Ecuador y 1735 en CERO (1685 confirmadas, 50 no documentadas)</li>
        </ul>
        <b-button squared v-b-toggle.sidebar-categories class="categories-button" v-show="show_categories_button">Ver categorías</b-button>
      </b-card>
    </b-col>
  </b-row>
</b-container>
</template>
<script setup>
import { eventBus } from "../main";
import species_list from "../assets/species_list.json";
</script>

<script>
export default {
  data() {
    return {
      species_list: species_list,
      category_list: [],
      currentPage: 1,
      perPage:50,
      showIframes: true,  
      show_categories_button:false,
    }
  },
  props: ['category'],
  methods: {
    species_list_table() {
        this.category_list = this.species_list
          .filter((s) => s.category.includes(this.category.code));
        this.show_categories_button = false;
    }
  },
  created: function() {
    eventBus.$on("userdata-changed", (data) => {
      this.species_list_table();
    });
  },
  watch: { 
    category: function(newVal, oldVal) { // watch it
      this.currentPage = 1;
      this.species_list_table();
      this.showIframes = false;
      this.$nextTick(() => {
        this.showIframes = true;
      });
    },
    currentPage() {
      this.showIframes = false;
      this.$nextTick(() => {
        this.showIframes = true;
      });
    }
  },
  mounted: function () {   
    if (window.innerWidth <= 760){
      this.show_categories_button = true;
    }
  },
};

</script>
