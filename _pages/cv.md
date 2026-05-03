---
layout: archive
title: "CV"
permalink: /cv/
author_profile: true
redirect_from:
  - /resume
---

{% include base_path %}

Education
======
* Ph.D. in Engineering Science, Tecnologico de Monterrey, 2029 (expected)  
  * Research focus: Brain-Computer Interfaces for communication  
  * Supervisor: Dr. Mauricio Adolfo Ramírez Moreno  

* Exchange Semester, Kyung Hee University Global Campus, South Korea, 2023  
  * GPA: 4.35 / 4.5  

* B.Sc. in Biomedical Engineering, Tecnologico de Monterrey, 2024  
  * Graduated with honors (top 10%, GPA: 96.13)  


Work experience
======
* 2025–Present: Graduate Research Assistant  
  * IUCRC Brain Center International Site, Tecnologico de Monterrey  
  * Duties include: Technical support in research on neural engineering and humanities integration  

* 2023–2024: Undergraduate Research Assistant  
  * IUCRC Brain Center International Site, Tecnologico de Monterrey  
  * Duties included:  
    * Co-authored conference papers  
    * Developed preprocessing and feature extraction pipelines (EEG, HRV, EDA)  
    * Implemented machine learning models for cognitive state classification  


Research projects
======
* 2024: Mobile application for real-time stress monitoring in medical students  
  * Developed ML model for stress detection (Python)  
  * Built feature extraction pipeline for physiological signals  
  * Integrated system into a web API  
  * Designed and executed data acquisition protocol  

* 2022: Wearable device for stress detection in individuals with ASD  
  * Designed hardware for physiological signal acquisition  
  * Implemented embedded programming (C++ / Arduino)  
  * Developed PCB circuitry and wireless communication  
  * Designed 3D-printed enclosure  


Grants and funding
======
* 2025–2027: Technological Application for the Diagnosis and Regulation of Stress in UABC Students  
  * Funding: Universidad Autónoma de Baja California  
  * Amount: $550,000 MXN  
  * Role: Specialized consultant  
  * Principal investigator: Dr. Maday Alicia Coronel Santos  


Intellectual property
======
* 2024: Machine Learning Model for Mental Fatigue Prediction Using Biometric Data  
  * Public Registry of Copyright (Mexico)  
  * Registry Number: 03-2024-101412163300-01  
  * Role: Coauthor  


Skills
======
* Signal acquisition and analysis  
  * EEG, ECG, BVP, EDA (including HRV analysis)  

* Programming  
  * Python (NumPy, Pandas, Scikit-learn, MNE, BrainFlow)  
  * MATLAB (Signal Processing Toolbox, EEGLAB)  

* Software  
  * MS Office, SolidWorks, EAGLE  

* Languages  
  * Spanish (Native)  
  * English (C1)  
  * French (A2)  


Publications
======
  <ul>{% for post in site.publications reversed %}
    {% include archive-single-cv.html %}
  {% endfor %}</ul>
  
Talks
======
  <ul>{% for post in site.talks reversed %}
    {% include archive-single-talk-cv.html  %}
  {% endfor %}</ul>
  
Teaching
======
  <ul>{% for post in site.teaching reversed %}
    {% include archive-single-cv.html %}
  {% endfor %}</ul>
