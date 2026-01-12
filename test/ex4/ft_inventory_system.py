def inventory_system(value_item, back_pack):
    sword_item = len(back_pack.get("weapons"))
    sword_val = sword_item * value_item.get("weapon")
    potion_item = len(back_pack.get("potions"))
    potion_val = potion_item * value_item.get("potion")
    shield_item = len(back_pack.get("armor"))
    shield_val = shield_item * value_item.get("armor")
    total_val = shield_val + potion_val + sword_val
    total_item = sword_item + potion_item + shield_item
    print(f"=== {back_pack.get('name')}'s Inventory ===")
    print(
        f"sword (weapon, rare): {sword_item}x @ "
        f"{value_item.get('weapon')} gold each = {sword_val} gold"
    )
    print(
        f"potion (consumable, common): {potion_item}x @ "
        f"{value_item.get('potion')} gold each = {potion_val} gold"
    )
    print(
        f"shield (armor, uncommon): {shield_item}x @ "
        f"{value_item.get('armor')} gold each = {shield_val} gold\n"
    )
    print(f"Inventory value: {total_val} gold")
    print(f"Item count: {total_item} items")
    print(
        f"Categories: weapon({sword_item}), consumable({potion_item}), "
        f"armor({shield_item})\n"
    )


def transaction_system(value_item, item1, item2):
    print(
        f"=== Transaction: {item1['name']} gives "
        f"{item2['name']} 2 potions ==="
    )
    item2["potions"] = item1.get("potions")[:2]
    item1["potions"] = item1.get("potions")[2:]
    print("Transaction successful!\n")
    sword_item1 = len(item1.get("weapons"))
    sword_val1 = sword_item1 * value_item.get("weapon")
    potion_item1 = len(item1.get("potions"))
    potion_val1 = potion_item1 * value_item.get("potion")
    shield_item1 = len(item1.get("armor"))
    shield_val1 = shield_item1 * value_item.get("armor")
    total_val1 = sword_val1 + potion_val1 + shield_val1
    total_item1 = sword_item1 + potion_item1 + shield_item1
    sword_item2 = len(item2.get("weapons"))
    sword_val2 = sword_item2 * value_item.get("weapon")
    potion_item2 = len(item2.get("potions"))
    potion_val2 = potion_item2 * value_item.get("potion")
    shield_item2 = len(item2.get("armor"))
    shield_val2 = shield_item2 * value_item.get("armor")
    total_val2 = sword_val2 + potion_val2 + shield_val2
    total_item2 = sword_item2 + potion_item2 + shield_item2
    print("=== Updated Inventories ===")
    print(f"{item1["name"]} potions: {potion_item1}")
    print(f"{item2["name"]} potions: {potion_item2}\n")
    print("=== Inventory Analytics ===")
    if total_val1 > total_val2:
        print(f"Most valuable player: {item1["name"]} ({total_val1} gold)")
    else:
        print(f"Most valuable player: {item2["name"]} ({total_val2} gold)")
    if total_item1 > total_item2:
        print(f"Most items: {item1["name"]} ({total_item1} items)")
    elif total_item1 < total_item2:
        print(f"Most items: {item2["name"]} ({total_item2} gold)")
    else:
        print(
            f"Most items: {item1["name"]} == {item2["name"]} "
            f"({total_item2} gold)"
        )
    it1_uni = item1.get('weapons') + item1.get('potions') + item1.get('armor')
    it2_uni = item2.get('weapons') + item2.get('potions') + item2.get('armor')
    rare = []
    for item in it1_uni:
        if item not in it2_uni:
            rare.append(item)
    for item in it2_uni:
        if item not in it1_uni:
            rare.append(item)
    print("Rarest items: ", end="")
    i = 0
    size = len(rare)
    while i < size:
        print(rare[i], end="")
        if i != size - 1:
            print(", ", end="")
        i += 1
    print("")


if __name__ == "__main__":
    print("=== Player Inventory System ===\n")
    value_item = {
        "weapon": 500,
        "potion": 50,
        "armor": 200
    }
    alice_item = {
        "name": "Alice",
        "weapons": ["AK-47", "RPG", "M4"],
        "potions": ["health_pack", "health_pack", "health_pack"],
        "armor": ["helmet"]
    }
    bob_item = {
        "name": "Bob",
        "weapons": ["AK-47", "M4"],
        "potions": [],
        "armor": ["helmet"]
    }
    inventory_system(value_item, alice_item)
    inventory_system(value_item, bob_item)
    transaction_system(value_item, alice_item, bob_item)
