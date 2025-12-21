import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
// import { SidebarProvider, SidebarTrigger } from "./ui/sidebar";
// import AppSidebar from "@/layout/AppSidebar";
import Dashboard from "@/pages/Dashboard";
import Settings from "@/pages/Settings";

export default function AppLayout() {
  
  return (
    <Router>
      {/* <SidebarProvider> */}
        <div className="flex h-screen w-full">
          {/* <AppSidebar /> */}
          <main className="p-2 w-full">
            {/* <SidebarTrigger className="cursor-pointer"/> */}
            <div className="flex-1 overflow-y-auto px-2 py-4">
              <Routes>
                <Route path="/" element={<Dashboard />} />
                <Route path="/settings" element={<Settings />} />
              </Routes>
            </div>
          </main>
        </div>
      {/* </SidebarProvider> */}
    </Router>
  );
}
