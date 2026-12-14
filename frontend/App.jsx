/*
 * JANCO FILE DOCUMENTATION
 * Purpose: Wraps the Expo app in authentication and theme providers and renders its content.
 * Why: It provides the shared context required by the mobile application.
 * Uses or links to: frontend/App/components/AppContent.jsx, frontend/App/constants/theme/ThemeContext.js, frontend/App/hooks/authContext.js.
 * Imported or linked from: frontend/index.js.
 */

import React from "react";
import { AuthProvider } from "./App/hooks/authContext";
import { ThemeProvider } from "./App/constants/theme/ThemeContext";
import AppContent from "./App/components/AppContent";

export default function App() {
  return (
    <ThemeProvider>
      <AuthProvider>
        <AppContent />
      </AuthProvider>
    </ThemeProvider>
  );
}
