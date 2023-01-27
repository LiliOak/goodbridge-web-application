import { createStore } from 'vuex'

export default createStore({
    state: {
        access: '',
        refresh: '',
        isAuthenticated: false
    },
    mutations: {
        initializeStore(state) {
            if (localStorage.getItem("access")) {
                state.access = localStorage.getItem("access")
                state.refresh = localStorage.getItem("refresh")
                state.isAuthenticated = true
            }
            else {
                state.access = ''
                state.refresh = ''
            }
        },
        setAccess(state, access) {
            state.access = access
        },
        setRefresh(state, refresh) {
            state.refresh = refresh
        },
        setAuth(state, value) {
            state.isAuthenticated = value
        },
        resetState(state) {
            state.access = null;
            state.refresh = null;
            state.isAuthenticated = false;
        }
    }
})