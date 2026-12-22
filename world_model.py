import json,pathlib
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
f=3/(365.25*86400)
rows=[('Vacuum arrival',9.5e-147),('Earth destruction known',1e-16),('Natural extinction bound',1.1e-12),('Human extinction trigger low',1.2e-11),('Human extinction trigger high',7.5e-11),('Ord existential total',1.7e-10),('Collapse proxy high',2.7e-10),('Nuclear onset high',2.4e-9)]
res={'three_second_fraction_year':f,'rows':[{'name':n,'probability':p} for n,p in rows]}
pathlib.Path(__file__).with_name('results.json').write_text(json.dumps(res,indent=2))
fig,ax=plt.subplots(figsize=(7,3.8)); ax.barh([r[0] for r in rows],[r[1] for r in rows]); ax.set_xscale('log'); ax.set_xlabel('Probability in next 3 seconds'); fig.tight_layout(); fig.savefig(pathlib.Path(__file__).parent/'figures/fig_rates.pdf'); fig.savefig(pathlib.Path(__file__).parent/'figures/fig_rates.png',dpi=220)
print(f)
