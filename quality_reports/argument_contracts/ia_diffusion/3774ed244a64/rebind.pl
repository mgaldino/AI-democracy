# Convert source coordinates for the Deep Review diff and amend the affected claims.
use strict;
use warnings;
use POSIX qw(strftime);
my $when = strftime("%Y-%m-%dT%H:%M:%SZ",gmtime);
while (<>) {
  s/(?<![a-zA-Z0-9.])\b(2[3-9]\d|[3-8]\d\d|90[0-8])\b/$1+($1>=487?4:$1<=439||$1>=469?2:0)/ge;
  s/L625 further/L629 further/;
  s/98e9edd967b45ade6e79834a0ab37381b7b071fc2fac3ef21b6dba4c7ac5b497/3774ed244a645fe21d7f0d16254f4931865940581a878b6aec1609d6697bf3e1/g;
  s/98e9edd967b4/3774ed244a64/g;
  s/d9ed92deb7d247564efc646e503d052c71936a7ff2bce8e91664c5e655093996/0ff7157fa70e57ea536df0e80833b7887ca33dbe0ca109d6b1247b2e227bb4c1/g;
  s/13,646/13,430/g;
  s/13642/13430/g;
  s/2026-12-19T11:10:55Z/$when/g;
  s/See revalidation.md for substantive_scoped.*?Interpretive fidelity only\./See revalidation.md for substantive_scoped checks against ia_diffusion:98e9edd967b4:round1. Same IDs plus C23 and C24 for the two conditional commercial comparisons. S01 through S04 updated. Proofs unchanged.","All six historical readings reconciled against DR01 through DR12 and the revised text. Interpretive fidelity only./;
  s/retains the six earlier readings.*/retains all earlier IDs and introduces C23 and C24 for two sensitivity arguments. The scope of the proofs is unchanged./;
  s/No further hosting profit adjustment or US veto \(129, 218\)/No further hosting profit adjustment in the baseline, no US veto or endogenous price equilibrium (129, 218, 224, 292, 499)/;
  s/Further Chinese hosting profit changes are omitted \(129, 218\)/Further Chinese hosting profit changes are omitted in the baseline. The two sensitivity comparisons do not solve a new price game (129, 218, 224, 292, 499)/;
  s/Expansion requires lower suspension risk and raises US profit/At fixed margins expansion requires lower suspension risk and raises US supplier profit/;
  s/Expansion implies lower risk/At fixed margins expansion implies lower risk/;
  s/\(1−p\)\/n nonincreasing on each feasible interval\./(1−p)\/n nonincreasing on each feasible interval. For a continuous density of Z, compare density at m2n with mean density from zero to m2n. The former must be weakly lower./g;
  s/441–468/441–470/g;
  s/23.1 percentage points \[7.9,38.3\] per SD for moderate or large Chinese traffic-share gains, N=109\./23.1 percentage points [7.9,38.3] per SD for moderate or large Chinese traffic-share gains (53 of 109). Top band only (19 of 109) gives 18.0 [3.6,32.5]. Both bands excluding flagged countries (42 of 88) give 19.2 [−3.3,41.7]./;
  s/\[7.9,38.3\], N=109\./[7.9,38.3], 53 of 109. Top band only (19 of 109) gives 18.0 [3.6,32.5]. Both bands excluding flagged countries (42 of 88) give 19.2 [−3.3,41.7]./;
  s/continent controls/continent controls (Americas pooled)/;
  s/log income and continent\./log income and continent (Americas pooled)./;
  s/Neither μ nor beliefs measured\./Neither μ nor beliefs measured. The slope can mask opposite responses./;
  s/Coverage randomization across independent markets could test frequency\./Partial assistance does not identify public release. One common election conditions on the realized shock. Demand frequencies average over G./;
  s/Randomized coverage across independent markets could test frequency\. Intermediate coverage mapping is unspecified\./Varying assistance coverage cannot identify universal release. A common election conditions on the realized shock. Demand frequencies average over G./;
  s/Intermediate coverage mapping is unspecified\./No extrapolation from partial coverage. One election conditions on the common shock. Frequencies average over G./;
  s/441, 476–487/441, 476–487/;
  s/170–174, 300–319/53–61, 170–174, 300–319/;
  s/"C21","C22"\],"evidence":\["Propositions 1–4/"C21","C22","C23","C24"],"evidence":["Propositions 1–4/;
  if (/"claim_id":"C22","text"/) {
    chomp; $_ .= qq{,\n      {"claim_id":"C23","text":"Lower US margins can weaken the commercial gain and change the incentive to demand.","strength":"fixed-base sensitivity"},\n      {"claim_id":"C24","text":"Other Chinese provider profits and variable forgone rent can change which pairs induce payment.","strength":"conditional accounting test"}\n};
  }
  if (/"claim_id":"C22","source_locator"/) {
    chomp; $_ .= qq{,\n      {"claim_id":"C23","source_locator":"129, 147–160, 224, 499, 552","evidence":"At given n and B, a smaller m2 weakly raises p and weakly reduces D. T may fall. Expansion need not improve profits when margins change.","scope":"Fixed rates and costs in the baseline. No equilibrium pricing game."},\n      {"claim_id":"C24","source_locator":"129, 216, 284–292, 325–341, 499, 656–665","evidence":"Within each rule, at a given pair of forecasts, pay iff vRA + ΔH > (1+φ)R(nF). Sum gains worldwide and count the cost once.","scope":"Buyers’ terms fixed. ΔH concerns other providers only. The developer loses R(nF)>0. No assertion that P3 persists with arbitrary hosting losses. Table 2 still uses fixed R and zero ΔH."}\n};
  }
  if (/^\|C22\|/) {
    $_ .= "|C23|At fixed n and B a smaller m2 weakly raises p and weakly lowers D. T can fall. Profit need not rise with expansion if margins change. Rates and costs are fixed in the baseline.|129, 147–160, 224, 499, 552|\n|C24|At each pair and rule with buyer terms fixed, pay iff vRA + ΔH > (1+φ)R(nF). Positive R(nF) belongs to the developer. ΔH covers other providers only. Sum worldwide gains and count the cost once. Table 2 and P3 keep R fixed and ΔH zero.|129, 216, 284–292, 325–341, 499, 656–665|\n";
  }
  s/SHA-258/SHA-256/g;
  print;
}
