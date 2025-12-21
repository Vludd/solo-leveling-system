import AttributesCard from "@/components/dashboard/Stats/AttributesCard";
import { ModeToggle } from "@/components/theme/mode-toggle";
import { UserActivity } from "@/components/usercard/UserActivity";
import { UserCard } from "@/components/usercard/UserCard";
import { userAttributes } from "@/data/userData";

export default function Dashboard() {

  return(
    <div>
      <header className="flex justify-between">
        <h2 className="text-2xl font-bold mb-4">Dashboard</h2>
        <ModeToggle />
      </header>
      <main className="w-full grid grid-cols-1 md:grid-cols-2 xl:grid-cols-4 gap-4">
        <UserCard className="col-span-1"/>
        <UserActivity className="col-span-1 md:col-span-1 xl:col-span-3"/>
        <AttributesCard attributes={userAttributes} className="col-span-1 md:col-span-1 xl:col-span-2" />
      </main>
    </div>
  )
}
