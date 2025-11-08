// import './App.css'
import AppProvider from './components/AppProvider'
import { ThemeProvider } from './components/theme-provider'

export default function App() {

  return (
    <ThemeProvider defaultTheme="system" storageKey="vite-ui-theme">
      <AppProvider />
    </ThemeProvider>
  )
}
