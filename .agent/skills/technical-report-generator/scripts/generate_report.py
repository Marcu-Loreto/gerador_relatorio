#!/usr/bin/env python3
"""
Technical Report Generator Script
Helps generate structured reports from test data and requirements.
"""
import sys
import json
from pathlib import Path
from datetime import datetime


def parse_test_results(file_path: str) -> dict:
    """Parse test results from various formats."""
    path = Path(file_path)
    content = path.read_text(encoding='utf-8')
    
    if path.suffix == '.json':
        data = json.loads(content)
        if isinstance(data, dict):
            return data
        return {"tests": data}
    elif path.suffix in ['.csv', '.md']:
        return {"raw_content": content, "format": path.suffix}
    else:
        return {"raw_content": content, "format": "text"}


def extract_metrics(test_data: dict) -> dict:
    """Extract key metrics from test data."""
    metrics = {
        "total": 0,
        "passed": 0,
        "failed": 0,
        "skipped": 0,
        "coverage": 0
    }
    
    if "tests" in test_data:
        tests = test_data["tests"]
        if isinstance(tests, list):
            metrics["total"] = len(tests)
            for test in tests:
                status = test.get("status", "").lower()
                if status in ["pass", "passed", "success"]:
                    metrics["passed"] += 1
                elif status in ["fail", "failed"]:
                    metrics["failed"] += 1
                elif status in ["skip", "skipped"]:
                    metrics["skipped"] += 1
    
    if metrics["total"] > 0:
        metrics["pass_rate"] = round((metrics["passed"] / metrics["total"]) * 100, 2)
    
    return metrics


def generate_report_template(product_name: str, test_results: dict) -> str:
    """Generate a report template with extracted data."""
    metrics = extract_metrics(test_results)
    
    template = f"""# Relatório Técnico - {product_name}

**Data de Geração:** {datetime.now().strftime('%Y-%m-%d')}

---

## 1. Resumo Executivo

**Status:** Em análise

**Métricas Extraídas:**
- Total de Testes: {metrics['total']}
- Aprovados: {metrics['passed']}
- Reprovados: {metrics['failed']}
- Taxa de Sucesso: {metrics.get('pass_rate', 'N/A')}%

*[Complete com análise dos resultados]*

---

## 2. Descrição do Produto

*[Adicionar informações do produto]*

---

## 3. Objetivos e KPIs

*[Definir objetivos e indicadores de sucesso]*

---

## 4. Estratégia de Testes

*[Documentar tipos de testes realizados]*

---

## 5. Resultados dos Testes

| Métrica | Valor |
|---------|-------|
| Total | {metrics['total']} |
| Aprovados | {metrics['passed'] |
| Reprovados | {metrics['failed']} |
| Taxa de Sucesso | {metrics.get('pass_rate', 'N/A')}% |

*[Adicionar análise detalhada]*

---

## 6. Análise Crítica

*[Preencher com insights]*

---

## 7. Conclusão

*[Avaliação final]*

---

## 8. Recomendações

*[Próximos passos]*

---

# Roteiro de Apresentação Executiva

## Slide 1: Contexto e Problema
- *[Bullet 1]*
- *[Bullet 2]*
- *[Bullet 3]*

## Slide 2: Solução/Produto
- *[Bullet 1]*
- *[Bullet 2]*
- *[Bullet 3]*

## Slide 3: Objetivos do Projeto
- *[Bullet 1]*
- *[Bullet 2]*
- *[Bullet 3]*

## Slide 4: Estratégia de Testes
- *[Bullet 1]*
- *[Bullet 2]*
- *[Bullet 3]*

## Slide 5: Resultados
- *[Bullet 1]*
- *[Bullet 2]*
- *[Bullet 3]*

## Slide 6: Análise Crítica
- *[Bullet 1]*
- *[Bullet 2]*
- *[Bullet 3]*

## Slide 7: Riscos
- *[Bullet 1]*
- *[Bullet 2]*
- *[Bullet 3]*

## Slide 8: Recomendação Executiva
- *[Bullet 1]*
- *[Bullet 2]*
- *[Bullet 3]*

## Slide 9: Próximos Passos
- *[Bullet 1]*
- *[Bullet 2]*
- *[Bullet 3]*
"""
    return template


def main():
    if len(sys.argv) < 3:
        print("Usage: python generate_report.py <product_name> <test_results_file> [output_file]")
        sys.exit(1)
    
    product_name = sys.argv[1]
    test_results_file = sys.argv[2]
    output_file = sys.argv[3] if len(sys.argv) > 3 else "relatorio_tecnico.md"
    
    print(f"Parsing test results from: {test_results_file}")
    test_data = parse_test_results(test_results_file)
    
    print(f"Generating report template for: {product_name}")
    report = generate_report_template(product_name, test_data)
    
    Path(output_file).write_text(report, encoding='utf-8')
    print(f"Report saved to: {output_file}")


if __name__ == "__main__":
    main()