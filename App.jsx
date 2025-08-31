import { useState, useEffect } from 'react'
import { BrowserRouter as Router, Routes, Route, Link, useLocation } from 'react-router-dom'
import { 
  BarChart3, 
  Bot, 
  Campaign, 
  Settings, 
  Home, 
  Plus,
  Activity,
  Users,
  TrendingUp,
  Clock,
  CheckCircle,
  AlertCircle
} from 'lucide-react'
import { Button } from '@/components/ui/button.jsx'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card.jsx'
import { Badge } from '@/components/ui/badge.jsx'
import { Progress } from '@/components/ui/progress.jsx'
import Dashboard from './components/Dashboard.jsx'
import Agentes from './components/Agentes.jsx'
import Campanhas from './components/Campanhas.jsx'
import Relatorios from './components/Relatorios.jsx'
import './App.css'

function Sidebar() {
  const location = useLocation()
  
  const menuItems = [
    { icon: Home, label: 'Dashboard', path: '/' },
    { icon: Bot, label: 'Agentes', path: '/agentes' },
    { icon: Campaign, label: 'Campanhas', path: '/campanhas' },
    { icon: BarChart3, label: 'Relatórios', path: '/relatorios' },
    { icon: Settings, label: 'Configurações', path: '/configuracoes' }
  ]

  return (
    <div className="w-64 bg-slate-900 text-white h-screen fixed left-0 top-0 z-10">
      <div className="p-6">
        <div className="flex items-center space-x-2 mb-8">
          <Bot className="h-8 w-8 text-blue-400" />
          <h1 className="text-xl font-bold">Agentes Marketing</h1>
        </div>
        
        <nav className="space-y-2">
          {menuItems.map((item) => {
            const Icon = item.icon
            const isActive = location.pathname === item.path
            
            return (
              <Link
                key={item.path}
                to={item.path}
                className={`flex items-center space-x-3 px-4 py-3 rounded-lg transition-colors ${
                  isActive 
                    ? 'bg-blue-600 text-white' 
                    : 'text-slate-300 hover:bg-slate-800 hover:text-white'
                }`}
              >
                <Icon className="h-5 w-5" />
                <span>{item.label}</span>
              </Link>
            )
          })}
        </nav>
      </div>
      
      <div className="absolute bottom-6 left-6 right-6">
        <Card className="bg-slate-800 border-slate-700">
          <CardContent className="p-4">
            <div className="flex items-center space-x-2 mb-2">
              <Activity className="h-4 w-4 text-green-400" />
              <span className="text-sm text-slate-300">Sistema Online</span>
            </div>
            <div className="text-xs text-slate-400">
              4 agentes ativos
            </div>
          </CardContent>
        </Card>
      </div>
    </div>
  )
}

function Header() {
  return (
    <header className="bg-white border-b border-slate-200 h-16 fixed top-0 left-64 right-0 z-5">
      <div className="flex items-center justify-between h-full px-6">
        <div>
          <h2 className="text-lg font-semibold text-slate-800">
            Sistema de Agentes de Marketing
          </h2>
        </div>
        
        <div className="flex items-center space-x-4">
          <Button variant="outline" size="sm">
            <Plus className="h-4 w-4 mr-2" />
            Nova Campanha
          </Button>
          
          <div className="flex items-center space-x-2">
            <div className="w-8 h-8 bg-blue-500 rounded-full flex items-center justify-center">
              <span className="text-white text-sm font-medium">U</span>
            </div>
            <span className="text-sm text-slate-600">Usuário</span>
          </div>
        </div>
      </div>
    </header>
  )
}

function App() {
  return (
    <Router>
      <div className="min-h-screen bg-slate-50">
        <Sidebar />
        <Header />
        
        <main className="ml-64 pt-16 p-6">
          <Routes>
            <Route path="/" element={<Dashboard />} />
            <Route path="/agentes" element={<Agentes />} />
            <Route path="/campanhas" element={<Campanhas />} />
            <Route path="/relatorios" element={<Relatorios />} />
            <Route path="/configuracoes" element={<div>Configurações em desenvolvimento</div>} />
          </Routes>
        </main>
      </div>
    </Router>
  )
}

export default App

