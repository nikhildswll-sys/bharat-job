// Firebase v10 Modular SDK for RozgarOne with Firestore & Analytics
import { initializeApp } from "https://www.gstatic.com/firebasejs/10.13.2/firebase-app.js";
import { getAnalytics, logEvent } from "https://www.gstatic.com/firebasejs/10.13.2/firebase-analytics.js";
import { getFirestore, collection, addDoc, serverTimestamp } from "https://www.gstatic.com/firebasejs/10.13.2/firebase-firestore.js";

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
  const db = getFirestore(app);
  
  window._firebaseApp = app;
  window._firebaseAnalytics = analytics;
  window._firebaseDb = db;
  
  // Track page view event
  logEvent(analytics, 'page_view', {
    page_title: document.title,
    page_location: window.location.href,
    page_path: window.location.pathname
  });

  // Global helper to record Waitlist emails in Firebase Firestore & Analytics
  window.saveWaitlistLeadToFirebase = async function(email) {
    // 1. Log conversion in Analytics
    try {
      logEvent(analytics, 'generate_lead', {
        value: 499,
        currency: 'INR',
        lead_type: 'api_waitlist',
        user_email: email
      });
    } catch(e) {}

    // 2. Save directly to Firestore database collection 'api_waitlist'
    try {
      await addDoc(collection(db, "api_waitlist"), {
        email: email,
        source: "api_pricing_page",
        created_at: new Date().toISOString(),
        timestamp: serverTimestamp()
      });
      console.log('Lead saved to Firebase Firestore successfully.');
      return true;
    } catch (e) {
      console.warn('Firestore write notice:', e);
      return false;
    }
  };

} catch (err) {
  console.debug('Firebase initialization skipped:', err);
}
