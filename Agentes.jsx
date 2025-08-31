import { useState } from 'react'
import { 
  Bot, 
  Settings, 
  Play, 
  Pause, 
  MoreVertical,
  CheckCircle,
  Clock,
  AlertCircle,
  Brain,
  PenTool,
  Share2,
  BarChart3
} from 'lucide-react'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card.jsx'
import { Badge } from '@/components/ui/badge.jsx'
import { Button } from '@/components/ui/button.jsx'
import { Progress } from '@/components/ui/progress.jsx'
import { 
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuItem,
  DropdownMenuTrigger,
} from '@/components/ui/dropdown-menu.jsx'

const Agentes = () => {
  const [agentes, setAgentes] = useState([
    {
      id: 1,
      nome: 'Agente Estrategista',
      tipo: 'estrategista',
      status: 'ativo',
      descricao: 'Responsável por análise de tendências e definição de estratégia de conteúdo',
      ultimaExecucao: '2 min atrás',
      tarefasConcluidas: 45,
      taxaSucesso: 96,
      tempoMedioExecucao: '2.3 min',
      configuracao: {
        maxPalavrasChave: 10,
        idioma: 'pt-BR',
        fontesTendencias: ['Google Trends', 'Social Media']
      }
    },
    {
      id: 2,
      nome: 'Agente Redator',
      tipo: 'redator',
      status: 'ativo',
      descricao: 'Cria conteúdo escrito otimizado para SEO e engajamento',
      ultimaExecucao: '15 min atrás',
      tarefasConcluidas: 38,
      taxaSucesso: 94,
      tempoMedioExecucao: '8.7 min',
      configuracao: {
        tamanhoArtigoMin: 800,
        tamanhoArtigoMax: 1500,
        densidadePalavraChave: 0.02,
        tom: 'profissional_amigavel'
      }
    },
    {
      id: 3,
      nome: 'Agente Mídia Social',
      tipo: 'midia_social',
      status: 'ativo',
      descricao: 'Gerencia criação e agendamento de conteúdo para redes sociais',
      ultimaExecucao: '1 hora atrás',
      tarefasConcluidas: 52,
      taxaSucesso: 91,
      tempoMedioExecucao: '4.1 min',
      configuracao: {
        plataformas: ['LinkedIn', 'Twitter', 'Facebook'],
        postsPorPlataforma: 3,
        hashtagsMax: 5
      }
    },
    {
      id: 4,
      nome: 'Agente Analista',
      tipo: 'analista',
      status: 'processando',
      descricao: 'Monitora métricas e gera relatórios de performance das campanhas',
      ultimaExecucao: '30 min atrás',
      tarefasConcluidas: 29,
      taxaSucesso: 98,
      tempoMedioExecucao: '5.2 min',
      configuracao: {
        periodoAnalise: 7,
        metricasPrincipais: ['impressões', 'engajamento', 'conversões'],
        frequenciaColeta: 'diária'
      }
    }
  ])

  const getAgenteIcon = (tipo) => {
    switch (tipo) {
      case 'estrategista':
        return <Brain className="h-6 w-6" />
      case 'redator':
        return <PenTool className="h-6 w-6" />
      case 'midia_social':
        return <Share2 className="h-6 w-6" />
      case 'analista':
        return <BarChart3 className="h-6 w-6" />
      default:
        return <Bot className="h-6 w-6" />
    }
  }

  const getStatusBadge = (status) => {
    switch (status) {
      case 'ativo':
        return <Badge className="bg-green-100 text-green-800">Ativo</Badge>
      case 'processando':
        return <Badge className="bg-yellow-100 text-yellow-800">Processando</Badge>
      case 'inativo':
        return <Badge className="bg-gray-100 text-gray-800">Inativo</Badge>
      case 'erro':
        return <Badge className="bg-red-100 text-red-800">Erro</Badge>
      default:
        return <Badge variant="outline">{status}</Badge>
    }
  }

  const getStatusIcon = (status) => {
    switch (status) {
      case 'ativo':
        return <CheckCircle className="h-4 w-4 text-green-500" />
      case 'processando':
        return <Clock className="h-4 w-4 text-yellow-500" />
      case 'erro':
        return <AlertCircle className="h-4 w-4 text-red-500" />
      default:
        return <Clock className="h-4 w-4 text-gray-500" />
    }
  }

  const toggleAgenteStatus = (id) => {
    setAgentes(agentes.map(agente => {
      if (agente.id === id) {
        return {
          ...agente,
          status: agente.status === 'ativo' ? 'inativo' : 'ativo'
        }
      }
      return agente
    }))
  }

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex justify-between items-center">
        <div>
          <h1 className="text-3xl font-bold text-slate-900">Agentes</h1>
          <p className="text-slate-600 mt-2">
            Gerencie e monitore seus agentes de marketing inteligentes
          </p>
        </div>
        <Button>
          <Bot className="h-4 w-4 mr-2" />
          Novo Agente
        </Button>
      </div>

      {/* Stats Overview */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        <Card>
          <CardContent className="p-4">
            <div className="flex items-center space-x-2">
              <CheckCircle className="h-5 w-5 text-green-500" />
              <div>
                <p className="text-sm font-medium">Agentes Ativos</p>
                <p className="text-2xl font-bold">3</p>
              </div>
            </div>
          </CardContent>
        </Card>
        
        <Card>
          <CardContent className="p-4">
            <div className="flex items-center space-x-2">
              <Clock className="h-5 w-5 text-yellow-500" />
              <div>
                <p className="text-sm font-medium">Processando</p>
                <p className="text-2xl font-bold">1</p>
              </div>
            </div>
          </CardContent>
        </Card>
        
        <Card>
          <CardContent className="p-4">
            <div className="flex items-center space-x-2">
              <BarChart3 className="h-5 w-5 text-blue-500" />
              <div>
                <p className="text-sm font-medium">Taxa Sucesso Média</p>
                <p className="text-2xl font-bold">95%</p>
              </div>
            </div>
          </CardContent>
        </Card>
        
        <Card>
          <CardContent className="p-4">
            <div className="flex items-center space-x-2">
              <Bot className="h-5 w-5 text-purple-500" />
              <div>
                <p className="text-sm font-medium">Tarefas Hoje</p>
                <p className="text-2xl font-bold">164</p>
              </div>
            </div>
          </CardContent>
        </Card>
      </div>

      {/* Agents Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {agentes.map((agente) => (
          <Card key={agente.id} className="hover:shadow-lg transition-shadow">
            <CardHeader>
              <div className="flex items-start justify-between">
                <div className="flex items-center space-x-3">
                  <div className="p-2 bg-blue-100 rounded-lg">
                    {getAgenteIcon(agente.tipo)}
                  </div>
                  <div>
                    <CardTitle className="text-lg">{agente.nome}</CardTitle>
                    <CardDescription className="mt-1">
                      {agente.descricao}
                    </CardDescription>
                  </div>
                </div>
                
                <DropdownMenu>
                  <DropdownMenuTrigger asChild>
                    <Button variant="ghost" size="sm">
                      <MoreVertical className="h-4 w-4" />
                    </Button>
                  </DropdownMenuTrigger>
                  <DropdownMenuContent align="end">
                    <DropdownMenuItem>
                      <Settings className="h-4 w-4 mr-2" />
                      Configurar
                    </DropdownMenuItem>
                    <DropdownMenuItem>
                      <BarChart3 className="h-4 w-4 mr-2" />
                      Ver Métricas
                    </DropdownMenuItem>
                    <DropdownMenuItem onClick={() => toggleAgenteStatus(agente.id)}>
                      {agente.status === 'ativo' ? (
                        <>
                          <Pause className="h-4 w-4 mr-2" />
                          Pausar
                        </>
                      ) : (
                        <>
                          <Play className="h-4 w-4 mr-2" />
                          Ativar
                        </>
                      )}
                    </DropdownMenuItem>
                  </DropdownMenuContent>
                </DropdownMenu>
              </div>
            </CardHeader>
            
            <CardContent className="space-y-4">
              {/* Status and Last Execution */}
              <div className="flex items-center justify-between">
                <div className="flex items-center space-x-2">
                  {getStatusIcon(agente.status)}
                  {getStatusBadge(agente.status)}
                </div>
                <span className="text-sm text-slate-500">
                  Última execução: {agente.ultimaExecucao}
                </span>
              </div>

              {/* Performance Metrics */}
              <div className="grid grid-cols-3 gap-4 text-center">
                <div>
                  <p className="text-2xl font-bold text-blue-600">{agente.tarefasConcluidas}</p>
                  <p className="text-xs text-slate-500">Tarefas Concluídas</p>
                </div>
                <div>
                  <p className="text-2xl font-bold text-green-600">{agente.taxaSucesso}%</p>
                  <p className="text-xs text-slate-500">Taxa de Sucesso</p>
                </div>
                <div>
                  <p className="text-2xl font-bold text-purple-600">{agente.tempoMedioExecucao}</p>
                  <p className="text-xs text-slate-500">Tempo Médio</p>
                </div>
              </div>

              {/* Success Rate Progress */}
              <div>
                <div className="flex justify-between text-sm mb-2">
                  <span>Taxa de Sucesso</span>
                  <span>{agente.taxaSucesso}%</span>
                </div>
                <Progress value={agente.taxaSucesso} className="h-2" />
              </div>

              {/* Configuration Preview */}
              <div className="bg-slate-50 p-3 rounded-lg">
                <p className="text-sm font-medium mb-2">Configuração Atual:</p>
                <div className="space-y-1">
                  {Object.entries(agente.configuracao).slice(0, 2).map(([key, value]) => (
                    <div key={key} className="flex justify-between text-xs">
                      <span className="text-slate-600 capitalize">
                        {key.replace(/([A-Z])/g, ' $1').toLowerCase()}:
                      </span>
                      <span className="font-medium">
                        {Array.isArray(value) ? value.join(', ') : String(value)}
                      </span>
                    </div>
                  ))}
                </div>
              </div>

              {/* Action Buttons */}
              <div className="flex space-x-2">
                <Button 
                  variant="outline" 
                  size="sm" 
                  className="flex-1"
                  onClick={() => toggleAgenteStatus(agente.id)}
                >
                  {agente.status === 'ativo' ? (
                    <>
                      <Pause className="h-4 w-4 mr-2" />
                      Pausar
                    </>
                  ) : (
                    <>
                      <Play className="h-4 w-4 mr-2" />
                      Ativar
                    </>
                  )}
                </Button>
                <Button variant="outline" size="sm" className="flex-1">
                  <Settings className="h-4 w-4 mr-2" />
                  Configurar
                </Button>
              </div>
            </CardContent>
          </Card>
        ))}
      </div>
    </div>
  )
}

export default Agentes

