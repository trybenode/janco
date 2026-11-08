/*
 * JANCO FILE DOCUMENTATION
 * Purpose: Provides the app card interface component for the Expo mobile application.
 * Why: It keeps shared interface behavior reusable and consistent.
 * Uses or links to: frontend/App/constants/theme/ThemeContext.js.
 * Imported or linked from: frontend/App/screens/BookingHistoryScreen.jsx, frontend/App/screens/BookingScreen.jsx, frontend/App/screens/HomeScreen.jsx, frontend/App/screens/Janitor/JanitorDashBoardScreen.jsx, frontend/App/screens/Janitor/JanitorRegistrationScreen.jsx, frontend/App/screens/Janitor/JanitorScheduleScreen.jsx, frontend/App/screens/Janitor/VerificationScreen.jsx, frontend/App/screens/JobStatusScreen.jsx; 5 more in docs/file-inventory.md.
 */

/**
 * AppCard — MD3 elevated card with optional press handler.
 *
 * Props:
 *   - children: React.ReactNode
 *   - elevation?: 0 | 1 | 2 | 3 | 4 | 5 (default 1)
 *   - onPress?: () => void  — makes card tappable (48dp min touch target)
 *   - style?: ViewStyle      — merged into container
 *
 * @module components/ui/AppCard
 */

import React from 'react';
import { Pressable, StyleSheet, View } from 'react-native';
import { useTheme } from '../../constants/theme/ThemeContext';

export default function AppCard({ children, elevation = 1, onPress, style }) {
  const { colors, elevation: elevationMap, spacing } = useTheme();

  const elevStyle = elevationMap[`level${elevation}`] ?? {};

  const cardStyle = [
    styles.card,
    {
      backgroundColor: colors.surface,
      borderRadius: spacing.md,
      padding: spacing.md,
    },
    elevStyle,
    style,
  ];

  if (onPress) {
    return (
      <Pressable
        onPress={onPress}
        style={({ pressed }) => [
          ...cardStyle,
          styles.touchTarget,
          pressed && { opacity: 0.85 },
        ]}
        accessibilityRole="button"
      >
        {children}
      </Pressable>
    );
  }

  return <View style={cardStyle}>{children}</View>;
}

const styles = StyleSheet.create({
  card: {
    overflow: 'hidden',
  },
  touchTarget: {
    minHeight: 48,
    minWidth: 48,
  },
});
