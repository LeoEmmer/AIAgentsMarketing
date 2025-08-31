import { useState } from 'react'
import { 
  Campaign, 
  Plus, 
  Play, 
  Pause, 
  MoreVertical,
  CheckCircle,
  Clock,
  AlertCircle,
  Eye,
  Edit,
  Trash2,
  Target,
  Calendar,
  TrendingUp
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
import { 
  Dialog,
  DialogContent,
  DialogDescription,
  DialogHeader,
  DialogTitle,
  DialogTrigger,
} from '@/components/ui/dialog.jsx'
import { Input } from '@/components/ui/input.jsx'
import { Label } from '@/components/ui/label.jsx'
import { Textarea } from '@/components/ui/textarea.jsx'

const Campanhas = () => {
  const [campanhas, setCampanhas] = useState([
    {
      id: 1,
      nome: 'Produtividade 2025',
      objetivo: 'Promover soluções de automação inteligente para empresas',
      status: 'em_andamento',
      progresso: 75,
      criadaEm: '2025-01-15',
      temaPrincipal: 'Como a automação inteligente pode revolucionar sua produtividade',
      palavrasChave: ['automação', 'produtividade', 'tecnologia', 'eficiência'],
      tarefas: {
        total: 4,
        concluidas: 3,
        pendentes: 1
      },
      metricas: {
        impressoes: 12500,
        engajamento: 625,
        cliques: 250,
        conversoes: 15
      }
    },
    {
      id: 2,
      nome: 'Marketing Digital Trends',
      objetivo: 'Educar sobre tendências de marketing digital para 2025',
      status: 'concluida',
      progresso: 100,
      criadaEm: '2025-01-10',
      temaPrincipal: 'As 10 principais tendências de marketing digital para 2025',
      palavrasChave: ['marketing digital', 'tendências', 'estratégia', 'inovação'],
      tarefas: {
        total: 4,
        concluidas: 4,
        pendentes: 0
      },
      metricas: {
        impressoes: 18750,
        engajamento: 1125,
        cliques: 375,
        conversoes: 28
      }
    },
    {
      id: 3,
      nome: 'Transformação Digital',
      objetivo: 'Demonstrar benefícios da transformação digital para PMEs',
      status: 'planejamento',
      progresso: 0,
      criadaEm: '2025-01-20',
      temaPrincipal: 'Guia completo de transformação digital para pequenas empresas',
      palavrasChave: ['transformação digital', 'PME', 'tecnologia', 'crescimento'],
      tarefas: {
        total: 4,
        concluidas: 0,
        pendentes: 4
      },
      metricas: {
        impressoes: 0,
        engajamento: 0,
        cliques: 0,
        conversoes: 0
      }
    },
    {
      id: 4,
      nome: 'IA no Trabalho',
      objetivo: 'Explorar como a IA está transformando o ambiente de trabalho',
      status: 'pausada',
      progresso: 25,
      criadaEm: '2025-01-12',
      temaPrincipal: 'O futuro do trabalho: como a IA está redefinindo profissões',
      palavrasChave: ['inteligência artificial', 'trabalho', 'futuro', 'profissões'],
      tarefas: {
        total: 4,
        concluidas: 1,
        pendentes: 3
      },
      metricas: {
        impressoes: 3200,
        engajamento: 128,
        cliques: 64,
        conversoes: 3
      }
    }
  ])

  const [novaCampanha, setNovaCampanha] = useState({
    nome: '',
    objetivo: '',
    temaPrincipal: '',
    palavrasChave: ''
  })

  const [dialogAberto, setDialogAberto] = useState(false)

  const getStatusBadge = (status) => {
    switch (status) {
      case 'em_andamento':
        return <Badge className="bg-blue-100 text-blue-800">Em Andamento</Badge>
      case 'concluida':
        return <Badge className="bg-green-100 text-green-800">Concluída</Badge>
      case 'planejamento':
        return <Badge className="bg-yellow-100 text-yellow-800">Planejamento</Badge>
      case 'pausada':
        return <Badge className="bg-gray-100 text-gray-800">Pausada</Badge>
      default:
        return <Badge variant="outline">{status}</Badge>
    }
  }

  const getStatusIcon = (status) => {
    switch (status) {
      case 'em_andamento':
        return <Clock className="h-4 w-4 text-blue-500" />
      case 'concluida':
        return <CheckCircle className="h-4 w-4 text-green-500" />
      case 'pausada':
        return <AlertCircle className="h-4 w-4 text-gray-500" />
      default:
        return <Clock className="h-4 w-4 text-yellow-500" />
    }
  }

  const criarCampanha = () => {
    const nova = {
      id: campanhas.length + 1,
      ...novaCampanha,
      status: 'planejamento',
      progresso: 0,
      criadaEm: new Date().toISOString().split('T')[0],
      palavrasChave: novaCampanha.palavrasChave.split(',').map(p => p.trim()),
      tarefas: {
        total: 4,
        concluidas: 0,
        pendentes: 4
      },
      metricas: {
        impressoes: 0,
        engajamento: 0,
        cliques: 0,
        conversoes: 0
      }
    }

    setCampanhas([...campanhas, nova])
    setNovaCampanha({ nome: '', objetivo: '', temaPrincipal: '', palavrasChave: '' })
    setDialogAberto(false)
  }

  const executarCampanha = (id) => {
    setCampanhas(campanhas.map(campanha => {
      if (campanha.id === id && campanha.status === 'planejamento') {
        return { ...campanha, status: 'em_andamento' }
      }
      return campanha
    }))
  }

  const pausarCampanha = (id) => {
    setCampanhas(campanhas.map(campanha => {
      if (campanha.id === id && campanha.status === 'em_andamento') {
        return { ...campanha, status: 'pausada' }
      }
      return campanha
    }))
  }

  const formatarData = (data) => {
    return new Date(data).toLocaleDateString('pt-BR')
  }

  const calcularTaxaEngajamento = (metricas) => {
    if (metricas.impressoes === 0) return 0
    return ((metricas.engajamento / metricas.impressoes) * 100).toFixed(1)
  }

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex justify-between items-center">
        <div>
          <h1 className="text-3xl font-bold text-slate-900">Campanhas</h1>
          <p className="text-slate-600 mt-2">
            Gerencie suas campanhas de marketing automatizadas
          </p>
        </div>
        
        <Dialog open={dialogAberto} onOpenChange={setDialogAberto}>
          <DialogTrigger asChild>
            <Button>
              <Plus className="h-4 w-4 mr-2" />
              Nova Campanha
            </Button>
          </DialogTrigger>
          <DialogContent className="sm:max-w-[425px]">
            <DialogHeader>
              <DialogTitle>Criar Nova Campanha</DialogTitle>
              <DialogDescription>
                Defina os parâmetros para sua nova campanha de marketing
              </DialogDescription>
            </DialogHeader>
            <div className="grid gap-4 py-4">
              <div className="grid gap-2">
                <Label htmlFor="nome">Nome da Campanha</Label>
                <Input
                  id="nome"
                  value={novaCampanha.nome}
                  onChange={(e) => setNovaCampanha({...novaCampanha, nome: e.target.value})}
                  placeholder="Ex: Produtividade 2025"
                />
              </div>
              <div className="grid gap-2">
                <Label htmlFor="objetivo">Objetivo</Label>
                <Textarea
                  id="objetivo"
                  value={novaCampanha.objetivo}
                  onChange={(e) => setNovaCampanha({...novaCampanha, objetivo: e.target.value})}
                  placeholder="Descreva o objetivo principal da campanha"
                />
              </div>
              <div className="grid gap-2">
                <Label htmlFor="tema">Tema Principal</Label>
                <Input
                  id="tema"
                  value={novaCampanha.temaPrincipal}
                  onChange={(e) => setNovaCampanha({...novaCampanha, temaPrincipal: e.target.value})}
                  placeholder="Tema do conteúdo principal"
                />
              </div>
              <div className="grid gap-2">
                <Label htmlFor="palavras">Palavras-chave</Label>
                <Input
                  id="palavras"
                  value={novaCampanha.palavrasChave}
                  onChange={(e) => setNovaCampanha({...novaCampanha, palavrasChave: e.target.value})}
                  placeholder="palavra1, palavra2, palavra3"
                />
              </div>
            </div>
            <div className="flex justify-end space-x-2">
              <Button variant="outline" onClick={() => setDialogAberto(false)}>
                Cancelar
              </Button>
              <Button onClick={criarCampanha}>
                Criar Campanha
              </Button>
            </div>
          </DialogContent>
        </Dialog>
      </div>

      {/* Stats Overview */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        <Card>
          <CardContent className="p-4">
            <div className="flex items-center space-x-2">
              <Campaign className="h-5 w-5 text-blue-500" />
              <div>
                <p className="text-sm font-medium">Total de Campanhas</p>
                <p className="text-2xl font-bold">{campanhas.length}</p>
              </div>
            </div>
          </CardContent>
        </Card>
        
        <Card>
          <CardContent className="p-4">
            <div className="flex items-center space-x-2">
              <Clock className="h-5 w-5 text-yellow-500" />
              <div>
                <p className="text-sm font-medium">Em Andamento</p>
                <p className="text-2xl font-bold">
                  {campanhas.filter(c => c.status === 'em_andamento').length}
                </p>
              </div>
            </div>
          </CardContent>
        </Card>
        
        <Card>
          <CardContent className="p-4">
            <div className="flex items-center space-x-2">
              <CheckCircle className="h-5 w-5 text-green-500" />
              <div>
                <p className="text-sm font-medium">Concluídas</p>
                <p className="text-2xl font-bold">
                  {campanhas.filter(c => c.status === 'concluida').length}
                </p>
              </div>
            </div>
          </CardContent>
        </Card>
        
        <Card>
          <CardContent className="p-4">
            <div className="flex items-center space-x-2">
              <TrendingUp className="h-5 w-5 text-purple-500" />
              <div>
                <p className="text-sm font-medium">Taxa Sucesso</p>
                <p className="text-2xl font-bold">94%</p>
              </div>
            </div>
          </CardContent>
        </Card>
      </div>

      {/* Campaigns Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {campanhas.map((campanha) => (
          <Card key={campanha.id} className="hover:shadow-lg transition-shadow">
            <CardHeader>
              <div className="flex items-start justify-between">
                <div className="flex-1">
                  <div className="flex items-center space-x-2 mb-2">
                    {getStatusIcon(campanha.status)}
                    <CardTitle className="text-lg">{campanha.nome}</CardTitle>
                  </div>
                  <CardDescription className="text-sm">
                    {campanha.objetivo}
                  </CardDescription>
                </div>
                
                <DropdownMenu>
                  <DropdownMenuTrigger asChild>
                    <Button variant="ghost" size="sm">
                      <MoreVertical className="h-4 w-4" />
                    </Button>
                  </DropdownMenuTrigger>
                  <DropdownMenuContent align="end">
                    <DropdownMenuItem>
                      <Eye className="h-4 w-4 mr-2" />
                      Ver Detalhes
                    </DropdownMenuItem>
                    <DropdownMenuItem>
                      <Edit className="h-4 w-4 mr-2" />
                      Editar
                    </DropdownMenuItem>
                    {campanha.status === 'planejamento' && (
                      <DropdownMenuItem onClick={() => executarCampanha(campanha.id)}>
                        <Play className="h-4 w-4 mr-2" />
                        Executar
                      </DropdownMenuItem>
                    )}
                    {campanha.status === 'em_andamento' && (
                      <DropdownMenuItem onClick={() => pausarCampanha(campanha.id)}>
                        <Pause className="h-4 w-4 mr-2" />
                        Pausar
                      </DropdownMenuItem>
                    )}
                    <DropdownMenuItem className="text-red-600">
                      <Trash2 className="h-4 w-4 mr-2" />
                      Excluir
                    </DropdownMenuItem>
                  </DropdownMenuContent>
                </DropdownMenu>
              </div>
            </CardHeader>
            
            <CardContent className="space-y-4">
              {/* Status and Progress */}
              <div className="flex items-center justify-between">
                {getStatusBadge(campanha.status)}
                <span className="text-sm text-slate-500">
                  Criada em {formatarData(campanha.criadaEm)}
                </span>
              </div>

              {/* Progress Bar */}
              <div>
                <div className="flex justify-between text-sm mb-2">
                  <span>Progresso</span>
                  <span>{campanha.progresso}%</span>
                </div>
                <Progress value={campanha.progresso} className="h-2" />
              </div>

              {/* Tasks Summary */}
              <div className="bg-slate-50 p-3 rounded-lg">
                <div className="flex justify-between items-center mb-2">
                  <span className="text-sm font-medium">Tarefas</span>
                  <span className="text-xs text-slate-500">
                    {campanha.tarefas.concluidas}/{campanha.tarefas.total}
                  </span>
                </div>
                <div className="grid grid-cols-3 gap-2 text-center">
                  <div>
                    <p className="text-lg font-bold text-green-600">{campanha.tarefas.concluidas}</p>
                    <p className="text-xs text-slate-500">Concluídas</p>
                  </div>
                  <div>
                    <p className="text-lg font-bold text-yellow-600">{campanha.tarefas.pendentes}</p>
                    <p className="text-xs text-slate-500">Pendentes</p>
                  </div>
                  <div>
                    <p className="text-lg font-bold text-blue-600">{campanha.tarefas.total}</p>
                    <p className="text-xs text-slate-500">Total</p>
                  </div>
                </div>
              </div>

              {/* Metrics */}
              {campanha.status !== 'planejamento' && (
                <div className="bg-blue-50 p-3 rounded-lg">
                  <p className="text-sm font-medium mb-2">Métricas</p>
                  <div className="grid grid-cols-2 gap-4 text-center">
                    <div>
                      <p className="text-lg font-bold text-blue-600">
                        {campanha.metricas.impressoes.toLocaleString()}
                      </p>
                      <p className="text-xs text-slate-500">Impressões</p>
                    </div>
                    <div>
                      <p className="text-lg font-bold text-green-600">
                        {calcularTaxaEngajamento(campanha.metricas)}%
                      </p>
                      <p className="text-xs text-slate-500">Engajamento</p>
                    </div>
                    <div>
                      <p className="text-lg font-bold text-purple-600">
                        {campanha.metricas.cliques}
                      </p>
                      <p className="text-xs text-slate-500">Cliques</p>
                    </div>
                    <div>
                      <p className="text-lg font-bold text-orange-600">
                        {campanha.metricas.conversoes}
                      </p>
                      <p className="text-xs text-slate-500">Conversões</p>
                    </div>
                  </div>
                </div>
              )}

              {/* Keywords */}
              <div>
                <p className="text-sm font-medium mb-2">Palavras-chave</p>
                <div className="flex flex-wrap gap-1">
                  {campanha.palavrasChave.slice(0, 4).map((palavra, index) => (
                    <Badge key={index} variant="outline" className="text-xs">
                      {palavra}
                    </Badge>
                  ))}
                  {campanha.palavrasChave.length > 4 && (
                    <Badge variant="outline" className="text-xs">
                      +{campanha.palavrasChave.length - 4}
                    </Badge>
                  )}
                </div>
              </div>

              {/* Action Buttons */}
              <div className="flex space-x-2">
                {campanha.status === 'planejamento' && (
                  <Button 
                    size="sm" 
                    className="flex-1"
                    onClick={() => executarCampanha(campanha.id)}
                  >
                    <Play className="h-4 w-4 mr-2" />
                    Executar
                  </Button>
                )}
                {campanha.status === 'em_andamento' && (
                  <Button 
                    variant="outline" 
                    size="sm" 
                    className="flex-1"
                    onClick={() => pausarCampanha(campanha.id)}
                  >
                    <Pause className="h-4 w-4 mr-2" />
                    Pausar
                  </Button>
                )}
                <Button variant="outline" size="sm" className="flex-1">
                  <Eye className="h-4 w-4 mr-2" />
                  Detalhes
                </Button>
              </div>
            </CardContent>
          </Card>
        ))}
      </div>
    </div>
  )
}

export default Campanhas

