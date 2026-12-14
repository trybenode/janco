/*
 * JANCO FILE DOCUMENTATION
 * Purpose: Provides the tab bar background interface component for the Expo mobile application.
 * Why: It keeps shared interface behavior reusable and consistent.
 * Uses or links to: None identified by static analysis; framework, runtime, or external consumers may exist.
 * Imported or linked from: frontend/App/components/ParallaxScrollView.jsx.
 */

// // This is a shim for web and Android where the tab bar is generally opaque.
// export default undefined;

// export function useBottomTabOverflow() {
//   return 0;
// }
// // 
// components/ui/TabBarBackground.jsx
import { Platform, View, StyleSheet } from 'react-native';
import { BlurView } from 'expo-blur';

export default function TabBarBackground() {
  if (Platform.OS === 'ios') {
    return <BlurView tint="default" intensity={100} style={StyleSheet.absoluteFill} />;
  }

  return <View style={styles.fallback} />;
}

const styles = StyleSheet.create({
  fallback: {
    backgroundColor: 'white',
    flex: 1,
  },
});