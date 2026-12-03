import numpy as np
import matplotlib.pyplot as plt
from scipy.linalg import solve_continuous_lyapunov

"""
Guide to config block 

(a) N is the number of neurons
(b) M is the number of Excitatory Neurons 
(c) p is the connection probability
(d) gamma is how strong an inhibitory synpase is with respect to an excitatory one
(e) R is the radius of the eigenvalue disk

These ones are for the GD Loop:

(a) Eta is the learning rate
(b) n_iter is the GD iterations
(c) tol is residual tolerance, Back to CFD days
(d) alpha_prev is the initialization Param for the GD and Residual Loop

Use caps for Matrices and lowercase for numbers
"""


# Config Block

N = 200


def disk_viz(W):

    eigs = np.linalg.eigvals(W)
    fig = plt.figure(figsize = (5,5))
    plt.scatter(eigs.real, eigs.imag, s = 10, c ="black")
    plt.title(f"Eigenvalue Disk with Spectral Abscissa: {eigs.real.max():.2f}")
    plt.axvline(1, ls="--", c ="red")
    plt.gca().set_aspect("equal")
    plt.show()

    return fig



def lya_q_p(W,s):

    # S= np.linalg.eigvals(W).max
    
    N = W.shape[0]
    A = W - s*np.eye(N)
    Q = solve_continuous_lyapunov(A.T, -2*np.eye(N))
    P = solve_continuous_lyapunov(A, -2*np.eye(N))

    return Q,P

def ssa_gradients(W):

    alpha = np.linalg.eigvals(W).real.max()
    s = max(1.5*alpha, alpha+0.2)
    Q,P = lya_q_p(W,s)
    G = Q@P/np.trace(Q@P)

    return G,alpha


def make_net(N,p=0.1,R=10,gamma=3,seed=0):

    #constants 

    w0 = R/ (np.sqrt(p*(1-p)*(1+gamma**2)/2))

    M = N//2

    #Core Block

    rng = np.random.default_rng(seed)
    mask = rng.random((N,N))<p
    np.fill_diagonal(mask,False)

    values = np.where(np.arange(N) < M, w0/np.sqrt(N), -(gamma*w0)/np.sqrt(N) )
    W = np.where(mask,values,0)

    return W


def stabilize_net(W, eta=10, tol=1e-2 ,n_iter=5000 ,density_cap = 0.4, gamma=3, seed=0):

    N = W.shape[0]
    #constants 

    M = N//2

    K = int(density_cap*(N-M))

    rng = np.random.default_rng(seed)

    #Cortex Realism 
    
    allowed_I = W[:,M:] != 0

    # GD Loop
    
    W_soc = W.copy()

    alphas = []

    for i in range(N):
    
            empty = np.flatnonzero(~allowed_I[i])
            
            if i >=M:
                empty = empty[empty != i-M]
    
            extra = rng.choice(empty, K- allowed_I[i].sum(), replace= False)

            allowed_I[i,extra] = True

    for i in range(n_iter):
    
            G,alpha = ssa_gradients(W_soc)
    
            alphas.append(alpha)
    
            if i >=100 and abs(alphas[-1]- alphas[-101]) < tol:
                break
    
    
            WI = W_soc[:, M:]
            GI = G[:, M:]
    
            WI[allowed_I] -= eta*GI[allowed_I]
            WI[WI>0] = 0
    
            W_soc[:M, M:] *= -gamma*W_soc[:M, :M].mean()/W_soc[:M,M:].mean()
            W_soc[M:, M:] *= -gamma*W_soc[M:, :M].mean()/W_soc[M:,M:].mean()
    
            dead = allowed_I & (WI == 0)
    
            for r in np.flatnonzero(dead.any(axis=1)):
                d = np.flatnonzero(dead[r])
                allowed_I[r,d] = False
    
                empty = np.flatnonzero(~allowed_I[r])
                if r >= M:
    
                    empty = empty[empty != r-M]
    
                new = rng.choice(empty, len(d), replace = False)
    
                allowed_I[r,new] = True
    
            if i % 20 == 0:
    
                print(i,round(alpha,3))

    return W_soc, np.array(alphas)
    

if __name__ == "__main__":


    W = make_net(200)

    disk_viz(W)

    W_soc, alphas = stabilize_net(W)

    print(f"This took {len(alphas)-1} iterations")

    disk_viz(W_soc)



    

    


