/*
 * JANCO FILE DOCUMENTATION
 * Purpose: Provides the normalize interface component for the Expo mobile application.
 * Why: It keeps shared interface behavior reusable and consistent.
 * Uses or links to: None identified by static analysis; framework, runtime, or external consumers may exist.
 * Imported or linked from: None identified by static analysis; framework, runtime, or external consumers may exist.
 */

// theme/normalize.js
// import { scale, verticalScale, moderateScale } from 'react-native-size-matters';
import{scale,moderateScale,verticalScale} from 'react-native-size-matters'
export const normalizeFont = (size) => moderateScale(size);
export const normalizeSpace = (size) => scale(size);
export const normalizeHeight = (size) => verticalScale(size);
