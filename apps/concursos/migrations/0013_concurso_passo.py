"""Adiciona o campo ``passo`` ao modelo Concurso."""

from django.db import migrations, models


class Migration(migrations.Migration):
    """Adiciona campo ``passo`` com valores 1, 2 e 3."""

    dependencies = [
        ("concursos", "0012_remove_cargos_novo"),
    ]

    operations = [
        migrations.AddField(
            model_name="concurso",
            name="passo",
            field=models.PositiveSmallIntegerField(
                choices=[
                    (1, "Identificação do concurso"),
                    (2, "Publicações e resultados"),
                    (3, "Vigência"),
                ],
                default=1,
                verbose_name="Passo do Cadastro",
            ),
        ),
    ]
