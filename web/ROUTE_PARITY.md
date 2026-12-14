# Expo → PWA route parity

| Expo screen | PWA route | State |
| --- | --- | --- |
| SplashScreen | Root layout loading state | Implemented |
| LoginScreen / SignupScreen | `/login` | Implemented |
| ForgetPasswordScreen | `/forgot-password` | Implemented |
| UpdatePasswordScreen | `/update-password` | Implemented |
| RegistrationScreen | `/registration` | Implemented |
| LegalScreen | `/legal/terms`, `/legal/privacy` | Implemented |
| HomeScreen | `/`, `/portal` | Implemented |
| BookingScreen | `/book` | Implemented with persistent four-step funnel |
| PriceEstimateScreen | `/price-estimate` | Implemented |
| RoomScanScreen | `/room-scan` | Implemented handoff/editable measurement |
| NearbyJanitorsScreen | `/nearby-janitors` and booking review | Implemented |
| PaymentScreen / AuthCallbackScreen | `/payment/callback`, `/auth/callback` | Implemented |
| BookingHistoryScreen | `/portal/bookings` | Implemented |
| JobStatusScreen | `/portal/jobs/[id]` | Implemented with polling/recovery |
| ChatScreen / JanitorChatScreen | `/portal/chat/[jobId]` | Implemented with HTTP fallback and WebSocket updates |
| RatingScreen | `/portal/rate/[id]` | Implemented |
| ProfileScreen | `/portal/profile` | Implemented |
| JanitorDashBoardScreen | `/janitor` | Implemented |
| JanitorScheduleScreen | `/janitor/schedule` | Implemented |
| JanitorRegistrationScreen | `/janitor/register` | Implemented |
| JanitorStatusScreen | `/janitor/status` | Implemented |
| VerificationScreen | `/janitor/verification` | Implemented |

All authenticated routes use the mobile design tokens and shared shell. The browser does not duplicate pricing or booking lifecycle rules; it submits typed requests to the FastAPI service.
