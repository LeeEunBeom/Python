milk_orders = {'101': {'milk': 1, 'yogurt': 5},
               '102': {'milk': 2},
               '103': {'milk': 1, 'yogurt': 10},
               '104': {'yogurt': 15}}

for milk in milk_orders:
    if milk_orders[milk].get('milk') is not None:
        print(f'{milk}호 milk: {milk_orders[milk].get('milk')}개')
    pass