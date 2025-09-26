import random
import time


class BattleManager:
    def start_battle(self, char1, char2):
        print("전투 시작!")
        time.sleep(1)

        # 선공 랜덤 결정
        turn = random.choice([char1, char2])
        print(f"{turn.get_name()}가 먼저 공격합니다!\n")
        time.sleep(1)

        def choose_action(entity):  # 공격 타입 선택 : 70%는 기본 공격, 30%는 특수 공격
            return entity.attack if random.random() < 0.7 else entity.special_attack

        def perform_attack(attacker, defender):
            # 공격자(attacker)가 방어자(defender)를 공격하고, 방어자가 살아있으면 반격까지 수행
            action = choose_action(attacker)  # 공격 타입 결정
            try:
                action(defender)  # 공격 수행
            except Exception as e:
                print(f"{attacker.get_name()}의 공격 실패: {e}")  # 예외 처리
            time.sleep(1)

            # 반격
            if defender.is_alive():  # 방어자가 살아있으면
                counter_action = choose_action(defender)  # 반격 공격 타입 결정
                try:
                    counter_action(attacker)  # 반격 수행
                except Exception as e:
                    print(f"{defender.get_name()}의 공격 실패: {e}")  # 예외 처리
                time.sleep(1)

        # 전투 루프
        while char1.is_alive() and char2.is_alive():  # 둘 중 하나가 죽으면 종료
            if turn == char1:  # 공격자와 방어자 결정
                attacker, defender = char1, char2
            else:
                attacker, defender = char2, char1

            perform_attack(attacker, defender)

            # 공격 순서 바꾸기
            turn = defender  # 다음 턴에는 반격한 캐릭터가 먼저 공격

            # 현재 상태 출력
            print("--- 현재 상태 ---")
            char1.show_status()  # char1의 Lv, HP, ATK 출력
            char2.show_status()  # char2의 Lv, HP, ATK 출력
            print()
            time.sleep(1)

        # 전투 종료 및 승패 출력
        if char1.is_alive():
            print(f"{char1.get_name()} 승리!")
        else:
            print(f"{char2.get_name()} 승리! 게임 종료")
