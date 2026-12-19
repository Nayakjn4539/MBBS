---
status: pending
tags: []
subject: Pharmacology
topic: Antidepressant Drugs
up: 487
---

# Trimipramine

**Drug Class:** Antidepressant Drugs (TCAs)
**Subclass:** Tertiary amine tricyclic antidepressant

#### **Mechanism of Action**
Trimipramine exerts its antidepressant effects through multiple neurochemical pathways in the [[central nervous system]]:
*   **Monoamine Reuptake Inhibition:** It blocks the neuronal reuptake of both [[serotonin]] (5-HT) and [[norepinephrine]] (NE) into the presynaptic terminals, increasing their concentration in the [[synaptic cleft]].
*   **Receptor Blockade:** Similar to other structurally related TCAs (like amitriptyline and [[doxepin]]), trimipramine acts as an antagonist at several other receptor sites, which is primarily responsible for its side-effect profile:
    *   **H1 histamine receptors:** Blockade produces marked [[sedation]] and weight gain.
    *   **Muscarinic acetylcholine receptors:** Blockade causes classical anticholinergic effects.
    *   **Alpha-1 adrenergic receptors:** Blockade leads to orthostatic hypotension.

> [!warning] Diagram Alert
> flowchart showing the inhibition of norepinephrine and serotonin reuptake at the synaptic cleft and competitive blockade of postsynaptic muscarinic, histaminergic, and alpha-adrenergic receptors by trimipramine

#### **Pharmacological Properties & Dosing**
*   **Typical Daily Dose:** 75–200 mg/day.
*   **Biogenic Amine Target:** Primarily targets both norepinephrine and serotonin.
*   Due to its prominent H1 antihistaminic action, it is highly sedating and is often administered at bedtime to assist patients suffering from depression accompanied by severe insomnia.

#### **Adverse Effect Profile**
Trimipramine has a heavy side-effect burden compared to newer agents like [[Selective Serotonin Reuptake Inhibitors]] (SSRIs). Its toxicity profile is dose-dependent.

| System / Effect | Severity / Incidence | Pathophysiological Cause |
| :--- | :--- | :--- |
| **Sedation** | Severe (3+) | Potent H1 histamine receptor blockade. |
| **Anticholinergic Effects** | Severe (3+) | Muscarinic receptor blockade (causes dry mouth, blurred vision, [[urinary retention]], [[constipation]]). |
| **Cardiac Effects** | Severe (3+) | Inhibition of [[Ion channels and pores\|sodium channels]] and potassium channels (causes [[tachycardia]], [[Common pre-operarive problems and management#Arrhythmias\|arrhythmias]], and QTc prolongation). |
| **Orthostatic Hypotension** | Moderate (2+) | Alpha-1 adrenergic receptor blockade. |
| **[[Seizures]]** | Moderate (2+) | Lowers the seizure threshold. |
| **Weight Gain** | Moderate (2+) | H1 histamine receptor and potential serotonin receptor antagonism. |
| **Sexual Dysfunction** | Moderate (2+) | Altered serotonergic transmission and adrenergic transmission. |
| **Gastrointestinal Effects** | Minimal (0/+) | Less direct GI irritation compared to SSRIs. |
| **Agitation** | Negligible (0) | Highly sedating nature prevents agitation. |

#### **Toxicity and Overdose**
TCA overdose, including trimipramine, is a life-threatening medical emergency due to severe cardiotoxicity and neurotoxicity. 

**Mnemonic for TCA Toxicity:**
Remember the **3 C's** of TCA Overdose:
*   **C**oma (due to profound CNS depression and antihistaminic effects)
*   **C**onvulsions (due to lowered seizure threshold)
*   **C**ardiotoxicity (due to sodium channel blockade leading to arrhythmias and widened QRS complex)

**Mnemonic for TCA Receptor Blockade Side Effects:**
**Anti-HAM**
*   **H**istamine blockade = Sedation, weight gain
*   **A**drenergic (alpha-1) blockade = Postural hypotension
*   **M**uscarinic blockade = Dry mouth, constipation, blurred vision, urinary retention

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
