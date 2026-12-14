/*
 * JANCO FILE DOCUMENTATION
 * Purpose: Defines the / page for the admin application.
 * Why: It makes this interface available through the application router.
 * Uses or links to: None identified by static analysis; framework, runtime, or external consumers may exist.
 * Imported or linked from: None identified by static analysis; framework, runtime, or external consumers may exist.
 * Entry point: Framework-discovered Next.js entry point.
 */

import { redirect } from "next/navigation";

export default function HomePage() {
  redirect("/dashboard");
}
