# Research sources for the school site

Reviewed December 15, 2026. These sources inform the homepage, research page and policy brief. None evaluated Orchen. Keep the population, comparison group and type of evidence with each result.

| Source | Publication | What the evidence supports |
|---|---|---|
| [Harrison et al.](https://arxiv.org/abs/2609.14789) | September 13, 2026, preprint | Four weeks of GCSE science practice in England with Medly versus independent study. Hedges’ g was 0.33, with a 95% confidence interval of 0.18 to 0.48. Only 644 of 929 students completed the follow-up test. It used curriculum-based questions and did not measure final GCSE grades. |
| [Liu et al.](https://edworkingpapers.com/ai26-1598) · [Tables 2 and 3](https://edworkingpapers.com/sites/default/files/ai26-1598.pdf#page=42) | October 2026, working paper | The grade difference of −0.37 standard deviations applies to the 1,353 undergraduates in comparable sections of the same courses. Across the trial, 172 of the 1,152 students offered the tool used it. Most instructors chose direct instruction. Keep the distinction between offering access and using the tool. |
| [Bastani et al.](https://www.pnas.org/doi/10.1073/pnas.2422633122) | June 25, 2025, peer-reviewed, PNAS | In one Turkish high school, the basic GPT-4 group scored 17% below the control group in relative terms on a later independent math test, a difference of 5.4 percentage points. The tutor with teacher-designed hints and other safeguards showed no statistically significant difference from the control group. |
| [College Board, Figure 10](https://research.collegeboard.org/media/pdf/ai-research-brief-3-vf.pdf#page=17) | February 2026, survey | The 84% agreement about original expression describes the views of 2,963 college faculty respondents. Researchers did not measure changes in student writing. |
| [RAND](https://www.rand.org/pubs/research_reports/RRA4742-1.html) · [Figures 1, 2, 4 and 7](https://www.rand.org/content/dam/rand/pubs/research_reports/RRA4700/RRA4742-1/RAND_RRA4742-1.pdf) | March 17, 2026, survey | In December 2025, 1,214 U.S. students ages 12 to 29 reported on AI. Homework use rose from 48% in May to 62% in December. Concern about critical thinking rose from 54% in February to 67% in December. These answers describe behavior and beliefs. |
| [Brookings](https://www.brookings.edu/articles/a-new-direction-for-students-in-an-ai-world-prosper-prepare-protect/) | January 14, 2026, research review | The authors consulted more than 500 people across 50 countries, including educators, parents and students, and reviewed more than 400 studies. Their assessment weighs risks and potential benefits for children. |
| [OECD](https://www.oecd.org/en/publications/oecd-digital-education-outlook-2026_062a7394-en.html) | January 19, 2026, evidence review | The review emphasizes teaching goals, independent thinking, teacher involvement and evaluation. |
| [Kosmyna et al.](https://arxiv.org/abs/2506.08872) | June 2025, preprint revised December 31, 2025 | The essay-writing study included 54 participants in its first three sessions and 18 in the fourth. The EEG results cannot establish lasting harm or effects on children’s development. |

## Earlier claims to avoid

- The Brookings review did not follow a million students. Broader achievement trends also cannot establish how AI affected students.
- [Education Week](https://www.edweek.org/technology/real-time-data-shows-exactly-how-students-use-ai-on-school-technology/2026/03) reported that 95% of **deflected queries** involved attempts to get AI to do schoolwork. This percentage applies only to queries that triggered a response under district rules. Roughly 80% of conversations fell within district policy.

## Publishing the downloadable brief

Edit the brief HTML first. Change its displayed date and the ISO date on the same time element. Use that date as YYYYMMDD in the PDF download links on both the brief and the heads-of-school page so returning visitors receive the current edition.

Run `python3 scripts/generate-policy-brief.py` with ReportLab installed and DejaVu fonts under `/usr/share/fonts/truetype/dejavu`. The script reads the six evidence cards, three policy options, disclosure and twelve questions from the web edition. Render all three pages, check the source links and compare the result with the web edition before committing.
