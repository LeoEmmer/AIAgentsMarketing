import { useState, useEffect } from 'react'
import { 
  BarChart3, 
  Bot, 
  Campaign, 
  TrendingUp,
  Clock,
  CheckCircle,
  AlertCircle,
  Users,
  Eye,
  MousePointer,
  Share2
} from 'lucide-react'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card.jsx'
import { Badge } from '@/components/ui/badge.jsx'
import { Progress } from '@/components/ui/progress.jsx'
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, LineChart, Line, PieChart, Pie, Cell } from 'recharts'

const Dashboard = () => {
  const [stats, setStats] = useState({
    totalAgentes: 4,
    agentesAtivos: 4,
    campanhasAtivas: 2,
    tarefasPendentes: 3,
    campanhasConcluidas: 8,
    taxaSucesso: 92
  })

  const [recentActivities, setRecentActivities] = useState([
    {
      id: 1,
      tipo: 'campanha_criada',
      titulo: 'Nova campanha "Produtividade 2025" criada',
      agente: 'Sistema',
      tempo: '2 min atrás',
      status: 'sucesso'
    },
    {
      id: 2,
      tipo: 'artigo_publicado',
      titulo: 'Artigo sobre automação inteligente publicado',
      agente: 'Agente Redator',
      tempo: '15 min atrás',
      status: 'sucesso'
    },
    {
      id: 3,
      tipo: 'analise_concluida',
      titulo: 'Análise de métricas da campanha anterior concluída',
      agente: 'Agente Analista',
      tempo: '1 hora atrás',
      status: 'sucesso'
    },
    {
      id: 4,
      tipo: 'erro_processamento',
      titulo: 'Erro na publicação automática no Twitter',
      agente: 'Agente Mídia Social',
      tempo: '2 horas atrás',
      status: 'erro'
    }
  ])

  const performanceData = [
    { mes: 'Jan', campanhas: 12, conversoes: 145 },
    { mes: 'Fev', campanhas: 15, conversoes: 189 },
    { mes: 'Mar', campanhas: 18, conversoes: 234 },
    { mes: 'Abr', campanhas: 22, conversoes: 298 },
    { mes: 'Mai', campanhas: 25, conversoes: 356 }
  ]

  const engajamentoData = [
    { plataforma: 'LinkedIn', valor: 85 },
    { plataforma: 'Twitter', valor: 72 },
    { plataforma: 'Facebook', valor: 68 },
    { plataforma: 'Blog', valor: 91 }
  ]

  const distribuicaoTarefas = [
    { name: 'Concluídas', value: 78, color: '#10b981' },
    { name: 'Em Andamento', value: 15, color: '#f59e0b' },
    { name: 'Pendentes', value: 7, color: '#ef4444' }
  ]

  const getStatusIcon = (status) => {
    switch (status) {
      case 'sucesso':
        return <CheckCircle className="h-4 w-4 text-green-500" />
      case 'erro':
        return <AlertCircle className="h-4 w-4 text-red-500" />
      default:
        return <Clock className="h-4 w-4 text-yellow-500" />
    }
  }

  return (
    <div className="space-y-6">
      {/* Header */}
      <div>
        <h1 className="text-3xl font-bold text-slate-900">Dashboard</h1>
        <p className="text-slate-600 mt-2">
          Visão geral do desempenho dos seus agentes de marketing
        </p>
      </div>

      {/* Stats Cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Agentes Ativos</CardTitle>
            <Bot className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">{stats.agentesAtivos}/{stats.totalAgentes}</div>
            <p className="text-xs text-muted-foreground">
              100% dos agentes operacionais
            </p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Campanhas Ativas</CardTitle>
            <Campaign className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">{stats.campanhasAtivas}</div>
            <p className="text-xs text-muted-foreground">
              +2 desde a semana passada
            </p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Taxa de Sucesso</CardTitle>
            <TrendingUp className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">{stats.taxaSucesso}%</div>
            <p className="text-xs text-muted-foreground">
              +5% desde o mês passado
            </p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Tarefas Pendentes</CardTitle>
            <Clock className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">{stats.tarefasPendentes}</div>
            <p className="text-xs text-muted-foreground">
              Processamento em andamento
            </p>
          </CardContent>
        </Card>
      </div>

      {/* Charts Row */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Performance Chart */}
        <Card>
          <CardHeader>
            <CardTitle>Performance Mensal</CardTitle>
            <CardDescription>
              Campanhas executadas e conversões geradas
            </CardDescription>
          </CardHeader>
          <CardContent>
            <ResponsiveContainer width="100%" height={300}>
              <BarChart data={performanceData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="mes" />
                <YAxis />
                <Tooltip />
                <Bar dataKey="campanhas" fill="#3b82f6" name="Campanhas" />
                <Bar dataKey="conversoes" fill="#10b981" name="Conversões" />
              </BarChart>
            </ResponsiveContainer>
          </CardContent>
        </Card>

        {/* Engagement Chart */}
        <Card>
          <CardHeader>
            <CardTitle>Engajamento por Plataforma</CardTitle>
            <CardDescription>
              Taxa de engajamento média das últimas campanhas
            </CardDescription>
          </CardHeader>
          <CardContent>
            <div className="space-y-4">
              {engajamentoData.map((item) => (
                <div key={item.plataforma} className="flex items-center space-x-4">
                  <div className="w-20 text-sm font-medium">{item.plataforma}</div>
                  <div className="flex-1">
                    <Progress value={item.valor} className="h-2" />
                  </div>
                  <div className="w-12 text-sm text-right">{item.valor}%</div>
                </div>
              ))}
            </div>
          </CardContent>
        </Card>
      </div>

      {/* Bottom Row */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Recent Activities */}
        <Card className="lg:col-span-2">
          <CardHeader>
            <CardTitle>Atividades Recentes</CardTitle>
            <CardDescription>
              Últimas ações executadas pelos agentes
            </CardDescription>
          </CardHeader>
          <CardContent>
            <div className="space-y-4">
              {recentActivities.map((activity) => (
                <div key={activity.id} className="flex items-start space-x-4 p-3 rounded-lg bg-slate-50">
                  <div className="mt-1">
                    {getStatusIcon(activity.status)}
                  </div>
                  <div className="flex-1 min-w-0">
                    <p className="text-sm font-medium text-slate-900">
                      {activity.titulo}
                    </p>
                    <div className="flex items-center space-x-2 mt-1">
                      <Badge variant="outline" className="text-xs">
                        {activity.agente}
                      </Badge>
                      <span className="text-xs text-slate-500">{activity.tempo}</span>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </CardContent>
        </Card>

        {/* Task Distribution */}
        <Card>
          <CardHeader>
            <CardTitle>Distribuição de Tarefas</CardTitle>
            <CardDescription>
              Status atual das tarefas no sistema
            </CardDescription>
          </CardHeader>
          <CardContent>
            <ResponsiveContainer width="100%" height={200}>
              <PieChart>
                <Pie
                  data={distribuicaoTarefas}
                  cx="50%"
                  cy="50%"
                  innerRadius={40}
                  outerRadius={80}
                  paddingAngle={5}
                  dataKey="value"
                >
                  {distribuicaoTarefas.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={entry.color} />
                  ))}
                </Pie>
                <Tooltip />
              </PieChart>
            </ResponsiveContainer>
            <div className="mt-4 space-y-2">
              {distribuicaoTarefas.map((item) => (
                <div key={item.name} className="flex items-center justify-between text-sm">
                  <div className="flex items-center space-x-2">
                    <div 
                      className="w-3 h-3 rounded-full" 
                      style={{ backgroundColor: item.color }}
                    />
                    <span>{item.name}</span>
                  </div>
                  <span className="font-medium">{item.value}%</span>
                </div>
              ))}
            </div>
          </CardContent>
        </Card>
      </div>
    </div>
  )
}

export default Dashboard

