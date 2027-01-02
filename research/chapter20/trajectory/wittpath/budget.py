"""Two levels of rank selection under a common coefficient budget."""
from copy import deepcopy
from dataclasses import dataclass
from math import isfinite
from operator import index


@dataclass(frozen=True)
class BlockPlan:
    ranks: dict
    per_block: dict
    parameters: int
    loss: float


def _combine(tables,cap):
    # One option per table. Keep the best loss at each exact integer spend.
    best = {0:0.}
    previous = []
    for table in tables:
        next_best = {}
        choices = {}
        for cost,penalty in sorted(table.items()):
            for used,score in best.items():
                total = used+cost
                if total<=cap and score+penalty<next_best.get(total,float("inf")):
                    next_best[total] = score+penalty
                    choices[total] = cost
        if not next_best:
            raise ValueError("no feasible allocation")
        best = next_best
        previous.append(choices)
    return best,previous


def _unpack(choices,total):
    result = []
    for table in reversed(choices):
        spend = table[total]
        total -= spend
        result.append(spend)
    return result[::-1]


def allocate_blocks(losses,units,groups,budget,*,biases=None,minimum=None,minimum_rank=None,exact=False):
    """Minimize a sum of layer penalties with per-block coefficient floors.

    losses[key][rank] supplies one scalar penalty per admissible positive rank.
    units[key] is cost per unit rank, groups[key] is the block containing key.
    Costs, floors, biases and the global budget are integer coefficient counts.
    minimum is a mapping from block to minimum spend including any bias.
    minimum_rank maps layer keys to lower bounds on their admissible ranks.
    The default budget is a ceiling. Set exact=True to require an exact spend.
    This sparse dynamic program suits moderately sized discrete rank grids.
    """
    budget = index(budget)
    if biases is None:
        biases = dict.fromkeys(losses,0)
    if minimum is None:
        minimum = {}
    if minimum_rank is None:
        minimum_rank = {}
    if (not losses or not set(minimum_rank)<=set(losses)
            or any(set(losses)!=set(d) for d in (groups,units,biases))
            or budget<=0 or not set(minimum)<=set(groups.values())):
        raise ValueError("invalid budget or group, layer or floor keys")
    blocks,tables = {},{}
    for key,scores in losses.items():
        unit,bias = index(units[key]),index(biases[key])
        lower = index(minimum_rank.get(key,1))
        if unit<=0 or bias<0 or lower<1 or not scores:
            raise ValueError("invalid layer costs or empty candidate set")
        blocks.setdefault(groups[key],[]).append(key)
        table = {}
        for rank,score in scores.items():
            rank,score = index(rank),float(score)
            if rank<1 or not isfinite(score):
                raise ValueError("expected positive rank and finite loss")
            if rank>=lower:
                table[bias+unit*rank] = score
        tables[key] = table

    frontiers,choices = {},{}
    for block,keys in blocks.items():
        floor = index(minimum.get(block,0))
        if floor<0:
            raise ValueError("negative block minimum")
        costs,choices[block] = _combine([tables[k] for k in keys],budget)
        frontiers[block] = {c:v for c,v in costs.items() if c>=floor}
    values,outer = _combine(frontiers.values(),budget)
    spend = budget if exact else min(values,key=lambda c:(values[c],c))
    if spend not in values:
        raise ValueError("no allocation at exact spend")
    per_block = dict(zip(blocks,_unpack(outer,spend)))
    ranks = {}
    for block,keys in blocks.items():
        for key,used in zip(keys,_unpack(choices[block],per_block[block])):
            ranks[key] = (used-index(biases[key]))//index(units[key])
    return BlockPlan(ranks,per_block,spend,values[spend])


@dataclass
class BlockProfile:
    """Temporary calibration state. Keep the source model unchanged until done."""
    model: object
    groups: dict
    paths: dict
    losses: dict
    units: dict
    biases: dict

    def plan(self,budget,*,minimum=None,minimum_rank=None,exact=False):
        return allocate_blocks(self.losses,self.units,self.groups,budget,
                               biases=self.biases,minimum=minimum,minimum_rank=minimum_rank,exact=exact)

    def compact(self,plan):
        """Construct an independent model with the chosen factors."""
        from wittalgebra.observe import project_layers
        if set(plan.ranks)!=set(self.groups) or any(
                r not in self.losses[k] for k,r in plan.ranks.items()):
            raise ValueError("plan does not match calibrated ranks")
        ranks = {key:plan.ranks[key[0]] for key in self.paths}
        replacements = project_layers(self.paths,ranks)
        if sum(p.numel() for m in replacements.values() for p in m.parameters())!=plan.parameters:
            raise ValueError("plan does not match parameter count")
        return deepcopy(self.model,{id(self.model.get_submodule(k)):m
                                    for k,m in replacements.items()}).eval()


def fit_blocks(model,groups,batches,probe,*,select=lambda y:y,rank_step=16,probes=4,seed=35):
    """Fit activation paths and Fisher costs once, then compare multiple block budgets.

    Supply a deterministic CPU float32 model in eval mode. groups maps disjoint
    module paths called once per forward to block names. Examples, probe and the
    selected output logits are used for calibration only. No labels required.
    """
    import torch
    from wittalgebra.observe import capture_io
    from wittplan.training import _fisher

    rank_step,probes = index(rank_step),index(probes)
    if not groups or min(rank_step,probes)<1 or any(m.training for m in model.modules()):
        raise ValueError("need nonempty paths, positive resolution and an eval-mode model")
    if any(not n or any(n.startswith(k+".") for k in groups) for n in groups):
        raise ValueError("use disjoint projection paths")
    layers = {n:model.get_submodule(n) for n in groups}
    if len(set(map(id,layers.values())))!=len(layers):
        raise ValueError("shared layers are unsupported")
    with torch.no_grad(),capture_io(layers) as moments:
        for x in batches:
            model(x)
    if set(moments)!={(n,0,None) for n in groups}:
        raise ValueError("expected unsliced calls to all selected projections")
    paths = {k:m.fit() for k,m in moments.items()}
    choices = {k:list(range(rank_step,len(p.gains),rank_step))+[len(p.gains)]
               for k,p in paths.items()}
    scores = _fisher(model,layers,paths,probe,select,choices,probes,seed)
    return BlockProfile(model,dict(groups),paths,{k[0]:v for k,v in scores.items()},
                        {k[0]:p.cost for k,p in paths.items()},{k[0]:len(p.my) for k,p in paths.items()})
