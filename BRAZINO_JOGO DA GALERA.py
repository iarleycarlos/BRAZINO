import random

# --- CONFIGURAÇÕES GLOBAIS (Estado do Jogo) ---
META_DA_CASA = 100.00
saldo_da_casa = 0.00

# --- FUNÇÕES BÁSICAS (Sem Alteração) ---
def lanca_moeda():
    """Retorna 'Cara' ou 'Coroa' de forma 100% aleatória."""
    return random.choice(['Cara', 'Coroa'])

def get_mensagem_motivacional():
    """Retorna uma mensagem motivacional aleatória."""
    mensagens = [
        "A resiliência é a chave. Continue em frente!",
        "Não desista agora, o próximo giro pode ser o seu.",
        "Aprender com as perdas faz parte do jogo. Tente mais uma vez!",
        "Lembre-se: grandes vitórias vêm após alguns tropeços."
    ]
    return random.choice(mensagens)

# --- FUNÇÃO DE JOGO (ALTERADA) ---
# A função agora recebe o palpite do jogador como um argumento
def jogar(aposta, palpite_jogador):
    global saldo_da_casa

    print("\n" + "="*30)
    print(f"** JOGO ATUAL - APOSTA: R$ {aposta:.2f} **")
    print("="*30)

    # 1. VALIDAÇÃO SIMPLES
    if aposta <= 0:
        print("❌ Erro: A aposta deve ser um valor positivo.")
        return

    # 2. LÓGICA DO JOGO
    resultado = lanca_moeda()
    # A linha 'palpite_jogador = 'Cara'' foi removida daqui

    print(f"O Jogador apostou em: {palpite_jogador}")
    print(f"Resultado do lançamento: {resultado}")

    if resultado == palpite_jogador:
        # VITÓRIA
        ganho = aposta * 2
        saldo_da_casa -= aposta
        print(" Vitória! é o brazino, jogo da galera Parabéns!")
        print(f"Você ganhou um total de R$ {ganho:.2f}")
    else:
        # DERROTA
        saldo_da_casa += aposta
        mensagem = get_mensagem_motivacional()
        print(f"QUE PENA. {mensagem}")

    # 3. MONITORAMENTO
    print("\n--- STATUS DA CASA ---")
    print(f"Saldo Atual da Casa: R$ {saldo_da_casa:.2f}")

    if saldo_da_casa >= META_DA_CASA:
        print(f"⭐ A Casa já apurou R$ {saldo_da_casa:.2f} (Meta atingida).")
    print("-" * 30)

# --- FUNÇÃO PRINCIPAL INTERATIVA (ALTERADA) ---
def loop_do_jogo():
    print(">>> BEM-VINDO AO JOGO DA MOEDA JUSTO <<<")
    print("Para sair, digite 'sair' ou aperte Ctrl+C a qualquer momento.")

    while True:
        try:
            # 1. Recebe o valor da aposta
            entrada_aposta = input("Digite o valor da sua aposta (ex: 10.50): R$ ")

            if entrada_aposta.lower() == 'sair':
                print("Obrigado por jogar! Saldo final da casa: R$ %.2f" % saldo_da_casa)
                break

            aposta_valor = float(entrada_aposta)

            # NOVIDADE: Loop para garantir que o usuário escolha 'Cara' ou 'Coroa'
            while True:
                palpite = input("Você aposta em 'Cara' ou 'Coroa'? ").strip().title()
                # .strip() remove espaços extras
                # .title() transforma a primeira letra em maiúscula (ex: 'cara' vira 'Cara')
                
                if palpite in ['Cara', 'Coroa']:
                    break # Sai do loop se a escolha for válida
                else:
                    print("🚨 Opção inválida. Por favor, digite apenas 'Cara' ou 'Coroa'.")

            # Chama a função principal do jogo com o valor e o palpite
            jogar(aposta_valor, palpite)

        except ValueError:
            print("\n🚨 Aposta inválida. Por favor, digite um número (ex: 5, 12.50).")
        except Exception as e:
            print(f"Ocorreu um erro inesperado: {e}")
            break

# Inicia o jogo
if __name__ == "__main__":
    loop_do_jogo()