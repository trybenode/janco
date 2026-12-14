/*
 * JANCO FILE DOCUMENTATION
 * Purpose: Provides the screen wrapper interface component for the Expo mobile application.
 * Why: It keeps shared interface behavior reusable and consistent.
 * Uses or links to: frontend/App/components/ui/AppHeader.jsx, frontend/App/components/ui/BottomNavBar.jsx, frontend/App/constants/theme/ThemeContext.js, frontend/App/constants/theme/index.js.
 * Imported or linked from: frontend/App/screens/BookingHistoryScreen.jsx, frontend/App/screens/BookingScreen.jsx, frontend/App/screens/HomeScreen.jsx, frontend/App/screens/Janitor/JanitorDashBoardScreen.jsx, frontend/App/screens/Janitor/JanitorRegistrationScreen.jsx, frontend/App/screens/Janitor/JanitorScheduleScreen.jsx, frontend/App/screens/Janitor/JanitorStatusScreen.jsx, frontend/App/screens/Janitor/VerificationScreen.jsx; 13 more in docs/file-inventory.md.
 */

import React from 'react';
import {
  KeyboardAvoidingView,
  Platform,
  RefreshControl,
  ScrollView,
  StyleSheet,
  View,
} from 'react-native';
import { SafeAreaView } from 'react-native-safe-area-context';
import { useTheme } from '../../constants/theme/ThemeContext';
import { Spacing } from '../../constants/theme';
import AppHeader from './AppHeader';
// import BottomNavBar from './BottomNavBar';

export default function ScreenWrapper({
  children,
  scrollable = true,
  avoidKeyboard = false,
  padding,
  style,
  // header
  title,
  showBack = false,
  onBack,
  headerRight,
  // nav
  showNav = false,
  activeTab,
  // scroll
  refreshControl,
}) {
  const { colors, isDark } = useTheme();

  const showHeader = !!title;

  const containerStyle = [
    styles.container,
    { backgroundColor: colors.background },
    style,
  ];

  const scrollPad = { paddingHorizontal: padding ?? Spacing.base };

  const content = scrollable ? (
    <ScrollView
      contentContainerStyle={[styles.scroll, scrollPad, showNav && styles.scrollWithNav]}
      keyboardShouldPersistTaps="handled"
      showsVerticalScrollIndicator={false}
      refreshControl={refreshControl}
    >
      {children}
    </ScrollView>
  ) : (
    <View style={[styles.flex, scrollPad]}>{children}</View>
  );

  const wrapped = avoidKeyboard ? (
    <KeyboardAvoidingView
      style={styles.flex}
      behavior={Platform.OS === 'ios' ? 'padding' : undefined}
      keyboardVerticalOffset={showHeader ? 56 : 0}
    >
      {content}
    </KeyboardAvoidingView>
  ) : (
    content
  );

  return (
    <SafeAreaView style={containerStyle} edges={['top', 'left', 'right']}>
      {showHeader && (
        <AppHeader title={title} showBack={showBack} onBack={onBack} rightElement={headerRight} />
      )}
      {wrapped}
      {/* {showNav && <BottomNavBar activeTab={activeTab} />} */}
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1 },
  flex: { flex: 1 },
  scroll: { flexGrow: 1, paddingBottom: Spacing.xxl },
  scrollWithNav: { paddingBottom: 80 },
});
