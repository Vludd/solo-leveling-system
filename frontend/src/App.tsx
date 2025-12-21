// import './App.css'
import AppLayout from './components/AppLayout'
import { ThemeProvider } from './components/theme/theme-provider'

export default function App() {

  return (
    <ThemeProvider defaultTheme="system" storageKey="vite-ui-theme">
      <AppLayout />
    </ThemeProvider>
  )
}
