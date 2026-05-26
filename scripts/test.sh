# source ~/.nvm/nvm.sh

# nvm use 18

source ./scripts/env_var.sh

python -m vanguard.n8n_tester.pseudo_node.run_pseudo_node
# python -m vanguard.n8n_tester.pseudo_node.templates
# python -m vanguard.agent.utils