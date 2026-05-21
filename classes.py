class Colaborador():
    def __init__(self,nome,idade,cargo,salario,dataadmissao):
        self.nome = nome
        self.idade = idade
        self.cargo = cargo
        self.salario = salario
        self.admissao = dataadmissao
        
    def __str__(self):
        return f'{self.nome};{self.idade};{self.cargo};{self.salario};{self.admissao}\n'