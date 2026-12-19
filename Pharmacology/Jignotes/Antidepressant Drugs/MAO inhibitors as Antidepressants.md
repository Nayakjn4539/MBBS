---
status: pending
tags: []
subject: Pharmacology
topic: Antidepressant Drugs
up: 480
---

# MAO inhibitors as Antidepressants

# Monoamine Oxidase Inhibitors (MAOIs)

### Mechanism of Action
Monoamine oxidase (MAO) is a mitochondrial enzyme distributed widely in nerve tissues, the gut, and the liver. In the presynaptic neuron, MAO acts as a "safety valve" by oxidatively deaminating and inactivating excess neurotransmitters (such as [[norepinephrine]], [[Dopamine Precursor - Levodopa|dopamine]], and [[serotonin]]) that leak out of synaptic vesicles. 

By irreversibly or reversibly inactivating this enzyme, MAOIs prevent the degradation of these monoamines. This leads to the accumulation of neurotransmitters within the presynaptic neuron and subsequent diffusion of excess [[Neurotransmitter Exocytosis|neurotransmitter]] into the [[synaptic cleft]], amplifying neuronal signaling.

> [!warning] Diagram Alert
> flowchart showing the mechanism of monoamine oxidase inhibitors blocking neurotransmitter degradation in the presynaptic terminal leading to increased synaptic cleft concentration

### Isoforms of Monoamine Oxidase
There are two primary isoenzyme forms of MAO, which differ in their substrate specificity:
*   **MAO-A:** Preferentially metabolizes serotonin and norepinephrine (and can also metabolize dopamine). It is highly active in the gut and liver to protect the body from exogenous biogenic amines in the diet.
*   **MAO-B:** Preferentially effective against serotonin and dopamine.

### Classification of MAOIs
| Drug Class | Examples | Characteristics |
| :--- | :--- | :--- |
| **Nonselective (Irreversible)** | Phenelzine, <br> Tranylcypromine, <br> Isocarboxazid | Form stable complexes with the enzyme, causing irreversible inactivation. Rarely used today due to severe dietary restrictions and toxicities. |
| **Selective MAO-B Inhibitors** | Selegiline | Also used in the treatment of [[Parkinson's disease]]. Available as a transdermal patch which avoids first-pass metabolism, producing less inhibition of gut and hepatic MAO at low doses. |
| **Reversible Inhibitors of MAO-A (RIMAs)** | [[Moclobemide]] | A relatively well-tolerated alternative for mild-to-moderate depression and atypical depression. Considered less risky for patients with cardiovascular risk factors. |

> **Mnemonic for MAOIs:** 
> **PITS** of Depression: **P**henelzine, **I**socarboxazid, **T**ranylcypromine, **S**elegiline.

### Therapeutic Uses
1. **Depression:** Effective in treating severe depression, particularly atypical depression and endogenous depression.
2. **Anxiety Disorders:** Can be used for various anxiety-related mood disorders.
*Note: Their widespread clinical use is heavily limited today due to complicated dietary restrictions and the potential for lethal drug-drug and drug-food interactions.*

### Major Adverse Effects & Toxicities

#### 1. The Cheese Reaction (Hypertensive Crisis)
Patients taking non-selective MAOIs lack the gut MAO needed to degrade tyramine (a vasoactive amine found in aged cheeses, processed meats, liver, pickled or smoked fish, and red wine). 
*   **Pathogenesis:** Unmetabolized tyramine enters the systemic circulation and triggers a massive release of stored [[catecholamines]] from nerve terminals.
*   **Clinical Presentation:** Occipital headache, stiff neck, [[tachycardia]], nausea, severe [[Systemic hypertension|hypertension]], [[cardiac arrhythmias]], [[seizures]], and potentially [[Stroke and Rheumatic Heart Disease\|stroke]].
*   **Management:** Intravenous administration of [[phentolamine]] (an alpha-adrenergic blocker).

#### 2. Serotonin Syndrome
A potentially lethal interaction occurs if MAOIs are co-administered with other serotonergic agents (such as [[selective serotonin reuptake inhibitors]], serotonin-norepinephrine reuptake inhibitors, or Antidepressant Drugs). The combination causes a massive, toxic accumulation of serotonin in the synapse.
*   **Clinical Presentation:** Sympathetic activation (profuse sweating, increased [[blood pressure]], increased heart rate), mydriasis, rigid muscles, ocular clonus, and hyperthermia.
*   **Management:** 
    *   Immediately discontinue offending drugs.
    *   Administer a benzodiazepine (like lorazepam).
    *   If unresponsive, administer cyproheptadine (a 5-HT2 receptor blocker).

#### 3. Other Adverse Effects
*   Drowsiness
*   Orthostatic hypotension
*   Blurred vision and dry mouth
*   [[Constipation]]

### Key Pharmacological Rules and Interactions
*   **The Washout Period:** To prevent serotonin syndrome, a strict washout period of at least **2 weeks** is required when switching a patient between an SSRI/SNRI and an MAOI. 
*   **The [[Fluoxetine]] Exception:** Because fluoxetine has a highly prolonged half-life, it must be discontinued for at least **6 weeks** before initiating an MAOI.
*   **Contraindicated Medications:** MAOIs must not be combined with sympathomimetics or certain opioid analgesics (e.g., meperidine) due to severe interaction risks.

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
