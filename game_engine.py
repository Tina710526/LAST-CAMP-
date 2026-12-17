import random
ITEMS={"wood":"木材","stone":"石頭","food":"食物","water":"清水","herb":"草藥","vine":"藤蔓","axe":"斧頭","shelter":"避雨棚","signal":"求救信號架"}
LOCATIONS={"海灘":{"wood":(1,2),"food":(0,1)},"森林":{"wood":(1,3),"herb":(0,1),"vine":(0,2)},"淡水湖":{"water":(1,3),"food":(0,1)},"洞窟":{"stone":(1,3),"herb":(0,1)},"廢棄營地":{"wood":(0,2),"stone":(0,1),"food":(0,1)},"信號山頂":{"stone":(0,2)}}
RECIPES={"斧頭":{"wood":2,"stone":1},"避雨棚":{"wood":3,"vine":2},"求救信號架":{"wood":4,"stone":2}}
class SurvivalGame:
    def __init__(self,name="旅人",skill="採集達人"):
        self.name=name; self.skill=skill; self.day=1; self.hp=self.hunger=self.thirst=self.stamina=100
        self.items={k:0 for k in ITEMS}; self.items.update(food=2,water=1); self.history=[]; self.lake=self.peak=False; self.rescued=False
    def record(self,s): self.history.append(s); return s
    def explore(self,place):
        if place not in LOCATIONS:return "未知地點"
        cost=12 if self.skill=="野外求生" else 18
        if self.stamina<cost:return "體力不足，請先休息"
        self.stamina-=cost; self.hunger=max(0,self.hunger-5); self.thirst=max(0,self.thirst-7)
        for k,(lo,hi) in LOCATIONS[place].items(): self.items[k]+=random.randint(lo,hi)
        self.lake |= place=="淡水湖"; self.peak |= place=="信號山頂"
        if self.peak and self.items['signal']>0: self.rescued=True
        return self.record(f"探索{place}，找到資源。")
    def gather(self):
        if self.stamina<8:return "體力不足"
        self.stamina-=8; self.items["wood"]+=2 if self.skill=="採集達人" else 1
        return self.record("收集附近資源，獲得木材。")
    def rest(self):
        self.stamina=min(100,self.stamina+35); self.hp=min(100,self.hp+8); return self.record("休息完成。")
    def use(self,k):
        if k not in ("food","water","herb") or self.items[k]<1:return "沒有可使用的物品"
        self.items[k]-=1
        if k=="food":self.hunger=min(100,self.hunger+28)
        elif k=="water":self.thirst=min(100,self.thirst+35)
        else:self.hp=min(100,self.hp+22)
        return self.record(f"使用{ITEMS[k]}。")
    def craft(self,recipe):
        if recipe not in RECIPES:return "未知配方"
        req=RECIPES[recipe]
        if any(self.items[k]<v for k,v in req.items()):return "材料不足"
        for k,v in req.items():self.items[k]-=v
        out={"斧頭":"axe","避雨棚":"shelter","求救信號架":"signal"}[recipe];self.items[out]+=1
        if out=="signal" and self.peak: self.rescued=True
        return self.record(f"製作成功：{recipe}")
    def next_day(self):
        if self.day>=7:return "已到第七天"
        self.day+=1;self.hunger=max(0,self.hunger-10);self.thirst=max(0,self.thirst-12);self.stamina=min(100,self.stamina+18)
        return self.record(f"第{self.day}天開始")
    def ending(self):
        return "成功獲救！" if self.rescued else ("生存挑戰結束。" if self.hp<=0 or self.day>=7 else "故事還在繼續。")
    def status(self):
        inv="、".join(f"{ITEMS[k]} {v}" for k,v in self.items.items() if v)
        return f"第{self.day}/7天｜生命{self.hp}｜飢餓{self.hunger}｜口渴{self.thirst}｜體力{self.stamina}\n背包：{inv}\n紀錄："+ "；".join(self.history[-4:])
