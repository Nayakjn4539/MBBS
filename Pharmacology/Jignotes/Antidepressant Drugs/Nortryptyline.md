---
status: pending
tags: []
subject: Pharmacology
topic: Antidepressant Drugs
up: 493
---
# Nortryptyline

### Nortriptyline

> [!warning] Diagram Alert
> Flowchart demonstrating the mechanism of action of Nortriptyline, depicting the blockade of norepinephrine reuptake at the presynaptic nerve terminal and its downstream effects

#### Overview & Classification
Nortriptyline is a secondary amine belonging to the Antidepressant Drugs (TCAs) class. It is the active metabolite of the tertiary amine TCA, Amitriptyline. Compared to tertiary amine TCAs, secondary amines like Nortriptyline are generally better tolerated, exhibiting fewer Anticholinergic Effects, less [[Sedation]], and a lower risk of severe Orthostatic Hypotension.

#### Mechanism of Action
*   **Primary Action:** Nortriptyline exerts its antidepressant effects primarily by inhibiting the reuptake of [[Norepinephrine]] (NE) at the presynaptic neuronal membrane via blockade of the Norepinephrine Transporter (NET).
*   **Secondary Action:** It also blocks the reuptake of [[Serotonin]] (5-HT) to a lesser extent, leading to the accumulation of these monoamines in the synaptic cleft and enhancing monoaminergic neurotransmission.
*   **Receptor Blockade:** It acts as a competitive antagonist at several other receptor sites, which is largely responsible for its side effect profile:
    *   [[Muscarinic Receptors]] (causing anticholinergic effects)
    *   Alpha-1 Adrenergic Receptors (causing vascular effects)
    *   Histamine H1 Receptors (causing sedation)

#### Therapeutic Indications
While modern practice frequently utilizes [[Selective Serotonin Reuptake Inhibitors]] (SSRIs) as first-line agents, Nortriptyline remains highly effective and is specifically indicated or utilized off-label for several conditions:

1.  **Major Depressive Disorder (MDD):** Effective for clinical depression, though often used when patients are refractory to newer antidepressants.
2.  **Neuropathic Pain:** Highly effective for treating [[Anaesthesia and Pain Relief#Chronic Pain|Chronic Pain]] conditions (with or without co-existing depression), such as Diabetic Neuropathy and Post-herpetic Neuralgia. 
3.  **[[Attention Deficit Hyperactivity Disorder]] (ADHD):** Used as a first-line non-stimulant alternative in children. It exhibits less depressant properties compared to other TCAs, making it comparable in efficacy to amphetamine-like drugs but with fewer behavioral fluctuations.
4.  **Smoking Cessation:** Serves as an effective second-line pharmacological agent for Nicotine Dependence.

#### Dosage and Administration
| Pharmacological Parameter | Clinical Details |
| :--- | :--- |
| **Typical Daily Dose** | 25 – 150 mg |
| **Maximum Dose** | 200 mg |
| **Administration** | Oral; treatment is typically initiated at a low dose and gradually titrated upwards based on patient response and tolerability. |

#### Adverse Effects
Because it is a secondary amine TCA, Nortriptyline has a more favorable tolerability profile than its parent drug Amitriptyline, but the following adverse effects are still prevalent:

*   **Anticholinergic Effects (Mild to Moderate):** Dry mouth, Blurred Vision, [[Constipation]], and [[Urinary Retention]].
*   **Cardiovascular Effects:** Orthostatic Hypotension (due to alpha-1 blockade), [[Tachycardia]], and dose-dependent prolongation of cardiac conduction leading to potentially fatal [[Common pre-operarive problems and management#Arrhythmias|Arrhythmias]] in overdose.
*   **Central Nervous System:** Mild Sedation, drowsiness, and occasionally agitation or confusion. Lowering of the Seizure Threshold. 
*   **Metabolic:** Weight Gain (due to H1 receptor blockade and appetite stimulation).
*   **Sexual:** Moderate incidence of Sexual Dysfunction.

#### Contraindications & Drug Interactions
*   **Monoamine Oxidase Inhibitors (MAOIs):** Absolute contraindication. Co-administration can result in a fatal Serotonin Syndrome or Hypertensive Crisis. A strict washout period of at least 2 weeks is mandatory when switching between an MAOI and a TCA.
*   **Cytochrome P450 System:** Hepatic metabolism of TCAs can be inhibited or induced by other drugs. Concurrent use with CYP inhibitors can increase Nortriptyline toxicity.
*   **Other CNS Depressants:** Additive effects when combined with alcohol, [[Benzodiazepines]], or [[Opioid Analgesics]].

---

#### 🧠 Mnemonics for Nortriptyline

**Remember its clinical uses with "NORT":**
*   **N**europathic pain (highly effective!)
*   **O**ff-label for ADHD (alternative to stimulants)
*   **R**eplacement for smoking (second-line for cessation)
*   **T**hwart depression (major depressive disorder)

**Remember the general TCA side effect profile with "TCA":**
*   **T**oxicity (Cardiac Arrhythmias / Tachycardia)
*   **C**holinergic block (Constipation, dry mouth, blurred vision)
*   **A**lpha-1 block and Appetite (Orthostatic Hypotension and Weight Gain)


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
