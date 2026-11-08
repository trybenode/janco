/*
 * JANCO FILE DOCUMENTATION
 * Purpose: Provides the themed view interface component for the Expo mobile application.
 * Why: It keeps shared interface behavior reusable and consistent.
 * Uses or links to: frontend/App/hooks/useThemeColor.js.
 * Imported or linked from: frontend/App/components/ParallaxScrollView.jsx.
 */

import React from 'react';
import { useThemeColor } from '../hooks/useThemeColor';

export function ThemedView({ style = {}, lightColor, darkColor, ...otherProps }) {
  const backgroundColor = useThemeColor({ light: lightColor, dark: darkColor }, 'background');

  return (
    <div
      style={{ backgroundColor, ...style }}
      {...otherProps}
    />
  );
}
