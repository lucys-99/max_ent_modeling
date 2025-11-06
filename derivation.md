## Some of the math equations in the slides: 

$\frac{\partial \mathcal{L}}{\partial P(y \mid x)}=-\tilde{P}(x)[\log P(y \mid x)+1]-\tilde{P}(x) \sum_i \lambda_i y \phi_i(x)-\alpha(x)=0$


$\log P(y \mid x)=-\sum_{i=1}^d \lambda_i y \phi_i(x)-(\underbrace{\frac{\alpha(x)}{\tilde{P}(x)}+1}_{\log Z(x)})$

$\frac{\partial \mathcal{L}(\lambda)}{\partial \lambda_j}=\frac{\partial}{\partial \lambda_j} \sum_{k=1}^N \log P\left(y^{(k)} \mid \mathbf{x}^{(k)}\right)$


$\text{Maximize} \mathcal{L}(\lambda)=\sum_{k=1}^N \log P\left(y^{(k)} \mid \mathbf{x}^{(k)} ; \lambda\right)$


$\begin{aligned} \frac{\partial}{\partial \lambda_j} \log Z(x)  & = \frac{exp(\sum_{i}\lambda_i \phi_i(x))}{ \sum_{y\in\{0,1\}} exp(y \sum_{i}\lambda_i \phi_i(x))} \cdot\phi_j(x) \\ & = P(y|x)\cdot\phi_j(x) \end{aligned}$

$\frac{\partial \operatorname{L}(\lambda)}{\partial \lambda_j}=\underbrace{\sum_{k=1}^N\left[y^{(k)} - P\left(y=1 \mid \mathbf{x}^{(k)}\right)\right]}_\text{prediction error} \phi_j\left(\mathbf{x}^{(k)}\right)$


$\phi(x,y)=1$

$\lambda_{new} = \lambda_{old} + \eta\cdot \frac{\delta L(\lambda)}{\delta \lambda_j}$