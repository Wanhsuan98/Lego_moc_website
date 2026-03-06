<template>
  <div class="grid md:grid-cols-3 text-gray-500 body">
    <Navbar class="font-body"></Navbar>

    <!--content wrapper I-->
    <ProductSummaryCard></ProductSummaryCard>
  </div>
  <Footer1></Footer1>
</template>

<script setup>
import Navbar from "../components/Navbar.vue";
import Footer1 from "../components/Footer.vue";
import ProductSummaryCard from "../components/products/ProductSummaryCard.vue";
</script>

<style scoped>
.body {
  margin: 0px;
  width: 100%;
  height: 100%;
}

.nav {
  width: 300px;
}
.navbarall {
  width: 100%;
}
</style>
