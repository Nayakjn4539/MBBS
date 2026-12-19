---
status: pending
tags: []
subject: Community medicine
topic: Principles Of Epidemiology And Epidemiological Methods
up: 81
---

# Bradford hill’s criteria for causation

In epidemiology, distinguishing a mere statistical association from a true causal relationship is vital. The Bradford Hill criteria (also known as the Surgeon General’s Criteria) provide a framework to judge whether an observed statistical association plays a causal role in the etiology of a disease. 

**Mnemonic to remember the criteria:**
<u>*T*wo *S*illy *S*tudents *C*aught *B*ad *C*olds *D*oing *R*esearch *S*tudies</u>
*   **T**wo = **T**emporal association
*   **S**illy = **S**trength of association
*   **S**tudents = **S**pecificity of association
*   **C**aught = **C**onsistency of association
*   **B**ad = **B**iological plausibility
*   **C**olds = **C**oherence of association
*   **D**oing = **D**ose-response relationship
*   **R**esearch = **R**eversibility (Cessation of exposure)
*   **S**tudies = **S**tudy design

### 1. Temporal Association
*   Implies that the cause *must* precede the effect.
*   It considers the order of appearance and the length of the interval between the exposure and the disease.
*   It is the **<u>most important criterion</u>** of causal association.
*   *Best established by:* A prospective (concurrent) cohort study.

### 2. Strength of Association
*   The larger the magnitude of the association, the greater the likelihood of a causal relationship.
*   *Measured by:* **Relative Risk** (in cohort studies) and **Odds Ratio** (in case-control studies). 

### 3. Specificity of Association
*   Implies that the disease under study is caused *only* by the specific risk factor under study (a "one-to-one" relationship).
*   This is the **<u>most difficult criterion to establish</u>** and is considered the **weakest criterion** for causal association because a single factor can cause multiple diseases and multiple factors can cause a single disease.

### 4. Consistency of Association
*   The association is deemed consistent if the results are replicable in different settings and by different methods.
*   Evidence from a single study is seldom sufficient to establish causality.

### 5. Biological Plausibility
*   The association must have biological credibility.
*   The mechanism should be anatomically or physiologically explainable (e.g., hot smoke inhalation depositing chemical carcinogens directly into lung tissues).

### 6. Coherence of Association
*   The causal association must be coherent with (supported by) relevant known facts, historical trends, and related studies.

### 7. Dose-Response Relationship
*   Also known as a *biological gradient*.
*   Implies that an *increase in the dose* of the cause leads to an *increase in the incidence or prevalence* of the effect.
*   The presence of a dose-response relationship strongly supports causality.

### 8. Reversibility (Cessation of Exposure)
*   Implies that the removal of the possible cause or termination of the habit reduces the risk of the disease. 

### 9. Study Design
*   The ability to prove causation heavily depends on utilizing a strong epidemiological study design.
*   *Strongest ability to prove causation:* Meta-analysis and Randomized Controlled Trials (RCTs).
*   *Moderate ability:* Cohort and Case-Control studies.
*   *Weakest ability:* Cross-sectional and Ecological studies.

### Summary Table: Application of Criteria

| Criterion | Explanation | Classic Example (Cigarette Smoking & Lung Cancer) |
| :--- | :--- | :--- |
| **Temporality** | Cause happens before effect | Lung cancer occurs in smokers of long-standing duration; smoking precedes the cancer. |
| **Strength** | High relative risk / odds ratio | Smokers have a significantly high relative risk (e.g., 10 times greater risk) of developing lung cancer. |
| **Specificity** | Agent causes a specific disease | Hard to establish, as smoking also causes CHD and bronchitis, but the strongest link remains with lung cancer. |
| **Consistency** | Found across multiple studies | Over 50 retrospective and 9 prospective studies across different countries show the same association. |
| **Plausibility** | Biologically makes sense | Carcinogens in tobacco smoke are inhaled and deposited directly into the lungs. |
| **Coherence** | Matches known historical facts | Rising consumption of cigarettes historically matches the rising incidence of lung cancer deaths. |
| **Dose-Response**| More exposure = more disease | Lung cancer death rates increase progressively with the number of cigarettes smoked per day. |
| **Reversibility** | Less exposure = less disease | Quitting smoking leads to a progressive decline in the relative risk of lung cancer mortality. |

> [!warning] Diagram Alert
> Flowchart illustrating the 9 criteria of Bradford Hill arranged in a circle, all pointing towards a central hub labeled "Causal Inference"

### Clinical Relevance
Absolute proof of cause and effect is notoriously difficult to obtain in observational human studies due to the impossibility of controlling all confounding factors in a natural environment. Bradford Hill's criteria provide a crucial framework that guides public health experts and clinicians in evaluating epidemiological evidence. By systematically satisfying these criteria, health authorities can confidently implement preventive interventions (e.g., tobacco bans, dietary modifications) without needing to conduct definitive but highly unethical experiments on humans.

---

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
