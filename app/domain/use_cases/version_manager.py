from typing import Dict, Any
from datetime import datetime


class ScreenVersionManager:
    """Gerenciador de versões de telas"""
    
    def __init__(self):
        self.version_configs = {
            "v1": {
                "home": self._home_v1_transformer,
                "dashboard": self._dashboard_v1_transformer,
                "receitas": self._receitas_v1_transformer,
                "despesas": self._despesas_v1_transformer,
                "investimentos": self._investimentos_v1_transformer,
            },
            "v2": {
                "home": self._home_v2_transformer,
                "dashboard": self._dashboard_v2_transformer,
                "receitas": self._receitas_v2_transformer,
                "despesas": self._despesas_v2_transformer,
                "investimentos": self._investimentos_v2_transformer,
            }
        }
    
    def transform_data(self, screen_name: str, version: str, raw_data: Dict[str, Any]) -> Dict[str, Any]:
        """Transforma os dados de acordo com a versão da tela"""
        transformer = self.version_configs.get(version, {}).get(screen_name)
        
        if transformer:
            return transformer(raw_data)
        
        # Fallback para v1 se a versão não existir
        transformer = self.version_configs.get("v1", {}).get(screen_name)
        if transformer:
            return transformer(raw_data)
        
        # Se não houver transformer, retorna os dados originais
        return raw_data
    
    def _home_v1_transformer(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Transformer para tela home v1"""
        return {
            "user_info": data.get("user", {}),
            "summary": data.get("financial_summary", {}),
            "recent_transactions": data.get("transactions", [])[:5],
            "version": "v1"
        }
    
    def _home_v2_transformer(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Transformer para tela home v2"""
        return {
            "profile": data.get("user", {}),
            "dashboard_data": data.get("financial_summary", {}),
            "activity_feed": data.get("transactions", [])[:10],
            "recommendations": data.get("recommendations", []),
            "version": "v2"
        }
    
    def _dashboard_v1_transformer(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Transformer para dashboard v1"""
        return {
            "charts": data.get("charts", {}),
            "metrics": data.get("metrics", {}),
            "period": data.get("period", "month"),
            "version": "v1"
        }
    
    def _dashboard_v2_transformer(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Transformer para dashboard v2 - com widgets customizáveis"""
        return {
            "widgets": data.get("widgets", []),
            "layouts": data.get("layouts", {}),
            "user_preferences": data.get("preferences", {}),
            "version": "v2"
        }
    
    def _receitas_v1_transformer(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Transformer para receitas v1"""
        return {
            "income_list": data.get("incomes", []),
            "categories": data.get("income_categories", []),
            "total": data.get("total_income", 0),
            "version": "v1"
        }
    
    def _receitas_v2_transformer(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Transformer para receitas v2 - com análise detalhada"""
        return {
            "income_analytics": data.get("income_analytics", {}),
            "predictions": data.get("income_predictions", {}),
            "categorized_data": data.get("categorized_incomes", {}),
            "version": "v2"
        }
    
    def _despesas_v1_transformer(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Transformer para despesas v1"""
        return {
            "expense_list": data.get("expenses", []),
            "categories": data.get("expense_categories", []),
            "total": data.get("total_expenses", 0),
            "version": "v1"
        }
    
    def _despesas_v2_transformer(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Transformer para despesas v2 - com insights"""
        return {
            "expense_analytics": data.get("expense_analytics", {}),
            "spending_patterns": data.get("spending_patterns", {}),
            "budget_analysis": data.get("budget_analysis", {}),
            "version": "v2"
        }
    
    def _investimentos_v1_transformer(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Transformer para investimentos v1"""
        return {
            "portfolio": data.get("investments", []),
            "performance": data.get("performance", {}),
            "total_value": data.get("total_portfolio_value", 0),
            "version": "v1"
        }
    
    def _investimentos_v2_transformer(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Transformer para investimentos v2 - com análise avançada"""
        return {
            "portfolio_analysis": data.get("portfolio_analysis", {}),
            "risk_assessment": data.get("risk_assessment", {}),
            "market_trends": data.get("market_trends", {}),
            "recommendations": data.get("investment_recommendations", []),
            "version": "v2"
        }