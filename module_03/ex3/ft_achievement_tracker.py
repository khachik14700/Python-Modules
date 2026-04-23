if __name__ == "__main__":
    print("=== Achievement Tracker System ===\n")

    alice = {'first_kill', 'level_10', 'treasure_hunter', 'speed_demon'}
    bob = {'first_kill', 'level_10', 'boss_slayer', 'collector'}
    charlie = {'level_10', 'treasure_hunter', 'boss_slayer',
               'speed_demon', 'perfectionist'}

    print(f"Player alice achievements: {alice}")
    print(f"Player bob achievements: {bob}")
    print(f"Player charlie achievements: {charlie}")

    print("=== Achievement Analytics ===")
    uni = alice.union(bob, charlie)
    print(f"All unique achievements: {uni}")
    print(f"Total unique achievements: {len(uni)}\n")

    only = alice.intersection(bob, charlie)
    print(f"Common to all players: {only}")
    dif_1 = alice.difference(bob, charlie)
    dif_2 = bob.difference(alice, charlie)
    dif_3 = charlie.difference(alice, bob)
    dif = dif_1.union(dif_2, dif_3)
    print(f"Rare achievements (1 player): {dif}\n")

    print(f"Alice vs Bob common: {alice.intersection(bob)}")
    print(f"Alice unique: {alice.difference(bob, charlie)}")
    print(f"Bob unique: {bob.difference(alice, charlie)}")
