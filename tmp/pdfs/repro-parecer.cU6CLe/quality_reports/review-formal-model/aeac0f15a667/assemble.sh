#!/bin/sh
set -eu
cd "$(dirname "$0")"
{
 cat letter.md
 printf '\n---\n\n## Full review 1 · Design\n\n'
 cat design.md
 printf '\n---\n\n## Full review 2 · Technical presentation\n\n'
 cat technical.md
 printf '\n---\n\n## Full review 3 · Exposition\n\n'
 cat exposition.md
} > ../../2026-12-18_review-formal-model_ia_diffusion_17p.md
