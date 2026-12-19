---
status: pending
tags: []
subject: Pharmacology
topic: Anticoagulants
up: 715
---

# Ticagrelor

### Mechanism of Action
Ticagrelor is a reversible antiplatelet drug that belongs to the class of P2Y12 receptor antagonists. 
* It functions specifically as a **negative allosteric modulator (NAM)**. 
* By binding to an allosteric site, it blocks adenosine diphosphate (Adenosine Diphosphate) from binding to the orthosteric site on the platelet P2Y12 receptors.
* This action effectively inhibits platelet adhesion and [[Platelets|platelet aggregation]], reducing the formation of an arterial thrombus.

> [!warning] Diagram Alert
> Mechanism of action of Ticagrelor as a negative allosteric modulator on the platelet P2Y12 receptor

### Therapeutic Indications
Ticagrelor is FDA-approved for the management of various cardiovascular conditions:
* **Acute Coronary Syndrome (ACS):** Reduces the risk of cardiovascular death, [[Myocardial Infarction)|myocardial infarction]] (MI), and [[Stroke and Rheumatic Heart Disease|stroke]]. 
* **Post-Myocardial Infarction:** Used for secondary prevention in patients with a history of myocardial infarction.
* **Procedural and Medical Management:** Unlike [[prasugrel]] (which is primarily indicated only for patients undergoing intervention), ticagrelor is indicated for patients undergoing percutaneous coronary intervention (PCI) *as well as* those managed purely medically.

### Adverse Effects
The adverse effect profile of ticagrelor features unique manifestations distinct from other thienopyridines (like [[clopidogrel]]):
* **[[Common Respiratory symptoms#Dyspnea|Dyspnea]]:** Reported in up to 17% of patients. It is characteristically transient, often described as "air hunger," and is *not* associated with underlying pulmonary disease or [[heart failure]].
* **Bleeding:** Carries a higher risk of major bleeding, particularly intracranial bleeding, when compared to clopidogrel.

### Contraindications
* Absolute contraindication in patients with a history of prior intracranial bleeding (due to the significantly elevated risk of fatal hemorrhage).

### Management of Toxicity and Bleeding (Reversal)
* **Ineffective strategy:** Platelet transfusion is completely ineffective in reversing ticagrelor toxicity. Because the drug is a reversible inhibitor present in the plasma, it will simply bind to the P2Y12 receptors on the newly transfused platelets.
* **Specific Antidote:** **Bentracimab** (PB2452). This is a highly specific antibody fragment administered as an intravenous bolus followed by an infusion. It binds ticagrelor and its active metabolite with high affinity, rapidly and completely reversing its antiplatelet effects in cases of life-threatening bleeding or need for urgent surgery.

### Drug Interactions
Because ticagrelor relies heavily on hepatic metabolism, it participates in several critical drug-drug interactions.

| Interacting Agent(s) | Pharmacological Effect | Clinical Implication |
| :--- | :--- | :--- |
| **[[Aspirin#Aspirin\|Aspirin]] (> 100 mg/day)** | High maintenance doses of aspirin reduce the clinical effectiveness of ticagrelor. | Concomitant aspirin dose must be kept low (typically 81 mg/day) during maintenance therapy. |
| **Potent CYP3A inhibitors** *(e.g., [[ketoconazole]], [[itraconazole]], [[clarithromycin]], [[ritonavir]])* | Decreased metabolism and clearance of ticagrelor. | Markedly increased systemic exposure and risk of severe bleeding. Use should be avoided. |
| **Strong CYP3A inducers** *(e.g., [[rifampin]], [[phenytoin]], [[carbamazepine]])* | Increased metabolism and rapid clearance of ticagrelor. | Reduced therapeutic efficacy and increased risk of [[thrombosis]]. Use should be avoided. |
| **Opioids** | Decrease the systemic exposure and absorption of ticagrelor. | May lead to suboptimal antiplatelet effect during acute pain management. |
| **[[Simvastatin]] and [[Lovastatin]]** | Ticagrelor increases the serum concentrations of these statins. | Increased risk of statin toxicity (e.g., [[Muscular Dystrophy\|myopathy]], [[rhabdomyolysis]]). |
| **[[Digoxin]]** | Ticagrelor may alter digoxin metabolism and clearance. | Close monitoring of digoxin levels is required. |

### Mnemonic
To remember the unique characteristics of Ticagrelor, remember the acronym **TICA**:
* **T** - **T**ransfusion of platelets is useless (needs Bentracimab).
* **I** - **I**ntracranial bleeding risk is higher than clopidogrel (and contraindicated if prior history).
* **C** - **C**YP3A4 dependent (major interactions with inhibitors/inducers).
* **A** - **A**ir hunger (Dyspnea) is a common, unique side effect.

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
