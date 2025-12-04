Programa: DFA Atu Bukak Padrao "101" iha String Binariu
Deskrisaun

Programa ne’e uza Deterministic Finite Automata (DFA) hodi verifika se string binariu iha padrao "101".

Input: string ne’ebé hetan letra 0 no 1 deit.

Output:

ACEITA → se padrao 101 hetan.

LA ACEITA → se padrao 101 la hetan.

Forma Trabalha Programa

Programa husu input string binariu husi usuariu.

Funasaun verifica_padrao_101(text) sei lê letra kada fila.

Automata iha tres estado principal:

q0: la hetan buat, estado inicial

q1: hetan 1 primeira letra padrao

q2: hetan 10 (dois letra primeira padrao)

Transisaun estado baseia letra ne’ebé lee:

husi q0 → letra 1 → muda ba q1

husi q1 → letra 0 → muda ba q2

husi q2 → letra 1 → padrao completo 101 hetan → diretu ACEITA

letra la kombini → estado reinisia segundu DFA

Se loop remata no padrao la hetan → LA ACEITA
