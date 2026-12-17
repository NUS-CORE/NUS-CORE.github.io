// get the ninja-keys element
const ninja = document.querySelector('ninja-keys');

// add the home and posts menu items
ninja.data = [{
    id: "nav-home",
    title: "home",
    section: "Navigation",
    handler: () => {
      window.location.href = "/";
    },
  },{id: "nav-news",
          title: "News",
          description: "",
          section: "Navigation",
          handler: () => {
            window.location.href = "/news/";
          },
        },{id: "nav-research",
          title: "Research",
          description: "We bring control theory, optimization and machine learning together to make aerial robots agile, safe and intelligent.",
          section: "Navigation",
          handler: () => {
            window.location.href = "/research/";
          },
        },{id: "nav-people",
          title: "People",
          description: "The researchers and students of CORE Lab.",
          section: "Navigation",
          handler: () => {
            window.location.href = "/people/";
          },
        },{id: "nav-publications",
          title: "Publications",
          description: "Papers from CORE Lab, newest first.",
          section: "Navigation",
          handler: () => {
            window.location.href = "/publications/";
          },
        },{id: "nav-teaching",
          title: "Teaching",
          description: "Courses taught by Prof. Lin Zhao at NUS.",
          section: "Navigation",
          handler: () => {
            window.location.href = "/teaching/";
          },
        },{id: "nav-join-us",
          title: "Join Us",
          description: "Openings at CORE Lab, National University of Singapore.",
          section: "Navigation",
          handler: () => {
            window.location.href = "/join/";
          },
        },{id: "news-prof-lin-zhao-joined-the-national-university-of-singapore-and-founded-core-lab",
          title: 'Prof. Lin Zhao joined the National University of Singapore and founded CORE Lab....',
          description: "",
          section: "News",},{id: "news-finite-time-analysis-for-double-q-learning-is-accepted-to-neurips-2020-as-a-spotlight",
          title: 'Finite-Time Analysis for Double Q-learning is accepted to NeurIPS 2020 as a spotlight....',
          description: "",
          section: "News",},{id: "news-faster-non-asymptotic-convergence-for-double-q-learning-is-accepted-to-neurips-2021",
          title: 'Faster Non-asymptotic Convergence for Double Q-learning is accepted to NeurIPS 2021.',
          description: "",
          section: "News",},{id: "news-global-convergence-of-two-timescale-actor-critic-for-solving-lqr-is-accepted-to-aaai-2023-congrats-to-xuyang",
          title: 'Global Convergence of Two-timescale Actor-Critic for Solving LQR is accepted to AAAI 2023....',
          description: "",
          section: "News",},{id: "news-learning-agile-flight-maneuvers-deep-se-3-motion-planning-and-control-for-quadrotors-is-accepted-to-icra-2023",
          title: 'Learning Agile Flight Maneuvers: Deep SE(3) Motion Planning and Control for Quadrotors is...',
          description: "",
          section: "News",},{id: "news-the-co-pi-ed-project-on-robust-and-secure-intelligent-systems-for-autonomous-vehicles-won-the-ai-singapore-grand-challenge-award-in-robust-ai",
          title: 'The Co-PI’ed project on robust and secure intelligent systems for autonomous vehicles won...',
          description: "",
          section: "News",},{id: "news-our-project-on-fast-adaptive-meta-learning-control-of-aerial-robotic-systems-is-funded-by-the-moe-acrf-tier-2-grant",
          title: 'Our project on fast adaptive meta-learning control of aerial robotic systems is funded...',
          description: "",
          section: "News",},{id: "news-finite-time-analysis-of-single-timescale-actor-critic-is-accepted-to-neurips-2023-congrats-to-xuyang",
          title: 'Finite-time Analysis of Single-timescale Actor-Critic is accepted to NeurIPS 2023. Congrats to Xuyang!...',
          description: "",
          section: "News",},{id: "news-neural-moving-horizon-estimation-for-robust-flight-control-is-accepted-to-ieee-transactions-on-robotics-congrats-to-bingheng-zhengtian-and-shupeng",
          title: 'Neural Moving Horizon Estimation for Robust Flight Control is accepted to IEEE Transactions...',
          description: "",
          section: "News",},{id: "news-trust-region-neural-moving-horizon-estimation-for-robots-is-accepted-to-icra-2024-congrats-to-bingheng-and-xuyang",
          title: 'Trust-Region Neural Moving Horizon Estimation for Robots is accepted to ICRA 2024. Congrats...',
          description: "",
          section: "News",},{id: "news-welcome-research-fellows-dr-fenglan-wang-and-dr-lei-he",
          title: 'Welcome research fellows Dr. Fenglan Wang and Dr. Lei He!',
          description: "",
          section: "News",},{id: "news-prof-zhao-gave-an-invited-talk-at-the-rss-2024-workshop-on-frontiers-of-optimization-for-robotics-in-delft",
          title: 'Prof. Zhao gave an invited talk at the RSS 2024 workshop on Frontiers...',
          description: "",
          section: "News",},{id: "news-global-optimality-of-single-timescale-actor-critic-under-continuous-state-action-space-is-accepted-to-ijcai-2024-congrats-to-xuyang",
          title: 'Global Optimality of Single-Timescale Actor-Critic under Continuous State-Action Space is accepted to IJCAI...',
          description: "",
          section: "News",},{id: "news-welcome-phd-students-tianchen-sun-rui-huang-zichen-yan-and-ziyu-wan-and-master-s-by-research-students-shao-guo-and-tianyu-xu",
          title: 'Welcome PhD students Tianchen Sun, Rui Huang, Zichen Yan and Ziyu Wan, and...',
          description: "",
          section: "News",},{id: "news-welcome-phd-student-kuankuan-sima-and-master-s-student-xin-chen",
          title: 'Welcome PhD student Kuankuan Sima and master’s student Xin Chen!',
          description: "",
          section: "News",},{id: "news-robust-self-reconfiguration-for-fault-tolerant-control-of-modular-aerial-robot-systems-is-accepted-to-icra-2025-congrats-to-rui-siyu-and-zhiqian",
          title: 'Robust Self-Reconfiguration for Fault-Tolerant Control of Modular Aerial Robot Systems is accepted to...',
          description: "",
          section: "News",},{id: "news-prof-lin-zhao-received-the-inaugural-robert-brown-promising-researcher-award-moe-acrf-tier-2-and-the-college-teaching-excellence-award-ay2023-2024",
          title: 'Prof. Lin Zhao received the inaugural Robert Brown Promising Researcher Award (MOE AcRF...',
          description: "",
          section: "News",},{id: "news-our-team-won-the-judge-s-commendation-award-at-the-singapore-amazing-flying-machine-competition-category-e-drone-swarm-search-and-rescue",
          title: 'Our team won the Judge’s Commendation Award at the Singapore Amazing Flying Machine...',
          description: "",
          section: "News",},{id: "news-on-the-convergence-of-continuous-single-timescale-actor-critic-is-accepted-to-icml-2025-congrats-to-xuyang",
          title: 'On the Convergence of Continuous Single-timescale Actor-critic is accepted to ICML 2025. Congrats...',
          description: "",
          section: "News",},{id: "news-two-papers-accepted-to-iros-2025-mars-ftcp-project-and-dnd-filter",
          title: 'Two papers accepted to IROS 2025: MARS-FTCP [project] and DnD Filter.',
          description: "",
          section: "News",},{id: "news-incremental-policy-iteration-for-unknown-nonlinear-systems-with-stability-and-performance-guarantees-is-accepted-to-ieee-cdc-2025-congrats-to-qingkai-and-fenglan",
          title: 'Incremental Policy Iteration for Unknown Nonlinear Systems with Stability and Performance Guarantees is...',
          description: "",
          section: "News",},{id: "news-welcome-research-fellows-dr-lidong-li-and-dr-wenhan-cao-and-phd-students-nuthasith-gerdpratoom-shenao-wang-and-keyu-yan",
          title: 'Welcome research fellows Dr. Lidong Li and Dr. Wenhan Cao, and PhD students...',
          description: "",
          section: "News",},{id: "news-sign-safety-aware-image-goal-navigation-for-autonomous-drones-via-rl-is-accepted-to-ieee-ra-l-congrats-to-zichen-rui-lei-and-shao-project",
          title: 'SIGN: Safety-Aware Image-Goal Navigation for Autonomous Drones via RL is accepted to IEEE...',
          description: "",
          section: "News",},{id: "news-welcome-new-phd-students-yucong-wang-and-yichao-gao",
          title: 'Welcome new PhD students Yucong Wang and Yichao Gao!',
          description: "",
          section: "News",},{id: "news-diffpf-differentiable-particle-filtering-with-generative-sampling-via-conditional-diffusion-models-is-accepted-to-ieee-ra-l-congrats-to-ziyu",
          title: 'DiffPF: Differentiable Particle Filtering with Generative Sampling via Conditional Diffusion Models is accepted...',
          description: "",
          section: "News",},{id: "news-finite-time-analysis-of-actor-critic-methods-with-deep-neural-network-approximation-is-accepted-to-iclr-2026-kudos-to-xuyang-fengzhuo-and-keyu",
          title: 'Finite-Time Analysis of Actor-Critic Methods with Deep Neural Network Approximation is accepted to...',
          description: "",
          section: "News",},{id: "news-two-papers-accepted-to-icra-2026-aero-mppi-agile-mapless-drone-navigation-and-transformars-fault-tolerant-self-reconfiguration-of-modular-aerial-robots",
          title: 'Two papers accepted to ICRA 2026: AERO-MPPI (agile mapless drone navigation) and TransforMARS...',
          description: "",
          section: "News",},{id: "news-our-team-nus-aero-intelligence-won-the-champion-title-at-the-2026-safmc-high-speed-drone-flock-challenge",
          title: 'Our team NUS Aero Intelligence won the Champion title at the 2026 SAFMC...',
          description: "",
          section: "News",},{id: "news-safe-multi-agent-navigation-via-constrained-hjb-informed-learning-is-accepted-to-rss-2026-kudos-to-fenglan-xinguo-and-lei-project",
          title: 'Safe Multi-Agent Navigation via Constrained HJB-Informed Learning is accepted to RSS 2026. Kudos...',
          description: "",
          section: "News",},{id: "news-vipo-value-function-inconsistency-penalized-offline-reinforcement-learning-is-accepted-to-icml-2026-kudos-to-xuyang-keyu-and-guojian-project",
          title: 'VIPO: Value Function Inconsistency Penalized Offline Reinforcement Learning is accepted to ICML 2026....',
          description: "",
          section: "News",},{id: "news-congrats-to-dr-wenhan-cao-on-receiving-the-eric-and-wendy-schmidt-ai-in-science-postdoctoral-fellowship-awarded-to-no-more-than-five-scholars-at-nus-each-year-he-will-pursue-ai-for-robotics-at-core-lab",
          title: 'Congrats to Dr. Wenhan Cao on receiving the Eric and Wendy Schmidt AI...',
          description: "",
          section: "News",},{id: "news-core-lab-has-3-papers-accepted-to-iros-2026-congrats-to-everyone-on-the-excellent-teamwork",
          title: 'CORE Lab has 3 papers accepted to IROS 2026. Congrats to everyone on...',
          description: "",
          section: "News",},{id: "projects-agile-flight",
          title: 'Agile Flight',
          description: "Pushing aerial robots to fly fast and aggressively, through gates, gaps and clutter.",
          section: "Projects",handler: () => {
              window.location.href = "/research/agile-flight/";
            },},{id: "projects-control-theory",
          title: 'Control Theory',
          description: "Nonlinear, robust and data-driven control with guarantees, and the theory behind learning-based controllers.",
          section: "Projects",handler: () => {
              window.location.href = "/research/control-theory/";
            },},{id: "projects-embodied-ai",
          title: 'Embodied AI',
          description: "Foundation models that see, understand language and act, from aerial manipulation to world generation.",
          section: "Projects",handler: () => {
              window.location.href = "/research/embodied-ai/";
            },},{id: "projects-multi-agent-amp-modular-systems",
          title: 'Multi-Agent &amp;amp; Modular Systems',
          description: "Teams of robots that coordinate safely, and drone modules that dock into one machine and reconfigure on the fly.",
          section: "Projects",handler: () => {
              window.location.href = "/research/multi-agent/";
            },},{id: "projects-navigation",
          title: 'Navigation',
          description: "Drones that explore unknown spaces and find their goal from onboard vision alone.",
          section: "Projects",handler: () => {
              window.location.href = "/research/navigation/";
            },},{
        id: 'social-email',
        title: 'email',
        section: 'Socials',
        handler: () => {
          window.open("mailto:%7A%68%61%6F%6C%69%6E@%6E%75%73.%65%64%75.%73%67", "_blank");
        },
      },{
        id: 'social-github',
        title: 'GitHub',
        section: 'Socials',
        handler: () => {
          window.open("https://github.com/NUS-CORE", "_blank");
        },
      },{
        id: 'social-rss',
        title: 'RSS Feed',
        section: 'Socials',
        handler: () => {
          window.open("/feed.xml", "_blank");
        },
      },{
        id: 'social-scholar',
        title: 'Google Scholar',
        section: 'Socials',
        handler: () => {
          window.open("https://scholar.google.com/citations?user=091lFhYAAAAJ", "_blank");
        },
      },{
        id: 'social-youtube',
        title: 'YouTube',
        section: 'Socials',
        handler: () => {
          window.open("https://youtube.com/@CORE_Lab_NUS", "_blank");
        },
      },{
      id: 'light-theme',
      title: 'Change theme to light',
      description: 'Change the theme of the site to Light',
      section: 'Theme',
      handler: () => {
        setThemeSetting("light");
      },
    },
    {
      id: 'dark-theme',
      title: 'Change theme to dark',
      description: 'Change the theme of the site to Dark',
      section: 'Theme',
      handler: () => {
        setThemeSetting("dark");
      },
    },
    {
      id: 'system-theme',
      title: 'Use system default theme',
      description: 'Change the theme of the site to System Default',
      section: 'Theme',
      handler: () => {
        setThemeSetting("system");
      },
    },];
