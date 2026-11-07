/*
 * JANCO FILE DOCUMENTATION
 * Purpose: Defines the /dashboard shared layout for the admin application.
 * Why: It makes this interface available through the application router.
 * Uses or links to: janco-admin/components/layout/Sidebar.tsx, janco-admin/components/layout/Topbar.tsx.
 * Imported or linked from: None identified by static analysis; framework, runtime, or external consumers may exist.
 * Entry point: Framework-discovered Next.js entry point.
 */

import Sidebar from "@/components/layout/Sidebar";
import Topbar from "@/components/layout/Topbar";

export default function DashboardLayout({ children }: { children: React.ReactNode }) {
  return (
    <div className="flex h-screen overflow-hidden bg-bg">
      <Sidebar />
      <div className="flex flex-col flex-1 min-w-0 overflow-hidden">
        <Topbar />
        <main className="flex-1 overflow-y-auto p-6">{children}</main>
      </div>
    </div>
  );
}
