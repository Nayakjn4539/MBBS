---
status: pending
tags: []
subject: Pharmacology
topic: Antidepressant Drugs
up: 513
---

# Bupropion

**Overview**
Bupropion is a widely used atypical antidepressant with a chemical backbone composed of beta-phenethylamine. It features a unique pharmacological profile with mild CNS stimulant effects and is notable for lacking the typical adverse effects of most other antidepressants, particularly weight gain and sexual dysfunction. 

**Mechanism of Action**
*   Acts primarily as a weak dopamine reuptake inhibitor and norepinephrine reuptake inhibitor by blocking the dopamine transporter (DAT) and the norepinephrine transporter (NET).
*   It may induce the presynaptic release of [[Dopamine Precursor - Levodopa|dopamine]] and [[norepinephrine]].
*   Modulates the vesicular monoamine transporter 2 (VMAT2).
*   By augmenting the dopaminergic reward function, it effectively reduces cravings associated with chemical dependence.

> [!warning] Diagram Alert
> Mechanism of action of Bupropion at the dopaminergic and noradrenergic synapses showing DAT and NET inhibition and interaction with VMAT2

**Pharmacokinetics**
*   **Absorption:** Well absorbed orally and administered clinically as a racemic mixture. 
*   **Metabolism:** Extensively metabolized in the liver, primarily via the CYP2B6 enzyme pathway and by 11beta-hydroxysteroid dehydrogenase. 
    *   It is converted into several active metabolites, including hydroxybupropion (which has similar pharmacological activity and accumulates to substantial systemic levels), threohydrobupropion, and erythrohydrobupropion.
*   **Half-life:** The elimination half-life of the parent drug is approximately 11 hours.
*   **Interactions:** Because it utilizes the CYP2B6 pathway rather than more commonly shared enzymes, it carries a relatively low risk for drug-drug interactions. 

**Clinical Indications**
1.  **Major Depressive Disorder**: Used as monotherapy or as an augmenting agent alongside SSRIs (especially valuable when patients experience SSRI-induced sexual dysfunction).
2.  **Seasonal Affective Disorder**: Indicated for the prevention of seasonal depression.
3.  **Smoking Cessation**: Helps decrease cravings and attenuates withdrawal symptoms of [[nicotine]]; it is frequently combined with a nicotine patch for better outcomes.
4.  **[[Obesity]]**: Used as a weight-loss adjunct in combination with [[naltrexone]].
5.  **[[Attention Deficit Hyperactivity Disorder]]** (ADHD): Used off-label or as an alternative therapeutic option.

**Adverse Effects**
Bupropion is generally well tolerated, but its inherent stimulant properties dictate its side effect profile:
*   **Neurological/Psychiatric:** Insomnia, agitation, nervousness, tremor, and vivid dreams. It is known to produce the highest rate of anxiety among all antidepressants.
*   **Gastrointestinal:** Dry mouth, nausea, and weight loss (due to an anorexic effect).
*   **Autonomic:** Sweating.
*   **Major Risk:** **[[Seizures]]**. It causes a highly dose-dependent reduction in the seizure threshold.

*Key Advantage:* It is devoid of significant anticholinergic effects, orthostatic hypotension, and does **not** cause [[erectile dysfunction]], anorgasmia, or other forms of sexual dysfunction.

| Feature / System | Bupropion Effect Profile |
| :--- | :--- |
| **[[Sedation]]** | Minimal to None (exhibits stimulant effects) |
| **Weight Gain** | None (typically causes weight loss) |
| **Sexual Dysfunction** | None |
| **Seizure Risk** | Severe / Highly Dose-Dependent |
| **Anticholinergic Effects** | Minimal to None |
| **Cardiovascular Effects** | Minimal to None |

**Contraindications & Precautions**
*   **Seizure Disorders**: Absolute contraindication for patients with a history of epilepsy or who are at risk for seizures.
*   **[[Eating Disorders]]**: Contraindicated in patients with bulimia or [[anorexia nervosa]] due to electrolyte imbalances that further increase the risk of seizures.
*   **Bipolar Illness**: Can precipitate manic episodes.
*   **Monoamine Oxidase Inhibitors** (MAOIs): Co-administration is contraindicated and requires strict washout periods to prevent toxicity.

**Dosage & Administration**
*   **Typical Dose:** 100-300 mg/day (usually formulated as sustained-release or extended-release tablets).
*   **Maximum Dose:** Should not exceed 400-450 mg/day for depression due to the sharp, dose-dependent risk of seizures.
*   **Smoking Cessation:** Typically dosed at 150 mg/day.

*Mnemonic:* Remember **"BUP"** for **B**upropion: 
*   **B**ulimia is contraindicated
*   **U**nlikely to cause sexual dysfunction or weight gain
*   **P**rovokes seizures (lowers threshold)

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
