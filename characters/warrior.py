from characters.character import Character


class Warrior(Character):  # Character 추상 클래스 상속

    def __init__(self, name, level=1, health=100, attack_power=15):
        super().__init__(name, level, health, attack_power)

    def attack(self, target):

        dmg = self.attack_power  # 기본 공격 (Warrior ATK 15)
        target.take_damage(dmg)
        print(f"{self.name}의 기본 공격! {dmg} 데미지")

    def special_attack(self, target):  # 특수 공격 (2배의 공격력을 가하지만, 본인도 5의 체력을 잃음)
        dmg = self.attack_power * 2
        target.take_damage(dmg)
        self.take_damage(5)
        print(f"{self.name}의 강력한 일격 적 {dmg} 데미지, 자신 5 데미지 소모 (현재 체력 {self.health})")
