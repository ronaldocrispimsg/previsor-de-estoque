"""
backend/app/routes/dashboard.py
Rotas RESTful para agregação e estatísticas do Dashboard Executivo do Gestor.
"""

from datetime import date, timedelta
from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy import func
from sqlalchemy.orm import Session
from backend.app.database import get_db
from backend.app.models.produto import Produto
from backend.app.models.venda import Venda
from backend.app.schemas.dashboard import (
    DashboardStatsResponse,
    GraficoCategoria,
    GraficoPonto,
    ProdutoDestaque,
)
from backend.app.services.alert_service import gerar_alertas_estoque
from backend.app.services.forecasting import prever_demanda_produto

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])


@router.get("/stats", response_model=DashboardStatsResponse)
def obter_stats_dashboard(db: Session = Depends(get_db)):
    hoje = date.today()
    trinta_dias_atras = hoje - timedelta(days=30)

    total_produtos = db.query(Produto).count()

    # Vendas e faturamento nos últimos 30 dias
    vendas_30d = db.query(
        func.coalesce(func.sum(Venda.quantidade), 0),
        func.coalesce(func.sum(Venda.quantidade * Venda.preco), 0.0)
    ).filter(Venda.data >= trinta_dias_atras).first()

    total_qtd_30d = int(vendas_30d[0])
    total_faturamento_30d = float(vendas_30d[1])

    # Contagem de alertas ativos
    alertas = gerar_alertas_estoque(db, horizonte_dias=15)
    alertas_ruptura = sum(1 for a in alertas if a.tipo_alerta in ["RUPTURA", "ATENCAO"])
    alertas_excesso = sum(1 for a in alertas if a.tipo_alerta == "EXCESSO")

    # Amostra de acurácia média e cálculo de produtos em alta
    produtos = db.query(Produto).all()
    acuracias = []
    previsoes_calculadas = []

    for p in produtos:
        v_prod = db.query(Venda).filter(Venda.id_produto == p.id_produto).all()
        if v_prod:
            prev = prever_demanda_produto(p, v_prod, horizonte_dias=15)
            acuracias.append(prev.metricas.acuracia_estimada)
            previsoes_calculadas.append((p, prev))

    acuracia_media = round(sum(acuracias) / len(acuracias), 1) if acuracias else None

    # Top 5 produtos com maior demanda projetada
    previsoes_calculadas.sort(key=lambda item: item[1].resumo.demanda_prevista, reverse=True)
    produtos_em_alta = [
        ProdutoDestaque(
            id_produto=item[0].id_produto,
            nome=item[0].nome,
            categoria=item[0].categoria,
            valor=item[1].resumo.demanda_prevista,
            detalhe=f"{item[1].resumo.demanda_prevista} un previstas ({item[1].resumo.status_risco})"
        )
        for item in previsoes_calculadas[:5]
    ]

    # Top 5 produtos com maior urgência de reposição (menor estoque em relação à demanda)
    urgentes = [a for a in alertas if a.tipo_alerta in ["RUPTURA", "ATENCAO"]]
    alertas_urgentes = [
        ProdutoDestaque(
            id_produto=a.id_produto,
            nome=a.nome_produto,
            categoria=a.categoria,
            valor=a.dias_cobertura_estoque,
            detalhe=f"Cobre {a.dias_cobertura_estoque} dias (Comprar +{int(a.quantidade_sugerida)} un)"
        )
        for a in urgentes[:5]
    ]

    receita_risco_ruptura = sum(
        a.impacto_financeiro_estimado for a in alertas if a.tipo_alerta == "RUPTURA"
    )
    reducao_estimada_perdas_pct = (
        round(min(100.0, (receita_risco_ruptura / total_faturamento_30d) * 100.0), 1)
        if total_faturamento_30d > 0
        else 0.0
    )

    return DashboardStatsResponse(
        total_produtos=total_produtos,
        total_vendas_30d=total_qtd_30d,
        receita_estimada_30d=round(total_faturamento_30d, 2),
        acuracia_media_modelo=acuracia_media,
        alertas_ruptura=alertas_ruptura,
        alertas_excesso=alertas_excesso,
        reducao_estimada_perdas_pct=reducao_estimada_perdas_pct,
        produtos_em_alta=produtos_em_alta,
        alertas_urgentes=alertas_urgentes
    )


@router.get("/grafico-vendas", response_model=List[GraficoPonto])
def obter_grafico_vendas_geral(db: Session = Depends(get_db)):
    hoje = date.today()
    inicio = hoje - timedelta(days=60)

    vendas = db.query(
        Venda.data,
        func.sum(Venda.quantidade)
    ).filter(Venda.data >= inicio).group_by(Venda.data).order_by(Venda.data).all()

    mapa_vendas = {v[0]: float(v[1]) for v in vendas}

    resultado: List[GraficoPonto] = []
    data_cursor = inicio
    while data_cursor <= hoje:
        qtd_real = mapa_vendas.get(data_cursor, 0.0)
        resultado.append(
            GraficoPonto(
                label=data_cursor.strftime("%d/%m"),
                valor_real=qtd_real,
                valor_previsto=None
            )
        )
        data_cursor += timedelta(days=2)

    produtos = db.query(Produto).all()
    previsao_por_dia: dict[str, float] = {}

    for p in produtos:
        v_prod = db.query(Venda).filter(Venda.id_produto == p.id_produto).all()
        if not v_prod:
            continue
        prev = prever_demanda_produto(p, v_prod, horizonte_dias=15, data_referencia=hoje)
        for pt in prev.serie_temporal:
            if pt.demanda_prevista is not None:
                previsao_por_dia[pt.data] = previsao_por_dia.get(pt.data, 0.0) + pt.demanda_prevista

    for i in range(1, 16):
        dia_futuro = hoje + timedelta(days=i)
        chave_iso = dia_futuro.isoformat()
        if chave_iso in previsao_por_dia:
            resultado.append(
                GraficoPonto(
                    label=dia_futuro.strftime("%d/%m"),
                    valor_real=None,
                    valor_previsto=round(previsao_por_dia[chave_iso], 1)
                )
            )

    return resultado


@router.get("/grafico-categorias", response_model=List[GraficoCategoria])
def obter_grafico_categorias(db: Session = Depends(get_db)):
    hoje = date.today()
    sessenta_dias_atras = hoje - timedelta(days=60)

    registros = db.query(
        Produto.categoria,
        func.sum(Venda.quantidade),
        func.sum(Venda.quantidade * Venda.preco)
    ).join(Venda, Produto.id_produto == Venda.id_produto)\
     .filter(Venda.data >= sessenta_dias_atras)\
     .group_by(Produto.categoria).all()

    total_geral_vendas = sum(r[1] for r in registros) or 1

    resultado: List[GraficoCategoria] = []
    for cat, qtd, faturamento in registros:
        pct = round((qtd / total_geral_vendas) * 100, 1)
        resultado.append(
            GraficoCategoria(
                categoria=cat,
                total_vendas=int(qtd),
                faturamento=round(float(faturamento), 2),
                participacao_pct=pct
            )
        )

    resultado.sort(key=lambda x: x.total_vendas, reverse=True)
    return resultado
