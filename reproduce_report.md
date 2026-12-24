# reproduce_report.md — reproduction audit (NC revision, Round 3)

Date: 2026-12-24. Manuscript checked: `manuscript_ns/manuscript_ns.md` (rebuilt from `pipeline/manuscript_ns_build.py`, 72 references, abstract 147 words, main text 3124 words, Methods 4459 words).

- Checks: **170 PASS / 0 FAIL** of 170.

| Check | Expected (from result files) | Found in manuscript | Status | Note |
|---|---|---|---|---|
| EXP-1 dropout dir 10% | 47.6 | yes | PASS | text (V[drop10]=47.6) |
| EXP-1 dropout rnd 10% | 8.9 | yes | PASS | text (V[rdrop10]=8.9) |
| EXP-1 dropout thr 10% (V-check) | 62.3 | yes | PASS |  |
| EXP-1 budget dir 10% | 1,575 | yes | PASS | text (V[budget10]=1,575) |
| EXP-1 budget rnd 10% | -12 | yes | PASS | text (V[rbudget10]=-12) |
| EXP-1 budget thr 10% | 2,911 | yes | PASS | text (V[tbudget10]=2,911) |
| EXP-1 popdrop dir 10% | 5,320 | yes | PASS | text (V[popdrop10]=5,320) |
| EXP-1 popdrop rnd 10% | 1,186 | yes | PASS | text (V[rpopdrop10]=1,186) |
| EXP-1 popdrop thr 10% | 7,824 | yes | PASS | text (V[tpopdrop10]=7,824) |
| EXP-1 contrast dir-rnd 10% | 38.7 | yes | PASS | text (V[drdiff]=38.7) |
| EXP-6 rf_dir (spatial-block; ED Table 9) | 52.4 | yes | PASS |  |
| EXP-6 rf_rnd (spatial-block; ED Table 9) | 15.8 | yes | PASS |  |
| EXP-6 nc_dir (spatial-block; ED Table 9) | 67.4 | yes | PASS |  |
| EXP-6 nc_rnd (spatial-block; ED Table 9) | 19.2 | yes | PASS |  |
| EXP-6 sp_dir (spatial-block; ED Table 9) | 47.1 | yes | PASS |  |
| EXP-6 sp_rnd (spatial-block; ED Table 9) | 13.8 | yes | PASS |  |
| Moran I LST nanjing | 0.53 | yes | PASS |  |
| Moran I LST beijing | 0.55 | yes | PASS |  |
| Moran I LST shanghai | 0.42 | yes | PASS |  |
| EXP-7 npos | 201 | yes | PASS | V-check (V[exp7_npos]=201) |
| EXP-7 nonpos | 15 | yes | PASS | V-check (V[exp7_nonpos]=15) |
| EXP-7 ties (15) reported | 15 | yes | PASS |  |
| EXP-8 random audit TPR 10% | 8.0 | yes | PASS | text (V[exp8_rand_tpr10]=8.0) |
| EXP-8 random audit PPV | 98.6 | yes | PASS | text (V[exp8_rand_ppv10]=98.6) |
| EXP-8 residual audit TPR 10% | 32.9 | yes | PASS | text (V[exp8_resid_tpr10]=32.9) |
| EXP-8 residual audit PPV | 99.8 | yes | PASS | text (V[exp8_resid_ppv10]=99.8) |
| EXP-8 audits per caught random | 12.4 | yes | PASS | text (V[exp8_rand_audits]=12.4) |
| EXP-8 audits per caught residual | 3.0 | yes | PASS | text (V[exp8_resid_audits]=3.0) |
| EXP-9 target_rho0.00 | 3.0 | yes | PASS | text (V[exp9_rho0]=3.0) |
| EXP-9 target_rho0.25 | 15.8 | yes | PASS | text (V[exp9_rho25]=15.8) |
| EXP-9 target_rho0.50 | 26.7 | yes | PASS | text (V[exp9_rho50]=26.7) |
| EXP-9 target_rho0.75 | 38.6 | yes | PASS | text (V[exp9_rho75]=38.6) |
| EXP-9 target_rho1.00 | 48.8 | yes | PASS | text (V[exp9_rho100]=48.8) |
| EXP-9 feature_pass | 38.7 | yes | PASS | text (V[exp9_feat]=38.7) |
| EXP-9 label_directional | 47.7 | yes | PASS | text (V[exp9_label]=47.7) |
| EXP-9 label_random | 9.9 | yes | PASS | text (V[exp9_label_rnd]=9.9) |
| price layer median | 3,000 | yes | PASS |  |
| proceeds layer median | 108.5 | yes | PASS |  |
| Xi'an unit 3,432 | 3,432 | yes | PASS |  |
| Nanjing 18,576 | 18,576 | yes | PASS |  |
| Shenzhen 170 | 170 | yes | PASS |  |
| expansion new cases (13) | 13 | yes | PASS |  |
| total records (53) | 53 | yes | PASS |  |
| expansion entries 14, quotes verified 14/14 | 14/14 | yes | PASS |  |
| base kappa asset_type (ED Table 8) | 0.92 | yes | PASS |  |
| base kappa evidence_of_environmental_link (ED Table 8) | 0.88 | yes | PASS |  |
| base kappa cross_validation_status (ED Table 8) | 0.81 | yes | PASS |  |
| EXP-12 mean Fleiss kappa (ED Table 13) | 0.605 | yes | PASS | ED Table 13 mean |
| EXP-12 min Fleiss kappa (ED Table 13) | 0.305 | yes | PASS | ED Table 13 min |
| EXP-12 fields >= 0.75 (3 cited in Methods) | 3 | yes | PASS |  |
| ED Table 21 exists with interpretive counts | 28 supply / 22 monetization / 14 vendor | yes | PASS |  |
| main text free of kappa values | 0 kappa | yes | PASS |  |
| EXP-14 clustered directional dropout | 51.8 | yes | PASS | text (V[e14_dir_clu]=51.8) |
| EXP-14 clustered random dropout | 12.4 | yes | PASS | text (V[e14_rnd_clu]=12.4) |
| EXP-14 independent directional dropout | 49.8 | yes | PASS | text (V[e14_dir_ind]=49.8) |
| EXP-14 independent random dropout | 9.0 | yes | PASS | text (V[e14_rnd_ind]=9.0) |
| EXP-14 clustered budget shift | 1,834 | yes | PASS | text (V[e14_bud_clu]=1,834) |
| EXP-14 cluster size | 15.1 | yes | PASS | text (V[e14_cluster_size]=15.1) |
| EXP-14 n centres | 8.7 | yes | PASS | text (V[e14_ncenters]=8.7) |
| EXP-14 pos configs 9/9 both modes | 9/9 | yes | PASS |  |
| EXP-14 detection residual clustered | 23.6 | yes | PASS | text (V[e14d_res_clu]=23.6) |
| EXP-14 detection random clustered | 8.0 | yes | PASS | text (V[e14d_rand_clu]=8.0) |
| EXP-14 residual AUC clustered | 0.71 | yes | PASS | text (V[e14d_auc_clu]=0.71) |
| EXP-14 residual AUC independent | 0.81 | yes | PASS | text (V[e14d_auc_ind]=0.81) |
| EXP-15 residual recovered (10%, c=200) | 508 | yes | PASS |  |
| EXP-15 residual net (+¥308) | +¥308 | yes | PASS |  |
| EXP-15 residual net c=50 (+¥458, three-tier) | +¥458 | yes | PASS |  |
| EXP-15 residual net c=500 (+¥8, three-tier) | +¥8 | yes | PASS |  |
| EXP-15 random recovered (132) | ¥132 for random audit | yes | PASS |  |
| EXP-15 random net tiers (+82/−68/−368; ED Table 15C) | +¥82, −¥68 or −¥368 | yes | PASS |  |
| EXP-15 linearity R2 | 0.997 | yes | PASS |  |
| EXP-15 MISALLOCATION baseline 1,575 | 1,575 | yes | PASS |  |
| EXP-16 pooled | 40.6 | yes | PASS | text (V[e16_pool]=40.6) |
| EXP-16 CI lo | 30.6 | yes | PASS | text (V[e16_ci_lo]=30.6) |
| EXP-16 CI hi | 50.5 | yes | PASS | text (V[e16_ci_hi]=50.5) |
| EXP-16 PI lo | 3.7 | yes | PASS | text (V[e16_pi_lo]=3.7) |
| EXP-16 PI hi | 77.4 | yes | PASS | text (V[e16_pi_hi]=77.4) |
| EXP-16 tau2 (V-check; ED Table 16) | 230 | yes | PASS |  |
| EXP-16 I2 | 99.9 | yes | PASS | text (V[e16_I2]=99.9) |
| EXP-16 R2 0.82 (ED Table 16) | 0.82 | yes | PASS |  |
| EXP-16 eta2 rate 46% (ED Table 16) | 46% | yes | PASS |  |
| EXP-16 eta2 model 14% (ED Table 16) | 14% | yes | PASS |  |
| EXP-16 eta2 shift 13% (ED Table 16) | 13% | yes | PASS |  |
| EXP-16 eta2 city 10% (ED Table 16) | 10% | yes | PASS |  |
| EXP-16 eta2 residual 18% (ED Table 16) | 18% | yes | PASS |  |
| EXP-16 within-config draw variance 3% (text or ED) | 3% | yes | PASS |  |
| EXP-16 ties 15 all ridge | 15 | yes | PASS |  |
| EXP-18 mean top-10 overlap | 7.8 | yes | PASS | text (V[e18_overlap]=7.8) |
| EXP-18 match counts identical 15/15 | 15 | yes | PASS |  |
| EXP-18 extra query hits range 0-100 | 0-100 | yes | PASS |  |
| EXP-18 extra relevant in top-10 total | 1 | yes | PASS | one hit for 'China satellite data' listed in ED Table 20 |
| EXP-21 rows 3240 | 3240 | yes | PASS |  |
| EXP-21 OOF directional dropout 10% | 55.5 | yes | PASS | text (V[oof_drop10]=55.5) |
| EXP-21 OOF random dropout 10% | 12.4 | yes | PASS | text (V[oof_rdrop10]=12.4) |
| EXP-21 OOF threshold dropout 10% | 59.5 | yes | PASS | text (V[oof_tdrop10]=59.5) |
| EXP-21 OOF contrast dir-rnd (V-check; ED Table 17) | 43.1 | yes | PASS | config-mean contrast 43.1 (CI 29.6-56.2); reported in ED Table 17 |
| EXP-21 OOF positive configs 9/9 | 9 | yes | PASS |  |
| EXP-22 directional 10% | 47.6 | yes | PASS | text (V[e22_dir]=47.6) |
| EXP-22 nonvuln 10% | 1.3 | yes | PASS | text (V[e22_nonvuln]=1.3) |
| EXP-22 randsign 10% | 20.4 | yes | PASS | text (V[e22_randsign]=20.4) |
| EXP-22 contrast dir-randsign (V-check; ED Table 18) | 27.2 | yes | PASS |  |
| EXP-22 directional > randsign 9/9 (data) | 9 | yes | PASS |  |
| EXP-23 e23_uniform10 (uniform top 0.10) | 1,277 | yes | PASS | text (V[e23_uniform10]=1,277) |
| EXP-23 e23_vuln10 (vulnerability top 0.10) | 1,408 | yes | PASS | text (V[e23_vuln10]=1,408) |
| EXP-23 e23_pop10 (population top 0.10) | 1,575 | yes | PASS | text (V[e23_pop10]=1,575) |
| EXP-23 e23_uniform5 (ED Table 19; V-check) | 1,424 | yes | PASS |  |
| EXP-23 e23_uniform20 (ED Table 19; V-check) | 1,143 | yes | PASS |  |
| EXP-23 population rule equals EXP-1 budget | 1,575 | yes | PASS |  |
| EXP-23 residual-random diff | 23.9 | yes | PASS | text (V[e23_diff_res]=23.9) |
| EXP-23 paired CI lo | 22.8 | yes | PASS | text (V[e23_diff_res_lo]=22.8) |
| EXP-23 paired CI hi | 24.7 | yes | PASS | text (V[e23_diff_res_hi]=24.7) |
| EXP-23 90/90 units positive, q<0.001 (data) | 90 | yes | PASS |  |
| ScienceDB checksums (md5) | 107 ok / 0 bad | yes | PASS |  |
| abstract <=150 words | 147 | yes | PASS |  |
| main text <=3500 words | 3124 | yes | PASS |  |
| no unresolved template placeholders | 0 | yes | PASS |  |
| exactly one reserved [TODO: DOI] (or one backfilled Zenodo DOI), placed after the GitHub URL | [TODO: DOI] or zenodo doi | yes | PASS | [TODO: DOI] |
| data/code availability cites the public GitHub repository (tag v1.0) | github.com/chenyongjingg/illicit-env-data-recon | yes | PASS |  |
| ethics statement: institutional review not required (no placeholder) | Institutional review was not required | yes | PASS |  |
| Fig1 pdf+png exist | 2 | yes | PASS |  |
| Fig2 pdf+png exist | 2 | yes | PASS |  |
| Fig3 pdf+png exist | 2 | yes | PASS |  |
| Fig4 pdf+png exist | 2 | yes | PASS |  |
| Fig5 pdf+png exist | 2 | yes | PASS |  |
| ED Fig1 pdf+png exist | 2 | yes | PASS |  |
| ED Fig2 pdf+png exist | 2 | yes | PASS |  |
| ED Fig3 pdf+png exist | 2 | yes | PASS |  |
| ED Fig4 pdf+png exist | 2 | yes | PASS |  |
| display items: 5 figures + Table 1 = 6 <= 8 | 6 | yes | PASS |  |
| ED Table 22 present | 22 | yes | PASS |  |
| ED Table 23 present | 23 | yes | PASS |  |
| ED Table 24 present | 24 | yes | PASS |  |
| ED Table 25 present | 25 | yes | PASS |  |
| ED Table 26 present | 26 | yes | PASS |  |
| ED Table 27 present | 27 | yes | PASS |  |
| EXP-25 contrast range across six block/buffer variants | 23.0–39.7 | yes | PASS |  |
| EXP-25 lowest variant (20 km + 5 km buffer) | 38.8 vs 15.9 | yes | PASS |  |
| EXP-25 b5 reproduces EXP-6 spatialcv exactly | 0.0 | yes | PASS |  |
| EXP-26 OOF nonvuln dropout | 3.9% | yes | PASS |  |
| EXP-26 OOF randsign dropout | 20.0% | yes | PASS |  |
| EXP-26 contrast dir-randsign + CI | 35.5 pp (23.9–46.9) | yes | PASS |  |
| EXP-27 apparent validation RMSE rise | 0.150 °C | yes | PASS |  |
| EXP-27 selection change (directional) | 6% | yes | PASS |  |
| EXP-27 top-decile dropout directional / random | 65.1 / 13.5 | yes | PASS |  |
| EXP-19 ensemble directional | 62.4% | yes | PASS |  |
| EXP-19 ensemble random | 12.1% | yes | PASS |  |
| EXP-19 ensemble contrast + CI | 50.3 pp (46.0–54.3) | yes | PASS |  |
| EXP-19 ensemble 90/90 units positive | 90 | yes | PASS |  |
| EXP-24 Landsat 9 LST r range (ED Table 23) | 0.88-0.89 | yes | PASS |  |
| EXP-24 Landsat 9 NDVI r (ED Table 23) | 0.92 | yes | PASS |  |
| EXP-24 Landsat 9 level offsets (ED Table 23) | +3.7 and +9.2 | yes | PASS |  |
| EXP-24 alignment exact (0 m) | 0 | yes | PASS |  |
| ED Table 14 present | 14 | yes | PASS |  |
| ED Table 15 present | 15 | yes | PASS |  |
| ED Table 16 present | 16 | yes | PASS |  |
| ED Table 17 present | 17 | yes | PASS |  |
| ED Table 18 present | 18 | yes | PASS |  |
| ED Table 19 present | 19 | yes | PASS |  |
| ED Table 20 present | 20 | yes | PASS |  |
| ED Table 22 archived date sensitivity (ED check) | 31.2-49.1 vs 8.7-14.5 | yes | PASS |  |
| ED Table 15C three-tier block | present | yes | PASS |  |
| derived-data README (scene IDs, GHS epoch) | present | yes | PASS |  |
| traceability report 100% (all 58 rows PASS) | 58 / 58 | yes | PASS | rows anchored to quotes / derived / count; CSV overall=PASS for all: True |
| no [UNVERIFIED] in manuscript; verification record present | 0 | yes | PASS |  |
| stale string absent: '51 coded public records' | absent | yes | PASS |  |
| stale string absent: '51 records' | absent | yes | PASS |  |
| stale string absent: '36.4%' | absent | yes | PASS |  |
| stale string absent: '3,423' | absent | yes | PASS |  |
| stale string absent: '2004–2026' | absent | yes | PASS |  |
| stale string absent: 'pooled ten' | absent | yes | PASS |  |

## Notes carried forward

- EXP-1 was re-run with deterministic seeds (zlib.crc32 of a canonical key) after the audit found that the earlier implementation derived seeds from Python's salted `hash()`.
- EXP-3 detection numbers were superseded by EXP-8 and, for clustered contamination, by EXP-14.
- ScienceDB archive: 107/107 MD5 checksums match; DOI 10.57760/sciencedb.01dcm resolves (HTTP 200; live check cached).
- Round 3: primary analysis is EXP-21 (out-of-fold); EXP-1 is the in-sample sensitivity. EXP-14 (clustered contamination), EXP-15 (assumed-cost recovery), EXP-16 (decomposition/meta), EXP-18 (second snapshot), EXP-22 (dose-matched controls) and EXP-23 (reconciliation) are checked above.
- Word counts use whitespace-delimited tokens after removing <sup> tags (the earlier regex counter could swallow text between a literal '<' and a later '>'; fixed).
