step_0 = '0. 🙂 Starting Journey with Empty Backpack'
step_1 = '1. 📦 Picking up StarterKit (Armor, Shield, Sword, Potion)'
step_2 = '2. 🎁 Looting a Treasure Chest! (Map, Potion, Compass, Potion)'
step_3 = '3. 🧙‍ Visiting Merchant'
step_3_1 = '- Selling the Shield'
step_3_2 = '- Upgrading Sword -> Magic GreatSword'
step_4 = '4. 🔎 Checking Backpack'
step_5 = '5. 🤡 Dropped the Backpack Upside-Down ...'
step_6 = '6. ➡️ Sorting Item'
step_7 = '7. 🛌 Sleeping ...'
step_8 = '8. 💍 Found Magic Ring And Coin Pouch'
step_9 = '9. 💥 Half Backpack Contents Have Disappeared. Dam You Magic Ring ...'
step_10 = '10. 💀 Bandits Attacked.'
step_10_1 = 'Backpack Stolen...'

kits = ['Sword', 'Armor', 'Shield', 'Potion']
chests = ['Map', 'Potion', 'Compass', 'Potion']
ring = 'Magic Ring'
coin_pouch = ['Gold Coin', 'Silver Coin']

# 0️⃣ Start Backpack Game
# --------------------------------------------------
backpack = []
print(f'{step_0}')
print(f'🎒{backpack}')
print('-'*50)

# 1️⃣ Pick up StarterKit Items. (append)
# --------------------------------------------------
print(f'{step_1}')

print(f'🎒{backpack}')
print('-'*50)

# 2️⃣ Loot a Treasure Chest (extend)
# --------------------------------------------------
print(f'{step_2}')


print(f'🎒{backpack}')
print('-'*50)

# 3️⃣ Visit Merchant (remove, index)
# --------------------------------------------------
print(f'{step_3}')
print(f'{step_3_1}')
print(f'{step_3_2}')

print(f'🎒{backpack}')
print('-'*50)

# 4️⃣ Check Inventory (len, set, count)
# --------------------------------------------------
print(f'{step_4}')

print(f'🎒{backpack}')
print('-'*50)

# 5️⃣ Dropped the Backpack. (reverse)
# --------------------------------------------------
print(f'{step_5}')

print(f'🎒{backpack}')
print('-'*50)

# 6️⃣ Sorting Item (sort)
# --------------------------------------------------
print(f'{step_6}')

print(f'🎒{backpack}')
print('-'*50)

# 7️⃣ Items Stolen During Sleep (pop)
# --------------------------------------------------
print(f'{step_7}')

print(f'🎒{backpack}')
print('-'*50)

# 8️⃣ Found Magic-Ring (insert, append)
# --------------------------------------------------
print(f'{step_8}')


print(f'🎒{backpack}')
print('-'*50)

# 9️⃣ Half Backpack Contents Have Disappeared. Dam You Magic Ring ... (len, //, [start:end:step])
# --------------------------------------------------
print(f'{step_9}')


print(f'🎒{backpack}')
print('-'*50)

# 🔟 Bandits Stole Empty Backpack (None)
# --------------------------------------------------
print(f'{step_10}')
print(f'{step_10_1}')

print(f'🎒{backpack}')
print('-'*50)