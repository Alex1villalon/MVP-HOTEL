import React from 'react';
import ReactDOM from 'react-dom/client';
import App from './ui/App';

// Export a global function to initialize the widget
window.initHotelWidget = function (selector, config) {
    const container = document.querySelector(selector);
    if (!container) {
        console.error(`Hotel Widget: Container ${selector} not found`);
        return;
    }

    const root = ReactDOM.createRoot(container);
    root.render(
        <React.StrictMode>
            <App config={config} />
        </React.StrictMode>
    );
};
