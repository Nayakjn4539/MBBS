---
status: pending
tags: []
subject: Pharmacology
topic: Adrenergic Drugs
up: 87
---

# Catecholamines
Endogenous catecholamines function as vital neurotransmitters and [[Functional Organization Of The Human Body And Control Of Internal Environment\|hormones]] in the [[Autonomic Nervous System\|sympathetic nervous system]] and [[central nervous system]]. The three principal endogenous catecholamines are [[Dopamine Precursor - Levodopa\|Dopamine]], [[Norepinephrine]] (also known as noradrenaline), and [[Epinephrine]] (also known as adrenaline). 

#### 1. Synthesis of Catecholamines
The synthesis of catecholamines primarily occurs within the adrenergic neurons and the [[adrenal medulla]].
* **Step 1:** The precursor [[amino acid]] [[Phenylalanine]] is converted to [[Tyrosine]].
* **Step 2:** Tyrosine enters the adrenergic varicosity and is converted to [[Dopamine Precursor - Levodopa|L-DOPA]] by the enzyme **Tyrosine hydroxylase**.
  * *Clinical Significance:* This is the **rate-limiting step** in [[catecholamine synthesis]]. 
  * *Inhibitor:* **Metyrosine** (or alpha-methyl-p-tyrosine) competitively inhibits this enzyme, leading to the depletion of catecholamines.
* **Step 3:** L-DOPA is decarboxylated to Dopamine by **DOPA decarboxylase** (also known as aromatic L-amino acid decarboxylase).
  * *Inhibitor:* **Carbidopa** and **Benserazide** block this enzyme and prevent the peripheral conversion of L-DOPA (useful in [[Parkinson's disease]]).
* **Step 4:** Dopamine is transported into the storage vesicles, where it is converted to Norepinephrine by the enzyme **Dopamine beta-hydroxylase**.
  * *Inhibitor:* **[[Disulfiram]]** inhibits this step.
* **Step 5:** In the adrenal medulla (and select tracts in the brainstem), Norepinephrine diffuses into the cytoplasm where it is methylated to Epinephrine by the enzyme **[[Phenylethanolamine-N-methyltransferase]]** (**PNMT**). 
  * *Note:* Epinephrine then re-enters the chromaffin granules for storage.

> [!warning] Diagram Alert
> Flowchart showing the sequential enzymatic synthesis of dopamine, norepinephrine, and epinephrine from tyrosine, including the specific enzymes and inhibitors at each step

*Mnemonic for Catecholamine Synthesis:*
**T**ired **D**octors **D**on't **N**eed **E**xtra
* **T**yrosine
* **D**OPA
* **D**opamine
* **N**orepinephrine
* **E**pinephrine

#### 2. Storage of Catecholamines
* Catecholamines are pumped from the cytosol into synaptic vesicles (or chromaffin granules in the adrenal medulla) by the **Vesicular monoamine transporter 2** (**VMAT2**).
* They are stored in extremely high concentrations in a complex with **[[Adenosine Triphosphate|ATP]]**, specific proteins called **chromogranins**, and peptides like **Neuropeptide Y** (**NPY**).
* This storage mechanism protects catecholamines from degradation by cytosolic enzymes.
* *Inhibitors:* Drugs such as **Reserpine**, **Tetrabenazine**, **Deutetrabenazine**, and **Valbenazine** inhibit VMAT2. This leaves the catecholamines exposed in the cytosol, where they are destroyed by enzymes, ultimately depleting the sympathetic nerve endings.

#### 3. Release of Catecholamines
* **Exocytotic Release:** The arrival of an [[action potential]] causes membrane depolarization, opening voltage-sensitive [[Methods of Transport Across cell Membrane|calcium channels]]. The influx of [[Calcium]] triggers the fusion of storage vesicles with the neuronal membrane (facilitated by SNARE proteins such as SNAP-25, syntaxin, and synaptobrevin), discharging catecholamines and cotransmitters into the [[synaptic cleft]] via **[[exocytosis]]**.
* **Non-exocytotic Release:** Indirect-acting sympathomimetics (such as **Amphetamine** and **Tyramine**) enter the nerve terminal and displace stored catecholamines from the vesicles. These displaced catecholamines are subsequently pushed into the synaptic cleft by reverse transport or exchange diffusion via the Norepinephrine transporter, a process that does not require Calcium.

#### 4. Reuptake of Catecholamines
The primary method for terminating the action of released Norepinephrine is its rapid reuptake back into the presynaptic terminal.
* **Uptake 1 (Neuronal Reuptake):** Mediated by the **Norepinephrine transporter** (**NET**). This high-affinity transporter clears the majority of released Norepinephrine from the synaptic cleft. Once inside the cytoplasm, it can be re-sequestered into vesicles by VMAT2 or metabolized.
  * *Inhibitors:* **[[Cocaine]]** and **Antidepressant Drugs** (e.g., [[Imipramine]]) inhibit NET, causing catecholamines to accumulate in the synapse and potentiating their sympathetic effects.
* **Uptake 2 (Extraneuronal Uptake):** Mediated by the **Extraneuronal transporter** (**ENT**), which moves a small fraction of catecholamines into peripheral tissues (like smooth muscle and endothelium) for subsequent enzymatic degradation.

#### 5. Metabolism of Catecholamines
Metabolism plays a secondary role in terminating the action of neuronally released catecholamines, but it is the primary clearance mechanism for circulating catecholamines released from the adrenal medulla. Two main enzymes govern this process:
* **Monoamine oxidase** (**MAO**): Located primarily on the outer surface of [[mitochondria]] within nerve terminals and in tissues like the liver and intestinal epithelium. It oxidatively deaminates catecholamines.
  * *Inhibitors:* MAO inhibitors prevent degradation, increasing the releasable pool of catecholamines and potentiating the effects of indirectly acting amines like Tyramine.
* **Catechol-O-methyltransferase** (**Catechol-O-Methyltransferase**): A largely cytosolic enzyme (except in the adrenal medulla where it is membrane-bound) found mainly in the liver and other extraneuronal tissues. It methylates the catechol ring.
  * *Inhibitors:* Drugs like Entacapone block COMT to prevent the peripheral degradation of L-DOPA.

**Major End Products of Metabolism:**
Measurements of these urinary metabolites are clinically utilized to diagnose catecholamine-secreting tumors like[[General Medicine/Jignotes/Endocrine/Pheochromocytoma]]].

| Parent Catecholamine | Primary Urinary Metabolite(s) |
| :--- | :--- |
| **Epinephrine** and **Norepinephrine** | **Vanillylmandelic acid** (**[[Vanillylmandelic acid\|VMA]]**), **Normetanephrine**, **Metanephrine**, and **3-methoxy-4-hydroxyphenylglycol** (**MHPG**) |
| **Dopamine** | **Homovanillic acid** (**HVA**) |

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
