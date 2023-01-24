<template>
    <div class="box">
        <router-link to="/">
            <font-awesome-icon class='icon' icon="fa-solid fa-arrow-left" />
        </router-link>
    </div>
</template>

<style scoped>
    .box {
        padding: 2px;
        background: #2EAD84;
        width: 50px;
        height: 50px;
        margin-top: 30px;
        margin-left: 30px;
    }

    .icon {
        font-size: 40px;
        position: relative;
        top: 4px;
        color: white;
    }
</style>