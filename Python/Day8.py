import math

def algorithm(seed, pS, pL):
    needed,size = numIterationsNeeded(seed, pS, pL) # Checks how many iterations will I need to have a password long enough to crop the bit I want 
    probeSize = size-pS # How long should my end bit be so that I can still get my portion
    password = seed
    N=1

    # This part will build a password long enough such that I can get the portion I would copy last
    while(len(password)<2*needed):
        probe = password[N-1:2*N-1]
        probe = probe[::-1]
        password = password+probe
        N+=1

    # Now that I have all the information needed to create the last part of the word, I'll build it. 
    K = needed
    end = ''
    while(len(end)<probeSize+1):        
        probe = password[K-1:2*K-1]
        probe = probe[::-1]
        end = probe+end
        K-=1

    # Just process the last part of the word. The middle is not important
    probe = end[-(size-(pS-1)):-(size-(pS-1+pL))]
    return probe

def numIterationsNeeded(seed, pS, pL):
    a = len(seed)
    goal = pS+pL-a
    n = math.ceil((-1+math.sqrt(1+8*goal))/2.)
    size = int(a+n*(n+1)/2)
    return n, size

p_test = algorithm('abcde',60,8)
print(f'{p_test} - {p_test == 'dceacbed'}') # -> dceacbed
p_one = algorithm('nrjgmfpv',1492,16)
print(f'{p_one} - {p_one == 'gngnvpfmrjnvgjpf'}')
p_two = algorithm('nrjgmfpv',100000000001492,16)
print(p_two)