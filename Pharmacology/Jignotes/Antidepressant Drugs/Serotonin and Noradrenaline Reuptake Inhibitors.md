---
status: pending
tags: []
subject: Pharmacology
topic: Antidepressant Drugs
up: 503
---

# Serotonin and Noradrenaline Reuptake Inhibitors

### Serotonin and Noradrenaline Reuptake Inhibitors (SNRIs)

Serotonin and Noradrenaline Reuptake Inhibitors (SNRIs) represent a major class of antidepressant drugs that effectively treat major depressive disorder and a variety of anxiety and pain conditions. They share the dual-action property of older Antidepressant Drugs (Antidepressant Drugs) but generally possess a much safer adverse-effect profile.

#### Mechanism of Action
SNRIs exert their pharmacological effects by binding to and inhibiting both the serotonin transporter (SERT) and the norepinephrine transporter (NET) located on the presynaptic neuron. 
*   **Primary Effect:** This blockade prevents the reuptake of both [[serotonin]] (5-HT) and [[Norepinephrine|noradrenaline]] (NA/NE), leading to their accumulation in the [[synaptic cleft]]. 
*   **Enhanced Neurotransmission:** The increased concentration of these biogenic amines enhances downstream postsynaptic neurotransmission, which is primarily responsible for their mood-elevating and analgesic effects.
*   **Receptor Selectivity:** Unlike TCAs, SNRIs lack significant affinity for [[muscarinic receptors]], histamine H1 receptors, and alpha-adrenergic receptors. Therefore, they are largely devoid of the severe anticholinergic effects, [[sedation]], and profound orthostatic hypotension typically associated with older antidepressants.

> [!warning] Diagram Alert
> flowchart illustrating the presynaptic neuron releasing serotonin and noradrenaline into the synaptic cleft with SNRIs blocking the SERT and NET transporters leading to accumulation of neurotransmitters

#### Key Drugs in the SNRI Class

*   **[[Venlafaxine]]:** A prototype SNRI that selectively inhibits serotonin reuptake at lower doses but effectively inhibits noradrenaline reuptake at medium to higher doses. It is heavily metabolized by the cytochrome P450 system (specifically CYP2D6) into its active metabolite.
*   **[[Desvenlafaxine]]:** The primary active metabolite of venlafaxine (O-desmethylvenlafaxine). It shares a similar pharmacological profile, efficacy, and side-effect profile with the parent drug.
*   **[[Duloxetine]]:** A potent, balanced reuptake inhibitor of both serotonin and noradrenaline at all therapeutic doses. It possesses additional unique clinical indications, particularly in the management of neuropathic pain and [[fibromyalgia]].
*   **[[Milnacipran]] and [[Levomilnacipran]]:** Levomilnacipran is the active enantiomer of milnacipran. These agents have a higher relative affinity for NET compared to other SNRIs. 

> **Mnemonic for SNRI Drugs:**
> **V**ery **D**epressed **D**octors **L**ove **M**edicine
> * **V**enlafaxine
> * **D**esvenlafaxine
> * **D**uloxetine
> * **L**evomilnacipran
> * **M**ilnacipran

#### Clinical Indications
SNRIs are versatile medications used across a spectrum of psychiatric and neurological disorders.

| Clinical Condition | Notes and Specific Drug Preferences |
| :--- | :--- |
| **Major Depressive Disorder** | First-line therapy for depression, particularly when patients present with significant fatigue, lethargy, or comorbid pain syndromes. |
| **Generalized Anxiety Disorder** | Effective for long-term maintenance therapy of anxiety, panic attacks, and social anxiety disorder. |
| **Neuropathic Pain** | Duloxetine is heavily utilized as a first-line agent for diabetic neuropathy, fibromyalgia, and chronic musculoskeletal pain. |
| **Stress Urinary Incontinence** | Duloxetine increases urethral sphincter tone (via noradrenergic stimulation) and is used off-label or in specific regions for this condition in women. |
| **Menopausal Hot Flashes** | Used as a non-hormonal alternative for vasomotor symptoms associated with [[menopause]]. |

#### Pharmacokinetics
*   **Absorption and Distribution:** Well absorbed from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] with wide distribution into tissues, including the [[central nervous system]].
*   **Metabolism:** Extensively metabolized in the liver via the CYP450 enzymes. 
    *   Venlafaxine is metabolized heavily by CYP2D6.
    *   Duloxetine is metabolized by and is a moderate inhibitor of CYP2D6, increasing the risk of drug-drug interactions. 
*   **Excretion:** Predominantly excreted via the kidneys in the urine. Dosage adjustments are essential in significant renal impairment or hepatic impairment.

#### Adverse Effects
Because SNRIs increase both serotonin and noradrenaline, their side-effect profile is a blend of serotonergic and noradrenergic overstimulation.

*   **Gastrointestinal Effects:** Nausea, vomiting, [[constipation]], and anorexia. GI upset is the most common reason for early discontinuation but often subsides with time.
*   **CNS Effects:** Insomnia, agitation, dizziness, headache, and vivid dreams.
*   **Cardiovascular Effects:** Due to noradrenaline reuptake inhibition, SNRIs can cause a dose-dependent increase in [[blood pressure]] ([[Systemic hypertension|hypertension]]) and [[tachycardia]]. Some patients also demonstrate a high potential for orthostatic hypotension. 
*   **Sexual Dysfunction:** Very common (though slightly less than SSRIs). Includes [[erectile dysfunction]], delayed ejaculation, anorgasmia, and decreased libido.
*   **Serotonin Syndrome:** A potentially life-threatening condition if SNRIs are combined with other serotonergic agents (e.g., monoamine oxidase inhibitors/MAOIs, SSRIs, [[triptans]]). Symptoms include [[hyperthermia]], muscle rigidity, [[myoclonus]], and rapid fluctuations in vital signs. *Note: A washout period of at least 14 days is required when switching between an SNRI and an MAOI.*
*   **Discontinuation Syndrome:** Abrupt cessation leads to severe withdrawal symptoms (flu-like symptoms, "brain zaps," irritability). Drugs must be tapered gradually.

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
