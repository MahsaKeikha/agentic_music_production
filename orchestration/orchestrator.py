from AGENTS import concept_agent,composition_agent,arrangement_agent,production_agent,rights_agent
def run(c): return {'concept':concept_agent.run(c),'composition':composition_agent.run(c),'arrangement':arrangement_agent.run(c),'production':production_agent.run(c),'rights':rights_agent.run(c)}
