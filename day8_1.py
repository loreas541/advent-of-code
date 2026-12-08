
pass_start = 1391 

pass_length = 16
max_length = pass_start + pass_length
N = 1
seed = "gncqthjs"


def string_extend(seed, N):
    start = N-1
    end = 2*N-1
    substr = seed[start:end]
    return seed + substr[::-1]


while len(seed) < max_length:
    seed = string_extend(seed, N)
    N += 1

password = seed[pass_start-1: max_length -1]
print(password)


