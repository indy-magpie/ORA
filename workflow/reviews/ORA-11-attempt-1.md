# Independent review of the scoped network

Fresh-context verdict **pass**, candidate c2fc1eb10ca2bd3acae7a7f229b580a31390e7f6 and base a5a91440e39de0543c2f47af92ac9527243b34c1.

- C1. The reviewer rendered Dobson Table 1, p. 106, and independently compared the 16 printed values, ring positions, configurations and oil/peak identifiers with the OBS and EVD rows using Python CSV and Decimal. Each column sums to 100.0%. All four references, four compounds, three reactions, sixteen observations and twenty-five evidence rows passed relationship and controlled-value checks.
- C2. The reviewer read the two PDFs, including Dobson p. 102 and pp. 105–109 and the review pp. 768–769. Two fryer endpoints, background in starting oils, four unassigned peak configurations, eight predicted ring positions and four unobserved positions are accounted for. Each mechanism is an author interpretation. CL-72 has no conversion assay.
- C3. All nine legacy CSV counts and the specific C003 and R020 records were checked. The reviewer checked the project note and diagram, regenerated DOT and SVG independently and compared both byte-for-byte.

Commands included pdftoppm on Dobson PDF page 6, pdftotext -layout on both articles, Python csv/Decimal checks, sha256sum on the five tables, generator, figure files and PDFs, and XDG_CACHE_HOME=/tmp/ora11-review-cache python analysis/network/scoped.py --out /tmp/ora11-review-figure. Both cmp checks, python scripts/verify_recovery.py, python scripts/check_workflow.py check and git diff --check a5a9144..c2fc1eb passed. The figure's labels apply to these three arrows. Two endpoint mixtures cannot provide replicate precision or establish a causal pathway.
