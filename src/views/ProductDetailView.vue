<template>
  <div class="grid md:grid-cols-3 text-gray-500 body">
    <Navbar class="font-body"></Navbar>
    <main class="px-16 py-6 bg-gray-100 md:col-span-3">
      <div class="p-10 text-center">
        <h2 class="text-3xl text-lego font-body">Product Details</h2>
        <p class="mt-4 text-gray-600">This page is under construction.</p>
        <router-link to="/product" class="mt-8 inline-block btn btnHover">
          Back to Products
        </router-link>
      </div>
    </main>
  </div>
  <Footer1></Footer1>
</template>

<script setup>
import Navbar from "../components/Navbar.vue";
import Footer1 from "../components/Footer.vue";
</script>

<style scoped>
.body {
  margin: 0px;
  width: 100%;
  height: 100%;
}
</style>
