---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Antianginal Drugs
up: 608
---

# Beta Blockers as Antianginal

### Mechanism of Action
Beta-blockers act as competitive antagonists at beta-adrenergic receptors, primarily targeting the heart to mitigate the effects of the [[Autonomic Nervous System|sympathetic nervous system]]. 
* **Decreased Oxygen Demand:** By blocking beta-1 receptors, these drugs produce negative chronotropic (decreased heart rate) and negative inotropic (decreased myocardial contractility) effects. 
* **Improved Ischemic Balance:** The profound reduction in heart rate and contractility leads to a direct decrease in myocardial oxygen consumption (or myocardial oxygen demand), resolving the ischemia that causes anginal pain. 
* **Blood Pressure Reduction:** They also lower [[blood pressure]] by decreasing [[cardiac output]] and inhibiting renin release from the kidneys, further reducing cardiac afterload.

> [!warning] Diagram Alert
> Flowchart demonstrating the mechanism of action of beta-blockers in reducing myocardial oxygen demand and their synergistic hemodynamic interactions with organic nitrates

### Classification of Beta-Blockers in Angina
When treating ischemic heart disease, cardioselective beta-blockers are generally preferred over non-selective agents to minimize peripheral and respiratory side effects. 

**Mnemonic to remember Cardioselective Beta-blockers:**
> **Mr. BEAN Cardiologist** 
> **M**etoprolol
> **B**isoprolol / **B**etaxolol
> **E**smolol
> **A**tenolol / **A**cebutolol
> **N**ebivolol

| Drug Name | Selectivity | Clinical Profile & Features |
| :--- | :--- | :--- |
| **Propranolol** | Non-selective (β1, β2) | The prototype beta-blocker. Widely used, but avoidance is necessary in asthmatic patients due to β2 blockade. |
| **Atenolol** | Cardioselective (β1) | Widely used first-line agent. Half-life of 6–10 hours. |
| **Metoprolol succinate** | Cardioselective (β1) | Extended-release formulation with a half-life >12 hours, ensuring stable 24-hour efficacy. |
| **Bisoprolol** | Cardioselective (β1) | High selectivity for the heart with a half-life of 10-12 hours. |
| **Carvedilol** | Non-selective + α1 blockade | Possesses additional vasodilatory properties; excellent for patients with concomitant [[heart failure]]. |

### Clinical Indications in Ischemic Heart Disease
* **Stable Angina (Exertional Angina):** Beta-blockers are recommended as first-line therapy. They successfully reduce the severity and frequency of anginal attacks and increase exercise tolerance.
* **Unstable Angina / Acute Coronary Syndrome:** Recommended as a primary therapy to reduce ongoing myocardial ischemia.
* **Post-Myocardial Infarction (MI):** Beta-blockers are uniquely effective in reducing the risk of death and subsequent cardiovascular events following an MI. They also significantly improve mortality in patients who have heart failure with reduced ejection fraction.

### Contraindications and Cautions
While beta-blockers are highly effective for exertional angina, they possess specific contraindications:
* **Variant Angina (Prinzmetal angina):** Beta-blockers are completely ineffective and **contraindicated**. They can actually worsen coronary artery vasospasm because blocking β2-mediated vasodilation leaves α-receptor-mediated vasoconstriction unopposed.
* **[[Bronchial Asthma]]:** Nonselective β-blockers are strictly contraindicated as they precipitate bronchospasm. Cardioselective drugs can be used cautiously but require close monitoring.
* **Conduction System Disease:** Avoid in patients with severe [[bradycardia]] or high-degree [[atrioventricular block]] (AV block).
* **Agents with Intrinsic Sympathomimetic Activity (ISA):** Drugs like pindolol and acebutolol act as partial agonists. They should be completely avoided in patients with angina and a history of myocardial infarction because they provide inadequate suppression of resting heart rate.

### Combination Therapy in Angina
1. **With Organic Nitrates (Highly Synergistic):** 
   * Beta-blockers prevent the reflex tachycardia and positive inotropic effects that are often triggered by nitrate-induced vasodilation.
   * Conversely, nitrates increase venous capacitance, which helps attenuate the increase in left ventricular end-diastolic volume (preload) and wall stress caused by beta-blockade.
2. **With [[Calcium Channel Blockers]] (CCBs):**
   * *Safe Combination:* Can be successfully combined with dihydropyridines (e.g., nifedipine, amlodipine) to manage exertional angina.
   * *Dangerous Combination:* Concurrent administration with non-dihydropyridine CCBs (e.g., verapamil or diltiazem) is **contraindicated**. This combination can lead to severe bradycardia, complete AV block, and profound depression of left ventricular function.

### Important Adverse Effects & Management
* **Cardiovascular & Systemic:** Can cause marked bradycardia, AV block, peripheral hypoperfusion, and severe fatigue.
* **Metabolic:** They can mask the tachycardic and tremulous symptoms of [[Hypoglycemia in neonate|hypoglycemia]] in patients with [[diabetes mellitus]]; however, they can still be used in diabetics if patients are closely monitored.
* **Abrupt Withdrawal Syndrome:** It is crucial **never to discontinue beta-blocker therapy abruptly**. Rapid cessation can cause receptor up-regulation, leading to severe rebound angina, severe [[Systemic hypertension|hypertension]], cardiac arrhythmia, and even precipitate a myocardial infarction. The dose must be gradually tapered off over 2 to 3 weeks.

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
