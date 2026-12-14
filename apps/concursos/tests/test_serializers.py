"""Módulo tests/serializers/test_concurso_serializer."""

import pytest

from concursos.serializers import (
    ConcursoListSerializer,
    ConcursoSelectSerializer,
    ConcursoSerializer,
)

pytestmark = pytest.mark.django_db


def test_concurso_serializer_fields(concurso_analista):
    """Verifica concurso serializer fields."""
    serializer = ConcursoSerializer(concurso_analista)
    data = serializer.data
    assert "uuid" in data
    assert "nome" in data
    assert "cargos" in data
    assert "criado_em" in data
    assert "atualizado_em" in data
    assert data["nome"] == "Concurso de Analista"
    assert data["uuid"] == str(concurso_analista.uuid)
    assert len(data["cargos"]) == 1
    assert data["cargos"][0]["nome"] == "Analista de Sistemas"


def test_concurso_serializer_create(concurso_data):
    """Verifica concurso serializer create."""
    serializer = ConcursoSerializer(data=concurso_data)
    assert serializer.is_valid()
    concurso = serializer.save()
    assert concurso.nome == "Novo Concurso de Teste"
    assert concurso.cargos.count() == 1


def test_concurso_serializer_create_without_cargos(concurso_data_no_cargos):
    """Verifica concurso serializer create without cargos."""
    serializer = ConcursoSerializer(data=concurso_data_no_cargos)
    assert serializer.is_valid()
    concurso = serializer.save()
    assert concurso.nome == "Concurso Sem Cargos"
    assert concurso.cargos.count() == 0


def test_concurso_serializer_create_with_invalid_cargo_ids(
    concurso_data_invalid_cargo_ids,
):
    """Verifica concurso serializer create with invalid cargo ids."""
    serializer = ConcursoSerializer(data=concurso_data_invalid_cargo_ids)
    assert serializer.is_valid()
    concurso = serializer.save()
    assert concurso.nome == "Concurso com Cargo Inválido"
    assert concurso.cargos.count() == 0


def test_concurso_serializer_create_with_multiple_cargos(
    concurso_data_multiple_cargos,
):
    """Verifica concurso serializer create with multiple cargos."""
    serializer = ConcursoSerializer(data=concurso_data_multiple_cargos)
    assert serializer.is_valid()
    concurso = serializer.save()
    assert concurso.nome == "Concurso com Múltiplos Cargos"
    assert concurso.cargos.count() == 2


def test_concurso_serializer_update(concurso_analista, cargo_desenvolvedor):
    """Verifica concurso serializer update."""
    data = {
        "nome": "Concurso Atualizado",
        "cargos_ids": [str(cargo_desenvolvedor.uuid)],
    }
    serializer = ConcursoSerializer(concurso_analista, data=data, partial=True)
    assert serializer.is_valid()
    concurso = serializer.save()
    assert concurso.nome == "Concurso Atualizado"
    assert concurso.cargos.count() == 1
    assert cargo_desenvolvedor in concurso.cargos.all()


def test_concurso_serializer_update_clear_cargos(concurso_analista):
    """Verifica concurso serializer update clear cargos."""
    data = {"cargos_ids": []}
    serializer = ConcursoSerializer(concurso_analista, data=data, partial=True)
    assert serializer.is_valid()
    concurso = serializer.save()
    assert concurso.cargos.count() == 0


def test_concurso_serializer_validation_valid(concurso_data):
    """Verifica concurso serializer validation valid."""
    serializer = ConcursoSerializer(data=concurso_data)
    assert serializer.is_valid()


def test_concurso_serializer_validation_empty_nome():
    """Verifica concurso serializer validation empty nome."""
    serializer = ConcursoSerializer(
        data={"nome": "", "cargos_ids": ["invalid-uuid"]}
    )
    assert not serializer.is_valid()
    assert "nome" in serializer.errors


def test_concurso_serializer_validation_long_nome():
    """Verifica concurso serializer validation long nome."""
    data = {"nome": "A" * 201}
    serializer = ConcursoSerializer(data=data)
    assert not serializer.is_valid()
    assert "nome" in serializer.errors


def test_concurso_list_serializer_fields(concurso_analista):
    """Verifica concurso list serializer fields."""
    serializer = ConcursoListSerializer(concurso_analista)
    data = serializer.data
    assert "uuid" in data
    assert "nome" in data
    assert "cargos" in data
    assert "criado_em" not in data
    assert "atualizado_em" not in data
    assert data["nome"] == "Concurso de Analista"
    assert data["uuid"] == str(concurso_analista.uuid)
    assert len(data["cargos"]) == 1


def test_concurso_select_serializer_fields(concurso_analista):
    """Verifica concurso select serializer fields."""
    serializer = ConcursoSelectSerializer(concurso_analista)
    data = serializer.data
    assert "value" in data
    assert "label" in data
    assert "cargos" in data
    assert "uuid" not in data
    assert "nome" not in data
    assert data["value"] == str(concurso_analista.uuid)
    assert data["label"] == "Concurso de Analista"
    assert len(data["cargos"]) == 1


def test_concurso_serializer_cargos_ids_field(concurso_analista):
    """Verifica concurso serializer cargos ids field."""
    serializer = ConcursoSerializer(concurso_analista)
    data = serializer.data
    assert "cargos_ids" not in data
    data = {
        "nome": "Teste",
        "cargos_ids": [str(concurso_analista.cargos.first().uuid)],
        "numero_processo": "6016202200000010",
    }
    serializer = ConcursoSerializer(data=data)
    assert serializer.is_valid()


def test_concurso_serializer_nested_cargos(
    concurso_analista, cargo_desenvolvedor
):
    """Verifica concurso serializer nested cargos."""
    concurso_analista.cargos.add(cargo_desenvolvedor)
    serializer = ConcursoSerializer(concurso_analista)
    data = serializer.data
    assert len(data["cargos"]) == 2
    cargo_nomes = [cargo["nome"] for cargo in data["cargos"]]
    assert "Analista de Sistemas" in cargo_nomes
    assert "Desenvolvedor Backend" in cargo_nomes


def test_concurso_serializer_partial_update(concurso_analista):
    """Verifica concurso serializer partial update."""
    data = {"nome": "Nome Atualizado"}
    serializer = ConcursoSerializer(concurso_analista, data=data, partial=True)
    assert serializer.is_valid()
    concurso = serializer.save()
    assert concurso.nome == "Nome Atualizado"
    assert concurso.cargos.count() == 1


def test_concurso_serializer_create_with_empty_cargos_ids():
    """Verifica concurso serializer create with empty cargos ids."""
    data = {
        "nome": "Concurso Vazio",
        "cargos_ids": [],
        "numero_processo": "6016202200000011",
    }
    serializer = ConcursoSerializer(data=data)
    assert serializer.is_valid()
    concurso = serializer.save()
    assert concurso.nome == "Concurso Vazio"
    assert concurso.cargos.count() == 0


def test_concurso_serializer_update_with_none_cargos_ids(concurso_analista):
    """Verifica concurso serializer update with none cargos ids."""
    data = {"nome": "Nome Atualizado"}
    serializer = ConcursoSerializer(concurso_analista, data=data, partial=True)
    assert serializer.is_valid()
    concurso = serializer.save()
    assert concurso.nome == "Nome Atualizado"
    assert concurso.cargos.count() == 1


def test_concurso_serializer_invalid_uuid_format():
    """Verifica concurso serializer invalid uuid format."""
    data = {"nome": "Concurso Teste", "cargos_ids": ["invalid-uuid-format"]}
    serializer = ConcursoSerializer(data=data)
    assert not serializer.is_valid()
    assert "cargos_ids" in serializer.errors


def test_concurso_serializer_mixed_valid_invalid_cargos(cargo_analista):
    """Verifica concurso serializer mixed valid invalid cargos."""
    import uuid

    fake_uuid = uuid.uuid4()
    data = {
        "nome": "Concurso Misto",
        "cargos_ids": [str(cargo_analista.uuid), str(fake_uuid)],
        "numero_processo": "6016202200000012",
    }
    serializer = ConcursoSerializer(data=data)
    assert serializer.is_valid()
    concurso = serializer.save()
    assert concurso.nome == "Concurso Misto"
    assert concurso.cargos.count() == 1
    assert cargo_analista in concurso.cargos.all()


def test_concurso_serializer_cria_com_novos_campos(cargo_analista):
    """ConcursoSerializer persiste os campos novos no create."""
    from concursos.serializers import ConcursoSerializer

    serializer = ConcursoSerializer(
        data={
            "nome": "Concurso Serializer",
            "cargos_ids": [str(cargo_analista.uuid)],
            "banca_responsavel": "Cebraspe",
            "status": "INATIVO",
            "numero_processo": "6016202200779764",
            "data_autorizacao": "2026-01-10",
            "data_abertura": "2026-02-15",
            "classificacao_final": "2026-06-30",
            "link_edital": "https://exemplo.gov.br/edital.pdf",
            "habilitados_geral": 100,
            "habilitados_nna": 20,
            "habilitados_pcd": 5,
            "retificacoes": "Retificação 01/2026.",
            "data_homologacao": "2026-07-01",
            "data_prorrogacao": "2028-07-01",
            "vigencia_inicio": "2026-07-01",
            "vigencia_fim": "2028-07-01",
        }
    )
    assert serializer.is_valid(), serializer.errors
    concurso = serializer.save()
    assert concurso.banca_responsavel == "Cebraspe"
    assert concurso.status == "INATIVO"
    assert concurso.numero_processo == "6016202200779764"
    assert str(concurso.data_autorizacao) == "2026-01-10"
    assert str(concurso.data_abertura) == "2026-02-15"
    assert str(concurso.classificacao_final) == "2026-06-30"
    assert concurso.link_edital == "https://exemplo.gov.br/edital.pdf"
    assert concurso.habilitados_geral == 100
    assert concurso.habilitados_nna == 20
    assert concurso.habilitados_pcd == 5
    assert concurso.retificacoes == "Retificação 01/2026."
    assert str(concurso.data_homologacao) == "2026-07-01"
    assert str(concurso.data_prorrogacao) == "2028-07-01"
    assert str(concurso.vigencia_inicio) == "2026-07-01"
    assert str(concurso.vigencia_fim) == "2028-07-01"


def test_concurso_list_serializer_expoe_cargos_descricao(concurso_analista):
    """ConcursoListSerializer retorna cargos_descricao como 'codigo - nome'."""
    from concursos.serializers import ConcursoListSerializer

    data = ConcursoListSerializer(concurso_analista).data
    assert "cargos_descricao" in data
    assert data["cargos_descricao"] == ["0 - Analista de Sistemas"]
    assert "ano_edital" not in data
    assert "banca_responsavel" in data
    assert "status" in data
    assert "situacao" in data


def test_concurso_serializer_situacao_default_e_atualizacao(cargo_analista):
    """Situacao usa default INCOMPLETO no create e aceita atualização."""
    from concursos.serializers import ConcursoSerializer

    serializer = ConcursoSerializer(
        data={
            "nome": "Concurso Situacao",
            "cargos_ids": [str(cargo_analista.uuid)],
            "numero_processo": "6016202200000099",
        }
    )
    assert serializer.is_valid(), serializer.errors
    concurso = serializer.save()
    assert concurso.situacao == "INCOMPLETO"

    atualizacao = ConcursoSerializer(
        concurso, data={"situacao": "COMPLETO"}, partial=True
    )
    assert atualizacao.is_valid(), atualizacao.errors
    concurso = atualizacao.save()
    assert concurso.situacao == "COMPLETO"


def test_validate_numero_processo_rejeita_duplicado():
    """Numero de processo ja usado por outro concurso e rejeitado."""
    from concursos.models import Concurso

    Concurso.objects.create(nome="Concurso A", numero_processo="12345")

    serializer = ConcursoSerializer(
        data={"nome": "Concurso B", "numero_processo": "12345"}
    )
    assert serializer.is_valid() is False
    assert "numero_processo" in serializer.errors


def test_validate_numero_processo_permite_manter_proprio_na_edicao():
    """Concurso em edicao nao conflita com seu proprio numero_processo."""
    from concursos.models import Concurso

    concurso = Concurso.objects.create(
        nome="Concurso A", numero_processo="12345"
    )

    serializer = ConcursoSerializer(
        instance=concurso,
        data={"nome": "Concurso A Renomeado", "numero_processo": "12345"},
        partial=True,
    )
    assert serializer.is_valid() is True, serializer.errors


def test_validate_numero_processo_rejeita_vazio():
    """Numero de processo em branco nao e aceito pelo serializer."""
    serializer = ConcursoSerializer(
        data={"nome": "Concurso B", "numero_processo": ""}
    )
    assert serializer.is_valid() is False
    assert "numero_processo" in serializer.errors


def test_concurso_serializer_passo_default_atualizacao_e_validacao(
    cargo_analista,
):
    """Passo usa default 1, aceita 2 e 3 e rejeita valores inválidos."""
    serializer = ConcursoSerializer(
        data={
            "nome": "Concurso Passo",
            "cargos_ids": [str(cargo_analista.uuid)],
            "numero_processo": "6016202200000100",
        }
    )
    assert serializer.is_valid(), serializer.errors
    concurso = serializer.save()
    assert concurso.passo == 1

    for passo in (2, 3):
        atualizacao = ConcursoSerializer(
            concurso, data={"passo": passo}, partial=True
        )
        assert atualizacao.is_valid(), atualizacao.errors
        concurso = atualizacao.save()
        assert concurso.passo == passo

    invalido = ConcursoSerializer(concurso, data={"passo": 4}, partial=True)
    assert invalido.is_valid() is False
    assert "passo" in invalido.errors
