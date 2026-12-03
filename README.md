# Welcome to my Motor Cortex Dynamics Repo! 

In this repo I have documented various pieces of code i have developed throughout my journey in exploring motor cortex dynamics. This is done

## Stability Optimised Circuits 

File: soc/soc.py

### What is a SOC?

### Discussing the Algorithm

### Results

#### SOC Eigenvalue Distribution

<table>
  <tr>
    <th>Before</th>
    <th>After</th>
    <th>Shuffled SOC</th>
  </tr>
  <tr>
    <td><img src="figures/non-stabilized-network.png" width="300"></td>
    <td><img src="figures/stability-optimized-circuit.png" width="300"></td>
    <td><img src="figures/shuffled-soc.png" width="300"></td>
  </tr>
</table>

The shuffled SOC keeps the exact weights the optimisation learned but moves them to random positions, shuffling the excitatory and inhibitory columns separately so each neuron stays excitatory or inhibitory. Its eigenvalues spread back out into a disk and the spectral abscissa rises to 6.60, which shows the stability comes from how the weights are arranged, not from their values.


#### Training Curve

<p align="center">

  <img src="figures/alpha-convergence.png" width="500">

</p>

The spectral abscissa α (the largest real part of W's eigenvalues) falls with each gradient-descent step. Training stops when α has changed by less than 0.01 over the last 100 iterations.





## Reference:

Literature Referred and used for the Modelling to:

(a) Hennequin G, Vogels TP, Gerstner W. Optimal control of transient dynamics in balanced networks supports generation of complex movements. Neuron. 2014 Jun 18;82(6):1394-406.
