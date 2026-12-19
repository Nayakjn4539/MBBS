---
status: pending
tags: []
subject: Psychiatry
topic: Sex And Related Disorders
up: 123
---

# Frotteurism

# Frotteuristic Disorder (Frotteurism)

**Frotteurism** derives from the French word *frotter*, meaning "to rub". It is a paraphilic disorder characterized by recurrent and intense sexual arousal derived from touching or rubbing one's genitals or body against a nonconsenting, unsuspecting person. 

### Core Concept & Clinical Presentation
*   **The Setting:** The act, commonly referred to as *frottage*, frequently occurs in crowded, busy public places such as subways, buses, or sidewalks. In these environments, the perpetrator easily blends in, and the victim is often unable to immediately protest or recognize that the contact was intentional. 
*   **The Act:** The frotteur often uses his hands to rub the victim or rubs his pelvic area against the victim's buttocks or legs. The behavior is typically followed by or accompanied by masturbation to achieve orgasm.
*   **The Fantasy:** Frotteurs are generally passive and socially isolated. During the act, the individual may fantasize that the victim is mutually aroused by the touching, enjoys the encounter, or will eventually solicit sex from them.

### Demographics and Epidemiology
*   **Gender:** The disorder is observed almost exclusively in males. Females with frotteuristic preferences are extremely rare.
*   **Age of Onset:** Awareness of these urges typically emerges during adolescence or early adulthood. 
*   **Prevalence:** While uninvited sexual touching or rubbing against another person might occur in up to 30% of adult males in the general population, the clinical diagnosis of frotteuristic disorder applies to approximately 10% to 14% of adult males presenting to outpatient settings for paraphilic disorders.

**Easy-to-Remember Mnemonic: R.U.B.**
*   **R**ecurrent and intense arousal (lasting ≥ 6 months)
*   **U**nsuspecting and nonconsenting victims
*   **B**usy, crowded environments (e.g., trains, buses)

---

### Diagnostic Criteria 

Before making a diagnosis, it is crucial to differentiate between a *paraphilia* (the sexual interest itself) and a *paraphilic disorder* (the interest causing distress, impairment, or harm to others). If a patient acts on the urges with a nonconsenting person, the criteria for the disorder are automatically met.

| Feature | DSM-5 (Frotteuristic Disorder) | ICD-10 (Other Disorders of Sexual Preference) |
| :--- | :--- | :--- |
| **Duration** | ≥ 6 months | Not strictly specified, but generally persistent |
| **Core Symptoms** | <br> • Recurrent, intense sexual arousal from touching or rubbing against a nonconsenting person.<br> • Manifested by fantasies, urges, or behaviors. | <br> • Sexual arousal derived from rubbing against people in public spaces. |
| **Psychosocial Impact** | <br> • The individual has acted on the urges with a nonconsenting person, OR<br> • The urges/fantasies cause marked distress or impairment in social, occupational, or other areas of functioning. | <br> • Causes marked distress and/or psychosocial impairment. |
| **Specifiers** | <br> • **In a controlled environment:** Living in an institution where opportunities to offend are restricted.<br> • **In full remission:** No distress, impairment, or acting out with nonconsenting persons for ≥ 5 years in an uncontrolled environment. | N/A |

---

### Etiology and Pathogenesis
The exact cause of frotteuristic disorder is unknown, but a biopsychosocial model is generally applied:
*   **Psychodynamic Theory:** The behavior may be an attempt to meet unmet childhood dependency needs through inappropriate physical contact. It may also represent a fixation or regression to an earlier stage of psychosexual development.
*   **Behavioral (Learning) Theory:** Paraphilias often begin via conditioning. Accidental physical contact in a crowded space may become paired with intense sexual arousal, which is subsequently reinforced positively through masturbation. 
*   **Biological/Neurobiological Factors:** 
    *   *Monoamine Hypothesis:* Dysregulation in dopamine, serotonin, and norepinephrine systems—which modulate sexual motivation and appetite—is heavily implicated.
    *   *Neuroanatomical:* Subtle frontotemporal lobe damage or dysfunction may impair the individual's ability to control sexual impulses and inhibit inappropriate behavior.

---

### Differential Diagnosis & Comorbidity

**Differential Diagnosis:**
*   **Antisocial Personality Disorder (ASPD) & Conduct Disorder:** Adolescents with conduct disorder or adults with ASPD may touch others inappropriately as part of generalized norm-breaking behavior, but they lack the specific, sustained sexual interest and arousal characteristic of frotteurism.
*   **Substance Use Disorders:** Intoxicated individuals (especially on stimulants like cocaine or amphetamines) might engage in a single episode of inappropriate rubbing due to disinhibition. Frotteuristic disorder should only be diagnosed if recurrent urges and behaviors persist when the individual is sober.

**Comorbidity:**
*   **Paraphilic Crossover:** Frotteurs frequently suffer from multiple paraphilias. The most common co-occurring paraphilias are **Exhibitionism** and **Voyeurism**.
*   **Other Psychiatric Disorders:** High rates of comorbid major depressive disorder, bipolar disorder, anxiety disorders, hypersexuality, and substance use disorders.

---

### Management and Treatment
Treatment of frotteuristic disorder often involves a multimodal approach aimed at increasing impulse control, developing empathy, and reducing the biological sex drive.

**1. Psychological Interventions (First-Line)**
*   **Cognitive-Behavioral Therapy (CBT):** The most empirically supported psychotherapy for sex offenders. It includes cognitive restructuring (breaking down the rationalizations used to justify the behavior), social skills training, sex education, and trigger avoidance.
*   **Victim Empathy & Aversive Behavior Rehearsal:** The therapist may videotape the patient acting out their paraphilia with a mannequin and subsequently confront them to highlight their cognitive distortions and lack of victim empathy.
*   **Insight-Oriented Psychotherapy:** Helps the patient understand the underlying psychodynamics and life stressors (e.g., rejection or loneliness) that precipitate the urge to act out.

**2. Pharmacological Treatments**
*   **Selective Serotonin Reuptake Inhibitors (SSRIs):** Medications like fluoxetine and paroxetine can effectively diminish paraphilic obsessive-compulsive urges, decrease the overall time spent engaging in unconventional sexual fantasies, and reduce general hypersexuality.
*   **Antiandrogens / Hormonal Agents:** Reserved for severe, treatment-refractory, or dangerous cases. Drugs such as medroxyprogesterone acetate or GnRH agonists (e.g., leuprolide, triptorelin) chemically lower serum testosterone levels. This "chemical castration" significantly blunts the sexual drive to manageable levels, giving the patient better behavioral control. 

**3. External Controls**
*   Because the condition involves violating the rights of others, criminal justice involvement (probation, incarceration, or supervised treatment) is often the primary external control mechanism used to prevent recidivism while therapy is initiated.

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
