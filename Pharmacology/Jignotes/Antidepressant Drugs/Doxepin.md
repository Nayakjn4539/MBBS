---
status: pending
tags: []
subject: Pharmacology
topic: Antidepressant Drugs
up: 488
---

# Doxepin

**Class & Category**
Doxepin is a first-generation psychotropic agent belonging to the class of Antidepressant Drugs (TCAs). Chemically, it is classified as a tricyclic dibenzoxepin. While primarily developed to treat Depression and Anxiety, its potent receptor binding profile has expanded its clinical utility to Dermatology and Sleep medicine.

---

### **Mechanism of Action**
Doxepin is a highly promiscuous molecule that interacts with multiple receptor systems in the [[central nervous system]] and the periphery.
*   **Primary Antidepressant Action:** Inhibits the reuptake of [[serotonin]] (5-HT) and [[norepinephrine]] (NE) at the presynaptic neuronal membrane, thereby increasing their concentrations in the [[synaptic cleft]].
*   **Antihistamine Action:** Acts as a highly potent H1 receptor inverse agonist (often referred to as an H1 receptor antagonist). This is the primary basis for its intense sedative effects and anti-pruritic properties.
*   **Anticholinergic Action:** Competitively antagonizes muscarinic acetylcholine receptors, contributing to its side-effect profile.
*   **Alpha-1 Adrenergic Blockade:** Blocks peripheral alpha-1 adrenergic receptors, leading to vascular smooth muscle relaxation.

> [!warning] Diagram Alert
> Flowchart illustrating the multiple receptor binding sites of Doxepin (SERT, NET, H1, M1, Alpha-1) and the corresponding downstream clinical effects (both therapeutic benefits and adverse reactions)

---

### **Clinical Indications & Pharmacological Uses**
Because of its diverse receptor affinities, the clinical application of Doxepin is highly dose-dependent and formulation-specific.

#### **1. Psychiatric Disorders**
*   **Major Depressive Disorder (MDD):** Used at higher dosages (typically 75–150 mg/day) to alleviate symptoms of severe depression and anxiety disorders. 
*   *Note:* It is rarely used as a first-line agent today due to the availability of safer alternatives like [[Selective serotonin reuptake inhibitors]] (SSRIs) and Serotonin-norepinephrine reuptake inhibitors (SNRIs).

#### **2. Sleep Disorders**
*   **Insomnia:** Particularly effective for sleep maintenance insomnia. Due to its potent H1 receptor blockade, ultra-low doses (e.g., 3–6 mg) are highly effective at inducing and maintaining sleep without significant next-day residual "hangover" effects or classical TCA toxicities.

#### **3. Dermatological Conditions**
*   **Pruritus:** Doxepin is formulated as a 5% topical cream for the short-term management (up to 8 days) of moderate-to-severe pruritus associated with conditions such as:
    *   [[Atopic dermatitis]]
    *   [[Acute Eczematous Dermatitis|Eczema]]
    *   [[Lichen simplex chronicus]]
*   *Application:* Applied as a thin film exactly 4 times a day. Systemic absorption can occur with topical use, leading to mild drowsiness.

| Indication | Formulation / Route | Typical Dose Range | Primary Receptor Target |
| :--- | :--- | :--- | :--- |
| **Depression / Anxiety** | Oral (Capsule / Oral solution) | 75 mg – 150 mg/day | SERT & NET |
| **Insomnia** | Oral (Tablet) | 3 mg – 6 mg taken 30 min before bed | H1 receptor |
| **Pruritus** | Topical (Cream) | 5% cream applied 4 times/day | Peripheral H1 receptor & H2 receptor |

---

### **Pharmacokinetics**
*   **Absorption:** Well absorbed orally but undergoes significant first-pass metabolism in the liver.
*   **Distribution:** Highly lipophilic; easily crosses the Blood-Brain Barrier and has a large [[volume of distribution]]. Highly bound to [[plasma proteins]].
*   **Metabolism:** Metabolized in the liver primarily via the Cytochrome P450 system into its active metabolite, desmethyldoxepin.
*   **Duration of Action:** The therapeutic duration of action typically ranges from **6 to 24 hours**.

---

### **Adverse Effects**
The adverse effect profile of Doxepin is classically related to its off-target receptor blockades. Side effects are heavily dose-dependent and are more pronounced at the higher doses used for depression.

1.  **Antihistaminic Effects (H1 Blockade):**
    *   Profound [[sedation]] and somnolence.
    *   Weight gain (due to appetite stimulation).
2.  **Anticholinergic Effects (Muscarinic Blockade):**
    *   [[Xerostomia]] (dry mouth).
    *   [[Constipation]] and decreased gastrointestinal motility.
    *   [[Urinary retention]] (dangerous in patients with [[Benign prostatic hyperplasia]]).
    *   Blurred vision (due to cycloplegia and mydriasis).
    *   Risk of exacerbating angle-closure glaucoma.
3.  **Anti-Adrenergic Effects (Alpha-1 Blockade):**
    *   Orthostatic hypotension (leading to dizziness and fall risk, especially in the elderly).
    *   Reflex tachycardia.
4.  **Cardiovascular Toxicity (Overdose/High dose):**
    *   Blockade of fast cardiac [[Ion channels and pores|sodium channels]] leading to QRS prolongation, [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]], and potentially fatal ventricular fibrillation in overdose.

---

### **Contraindications & Precautions**
*   **[[Glaucoma]]:** Contraindicated in patients with untreated narrow-angle glaucoma.
*   **Urinary Retention:** Use with extreme caution in patients with severe Benign prostatic hyperplasia (BPH).
*   **Suicide Risk:** Like all TCAs, Doxepin has a very narrow therapeutic index. An overdose can be fatal due to cardiotoxicity and [[seizures]]. Supply should be strictly limited in severely depressed patients at risk for suicide.
*   **Co-administration with MAO Inhibitors:** May cause lethal serotonin syndrome. A washout period of at least 14 days is required when switching between these classes.

---

### **Mnemonic for Doxepin**
To easily remember the profile of Doxepin, remember **DOXEPIN**:
*   **D** – **D**epression treatment (historical primary use)
*   **O** – **O**ut cold! (Excellent for Insomnia due to H1 block)
*   **X** – **X**-tremely itchy (Pruritus relief via topical cream)
*   **E** – **E**xtra weight (Weight gain is a common side effect)
*   **P** – **P**eeing difficulty (Urinary retention / Anticholinergic effects)
*   **I** – **I**nverse agonist at H1 receptors
*   **N** – **N**orepinephrine & Serotonin reuptake inhibitor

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
