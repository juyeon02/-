from characters.character import Character

import random


class Rogue(Character):  # Character 추상 클래스 상속
    def __init__(self, name, level=1, health=90, attack_power=12):
        super().__init__(name, level, health, attack_power)

    def attack(self, target):  # 기본 공격 (rougue atk : 12)
        dmg = self.attack_power
        target.take_damage(dmg)
        print(f"{self.name}의 기본 공격! {dmg} 데미지")

    def special_attack(self, target):  # 특수 공격
        if random.random() < 0.7:  # 특수 공격(급습) 확률 70%
            dmg = self.attack_power * 3  # 성공 시 3배 공격력
            target.take_damage(dmg)
            print(f"{self.name}의 급습 성공! {dmg} 데미지")
        else:
            print(f"{self.name}의 급습 실패! 공격 불발")
