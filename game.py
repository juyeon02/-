import random
from characters.mage import Mage
from characters.rogue import Rogue
from characters.warrior import Warrior
from battle.battle_manager import BattleManager


def choose_character():
    # 플레이서 캐릭터 선택
    while True:
        print("당신의 캐릭터를 선택하세요:")
        choice = input("번호를 입력하세요 (1: 전사  2: 마법사  3: 도적) :  ")
        if choice == "1":
            return Warrior("전사")
        elif choice == "2":
            return Mage("마법사")
        elif choice == "3":
            return Rogue("도적")
        else:
            print("잘못된 입력입니다. 다시 선택해주세요.\n")


bm = BattleManager()
player = choose_character()


while True:
    # 적 캐릭터 랜덤 선택
    enemy_options = [
        Warrior("적 전사"),
        Mage("적 마법사"),
        Rogue("적 도적")
    ]

    enemy = random.choice(enemy_options)
    print(f"\n적 캐릭터: {enemy.get_name()} 등장!\n")

    # 전투 실행
    bm.start_battle(player, enemy)

    # 플레이어 승리 시 남은 체력으로 다음 적과 전투 여부 확인
    if player.is_alive():
        again = input("\n새로운 적과 전투를 계속 진행하시겠습니까? (y/n): ").lower()
        if again != "y":
            print("게임을 종료합니다. 수고하셨습니다!")
            break
    else:  # 플레이어가 죽으면 게임 오버
        print("\n게임 오버!")
        break
