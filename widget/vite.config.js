import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import { resolve } from 'path'

// https://vitejs.dev/config/
export default defineConfig({
    plugins: [react()],
    build: {
        lib: {
            entry: resolve(__dirname, 'src/index.js'),
            name: 'HotelWidget',
            fileName: 'hotel-widget',
        },
        rollupOptions: {
            // Ensure we bundle React for the standalone widget (simplest for MVP)
            // In a real scenario, we might want to externalize it if the host site uses React
            // But for "copy-paste" widget, bundling is safer.
            external: [],
            output: {
                globals: {
                },
            },
        },
    },
    define: {
        'process.env': {}
    }
})
