from agents.ingestion_agent import ingestion_agent
from agents.mapping_agent import mapping_agent
from agents.structural_diff_agent import structural_diff_agent
from agents.semantic_agent import semantic_agent
from agents.impact_agent import impact_agent
from agents.summary_agent import summary_agent

def run_pipeline(state):

    state = ingestion_agent(state)

    state = mapping_agent(state)

    state = structural_diff_agent(state)

    state = semantic_agent(state)

    state = impact_agent(state)

    state = summary_agent(state)

    return state