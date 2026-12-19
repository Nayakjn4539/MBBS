---
status: pending
tags: []
subject: Pharmacology
topic: Chronic Obstructive Lung Disease
up: 220
---

# Inhaled Corticosteroids for Chronic Obstructive Lung Disease

### Role of Inhaled Corticosteroids in Chronic Obstructive Pulmonary Disease 

Unlike their primary role as a cornerstone treatment in [[bronchial asthma]], the use of inhaled corticosteroids (ICS) in Chronic Obstructive Pulmonary Disease ([[Chronic Bronchitis|COPD]]) is limited and highly specific. 

#### Efficacy and Limitations
*   **Reduced Efficacy:** ICS therapy is significantly less effective in treating COPD than it is in bronchial asthma.
*   **Lack of Disease Modification:** They have *no effect* on the long-term progression of COPD, nor do they reduce mortality rates. 
*   **Anti-inflammatory Resistance:** Corticosteroids do not exhibit a clinically significant anti-inflammatory effect in COPD airways.

#### Mechanism of Corticosteroid Resistance
Patients with COPD develop an active resistance mechanism to the anti-inflammatory properties of [[glucocorticoids]]. 
1.  High levels of [[oxidative stress]] are present in the lungs of COPD patients.
2.  This oxidative stress impairs the activity of the enzyme histone deacetylase 2 (HDAC2).
3.  Reduced HDAC2 activity prevents the corticosteroids from successfully switching off the activated inflammatory genes, leading to steroid resistance.

> [!warning] Diagram Alert
> flowchart showing oxidative stress in COPD leading to decreased HDAC2 activity, resulting in corticosteroid resistance and unchecked lung inflammation

#### Clinical Indications for ICS in COPD
Due to their limited efficacy and potential for long-term systemic side effects, ICS are selectively prescribed. They are *only* indicated for reducing exacerbations in patients who meet specific criteria:
*   **Frequent Exacerbations:** Patients experiencing $\ge$ 2 severe exacerbations per year.
*   **Eosinophilic Phenotype:** Patients with elevated blood eosinophils (>300 cells/μL).

> **Mnemonic to remember ICS indications in COPD: FREE**
> **F**requent **R**elapse/Exacerbations ($\ge$ 2 per year)
> **E**osinophils Elevated (>300 cells/μL)
> **E**xclude if criteria aren't met!

#### Combination Therapy and Administration
When indicated, ICS are rarely used as monotherapy in COPD. They are optimally utilized in combination regimens to maximize bronchodilation and symptom control.
*   **Dual Therapy:** Formulated alongside a long-acting β2 agonist (LABA) (e.g., formoterol combined with mometasone or budesonide).
*   **Triple Therapy:** For optimal convenience and efficacy in symptomatic patients who benefit from steroids, ICS are administered via a triple fixed-dose inhaler that combines an ICS, a LABA, and a long-acting muscarinic antagonist (LAMA).

#### Withdrawal and De-escalation
Over-prescription of high-dose ICS in COPD is a common clinical issue. 
*   Because long-term use can cause significant systemic [[Oral Contraceptive Pills#Adverse Effects|adverse effects]], the therapy should be critically evaluated.
*   ICS can be safely withdrawn in COPD patients if they do *not* have frequent exacerbations and lack a high blood eosinophil count. 

#### Management of Acute Exacerbations
While *inhaled* steroids are used chronically only in specific patient subsets, systemic steroids play a different role during acute worsening of the disease.
*   A short course (1 to 3 weeks) of oral glucocorticoids may provide significant clinical benefit during an acute exacerbation of COPD.

### Summary Comparison: ICS in Asthma vs. COPD

| Feature | Bronchial Asthma | COPD |
| :--- | :--- | :--- |
| **Primary Role** | Mainstay/First-line anti-inflammatory therapy | Add-on therapy for selected severe cases |
| **Anti-inflammatory Effect** | Highly effective | Minimal due to active resistance |
| **Enzyme Activity (HDAC2)** | Normal functioning | Impaired by oxidative stress |
| **Effect on Disease Progression** | Significantly reduces progression | No effect on progression |
| **Effect on Mortality** | Decreases asthma-related mortality | No effect on mortality |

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
