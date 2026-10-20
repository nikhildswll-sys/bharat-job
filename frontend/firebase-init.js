// Firebase v10 Modular SDK for RozgarOne
import { initializeApp } from "https://www.gstatic.com/firebasejs/10.13.2/firebase-app.js";
import { getAnalytics, logEvent } from "https://www.gstatic.com/firebasejs/10.13.2/firebase-analytics.js";

// Web app Firebase configuration
const firebaseConfig = {
  apiKey: "AIzaSyCQkDNI9xtfpStrJeJCtT8XYtIB7d8tYIU",
  authDomain: "rozgarone-98695.firebaseapp.com",
  projectId: "rozgarone-98695",
  storageBucket: "rozgarone-98695.firebasestorage.app",
  messagingSenderId: "506745847771",
  appId: "1:506745847771:web:942900e282428eac3731fe",
  measurementId: "G-FEZYB4TQDB"
};

// Initialize Firebase & Analytics safely
try {
  const app = initializeApp(firebaseConfig);
  const analytics = getAnalytics(app);
  window._firebaseApp = app;
  window._firebaseAnalytics = analytics;
  
  // Track page view event
  logEvent(analytics, 'page_view', {
    page_title: document.title,
    page_location: window.location.href,
    page_path: window.location.pathname
  });
} catch (err) {
  // Graceful fallback if offline or blocked by ad blocker
  console.debug('Firebase analytics initialization skipped:', err);
}
