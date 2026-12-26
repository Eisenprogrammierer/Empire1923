# Recipe: Reduce File Complexity

Target hotspot: `game/presentation/app.py`
(complexity 0.5, centrality 0.9)

1. Read dependents: `grep -n 'game/presentation/app.py' readmenator-agent/ARCHITECTURE*.md`
2. Extract functions/classes into new files in the same subsystem
3. Update imports
4. Regenerate: `readmenator .`
