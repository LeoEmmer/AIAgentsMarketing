import { useState } from 'react'
import { 
  BarChart3, 
  TrendingUp, 
  Download, 
  Calendar,
  Filter,
  Eye,
  MousePointer,
  Share2,
  Target,
  DollarSign,
  Users
} from 'lucide-react'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card.jsx'
import { Badge } from '@/components/ui/badge.jsx'
import { Button } from '@/components/ui/button.jsx'
import { 
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from '@/components/ui/select.jsx'
import { 
  BarChart, 
  Bar, 
  XAxis, 
  YAxis, 
  CartesianGrid, 
  Tooltip, 
  ResponsiveContainer, 
  LineChart, 
  Line, 
  PieChart, 
  Pie, 
  Cell,
  AreaChart,
  Area
} from 'recharts'

const Relatorios = () => {
  const [periodoSelecionado, setPeriodoSelecionado] = useState('30d')
  const [plataformaSelecionada, setPlataformaSelecionada] = useState('todas')

  // Dados de performance por período
  const performanceData = [
    { periodo: 'Sem 1', impressoes: 8500, engajamento: 425, cliques: 170, conversoes: 12 },
    { periodo: 'Sem 2', impressoes: 12300, engajamento: 615, cliques: 246, conversoes: 18 },
    { periodo: 'Sem 3', impressoes: 15600, engajamento: 780, cliques: 312, conversoes: 25 },
    { periodo: 'Sem 4', impressoes: 18900, engajamento: 945, cliques: 378, conversoes: 31 }
  ]

  // Dados de engajamento por plataforma
  const engajamentoPorPlataforma = [
    { plataforma: 'LinkedIn', impressoes: 15000, engajamento: 1200, taxa: 8.0 },
    { plataforma: 'Twitter', impressoes: 22000, engajamento: 1540, taxa: 7.0 },
    { plataforma: 'Facebook', impressoes: 18000, engajamento: 1080, taxa: 6.0 },
    { plataforma: 'Blog', impressoes: 8500, engajamento: 765, taxa: 9.0 }
  ]

  // Dados de conversão por tipo de conteúdo
  const conversaoPorTipo = [
    { tipo: 'Artigos Técnicos', conversoes: 45, taxa: 3.2 },
    { tipo: 'Casos de Sucesso', conversoes: 38, taxa: 4.1 },
    { tipo: 'Guias Práticos', conversoes: 52, taxa: 2.8 },
    { tipo: 'Infográficos', conversoes: 29, taxa: 2.1 }
  ]

  // Dados de ROI por campanha
  const roiData = [
    { campanha: 'Produtividade 2025', investimento: 1200, receita: 4800, roi: 300 },
    { campanha: 'Marketing Trends', investimento: 800, receita: 3600, roi: 350 },
    { campanha: 'Transformação Digital', investimento: 1500, receita: 5250, roi: 250 },
    { campanha: 'IA no Trabalho', investimento: 600, receita: 1800, roi: 200 }
  ]

  // Dados de funil de conversão
  const funnelData = [
    { etapa: 'Impressões', valor: 63500, percentual: 100 },
    { etapa: 'Cliques', valor: 3175, percentual: 5.0 },
    { etapa: 'Visitantes', valor: 2540, percentual: 4.0 },
    { etapa: 'Leads', valor: 508, percentual: 0.8 },
    { etapa: 'Conversões', valor: 86, percentual: 0.14 }
  ]

  const cores = ['#3b82f6', '#10b981', '#f59e0b', '#ef4444', '#8b5cf6']

  const formatarMoeda = (valor) => {
    return new Intl.NumberFormat('pt-BR', {
      style: 'currency',
      currency: 'BRL'
    }).format(valor)
  }

  const formatarNumero = (valor) => {
    return new Intl.NumberFormat('pt-BR').format(valor)
  }

  const calcularCrescimento = (atual, anterior) => {
    if (anterior === 0) return 0
    return ((atual - anterior) / anterior * 100).toFixed(1)
  }

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex justify-between items-center">
        <div>
          <h1 className="text-3xl font-bold text-slate-900">Relatórios</h1>
          <p className="text-slate-600 mt-2">
            Análise detalhada do desempenho das suas campanhas
          </p>
        </div>
        
        <div className="flex space-x-2">
          <Select value={periodoSelecionado} onValueChange={setPeriodoSelecionado}>
            <SelectTrigger className="w-32">
              <SelectValue />
            </SelectTrigger>
            <SelectContent>
              <SelectItem value="7d">7 dias</SelectItem>
              <SelectItem value="30d">30 dias</SelectItem>
              <SelectItem value="90d">90 dias</SelectItem>
              <SelectItem value="1y">1 ano</SelectItem>
            </SelectContent>
          </Select>
          
          <Button variant="outline">
            <Download className="h-4 w-4 mr-2" />
            Exportar
          </Button>
        </div>
      </div>

      {/* KPIs Overview */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Total de Impressões</CardTitle>
            <Eye className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">63.5K</div>
            <p className="text-xs text-muted-foreground">
              <span className="text-green-600">+12.5%</span> vs período anterior
            </p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Taxa de Engajamento</CardTitle>
            <Share2 className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">7.2%</div>
            <p className="text-xs text-muted-foreground">
              <span className="text-green-600">+0.8%</span> vs período anterior
            </p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Taxa de Conversão</CardTitle>
            <Target className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">2.7%</div>
            <p className="text-xs text-muted-foreground">
              <span className="text-green-600">+0.3%</span> vs período anterior
            </p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">ROI Médio</CardTitle>
            <DollarSign className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">275%</div>
            <p className="text-xs text-muted-foreground">
              <span className="text-green-600">+25%</span> vs período anterior
            </p>
          </CardContent>
        </Card>
      </div>

      {/* Performance Trends */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <Card>
          <CardHeader>
            <CardTitle>Tendência de Performance</CardTitle>
            <CardDescription>
              Evolução das métricas principais ao longo do tempo
            </CardDescription>
          </CardHeader>
          <CardContent>
            <ResponsiveContainer width="100%" height={300}>
              <AreaChart data={performanceData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="periodo" />
                <YAxis />
                <Tooltip formatter={(value, name) => [formatarNumero(value), name]} />
                <Area 
                  type="monotone" 
                  dataKey="impressoes" 
                  stackId="1" 
                  stroke="#3b82f6" 
                  fill="#3b82f6" 
                  fillOpacity={0.6}
                  name="Impressões"
                />
                <Area 
                  type="monotone" 
                  dataKey="engajamento" 
                  stackId="2" 
                  stroke="#10b981" 
                  fill="#10b981" 
                  fillOpacity={0.6}
                  name="Engajamento"
                />
              </AreaChart>
            </ResponsiveContainer>
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardTitle>Engajamento por Plataforma</CardTitle>
            <CardDescription>
              Comparação de performance entre diferentes canais
            </CardDescription>
          </CardHeader>
          <CardContent>
            <ResponsiveContainer width="100%" height={300}>
              <BarChart data={engajamentoPorPlataforma}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="plataforma" />
                <YAxis />
                <Tooltip formatter={(value, name) => [formatarNumero(value), name]} />
                <Bar dataKey="engajamento" fill="#3b82f6" name="Engajamento" />
              </BarChart>
            </ResponsiveContainer>
          </CardContent>
        </Card>
      </div>

      {/* ROI and Conversion Analysis */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <Card>
          <CardHeader>
            <CardTitle>ROI por Campanha</CardTitle>
            <CardDescription>
              Retorno sobre investimento de cada campanha
            </CardDescription>
          </CardHeader>
          <CardContent>
            <div className="space-y-4">
              {roiData.map((item, index) => (
                <div key={index} className="flex items-center justify-between p-3 bg-slate-50 rounded-lg">
                  <div className="flex-1">
                    <p className="font-medium text-sm">{item.campanha}</p>
                    <p className="text-xs text-slate-500">
                      Investimento: {formatarMoeda(item.investimento)}
                    </p>
                  </div>
                  <div className="text-right">
                    <p className="font-bold text-green-600">{item.roi}%</p>
                    <p className="text-xs text-slate-500">
                      {formatarMoeda(item.receita)}
                    </p>
                  </div>
                </div>
              ))}
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardTitle>Conversão por Tipo</CardTitle>
            <CardDescription>
              Performance de diferentes tipos de conteúdo
            </CardDescription>
          </CardHeader>
          <CardContent>
            <ResponsiveContainer width="100%" height={250}>
              <PieChart>
                <Pie
                  data={conversaoPorTipo}
                  cx="50%"
                  cy="50%"
                  innerRadius={40}
                  outerRadius={80}
                  paddingAngle={5}
                  dataKey="conversoes"
                >
                  {conversaoPorTipo.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={cores[index % cores.length]} />
                  ))}
                </Pie>
                <Tooltip formatter={(value) => [value, 'Conversões']} />
              </PieChart>
            </ResponsiveContainer>
            <div className="mt-4 space-y-2">
              {conversaoPorTipo.map((item, index) => (
                <div key={index} className="flex items-center justify-between text-sm">
                  <div className="flex items-center space-x-2">
                    <div 
                      className="w-3 h-3 rounded-full" 
                      style={{ backgroundColor: cores[index % cores.length] }}
                    />
                    <span>{item.tipo}</span>
                  </div>
                  <span className="font-medium">{item.conversoes}</span>
                </div>
              ))}
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardTitle>Funil de Conversão</CardTitle>
            <CardDescription>
              Jornada do usuário desde impressão até conversão
            </CardDescription>
          </CardHeader>
          <CardContent>
            <div className="space-y-3">
              {funnelData.map((etapa, index) => (
                <div key={index} className="relative">
                  <div className="flex justify-between items-center mb-1">
                    <span className="text-sm font-medium">{etapa.etapa}</span>
                    <span className="text-sm text-slate-500">{etapa.percentual}%</span>
                  </div>
                  <div className="w-full bg-slate-200 rounded-full h-2">
                    <div 
                      className="bg-blue-600 h-2 rounded-full transition-all duration-300"
                      style={{ width: `${etapa.percentual}%` }}
                    />
                  </div>
                  <div className="text-right mt-1">
                    <span className="text-xs text-slate-600">
                      {formatarNumero(etapa.valor)}
                    </span>
                  </div>
                </div>
              ))}
            </div>
          </CardContent>
        </Card>
      </div>

      {/* Detailed Performance Table */}
      <Card>
        <CardHeader>
          <CardTitle>Performance Detalhada por Plataforma</CardTitle>
          <CardDescription>
            Métricas completas de todas as plataformas no período selecionado
          </CardDescription>
        </CardHeader>
        <CardContent>
          <div className="overflow-x-auto">
            <table className="w-full text-sm">
              <thead>
                <tr className="border-b">
                  <th className="text-left p-2">Plataforma</th>
                  <th className="text-right p-2">Impressões</th>
                  <th className="text-right p-2">Engajamento</th>
                  <th className="text-right p-2">Taxa Eng.</th>
                  <th className="text-right p-2">Cliques</th>
                  <th className="text-right p-2">CTR</th>
                  <th className="text-right p-2">Conversões</th>
                  <th className="text-right p-2">Taxa Conv.</th>
                </tr>
              </thead>
              <tbody>
                {engajamentoPorPlataforma.map((plataforma, index) => (
                  <tr key={index} className="border-b hover:bg-slate-50">
                    <td className="p-2 font-medium">{plataforma.plataforma}</td>
                    <td className="p-2 text-right">{formatarNumero(plataforma.impressoes)}</td>
                    <td className="p-2 text-right">{formatarNumero(plataforma.engajamento)}</td>
                    <td className="p-2 text-right">
                      <Badge variant="outline" className="text-green-600">
                        {plataforma.taxa}%
                      </Badge>
                    </td>
                    <td className="p-2 text-right">{Math.round(plataforma.impressoes * 0.05)}</td>
                    <td className="p-2 text-right">5.0%</td>
                    <td className="p-2 text-right">{Math.round(plataforma.impressoes * 0.001)}</td>
                    <td className="p-2 text-right">2.0%</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </CardContent>
      </Card>

      {/* Insights and Recommendations */}
      <Card>
        <CardHeader>
          <CardTitle>Insights e Recomendações</CardTitle>
          <CardDescription>
            Análise automática dos dados e sugestões de otimização
          </CardDescription>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div className="space-y-3">
              <h4 className="font-medium text-green-600">✅ Pontos Fortes</h4>
              <ul className="space-y-2 text-sm">
                <li className="flex items-start space-x-2">
                  <TrendingUp className="h-4 w-4 text-green-500 mt-0.5" />
                  <span>LinkedIn apresenta a maior taxa de engajamento (8.0%)</span>
                </li>
                <li className="flex items-start space-x-2">
                  <TrendingUp className="h-4 w-4 text-green-500 mt-0.5" />
                  <span>Casos de sucesso têm a melhor taxa de conversão (4.1%)</span>
                </li>
                <li className="flex items-start space-x-2">
                  <TrendingUp className="h-4 w-4 text-green-500 mt-0.5" />
                  <span>ROI médio de 275% supera benchmark do setor</span>
                </li>
              </ul>
            </div>
            
            <div className="space-y-3">
              <h4 className="font-medium text-orange-600">🎯 Oportunidades</h4>
              <ul className="space-y-2 text-sm">
                <li className="flex items-start space-x-2">
                  <Target className="h-4 w-4 text-orange-500 mt-0.5" />
                  <span>Aumentar investimento em conteúdo para LinkedIn</span>
                </li>
                <li className="flex items-start space-x-2">
                  <Target className="h-4 w-4 text-orange-500 mt-0.5" />
                  <span>Criar mais casos de sucesso para melhorar conversão</span>
                </li>
                <li className="flex items-start space-x-2">
                  <Target className="h-4 w-4 text-orange-500 mt-0.5" />
                  <span>Otimizar funil para reduzir perda entre cliques e conversões</span>
                </li>
              </ul>
            </div>
          </div>
        </CardContent>
      </Card>
    </div>
  )
}

export default Relatorios

