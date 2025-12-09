import pandas as pd
from openai import OpenAI
import os

class CreditAnalysisAgent:
    """
    Agente responsável por orquestrar a análise de crédito:
    1. Calcula KPIs determinísticos (Math Engine).
    2. Gera análise qualitativa via LLM (AI Engine).
    """
    
    def __init__(self, data_json, api_key=None):
        self.raw_data = data_json
        self.kpis = {}
        # Se houver chave, inicia o cliente. Se não, operamos em modo Mock.
        self.client = OpenAI(api_key=api_key) if api_key else None

    def _calculate_ratios(self):
        """Etapa Matemática: Gera índices financeiros via Pandas"""
        fin = self.raw_data['financials']
        op = self.raw_data['operation']
        
        # DataFrame para garantir precisão e facilitar expansão futura
        df = pd.DataFrame([fin])
        
        # 1. Liquidez Corrente (Capacidade de pagar curto prazo)
        self.kpis['liquidez_corrente'] = round(df['ativo_circulante'] / df['passivo_circulante'], 2).item()
        
        # 2. Margem EBITDA (Eficiência operacional)
        self.kpis['margem_ebitda'] = round((df['ebitda'] / df['receita_liquida']) * 100, 1).item()
        
        # 3. Alavancagem (Dívida Líquida / EBITDA)
        divida_liq = df['divida_total'] - df['disponivel']
        self.kpis['alavancagem'] = round(divida_liq / df['ebitda'], 2).item()
        
        # 4. Exposição (Quanto essa duplicata representa do PL)
        self.kpis['exposicao_pl'] = round((op['valor_solicitado'] / df['patrimonio_liquido']) * 100, 2).item()

        return self.kpis

    def _generate_ai_report(self):
        """Etapa Generativa: Cria o parecer textual"""
        
        prompt_user = f"""
        Aja como um Analista de Risco Sênior. Escreva um Memo de Crédito para:
        Empresa: {self.raw_data['company_name']}
        Setor: {self.raw_data['industry']}
        
        KPIs Financeiros Calculados:
        - Liquidez Corrente: {self.kpis['liquidez_corrente']} (Mercado ref: 1.5)
        - Alavancagem: {self.kpis['alavancagem']}x EBITDA (Mercado ref: 3.5x)
        - Margem EBITDA: {self.kpis['margem_ebitda']}%
        
        Operação:
        - Valor: R$ {self.raw_data['operation']['valor_solicitado']}
        - Impacto no PL: {self.kpis['exposicao_pl']}%
        
        Estrutura da Resposta:
        1. Parecer (Aprovar/Reprovar/Mitigar).
        2. Análise dos Indicadores (Destaque o maior risco e o maior ponto forte).
        3. Conclusão sucinta.
        """

        # Se tiver chave configurada, chama a OpenAI real
        if self.client:
            try:
                response = self.client.chat.completions.create(
                    model="gpt-4o", 
                    messages=[{"role": "user", "content": prompt_user}],
                    temperature=0.2
                )
                return response.choices[0].message.content
            except Exception as e:
                return f"Erro na API da OpenAI: {e}"
        
        # MOCK (Caso o usuário não tenha chave na hora)
        else:
            return f"""
            ⚠️ [MODO DEMONSTRAÇÃO - SEM API KEY]
            
            **Resultado: APROVAÇÃO RECOMENDADA**
            
            **Análise dos Indicadores:**
            O destaque positivo é a Liquidez de {self.kpis['liquidez_corrente']}, indicando boa saúde de caixa.
            O ponto de atenção é a alavancagem de {self.kpis['alavancagem']}x, mas está dentro do aceitável para o setor {self.raw_data['industry']}.
            
            **Conclusão:**
            A operação de R$ {self.raw_data['operation']['valor_solicitado']} tem baixo impacto no patrimônio ({self.kpis['exposicao_pl']}%) e deve ser liquidada sem problemas.
            """

    def analyze(self):
        """Método público que roda o pipeline completo"""
        self._calculate_ratios()
        report = self._generate_ai_report()
        return self.kpis, report