<template>
    <footer>
            <div class="copyright">
                <div class="container">
                    <p>
                        <a href="">Our Newsletter</a>
                    </p>
                    <p class="copy">
                        &copy;GoodBridge <span>2022</span>
                    </p>
                    <p>All Rights Reserved</p>
                </div>
            </div>
        </footer>
</template>

<style scoped>
footer{
    position:fixed;
    bottom: 1rem;
    width: 100%;
    height: 5rem;
    padding-top: 0rem;
}

.copyright {


    margin-top: 0rem;
    padding: 1.5rem 0 1rem 0;
    background-color: #F9680A;
    color: white;
    font-weight: normal;
}

.copyright .container {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding-left: 1rem;
    padding-right: 1rem;

}

.copyright .copy {
    color: white;
}

.copyright a {
    color: white;
    font-weight: normal;
}


</style>
