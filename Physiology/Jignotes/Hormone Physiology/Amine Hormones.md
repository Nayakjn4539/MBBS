---
status: pending
tags: []
subject: Physiology
topic: Hormone Physiology
up: 805
---
# Amine Hormones

### Classification and Origin of Amine Hormones
Amine hormones are low-molecular-weight chemical messengers derived from single amino acids. While most are derived from the amino acid [[tyrosine]], others are derived from [[tryptophan]] or [[histidine]]. 

Based on their synthesis and chemical properties, the primary amine hormones are divided into two major physiological groups with vastly different properties:
1. **[[Catecholamines]]**: Water-soluble hormones secreted by the [[adrenal medulla]] and central/peripheral neurons.
2. **[[Thyroid hormones]]**: Lipid-soluble hormones secreted by the [[thyroid gland]].

Other notable biogenic amines include **[[Serotonin]]**, **[[Melatonin]]**, and **[[Histamine]]**.

---

### 1. Catecholamines 
Catecholamines are water-soluble (hydrophilic) amine hormones that function both as circulating hormones and as neurotransmitters. The primary catecholamines are **[[epinephrine]]** (adrenaline), **[[norepinephrine]]** (noradrenaline), and **[[Dopamine Precursor - Levodopa|dopamine]]**.

*   **Source:** Primarily synthesized in the chromaffin cells of the adrenal medulla (80% epinephrine, 20% norepinephrine) and in postganglionic sympathetic neurons.
*   **Precursor:** Tyrosine
*   **Synthesis Pathway:** 
    1. Tyrosine $\rightarrow$ Dihydroxyphenylalanine (DOPA) via *tyrosine hydroxylase* (the rate-limiting step).
    2. DOPA $\rightarrow$ Dopamine via *dopa decarboxylase*.
    3. Dopamine $\rightarrow$ Norepinephrine via *dopamine-$\beta$-hydroxylase*.
    4. Norepinephrine $\rightarrow$ Epinephrine via *phenylethanolamine-N-methyltransferase* (PNMT).
    > [!warning] Diagram Alert
> Flowchart showing the sequential enzymatic synthesis of catecholamines from tyrosine to epinephrine
*   **Transport:** Being hydrophilic, they are transported freely dissolved in the blood plasma or loosely bound to proteins.
*   **Mechanism of Action:** They bind to cell-surface **[[adrenergic receptors]]** ($\alpha$ and $\beta$ types) and **dopaminergic receptors**, which are G-protein-coupled receptors (GPCRs). This binding activates intracellular second messenger systems (such as cAMP or IP3/DAG) to initiate rapid cellular responses.
*   **Metabolic Clearance:** Rapidly degraded by enzymes such as **[[Monoamine Oxidase Inhibitors|monoamine oxidase]] (MAO)** and **catechol-O-methyltransferase (COMT)**. Their half-life is very short (typically a few minutes).

### 2. Thyroid Hormones (Iodothyronines)
Unlike other amine hormones, thyroid hormones are highly lipid-soluble (lipophilic) and behave physiologically more like steroid hormones. The two main hormones are **[[thyroxine]] (T4)** and **[[triiodothyronine]] (T3)**.

*   **Source:** Synthesized in the follicular cells of the thyroid gland.
*   **Precursor:** Tyrosine and [[Iodine]].
*   **Synthesis:** Iodine is trapped by the thyroid gland and attached to tyrosine residues within a large glycoprotein scaffold called **[[thyroglobulin]]**. The iodinated tyrosines couple together (MIT + DIT = T3; DIT + DIT = T4) and are stored in the thyroid colloid until stimulated for release.
*   **Transport:** Because they are highly lipophilic, they cannot dissolve in blood plasma. They must be transported tightly bound to specific [[plasma proteins]] (e.g., **[[thyroxine-binding globulin]]**, transthyretin, and [[albumin]]).
*   **Mechanism of Action:** They readily cross the target cell membrane and bind to **[[intracellular receptors]]** located in the nucleus. The hormone-receptor complex acts as a transcription factor, binding to DNA and altering **gene transcription** and subsequent protein synthesis.
*   **Metabolic Clearance:** Have a much longer half-life compared to catecholamines (T4 has a half-life of about 7 days; T3 about 1 day).

---

### Comparison of Major Tyrosine-Derived Hormones

| Feature | Catecholamines | Thyroid Hormones |
| :--- | :--- | :--- |
| **Precursor** | Tyrosine | Tyrosine + Iodine |
| **Site of Synthesis** | Adrenal medulla, neurons | Thyroid gland |
| **Solubility** | Water-soluble (Hydrophilic) | Lipid-soluble (Lipophilic) |
| **Storage** | Secretory vesicles | Extracellularly in colloid (bound to thyroglobulin) |
| **Blood Transport** | Free or loosely bound | Highly bound to plasma proteins |
| **Receptor Location** | Cell membrane (GPCRs) | Intracellular (Nuclear) |
| **Primary Action** | Activates [[second messengers]] | Alters gene transcription |
| **Onset of Action** | Very rapid (seconds/minutes) | Slow (hours to days) |
| **Half-Life** | Very short (< 3 minutes) | Long (T4: ~7 days, T3: ~1 day) |

---

### Other Important Amine Hormones & Neuromodulators

*   **Serotonin (5-Hydroxytryptamine or 5-HT):** 
    *   *Precursor:* Tryptophan
    *   *Source:* Enterochromaffin cells of the gastrointestinal tract (major source), blood platelets, and serotonergic neurons in the brain (raphe nuclei).
    *   *Function:* Regulates intestinal motility, acts as a vasoconstrictor, and functions as a central neurotransmitter affecting mood, sleep, and appetite.
*   **Melatonin:** 
    *   *Precursor:* Serotonin (which comes from tryptophan)
    *   *Source:* [[Pineal gland]]
    *   *Function:* Coordinates the body's circadian rhythm and sleep-wake cycles. Its synthesis is inhibited by light and stimulated by darkness.
*   **Histamine:** 
    *   *Precursor:* Histidine
    *   *Source:* Mast cells, basophils, and specific neurons.
    *   *Function:* Mediates allergic and inflammatory responses, regulates gastric acid secretion (via H2 receptors on parietal cells), and acts as a central neuromodulator.

---
**Mnemonic for Tyrosine-Derived Hormones:**
*“**CATE** and **THY**ra are **TYR**ed”* 
**CATE**cholamines and **THY**roid hormones are both derived from **TYR**osine.

**Mnemonic for Catecholamine Synthesis Order:**
*“**T**o **D**o **D**aily **N**ew **E**xercises”*
**T**yrosine $\rightarrow$ **D**OPA $\rightarrow$ **D**opamine $\rightarrow$ **N**orepinephrine $\rightarrow$ **E**pinephrine.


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
