demands = [600, 500]
shares = [400, 600]



def inter_tenant_weight_adjustment(demands, shares):
    # demands is the demand vector for each tenant/VM
    users = len(demands)  
    
    # total share is the total of bought/available resources
    total_shares = sum(shares)


    remaining = 0
    # the total of unsatisfied demand. how much of resource is needed
    unsatisfied = 0

    # Calculate total unsatisfied demand and the contribution from satisfied users. 
    for j in range(users):
        if demands[j] > shares[j]:
            unsatisfied += demands[j] - shares[j]
        else:
            remaining += shares[j] - demands[j]

    # Distribute remaining capacity. 
    s_prime = shares.copy()
    for j in range(users):
        if demands[j] > shares[j]:
            s_prime[j] += ((demands[j] - shares[j]) / unsatisfied) * remaining
        else:
            s_prime[j] = demands[j]

    return s_prime

print(inter_tenant_weight_adjustment(demands, shares))
