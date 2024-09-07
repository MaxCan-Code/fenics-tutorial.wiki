// https://typst.app/docs/tutorial/advanced-styling
#set page(margin: 4%)
#set par(leading: 0.7em,spacing: 0.7em)
#set text(size: 10pt)
#set list(indent: 1em)
#show heading: set block(spacing: 0.7em)
#show link: underline
#align(
  center,
  grid(
    columns: (1fr, 1fr, 1fr),
    [https://github.com/MaxCan-Code],
    text(24pt, smallcaps[= Max Sun]),
    grid( gutter: 5pt,
      link("mailto:max.sun@bcaresearch.com"),
      [https://linkedin.com/in/max-sun-uoit], ),
  ),
)
#show heading.where(level: 1): h1 => [ #smallcaps(
    text(16pt, h1.body),
  ) #v(-0.4em) #line(length: 100%) ]
#let col3(title, loc, dur) = [ #grid(
    columns: (1fr, 1fr, 1fr),
    title, loc, dur,
  ) ]

= Qualifications
- *2+* years of experience in *database development*, *kdb+/q Developer Certificates*: Levels 1, 2, 3
- *Learned* APL, Lisp and Nix *independently*, *learned financial concepts* from APL role and kdb+ Capstone Projects
- Good knowledge of and familiarity with *Software Development Methodologies* and *Systems Development Life Cycle*:
  - Git workflows, CI, Agile, Kanban, DevOps
- Managed projects *independently and within a team*
- Keeps *client* communications *clear, precise, plain, and simple*
- Experience at *investment research firm* (BCA Research)
- Processed *time series* data from *large financial organisations*

= Experience
== #col3([Junior APL Developer], [BCA Research], [Jan 2023 -- Present])
// https://wikiwand.com/en/BCA%20Research
Learned Dyalog *APL* from scratch and used it with *SQL* to:
- Manage the *time series database* of *financial data*:
  CRUD, ETL, sanitation, metadata analysis
- *Extend existing GUI* to process new data source
  by converting source-specific data format to compatible format
- Retrieve *JSON* from *REST based OAuth2 API*
  with the client credentials grant type flow
- Ensure *data correctness* in flat file migration to SQL
  by *comparing and syncing* data across systems
- *Modernize and refactor 3* data retrieval functions into *1*
  by identifying and combining common operations
// - *Improve update processing speed* by *300%*
  // by grouping *100* update requests into bulk updates by data type
- Distinguish *active* and *inactive* time series
  by analyzing update history and metadata descriptors
- Sample code: https://github.com/MaxCan-Code/datakit

== #col3([Student Research Fellow], [Faulty of Science], [Jun 2022 -- Aug 2022])
- *Documented* setup, instructions, and parameters for running physics simulation
  with sources and further reading
- *Tuned simulation parameters* for efficient resource usage on cluster
  by profiling various runs
- Source code: https://github.com/MaxCan-Code/thesis

== #col3([Student Research Fellow], [Faulty of Science], [Jun 2021 -- Aug 2021])
- *Translated* simulation program from Python to Lisp
  using Hy, a Lisp that transpiles to Python
- *Ran and monitored simulations* on supercomputing cluster
  by submitting computing jobs with Slurm over SSH
- *Ensured reproducible simulation results*
  by tracking dependencies in reproducible lock files
- *Automated tests* by running CI workflows on GitHub Actions
  inside the Apptainer OCI container

== #col3([Thesis Student], [Faulty of Science], [Sep 2020 -- Apr 2021])
Title: Locating Objects with Active Electrolocation | Supervisor: Greg Lewis
- *Developed physics simulations* with
  JupyterLab on a port and shared directory specified via Docker Compose
- *Presented results* in LaTeX Beamer slides written in Emacs Org mode

= Presentations
== #col3([NumPy vs APL], [Colorado, USA], [LambdaConf 2024])
https://MaxCan-Code.github.io/numpy-tutorials/content/mooreslaw-tutorial.slides.html

== #col3([How Nix > Docker], [Toronto, Canada], [CppNorth 2022])
https://youtu.be/mNmaWeVoZE8

= Projects
== NixOS on Intel MacBook
- Minimalist terminal-centric setup
  preferring builtin features and defaults over extensions and frameworks

/*
= Awards
- Undergraduate Student Research Fellow Award (USRF) | Jun-Jul 2022
- USRF | Jun-Jul 2021
- Undergraduate Student Research Award (NSERC USRA) | May-Aug 2019
- NSERC USRA | May-Aug 2018
*/
= Volunteering
- ACM SIGPLAN Conferences: PLDI'24, SPLASH'23, ICFP'23, POPL'23 | https://conf.researchr.org/profile/conf/maxsun
- CppNorth: 2024, 2023, 2022

= Education
== #col3([Oshawa, ON], [UOIT], [Sep 2017 -- Apr 2023])
*Major*: Applied and Industrial Mathematics, BSc
| *Minor*: Computational Science
| Degree not obtained
