## Matthew Marmon
## 2/10/2025
# function that calculates the gradient descent of a function
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
def gdescent(f, fprime, x0, eta, matiters):
    xhistory = [x0]
    for _ in range (matiters-1):
        xhistory.append(xhistory[-1] - eta*fprime(xhistory[-1]))
    epochs = list(range(len(xhistory)))
    df = pd.DataFrame({'x': xhistory, 'epoch': epochs})
    plt.plot(df['epoch'], df['x'],'o-', color = 'r', label = 'x values')
    plt.title("Gradient Descent for f(x)")
    plt. xlabel("Iterations")
    plt. ylabel("x")
    plt.grid(alpha = .5)
    plt.show()
    finalx = xhistory[-1]
    finalf = f(finalx)
    return finalx, finalf