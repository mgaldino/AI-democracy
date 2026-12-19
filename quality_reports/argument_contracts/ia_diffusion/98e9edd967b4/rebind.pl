# Rebind the three reader-facing / structured records to this one known diff.
use strict;
use warnings;
use POSIX qw(strftime);
my $when = strftime("%Y-%m-%dT%H:%M:%SZ",gmtime);
while (<>) {
  s/(?<![a-zA-Z0-9.])\b(309|3[1-9]\d|[4-8]\d\d|90[0-6])\b/$1+2/ge;
  s/bea28718a2bddfe015f76bac15010061ddedec596fe238df216aa2c776a296ce/98e9edd967b45ade6e79834a0ab37381b7b071fc2fac3ef21b6dba4c7ac5b497/g;
  s/bea28718a2bd/98e9edd967b4/g;
  s/2f9005a8cddac6276fc1d8c3e1f35b96b2fc8aae65f926e665d1b191a33cc30a/d9ed92deb7d247564efc646e503d052c71936a7ff2bce8e91664c5e655093996/g;
  s/7ed024bd75a575940b143a81ccc55948414a30725bdfe9085a58ba9f94f36d37/90f3f8644c8695230f08f72a92a4b18b6390de9618c79ecb176c00d278ff68b9/g;
  s/13,543/13,642/g;
  s/13541/13642/g;
  s/\(\.\.\/\.\.\/\.\.\/\.\.\/(?:output\/pdf\/)?ia_diffusion\./(ia_diffusion./g;
  s/2026-12-19T10:41:19Z/$when/g;
  s/See revalidation.md for substantive_scoped.*?Interpretive fidelity only\./See revalidation.md for substantive_scoped checks against ia_diffusion:bea28718a2bd:round1. Same claim IDs. S01, S02, S03 and S05 clarified. S04 and S06 unchanged.","All six records reconciled with the independent final reading and the updated locators. Interpretive fidelity only./;
  s/retains prior IDs, preserves C17.*/retains the six earlier readings and all claim IDs. The independent reader and the contract reviewer checked the changed claims and their dependencies./;
  s/A guarantee requires changed decisions at each original equilibrium base\./At each original equilibrium base a guarantee requires changed decisions by a positive mass of administrations. Their identities may vary across bases./;
  s/at every closed root\. A single/at every closed root, with the switching group allowed to vary. A single/;
  s/Free switching, g=B−x/Free switching, eight common units and a US-only fraction 1−x of a ninth, g=B−x/;
  s/free switching, common repeat/free switching, eight common units and a US-only fraction 1−x of a ninth, common repeat/;
  s/At C\/v=\.40/In the A.4 example, demand frequency is nondecreasing in sales under the closed schedule. This sign is not required throughout the region. At C\/v=.40/;
  s/298–317, 495/298–317, 495/;
  s/No general sales sign follows from payment\./Across markets, payment allows either sales sign. Within a known market, observing payment can eliminate forecasts./;
  s/This inference holds hosting profits fixed\./This inference holds hosting profits fixed. Across markets both sales signs are possible./;
  s/288–290, 409, 875/216, 288–290, 409, 875/g;
  s/80% to 83% survives/Forecasting 80% after release attracts fewer than 80%. The gain from 80% to 83% survives/;
  s/309, 390/311, 390/;
  s/L623 further/L625 further/;
  print;
}
