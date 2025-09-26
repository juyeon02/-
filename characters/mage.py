from characters.character import Character


class Mage(Character):  # Character 추상 클래스 상속
    def __init__(self, name, level=1, health=80, attack_power=18, mana=100):
        super().__init__(name, level, health, attack_power)
        self.mana = mana

    def attack(self, target):  # 기본 공격 ( Mage ATK : 18)
        dmg = self.attack_power
        target.take_damage(dmg)
        print(f"{self.name}의 기본 공격! {dmg} 데미지")

    def special_attack(self, target):
        cost = 20
        if self.mana < cost:   # 마나 부족시 기본 공격으로 대체
            print(f"{self.name}: 마나 부족 (현재 {self.mana}) -> 기본 공격 실행 ")
            self.attack(target)
            return

        self.mana -= cost     # 마나 100, 특수 공격 시 1.5배 공격력 (마나 20 소모)
        dmg = int(self.attack_power * 1.5)
        target.take_damage(dmg)
        print(f"{self.name}의 파이어볼! {dmg} 데미지 (마나 -{cost})")
