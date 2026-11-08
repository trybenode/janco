/*
 * JANCO FILE DOCUMENTATION
 * Purpose: Provides the tab bar background ios interface component for the Expo mobile application.
 * Why: It keeps shared interface behavior reusable and consistent.
 * Uses or links to: None identified by static analysis; framework, runtime, or external consumers may exist.
 * Imported or linked from: None identified by static analysis; framework, runtime, or external consumers may exist.
 */

import { useBottomTabBarHeight } from '@react-navigation/bottom-tabs';
import { BlurView } from 'expo-blur';
import { StyleSheet } from 'react-native';

export default function BlurTabBarBackground() {
  return (
    <BlurView
  tint="default"
  intensity={100}
  style={StyleSheet.absoluteFill}
/>

  );
}

export function useBottomTabOverflow() {
  return useBottomTabBarHeight();
}
