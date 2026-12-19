---
status: pending
tags: []
subject: Pharmacology
topic: Antidepressant Drugs
up: 486
---

# Amitryptaline

### Classification and Overview
**Amitriptyline** is a first-generation, tertiary amine Tricyclic Antidepressant (TCA). While originally formulated for the treatment of psychiatric disorders, particularly Typical Depression, its clinical utility has significantly expanded to include the management of chronic pain syndromes. 

### Mechanism of Action
The pharmacological effects of Amitriptyline are mediated through multiple receptor sites in the [[Central Nervous System]] and periphery:
1. **Primary Therapeutic Action:** It primarily blocks the presynaptic reuptake of [[norepinephrine]] (NE) and [[serotonin]] (5-HT) via the neuronal NE transporter (NET) and neuronal serotonin transporter (SERT), respectively. This increases the concentration of these monoamines in the synaptic cleft, ameliorating depressive symptoms and enhancing descending inhibitory pain pathways.
2. **Receptor Antagonism (Off-target effects):** Amitriptyline is notorious for its lack of receptor selectivity. It acts as a potent antagonist at:
   * **Muscarinic acetylcholine receptors**
   * **Alpha-1 adrenergic receptors**
   * **Histamine H1 receptors**

> [!warning] Diagram Alert
> Flowchart showing the presynaptic nerve terminal, synaptic cleft, and postsynaptic membrane, highlighting the blockade of SERT and NET by amitriptyline, along with its collateral blockade of alpha-1, histamine H1, and muscarinic receptors

### Therapeutic Indications
Due to its broad receptor profile, the clinical applications of amitriptyline span both psychiatry and neurology:
* **Major Depressive Disorder**: Utilized for typical depression, usually at a daily dose of 100–200 mg.
* **Neuropathic Pain**: Amitriptyline affords considerable relief in chronic pain states such as diabetic neuropathy.
* **Post-herpetic Neuralgia**: It is highly effective, reducing the intensity of pain in approximately 50% of patients affected by this condition. 

### Adverse Effects Profile
Amitriptyline has a heavy adverse effect burden due to its multi-receptor blockade. Based on standardized side-effect profiling, it causes significant morbidities:

| Receptor Blocked / Mechanism | Associated Clinical Side Effects | Severity/Incidence Rating |
| :--- | :--- | :--- |
| **[[Muscarinic Receptors]]** | Dry mouth, blurred vision, [[urinary retention]], [[constipation]] | High (3+) |
| **Alpha-1 Adrenergic Receptors** | [[Postural hypotension]] (fainting upon standing), reflex [[tachycardia]] | High (3+) |
| **Histamine H1 Receptors** | Profound [[sedation]], weight gain | High (3+) |
| **Monoamine alterations** | Sexual dysfunction | Moderate (2+) |
| **Lowered seizure threshold** | [[Seizures]] | Moderate (2+) |
| **Ion Channel Blockade** | [[Cardiac arrhythmias]], ECG alterations | High (3+) |

*Note: Amitriptyline is generally avoided in the elderly if possible due to the high risk of anticholinergic side effects and falls secondary to orthostatic hypotension*. 

### Toxicity and Overdose Management
Amitriptyline overdose is highly lethal and frequently encountered in suicidal ingestions. 

**Clinical Presentation of Toxicity:**
The toxicity profile is classically remembered by the "3 C's":
* **C**oma (due to profound CNS depression and antihistamine effects)
* **C**onvulsions (due to lowered seizure threshold)
* **C**ardiotoxicity (due to myocardial sodium channel blockade, leading to widened QRS, prolonged QT, and fatal [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]])

**Management:**
* The first-line pharmacological treatment for reversing arrhythmias and cardiac conduction defects caused by amitriptyline toxicity is **Intravenous Sodium Bicarbonate (IV NaHCO3)**. This helps to overcome the sodium channel blockade and corrects acidosis.

> **Mnemonic for Amitriptyline Overdose:**
> **TCA** toxicity causes **T**hree **C**'s (**C**oma, **C**onvulsions, **C**ardiotoxicity). 
> You treat the **C**ardiotoxicity with a **C**arbonate (**[[Sodium bicarbonate]]**).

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
