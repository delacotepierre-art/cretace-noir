"""Simulateur de combat « Crétacé Noir », session 1.4.
Fidèle aux specs combat partie 1 (v1.0, R1-R19) et partie 2 (v1.1, R20-R45),
données contenu_combat_especes.md (v1.0). Outil de calcul, pas du code de production.
"""
import random, copy, math
from collections import Counter, defaultdict

def rnd(x):
    return int(math.floor(x + 0.5))

BASE_PARAMS = dict(
    prec={'gorge': 0.60, 'flanc': 0.90, 'pattes': 0.80},
    zmult={'gorge': 1.5, 'flanc': 1.0, 'pattes': 0.6},
    adv=1.5, dis=0.67, cap=2.0,
    kzone={'blind': 1.5, 'vuln': 0.75, 'norm': 1.0},
    dodge_pt=0.004, dodge_cap=0.30,
    pow_basic=6, pow_sig=10, sig_pow_override={},   # ex. {'allo': 8}
    cost_basic=2, cost_sig=5, end_max=10, regen=3, rest_bonus=5,
    wound_threshold=0.20, wound_chance=0.40,
    bleed_pct=0.05, bleed_turns=3, deep_pct=0.10, deep_turns=3, max_bleeds=2,
    frac_mult=0.75, limp_mult=0.75,
    flee_pct=0.15, wild_flee=True,
    sig_cap=0.95,
    telegraph='T1',          # T1 : l'annonce est l'action du tour N ; T2 : annonce + action normale au tour N
    player_telegraph=False,  # True : les signatures du joueur sont aussi annoncées
    frenzy=dict(seuil=0.50, f=1.25, a=0.85),
    allo_basic_zone='pattes',
    juv_mult=0.6,
    max_turns=60,
    species_override={},
    pv_mult=2.0,
    limp_mode='agi',      # 'agi' (spec), 'garantie' (boiterie sans seuil ni tirage), 'regen' (Agilité et régénération -1)
    limp_value=0.04,
    limp_blocks_flee=False,     # ex. {'stego': {'zones': {...}}}
)

SPECIES = {
    'orni':  dict(nom='Ornitholestes', type='rapide',   V=35, F=45, A=95, C=25,
                  zones={'gorge': 'vuln', 'flanc': 'vuln', 'pattes': 'vuln'},
                  sig=dict(bonus=15, effet='zone', perf=False)),
    'stego': dict(nom='Stégosaure', type='cuirasse',     V=65, F=35, A=30, C=70,
                  zones={'gorge': 'vuln', 'flanc': 'blind', 'pattes': 'vuln'},
                  sig=dict(bonus=0, effet='zone', perf=True)),
    'diplo': dict(nom='Diplodocus', type='colosse',      V=90, F=30, A=20, C=60,
                  zones={'gorge': 'vuln', 'flanc': 'norm', 'pattes': 'blind'},
                  sig=dict(bonus=0, effet='stun', perf=False)),
    'allo':  dict(nom='Allosaurus', type='colosse',      V=70, F=90, A=55, C=45,
                  zones={'gorge': 'norm', 'flanc': 'norm', 'pattes': 'vuln'},
                  sig=dict(bonus=0, effet='deep', perf=False), alpha=True),
    'dryo':  dict(nom='Dryosaurus', type='rapide',       V=35, F=45, A=95, C=25,
                  zones={'gorge': 'vuln', 'flanc': 'norm', 'pattes': 'norm'},
                  sig=dict(bonus=10, effet='zone', perf=False),
                  cap=dict(effet='fuite_assuree', limite=1)),  # option B (D-059) : capacité de fuite, une fois par combat
}
BEATS = {'rapide': 'colosse', 'colosse': 'cuirasse', 'cuirasse': 'rapide'}
ZONES = ['gorge', 'flanc', 'pattes']


class Dino:
    def __init__(self, key, stage, P):
        sp = copy.deepcopy(SPECIES[key])
        sp.update(P['species_override'].get(key, {}))
        self.key, self.sp, self.stage = key, sp, stage
        m = 1.0 if stage == 'adulte' else P['juv_mult']
        self.V, self.F, self.A, self.C = (rnd(sp[s] * m) for s in 'VFAC')
        self.maxpv = rnd(self.V * P['pv_mult'])
        self.pv = self.maxpv
        self.end = P['end_max']
        self.frac = self.limp = self.perf = False
        self.bleeds = []          # [pct, tours restants]
        self.skip_next = False
        self.stun_immune_until = -1
        self.frenzy = False
        self.alpha = sp.get('alpha', False)
        self.flee_used = False    # capacité de fuite utilisée (une fois par combat)
        self.announced = False    # signature annoncée (télégraphe)

    def Feff(self, P):
        f = self.F * (P['frac_mult'] if self.frac else 1) * (P['frenzy']['f'] if self.frenzy else 1)
        return rnd(f)

    def Aeff(self, P):
        a = self.A * (P['limp_mult'] if self.limp else 1) * (P['frenzy']['a'] if self.frenzy else 1)
        return rnd(a)

    @property
    def alive(self):
        return self.pv > 0


def type_mult(att, dfn, P):
    if BEATS[att.sp['type']] == dfn.sp['type']:
        return P['adv']
    if BEATS[dfn.sp['type']] == att.sp['type']:
        return P['dis']
    return 1.0


def power(att, kind, P):
    if kind == 'basic':
        return P['pow_basic']
    return P['sig_pow_override'].get(att.key, P['pow_sig'])


def damage(att, dfn, zone, kind, P):
    k = P['kzone'][dfn.sp['zones'][zone]]
    mult = min(P['cap'], type_mult(att, dfn, P) * P['zmult'][zone])
    d = att.Feff(P) * power(att, kind, P) / 10 * mult * 100 / (100 + dfn.C * k)
    return max(1, rnd(d))


def hit_chance(att, dfn, zone, kind, P):
    dodge = min(P['dodge_cap'], max(0, dfn.Aeff(P) - att.Aeff(P)) * P['dodge_pt'])
    prec = P['prec'][zone]
    if kind == 'sig':
        prec = min(P['sig_cap'], prec + att.sp['sig']['bonus'] / 100)
    return prec * (1 - dodge)


def basic_dpt(att, dfn, P):
    """Meilleure espérance de dégâts d'une basique (pour valoriser fracture et étourdissement)."""
    zones = [P['allo_basic_zone']] if att.alpha else ZONES
    return max(damage(att, dfn, z, 'basic', P) * hit_chance(att, dfn, z, 'basic', P) for z in zones)


def wound_value(att, dfn, zone, kind, P, dmg):
    """Valeur heuristique, en PV équivalents, de l'effet de blessure (R38 « en comptant la blessure probable »)."""
    def zone_val(z):
        if z == 'gorge':
            return P['bleed_pct'] * P['bleed_turns'] * dfn.maxpv
        if z == 'flanc':
            return 0 if dfn.frac else (1 - P['frac_mult']) * basic_dpt(dfn, att, P) * 4
        if dfn.limp:
            return 0
        bonus = 0.15 * dfn.maxpv if (P['limp_blocks_flee'] and dfn.Aeff(P) > att.Aeff(P)) else 0
        if P['limp_mode'] in ('regen', 'garantie_regen'):
            return bonus + 0.6 * max(0, damage(dfn, att, 'flanc', 'sig', P) - damage(dfn, att, 'flanc', 'basic', P)) + 0.04 * dfn.maxpv
        return bonus + P['limp_value'] * dfn.maxpv
    if kind == 'basic':
        if zone == 'pattes' and P['limp_mode'] in ('garantie', 'garantie_regen'):
            return zone_val(zone)
        if dmg < P['wound_threshold'] * dfn.maxpv:
            return 0
        return P['wound_chance'] * zone_val(zone)
    eff = att.sp['sig']['effet']
    if eff == 'zone':
        return zone_val(zone)
    if eff == 'stun':
        return basic_dpt(dfn, att, P)
    if eff == 'deep':
        return P['deep_pct'] * P['deep_turns'] * dfn.maxpv
    return 0


def options(att, dfn, P, allow_sig=True):
    out = []
    for kind in ('basic', 'sig'):
        if kind == 'sig' and not allow_sig:
            continue
        zones = ZONES
        if att.alpha and kind == 'basic':
            zones = [P['allo_basic_zone']]
        for z in zones:
            d = damage(att, dfn, z, kind, P)
            h = hit_chance(att, dfn, z, kind, P)
            v = h * (min(d, dfn.pv) + wound_value(att, dfn, z, kind, P, d))
            out.append((v, z, kind))
    # égalité : ordre gorge, flanc, pattes (tri stable)
    out.sort(key=lambda o: (-o[0], ZONES.index(o[1])))
    return out


# ---------- Politiques ----------
class Side:
    def __init__(self, team, role, policy, wild=False):
        self.team = team; self.role = role; self.policy = policy; self.wild = wild
        self.active = 0
        self.stats = Counter()

    @property
    def cur(self):
        return self.team[self.active]

    def alive_bench(self):
        return [i for i, d in enumerate(self.team) if d.alive and i != self.active]


def ai_choose(me, opp, P, turn):
    """Adversaire R35-R38."""
    d, o = me.cur, opp.cur
    if d.announced:
        return ('fire',)
    if d.end < P['cost_basic']:
        return ('rest',)
    if me.wild and P['wild_flee'] and not d.alpha and not (P['limp_blocks_flee'] and d.limp) and d.pv < P['flee_pct'] * d.maxpv and d.Aeff(P) > o.Aeff(P):
        return ('flee',)
    opts = options(d, o, P, allow_sig=d.end >= P['cost_sig'])
    v, z, kind = opts[0]
    if kind == 'sig':
        if P['telegraph'] == 'T1':
            return ('announce',)
        # T2 : meilleure basique + annonce, si l'endurance suffira au tour suivant
        bopts = [x for x in opts if x[2] == 'basic']
        vb, zb, _ = bopts[0]
        if d.end - P['cost_basic'] + P['regen'] >= P['cost_sig']:
            return ('attack', zb, 'basic', True, z)
        return ('attack', zb, 'basic', False)
    return ('attack', z, kind, False)


def matchup_score(d, o, P):
    my = max(1e-6, basic_dpt(d, o, P)); his = max(1e-6, basic_dpt(o, d, P))
    return (d.pv / his) / (max(1, o.pv) / my)


def player_choose(me, opp, P, turn):
    d, o = me.cur, opp.cur
    pol = me.policy
    if pol['kind'] == 'ai':
        c = ai_choose(me, opp, P, turn)
        return ('rest',) if c[0] == 'flee' else c
    # signature « fuite améliorée » (Dryosaurus, D-056) : utilisée seulement contre un animal sauvage
    if ('cap' in d.sp and not d.flee_used and opp.wild and not o.alpha and not o.sp.get('rival')
            and d.end >= P['cost_sig']):
        if pol.get('fuite_realiste'):
            # joueur réaliste : fuit seulement si le combat est perdu (tours avant sa mort < tours avant la mort de l'animal)
            # perte relative : le joueur voit son dinosaure perdre plus vite que l'animal (marge pol['marge'])
            perte_moi = 1 - d.pv / d.maxpv
            perte_animal = 1 - o.pv / o.maxpv
            if d.pv < 0.5 * d.maxpv and perte_moi > perte_animal + pol.get('marge', 0.1):
                return ('flee_sig',)
        elif d.pv < pol.get('fuite_seuil', 0.0) * d.maxpv:
            return ('flee_sig',)
    if P['player_telegraph'] and d.announced:
        return ('fire',)
    # Changement défensif : signature annoncée et létale (ou > 50 % PV) pour le dinosaure actif
    if pol.get('swap', True) and o.announced and me.alive_bench():
        sig_z = options(o, d, P)[0]
        worst = max(damage(o, d, z, 'sig', P) for z in ZONES)
        if worst >= d.pv or worst >= 0.5 * d.maxpv:
            best = max(me.alive_bench(), key=lambda i: me.team[i].pv - max(damage(o, me.team[i], z, 'sig', P) for z in ZONES))
            cand = me.team[best]
            if cand.pv - max(damage(o, cand, z, 'sig', P) for z in ZONES) > d.pv - worst:
                return ('swap', best)
    if d.end < P['cost_basic']:
        return ('rest',)
    if pol['kind'] == 'greedy':
        opts = options(d, o, P, allow_sig=d.end >= P['cost_sig'])
        v, z, kind = opts[0]
    elif pol['kind'] == 'fixed':
        z = pol['zone']
        kind = 'sig' if d.end >= P['cost_sig'] and pol.get('sig', True) else 'basic'
    elif pol['kind'] == 'random':
        z = random.Random(turn * 7919 + id(d) % 1000).choice(ZONES)
        kind = 'sig' if d.end >= P['cost_sig'] else 'basic'
    if kind == 'sig' and P['player_telegraph']:
        return ('announce',)
    return ('attack', z, kind, False)


def choose_replacement(side, opp, P):
    bench = side.alive_bench()
    if not bench:
        return None
    if side.role == 'player':
        return max(bench, key=lambda i: matchup_score(side.team[i], opp.cur, P))
    return bench[0]


# ---------- Résolution ----------
def apply_bleed(dfn, pct, P, turns):
    dfn.bleeds.append([pct, turns])
    if len(dfn.bleeds) > P['max_bleeds']:
        dfn.bleeds.pop(0)


def do_attack(att_side, dfn_side, zone, kind, P, rng, log, acted, actor_idx):
    a, d = att_side.cur, dfn_side.cur
    cost = P['cost_basic'] if kind == 'basic' else P['cost_sig']
    if a.end < cost:
        return
    a.end -= cost
    if kind == 'sig' and zone is None:
        # signature annoncée : zone choisie au moment de frapper (cible éventuellement changée)
            zone = max(ZONES, key=lambda z: hit_chance(a, d, z, 'sig', P) * (min(damage(a, d, z, 'sig', P), d.pv) + wound_value(a, d, z, 'sig', P, damage(a, d, z, 'sig', P))))
    h = hit_chance(a, d, zone, kind, P)
    att_side.stats[(kind, zone)] += 1
    if rng.random() >= h:
        att_side.stats['miss'] += 1
        return
    dmg = damage(a, d, zone, kind, P)
    full = d.pv == d.maxpv
    d.pv = max(0, d.pv - dmg)
    pct = dmg / d.maxpv
    log['max_hit'][(a.key, a.stage, kind)] = max(log['max_hit'][(a.key, a.stage, kind)], pct)
    if full and d.pv == 0 and d.stage == 'adulte':
        log['oneshot'][(a.key, d.key, kind)] += 1
    # blessures
    if kind == 'basic':
        if zone == 'pattes' and P['limp_mode'] in ('garantie', 'garantie_regen'):
            zone_wound(d, zone, P)
        elif dmg >= P['wound_threshold'] * d.maxpv and rng.random() < P['wound_chance']:
            zone_wound(d, zone, P)
    else:
        eff = a.sp['sig']['effet']
        if eff == 'zone':
            zone_wound(d, zone, P)
        elif eff == 'deep':
            apply_bleed(d, P['deep_pct'], P, P['deep_turns'])
        elif eff == 'stun':
            if log['turn'] > d.stun_immune_until:
                if not acted.get(dfn_side.role):
                    acted[dfn_side.role + '_stunned'] = True
                    d.stun_immune_until = log['turn'] + 1
                else:
                    d.skip_next = True
        if a.sp['sig']['perf']:
            d.perf = True
    # frénésie
    if d.alpha and not d.frenzy and d.pv > 0 and d.pv < P['frenzy']['seuil'] * d.maxpv:
        d.frenzy = True


def zone_wound(d, zone, P):
    if zone == 'gorge':
        apply_bleed(d, P['bleed_pct'], P, P['bleed_turns'])
    elif zone == 'flanc':
        d.frac = True
    else:
        d.limp = True


def fight(sideA, sideB, P, seed):
    """sideA = joueur, sideB = adversaire. Renvoie (issue, tours)."""
    rng = random.Random(seed)
    log = dict(turn=0, max_hit=defaultdict(float), oneshot=Counter())
    sides = {'player': sideA, 'ai': sideB}
    for t in range(1, P['max_turns'] + 1):
        log['turn'] = t
        acts = {}
        for role, me, opp in (('player', sideA, sideB), ('ai', sideB, sideA)):
            d = me.cur
            if d.skip_next:
                d.skip_next = False
                d.stun_immune_until = t + 1
                acts[role] = ('stunned',)
                continue
            fn = player_choose if role == 'player' else ai_choose
            acts[role] = fn(me, opp, P, t)
        acted = {}
        # (a) changements
        for role in ('player', 'ai'):
            if acts[role][0] == 'swap':
                sides[role].active = acts[role][1]
                sides[role].stats['swap'] += 1
                acted[role] = True
        # (b) autres actions par Agilité effective
        order = sorted(['player', 'ai'], key=lambda r: (-sides[r].cur.Aeff(P), 0 if r == 'player' else 1))
        for role in order:
            if acted.get(role):
                continue
            me = sides[role]; opp = sides['ai' if role == 'player' else 'player']
            act = acts[role]
            acted[role] = True
            if acted.get(role + '_stunned'):
                me.stats['stunned'] += 1
                continue
            if not me.cur.alive:
                continue
            if act[0] == 'stunned':
                me.stats['stunned'] += 1
            elif act[0] == 'rest':
                me.cur.end = min(P['end_max'], me.cur.end + P['rest_bonus'])
                me.stats['rest'] += 1
            elif act[0] == 'flee':
                me.stats['flee'] += 1
                return 'fuite', t, log
            elif act[0] == 'flee_sig':
                me.cur.end -= P['cost_sig']
                me.cur.flee_used = True
                me.stats['flee_sig'] += 1
                return 'fuite', t, log
            elif act[0] == 'announce':
                me.cur.announced = True
                me.stats['announce'] += 1
            elif act[0] == 'fire':
                me.cur.announced = False
                zf = getattr(me.cur, 'ann_zone', None) if P.get('zone_annoncee_fixe') else None
                do_attack(me, opp, zf, 'sig', P, rng, log, acted, role)
            elif act[0] == 'attack':
                _, z, kind, ann = act[:4]
                do_attack(me, opp, z, kind, P, rng, log, acted, role)
                if ann and me.cur.alive:
                    me.cur.announced = True
                    me.cur.ann_zone = act[4] if len(act) > 4 else None
                    me.stats['announce'] += 1
            # interruption si l'autre est K.O. : son action est annulée (il n'a pas agi)
            if not opp.cur.alive:
                acted['ai' if role == 'player' else 'player'] = True
        # effets de fin de tour
        for side in (sideA, sideB):
            for i, d in enumerate(side.team):
                if not d.alive:
                    continue
                for b in d.bleeds:
                    d.pv = max(0, d.pv - rnd(b[0] * d.maxpv))
                    b[1] -= 1
                d.bleeds = [b for b in d.bleeds if b[1] > 0]
                if d.alpha and not d.frenzy and 0 < d.pv < P['frenzy']['seuil'] * d.maxpv:
                    d.frenzy = True
                d.end = min(P['end_max'], d.end + max(0, P['regen'] - (1 if (d.limp and P['limp_mode'] in ('regen', 'garantie_regen')) else 0)))
        # K.O. et remplacement gratuit
        for role in ('player', 'ai'):
            side = sides[role]; opp = sides['ai' if role == 'player' else 'player']
            if not side.cur.alive:
                side.cur.announced = False
                r = choose_replacement(side, opp, P)
                if r is None:
                    return ('defaite' if role == 'player' else 'victoire'), t, log
                side.active = r
    return 'nul', P['max_turns'], log


def make_side(keys, stage, role, policy=None, wild=False, P=None):
    team = [Dino(k, s, P) for k, s in (keys if isinstance(keys[0], tuple) else [(k, stage) for k in keys])]
    return Side(team, role, policy or {'kind': 'greedy'}, wild=wild)


def run(pkeys, akeys, P, n=2000, pstage='adulte', astage='adulte', policy=None, wild=True, seed0=1):
    res = Counter(); turns = []; pstats = Counter(); astats = Counter()
    max_hit = defaultdict(float); oneshot = Counter()
    for i in range(n):
        A = make_side(pkeys, pstage, 'player', policy, P=P)
        B = make_side(akeys, astage, 'ai', wild=wild, P=P)
        out, t, log = fight(A, B, P, seed0 * 100003 + i)
        res[out] += 1; turns.append(t)
        pstats.update(A.stats); astats.update(B.stats)
        for k, v in log['max_hit'].items():
            max_hit[k] = max(max_hit[k], v)
        oneshot.update(log['oneshot'])
    turns.sort()
    return dict(win=res['victoire'] / n, lose=res['defaite'] / n, flee=res['fuite'] / n, draw=res['nul'] / n,
                med=turns[n // 2], p10=turns[n // 10], p90=turns[9 * n // 10],
                pstats=pstats, astats=astats, max_hit=max_hit, oneshot=oneshot)


def zone_share(stats):
    z = Counter()
    for k, v in stats.items():
        if isinstance(k, tuple):
            z[k[1]] += v
    tot = sum(z.values()) or 1
    return {k: z[k] / tot for k in ZONES}


def params(**kw):
    P = copy.deepcopy(BASE_PARAMS)
    for k, v in kw.items():
        P[k] = v
    return P


# ---------- Réglage proposé 1.4-A (session 1.4) ----------
def reglage_1_4_A(**over):
    kw = dict(telegraph='T2', adv=1.25, dis=0.80, pow_basic=5,
              prec={'gorge': 0.55, 'flanc': 0.90, 'pattes': 0.80},
              zmult={'gorge': 1.5, 'flanc': 1.0, 'pattes': 0.8},
              kzone={'blind': 1.5, 'vuln': 0.85, 'norm': 1.0},
              bleed_pct=0.04, limp_mode='garantie_regen', limp_blocks_flee=True,
              sig_pow_override={'allo': 7},
              species_override={'orni': dict(V=45, F=45, A=85, C=25), 'diplo': dict(V=80, F=40, A=20, C=60)})  # dryo : Rapide 35/45/95/25, signature de dégâts +10 et capacité de fuite (D-059, option B). Allosaurus signature 7 (D-060)
    kw.update(over)
    return params(**kw)


if __name__ == '__main__':
    P = reglage_1_4_A()
    for a in ['orni', 'stego', 'diplo']:
        for b in ['orni', 'stego', 'diplo']:
            r = run([a], [b], P, n=2000, policy={'kind': 'ai'}, wild=False)
            print(f"{a:6} contre {b:6} : {r['win']:.0%} de victoires, médiane {r['med']} tours")
