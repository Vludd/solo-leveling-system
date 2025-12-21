import { ModeToggle } from "@/components/theme/mode-toggle";
import { Avatar, AvatarFallback, AvatarImage } from "@/components/ui/avatar";
import { Button } from "@/components/ui/button";
import { DropdownMenu, DropdownMenuContent, DropdownMenuItem, DropdownMenuTrigger } from "@/components/ui/dropdown-menu";

import { 
  Sidebar, 
  SidebarContent, 
  SidebarFooter, 
  SidebarGroup, 
  SidebarGroupContent, 
  SidebarGroupLabel, 
  SidebarHeader, 
  SidebarMenu, 
  SidebarMenuButton, 
  SidebarMenuItem, 
  SidebarSeparator 
} from "@/components/ui/sidebar";

import { Calendar, ChartPie, ChevronUp, Ellipsis, Folders, ListTodo, Settings, Wand2 } from "lucide-react";
import { NavLink, Link } from "react-router-dom";


export default function AppSidebar() {
  const items = [
    {
      groupName: "",
      items: [
        { title: "AI", url: "/ai", icon: Wand2 },
      ]
    },
    {
      groupName: "General",
      items: [
        { title: "Dashboard", url: "/", icon: ChartPie },
        { title: "Calendar", url: "/calendar", icon: Calendar },
      ]
    },
    {
      groupName: "Goals",
      items: [
        { title: "Tasks", url: "/tasks", icon: ListTodo },
        { title: "Projects", url: "/projects", icon: Folders },
      ]
    },
    {
      groupName: "",
      items: [
        { title: "Settings", url: "/settings", icon: Settings },
      ]
    },
  ]

  function getNavLinkClass(item: any, isActive: boolean) {
    const base =
      "flex items-center gap-2 px-2 py-1.5 rounded-md w-full " +
      "transition-all duration-300 ease-in-out";

    const aiActive =
      "bg-gradient-to-r from-indigo-500 via-purple-500 to-pink-500 text-white animate-gradient-x";
    const aiInactive =
      "bg-gradient-to-r from-indigo-500/50 via-purple-500/50 to-pink-500/50 text-muted-foreground animate-gradient-x " +
      "hover:bg-gradient-to-r hover:from-indigo-500/50 hover:via-purple-500/50 hover:to-pink-500/50 hover:text-white";

    const defaultActive = "bg-secondary text-accent-foreground";
    const defaultInactive =
      "text-muted-foreground hover:text-accent-foreground hover:bg-secondary";

    if (isActive) return `${base} ${item.title === "AI" ? aiActive : defaultActive}`;
    return `${base} ${item.title === "AI" ? aiInactive : defaultInactive}`;
  }

  return (
    <Sidebar>

      <SidebarHeader className="flex flex-row items-center justify-between m-2">
        <Link to="/" className="font-bold cursor-pointer">
          Solo Leveling
        </Link>
        <ModeToggle />
      </SidebarHeader>
      
      <SidebarContent>
        {items.map((group, index) => (
          <SidebarGroup key={index} >
            {group.groupName && (
              <div className="flex justify-between w-full items-center">
                <SidebarGroupLabel 
                  className="text-xs font-medium text-muted-foreground uppercase tracking-wide"
                >
                  {group.groupName}
                </SidebarGroupLabel>
                <Button
                  variant="ghost"
                  className="w-6 h-6 rounded-full cursor-pointer"
                >
                  <Ellipsis />
                </Button>
              </div>
            )}
            <SidebarGroupContent>
              <SidebarMenu>
                {group.items.map((item) => (
                  <SidebarMenuItem key={item.title}>
                    <NavLink
                      to={item.url}
                      className={({ isActive }) => getNavLinkClass(item, isActive)}
                    >
                      <item.icon className="w-4 h-4 shrink-0" />
                      <span>{item.title}</span>
                    </NavLink>

                  </SidebarMenuItem>
                ))}
              </SidebarMenu>
            </SidebarGroupContent>

            {index < items.length - 1 && <SidebarSeparator className="mt-2" />}
          </SidebarGroup>
        ))}
      </SidebarContent>
      
      <SidebarFooter>
        <SidebarMenu>
          <SidebarMenuItem>
            <DropdownMenu>
              <DropdownMenuTrigger asChild>
                <SidebarMenuButton className="cursor-pointer">
                  <Avatar>
                    <AvatarImage 
                      src="https://avatars.githubusercontent.com/u/95350423?v=4&size=64" 
                      alt="@username"
                    />
                    <AvatarFallback>UN</AvatarFallback>
                  </Avatar> Username
                  <ChevronUp className="ml-auto" />
                </SidebarMenuButton>
              </DropdownMenuTrigger>
              <DropdownMenuContent
                side="top"
                className="w-[--radix-popper-anchor-width]"
              >
                <DropdownMenuItem className="cursor-pointer">
                  <span>Account</span>
                </DropdownMenuItem>
                <DropdownMenuItem className="cursor-pointer">
                  <span>Billing</span>
                </DropdownMenuItem>
                <DropdownMenuItem className="cursor-pointer">
                  <span>Sign out</span>
                </DropdownMenuItem>
              </DropdownMenuContent>
            </DropdownMenu>
          </SidebarMenuItem>
        </SidebarMenu>
      </SidebarFooter>
    </Sidebar>
  );
}
