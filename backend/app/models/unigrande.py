from tortoise import fields, models


class PeriodoLetivo(models.Model):
    id = fields.IntField(pk=True)
    ano = fields.IntField()  # Exemplo: 2025
    semestre = fields.IntField()  # Exemplo: 1 ou 2
    data_inicio = fields.DateField()
    data_fim = fields.DateField()

    class Meta:
        table = "periodos_letivos"
        unique_together = (("ano", "semestre"),)
        indexes = (("ano", "semestre"),)

    def __str__(self):
        return f"{self.ano}/{self.semestre}"


class Professor(models.Model):
    idt_prof = fields.IntField(pk=True)
    mat_prof = fields.IntField(unique=True, null=True)  # matrícula opcional
    nom_prof = fields.CharField(max_length=50)

    class Meta:
        table = "professores"

    def __str__(self):
        return self.nom_prof


class Curso(models.Model):
    cod_curso = fields.IntField(pk=True)
    nom_curso = fields.CharField(max_length=40)
    tot_cred = fields.IntField()
    idt_prof = fields.ForeignKeyField(
        "models.Professor", related_name="cursos", null=True
    )

    class Meta:
        table = "cursos"

    def __str__(self):
        return self.nom_curso


class Disciplina(models.Model):
    cod_disc = fields.IntField(pk=True)
    nom_disc = fields.CharField(max_length=50)
    creditos = fields.IntField()
    tpo_disc = fields.CharField(max_length=1)  # E = Estágio, N = Normal
    horas_obrig = fields.IntField()
    limite_faltas = fields.IntField()

    class Meta:
        table = "disciplinas"

    def __str__(self):
        return self.nom_disc


class Matriz(models.Model):
    id = fields.IntField(pk=True)
    cod_disc = fields.ForeignKeyField("models.Disciplina", related_name="matrizes")
    cod_curso = fields.ForeignKeyField("models.Curso", related_name="matrizes")
    periodo = fields.IntField()

    class Meta:
        table = "matrizes"
        unique_together = (("cod_disc", "cod_curso"),)

    def __str__(self):
        return f"{self.cod_curso} - {self.cod_disc} (Período {self.periodo})"


class Turma(models.Model):
    id = fields.IntField(pk=True)
    ano = fields.IntField()
    semestre = fields.IntField()
    cod_disc = fields.ForeignKeyField("models.Disciplina", related_name="turmas")
    vagas = fields.IntField()
    idt_prof = fields.ForeignKeyField("models.Professor", related_name="turmas")

    class Meta:
        table = "turmas"
        indexes = (("ano", "semestre", "cod_disc"),)

    def __str__(self):
        return f"Turma {self.cod_disc} - {self.ano}/{self.semestre}"


class Aluno(models.Model):
    mat_alu = fields.IntField(pk=True)
    nom_alu = fields.CharField(max_length=50)
    tot_cred_alu = fields.IntField()
    data_nasc = fields.DateField()
    mgp = fields.DecimalField(max_digits=4, decimal_places=2)
    cod_curso = fields.ForeignKeyField("models.Curso", related_name="alunos")

    class Meta:
        table = "alunos"

    def __str__(self):
        return self.nom_alu


class Matricula(models.Model):
    id = fields.IntField(pk=True)
    ano = fields.IntField()
    semestre = fields.IntField()
    mat_alu = fields.ForeignKeyField("models.Aluno", related_name="matriculas")
    cod_disc = fields.ForeignKeyField("models.Disciplina", related_name="matriculas")

    nota_01 = fields.DecimalField(max_digits=4, decimal_places=2, null=True)
    nota_02 = fields.DecimalField(max_digits=4, decimal_places=2, null=True)
    nota_03 = fields.DecimalField(max_digits=4, decimal_places=2, null=True)

    faltas_01 = fields.IntField(null=True)
    faltas_02 = fields.IntField(null=True)
    faltas_03 = fields.IntField(null=True)

    class Meta:
        table = "matriculas"
        indexes = (("ano", "semestre", "mat_alu", "cod_disc"),)

    def __str__(self):
        return f"Matrícula {self.mat_alu_id} - {self.cod_disc_id}"


class Historico(models.Model):
    id = fields.IntField(pk=True)
    ano = fields.IntField()
    semestre = fields.IntField()
    mat_alu = fields.ForeignKeyField("models.Aluno", related_name="historicos")
    cod_disc = fields.ForeignKeyField("models.Disciplina", related_name="historicos")

    situacao = fields.CharField(max_length=2)  # AP, RP etc.
    media = fields.DecimalField(max_digits=4, decimal_places=2)
    faltas = fields.IntField()

    class Meta:
        table = "historicos"
        indexes = (("ano", "semestre", "mat_alu", "cod_disc"),)

    def __str__(self):
        return f"Histórico {self.mat_alu_id} - {self.cod_disc_id}"
