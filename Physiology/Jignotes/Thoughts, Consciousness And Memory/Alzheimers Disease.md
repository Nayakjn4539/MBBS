---
status: pending
tags: []
subject: Physiology
topic: Thoughts, Consciousness And Memory
up: 1407
---

# Alzheimers Disease

### Definition and Clinical Features

[[Alzheimer's disease]] is a progressive neurodegenerative disorder characterized by premature aging of the brain and is the most common cause of senile dementia. The clinical deterioration heavily impacts areas driving the memory process.

*   **Memory Impairment:** Initial manifestation is typically a loss of episodic memory and [[short-term memory]]. The patient exhibits progressive forgetfulness and an inability to form new long-term memories.
*   **Cognitive Decline:** Gradual loss of overall cognitive functions, deterioration of language, and visuospatial deficits.
*   **Behavioral Changes:** Advanced stages are associated with severe confusion, agitation, depression, and the need for constant care. 
*   **Physical Changes:** Motor and sensory abnormalities, gait disturbances, and [[seizures]] are generally uncommon until the late phases of the disease.

### Etiology and Risk Factors

The etiology of Alzheimer's disease involves a complex interplay of genetic and environmental factors. While most cases are sporadic, about 5% are familial and present as early-onset disease. 

| Category | Risk Factors & Associated Genes |
| :--- | :--- |
| **Genetic Factors** | Mutations in APP gene (Chromosome 21)<br>Mutations in Presenilin-1 (Chromosome 14)<br>Mutations in Presenilin-2 (Chromosome 1)<br>Presence of the Apolipoprotein E4 (ApoE4) allele |
| **Co-morbid Conditions** | [[Down syndrome]] (Trisomy 21)<br>Cerebrovascular disease (e.g., [[atherosclerosis]], [[Systemic hypertension\|hypertension]])<br>History of severe head trauma |
| **Environmental/Other** | Advanced age (incidence doubles every 5 years after age 60)<br>Low education level, exposure to toxins or viruses |

*Note: Patients with Down syndrome possess three copies of the APP gene on chromosome 21, causing them to predictably develop neurological characteristics of Alzheimer's disease by midlife.*

### Pathology and Pathogenesis

The pathophysiology is characterized by three major macroscopic and microscopic hallmarks:

> [!warning] Diagram Alert
> Pathophysiological hallmarks of Alzheimer's Disease including extracellular amyloid plaques, intracellular neurofibrillary tangles, and overall brain atrophy

**1. Extracellular Amyloid Plaques**
*   **Formation:** Amyloid precursor protein (APP), a normal type I transmembrane protein, undergoes abnormal regulated intramembrane proteolysis. 
*   **Cleavage:** It is cleaved by β-secretase and γ-secretase to form toxic 40-42 amino acid polypeptides known as beta-amyloid peptides (Aβ). 
*   **Aggregation:** Aβ42 is highly hydrophobic and highly prone to aggregation, forming extracellular amyloid plaques (neuritic plaques) with a dense core surrounded by altered nerve fibers and reactive glial cells.
*   **Toxicity:** The aggregates can bind to AMPA receptors and calcium ion channels, drastically increasing calcium influx. They induce inflammatory responses and oxidative damage, culminating in cell death.

**2. Intracellular Neurofibrillary Tangles**
*   These are composed of poorly soluble, hyperphosphorylated forms of tau protein, which normally functions to bind to and stabilize cellular [[microtubules]]. 
*   Accumulation inside neurons forms neurofibrillary tangles that disrupt intracellular transport and neuronal viability.

**3. Cholinergic Degeneration and Brain Atrophy**
*   There is severe loss of cholinergic neurons that normally project from the basal forebrain, specifically the nucleus basalis of Meynert (substantia innominata), to the neocortex, [[amygdala]], and [[hippocampus]].
*   Extensive neuronal death causes gross brain atrophy, characterized by narrowing of the gyri, widening of the sulci, and marked enlargement of the cerebral ventricles. 

### Pharmacological Management

Currently, there is no cure, but therapeutic strategies target neurotransmitter imbalances to delay the worsening of symptoms.

*   **Acetylcholinesterase Inhibitors:** 
    *   *Examples:* Donepezil, Galantamine, Rivastigmine, Tacrine.
    *   *Mechanism:* Block the enzymatic breakdown of [[acetylcholine]] in the [[synaptic cleft]], increasing its availability to compensate for the loss of cholinergic neurons.
    *   *Mnemonic:* **D**on't **G**et **R**eally **T**angled (**D**onepezil, **G**alantamine, **R**ivastigmine, **T**acrine are used for Alzheimer's tangles).
*   **NMDA Receptor Antagonists:**
    *   *Examples:* Memantine.
    *   *Mechanism:* Blocks pathological activation of NMDA receptors to prevent glutamate-induced excitotoxicity, delaying cognitive decline in moderate to severe disease.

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
