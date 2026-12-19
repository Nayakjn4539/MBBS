---
status: pending
tags: []
subject: Pharmacology
topic: Antidepressant Drugs
up: 489
---

# Dothiepin

Dothiepin is a classical **tricyclic antidepressant (TCA)** utilized in the pharmacological management of psychiatric disorders, primarily depression. It shares the core pharmacological profile, therapeutic efficacy, and adverse effect spectrum characteristic of the TCA class.

#### Mechanism of Action
The therapeutic efficacy of Dothiepin is derived from its action on central neurotransmitter transporters:
- **Reuptake Inhibition:** It acts by blocking the presynaptic neuronal reuptake of both **[[norepinephrine]] (NE)** and **[[serotonin]] (5-HT)**.
- This blockade prevents the clearance of these monoamines, leading to an increased concentration of NE and 5-HT within the [[synaptic cleft]], which enhances monoaminergic transmission and gradually relieves depressive symptoms.

#### Pharmacological Actions and Adverse Effects
Dothiepin, like other Antidepressant Drugs, lacks receptor selectivity and inadvertently blocks several other receptors, leading to a prominent side effect profile:
- **Muscarinic Receptor Blockade (Anticholinergic Effects):** Results in dry mouth, blurred vision, [[constipation]], [[urinary retention]], and [[tachycardia]]. 
- **Histamine H1 Receptor Blockade:** Leads to pronounced **[[sedation]]** and **weight gain**.
- **Alpha-1 Adrenergic Receptor Blockade:** Causes **[[postural hypotension]]** (orthostatic hypotension), dizziness, and reflex tachycardia.
- **Cardiac Effects:** TCAs can cause significant cardiac toxicity, including [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]] and conduction disturbances, particularly at higher doses or in overdose.

#### Therapeutic Uses
- **Typical Depression:** Used for the treatment of major depressive disorder, especially when associated with insomnia or anxiety, taking advantage of its strong sedative properties.
- **Neuropathic Pain:** Antidepressant Drugs are highly effective and frequently utilized for chronic pain conditions such as diabetic neuropathy and post-herpetic neuralgia.
- **Anxiety Disorders:** TCAs can exert sustained beneficial effects in generalized anxiety disorder, social anxiety, and panic attacks.

#### Precautions and Overdose Toxicity
- **Narrow Therapeutic Index:** Dothiepin overdose is extremely dangerous and can be fatal. Severe toxicity presents with life-threatening [[cardiac arrhythmias]], severe hypotension, [[seizures]], and [[coma]].
- **Contraindications:** Due to its anticholinergic and cardiac effects, it should be used with extreme caution or avoided in patients with **ischaemic heart disease**, **[[benign prostatic hyperplasia]] (BPH)**, and **[[glaucoma]]**.
- **Drug Interactions:** It must not be co-administered with **Monoamine Oxidase Inhibitors (MAOIs)** due to the high risk of precipitating a fatal **hypertensive crisis** or **serotonin syndrome**.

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
