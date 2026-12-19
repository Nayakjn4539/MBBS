---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Alzheimers Disease
up: 442
---

# Pathophysiology of Alzheimer Disease

### Overview of Pathophysiology
[[Alzheimer's Disease|Alzheimer disease]] is a progressive neurodegenerative disorder characterized by marked atrophy of the cerebral cortex. The deterioration of cognitive and memory functions is intricately linked to the progressive loss of synapses and neurons within the cortex and the [[hippocampus]]. 

The pathophysiology of the disease is driven by three hallmark features:
1. Accumulation of senile plaques (comprised of β-amyloid accumulations).
2. Formation of numerous neurofibrillary tangles.
3. Progressive loss of cortical neurons, particularly cholinergic neurons.

---

### Protein Accumulation and Neurodegeneration

#### 1. The Amyloid Cascade (Senile Plaques)
Senile plaques are extracellular deposits resulting from the abnormal processing of the amyloid precursor protein (APP), which is a normal neuronal membrane protein.
*   **Physiological Pathway:** Normally, APP is cleaved by the enzyme α-secretase into a soluble APP fragment that is believed to serve a physiological trophic function.
*   **Pathological (Amyloidogenic) Pathway:** In Alzheimer disease, APP undergoes cleavage by β-secretase and γ-secretase at different points within the transmembrane domain. 
*   **Formation of Toxic Fragments:** This abnormal cleavage generates Aβ amyloid protein fragments of varying lengths, predominantly Aβ40 and Aβ42. Aβ42 has a high tendency to aggregate and form toxic oligomers and amyloid plaques.
*   **Genetic Factors:** Mutations in the APP gene or presenilins (proteins that form part of the γ-secretase complex) increase the proportion of Aβ converted into the strongly amyloidogenic Aβ42 form. Furthermore, mutations in the gene for the lipid transport protein ApoE4 impair the clearance of these Aβ oligomers, predisposing the individual to the disease.
*   **Cellular Damage:** The accumulation of Aβ leads to neurotoxicity through [[apoptosis]] and the triggering of an [[Termination of Acute Inflammatory Response|inflammatory response]].

> [!warning] Diagram Alert
> flowchart showing the normal versus amyloidogenic cleavage of amyloid precursor protein by secretases leading to a-beta accumulation and plaque formation

#### 2. Tauopathy (Neurofibrillary Tangles)
While plaques form outside the cells, neurofibrillary tangles form intracellularly.
*   **Normal Function:** Tau protein is a normal constituent of neurons that associates with intracellular [[microtubules]] to serve as tracks for fast axonal transport.
*   **Pathological Changes:** In Alzheimer disease, Tau protein is abnormally phosphorylated (hyperphosphorylated) by kinases such as glycogen synthase kinase-3β and cyclin-dependent kinase 5. This abnormal phosphorylation is enhanced by the presence of Aβ.
*   **Aggregation:** Hyperphosphorylated Tau dissociates from the microtubules, misfolds, and aggregates intracellularly to form paired helical filaments. 
*   **Consequences:** This dissociation impairs microtubule-dependent axonal transport. As the affected neurons undergo apoptosis and die, these filaments aggregate as extracellular neurofibrillary tangles.

| Feature | Senile Plaques | Neurofibrillary Tangles |
| :--- | :--- | :--- |
| **Primary Protein** | β-amyloid (Aβ42) | Hyperphosphorylated Tau protein |
| **Location** | Extracellular | Initially Intracellular, then Extracellular after cell death |
| **Origin** | Abnormal cleavage of amyloid precursor protein | Dissociation from microtubules |

---

### Neurotransmitter Dysregulation

The structural damage caused by protein accumulation leads to significant derangements in neurotransmitter systems, primarily affecting cholinergic and glutamatergic pathways.

#### 1. Cholinergic Deficit
*   There is a progressive and severe loss of cholinergic neurons within the cerebral cortex and basal forebrain structures, specifically the nucleus basalis of Meynert (which projects to the cortex) and the septohippocampal nucleus (which projects to the hippocampus).
*   The profound deficiency in cholinergic transmission is the primary neurochemical mechanism linked directly to the progressive memory loss and cognitive impairment that are the hallmark symptoms of Alzheimer disease.

#### 2. Glutamatergic Excitotoxicity
*   The underlying neurodegenerative process is also driven by excitotoxicity resulting from the overstimulation of NMDA-glutamate receptors and AMPA receptors in selected areas of the brain.
*   Excessive activation of these receptors limits the cell's ability to restrict ion influx, allowing toxic intracellular levels of [[calcium]] to accumulate.
*   This calcium overload promotes internal cellular oxidation (increasing [[reactive oxygen species]] and [[nitric oxide]]), lipid peroxidation, destabilization of [[lysosomes]], and severe damage to [[mitochondria]]. Ultimately, this leads to neuronal cell death via apoptotic pathways.

---

### Fun Mnemonic

To remember the key pathological mechanisms of Alzheimer disease, remember that the disease launches an **ATTAC** on the brain!

*   **A** - **A**myloid plaques (Extracellular Aβ42 accumulation)
*   **T** - **T**angles (Intracellular hyperphosphorylated Tau)
*   **T** - **T**ransport failure (Microtubules fall apart)
*   **A** - **A**cetylcholine drop (Loss of cholinergic neurons)
*   **C** - **C**alcium overload (NMDA/Glutamate excitotoxicity)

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
