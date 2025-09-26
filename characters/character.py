from abc import ABC, abstractmethod

# 추상 클래스


class Character(ABC):      # 추상 클래스 (이 클래스를 상속받아 Warrior, Mage, Rogue 캐릭터 구현 )
    def __init__(self, name, level, health, attack_power):
        self.name = name
        self.level = level
        self.health = health
        self.attack_power = attack_power

    @abstractmethod
    def attack(self, target):     # 기본 공격 (추상 메서드) target : 공격 대상 캐릭터 인스턴스
        pass

    @abstractmethod
    def special_attack(self, target):  # 특수 공격 (추상 메서드)
        pass

    def take_damage(self, damage):    # 피해를 입으면 체력이 감소
        self.health -= damage
        if self.health < 0:
            self.health = 0

    def is_alive(self):  # 캐릭터 생존 여부 확인 반환값: hp > 0이면 True, 아니면 False
        return self.health > 0

    def show_status(self):  # 캐릭터 정보를 출력
        print(f"{self.name} Lv{self.level} HP:{self.health} ATK:{self.attack_power}")

    def reset_health(self):  # 캐릭터의 체력을 초기화
        self.health == self.max_health

    def get_name(self):  # 캐릭터의 이름을 가져옴
        return self.name
