---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Alzheimers Disease
up: 447
---

# Cognition Enhancers for Alzheimer Disease

[[Alzheimer's Disease|Alzheimer disease]] (AD) is a progressive neurodegenerative disorder primarily characterized by the accumulation of senile plaques (comprising beta-amyloid or Aβ), the formation of neurofibrillary tangles (hyperphosphorylated tau proteins), and the profound loss of cortical neurons, particularly cholinergic neurons in the basal forebrain. 

Current pharmacological interventions are largely palliative. They provide modest, short-term symptomatic benefits but do not typically alter the underlying neurodegenerative process, with the recent exception of amyloid immunotherapy. 

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of Alzheimer disease (Amyloid precursor protein cleavage, plaque formation, Tau hyperphosphorylation) and the target sites for AChE inhibitors and NMDA antagonists

The major classes of drugs used to manage and enhance cognition in Alzheimer disease include:
1. **Acetylcholinesterase inhibitors**
2. **NMDA receptor antagonists**
3. **Amyloid immunotherapy**
4. **Nootropic agents** (Cognition enhancers)

---

### 1. Acetylcholinesterase Inhibitors (AChEIs)

The progressive loss of cholinergic transmission correlates closely with the memory loss seen in AD. Acetylcholinesterase inhibitors reversibly block the degradation of acetylcholine, thereby increasing its availability at functioning cholinergic synapses. 

**Key Drugs:**
*   **Donepezil**: A highly selective acetylcholinesterase inhibitor utilized across all stages of AD (mild, moderate, and severe). It possesses a long half-life (~24 hours), which allows for convenient once-daily dosing. 
*   **Rivastigmine**: Inhibits both acetylcholinesterase (AChE) and butyrylcholinesterase (BuChE). Unlike other agents, it is hydrolyzed by AChE to a carbamylate metabolite and undergoes no significant [[cytochrome P450]] metabolism, minimizing drug-drug interactions. It is available as a daily transdermal patch (which reduces GI side effects) and is the only agent specifically approved for dementia associated with Parkinson's disease. 
*   **Galantamine**: Provides dual action by competitively inhibiting AChE and acting as a positive allosteric modulator at central nicotinic receptors, further augmenting cholinergic action.
*   *Note*: **Tacrine** was the first drug in this class but is now obsolete due to its high risk of [[Alcohol Toxicity|hepatotoxicity]].

**Adverse Effects:**
Due to peripheral cholinergic excess, these drugs commonly cause gastrointestinal distress (nausea, vomiting, diarrhea, anorexia), [[bradycardia]], muscle cramps, tremors, and abnormal dreams. They should be used cautiously in patients with a history of [[syncope]] or cardiac conduction defects.

#### Comparison of Major AChEIs

| Feature | Donepezil | Rivastigmine | Galantamine |
| :--- | :--- | :--- | :--- |
| **Enzyme Inhibition** | Selective AChE | AChE and BuChE | Selective AChE |
| **Additional Mechanism** | None | None | Modulates [[nicotinic receptors]] |
| **Metabolism** | Hepatic (CYP2D6, CYP3A4) | Hydrolysis by esterases (No CYP450) | Hepatic (CYP2D6, CYP3A4) |
| **Administration** | Oral (Once daily) | Oral (Twice daily), Transdermal patch (Once daily) | Oral (Twice daily or Extended Release) |
| **Approved Indications**| Mild to severe AD | Mild to moderate AD, Parkinson's disease dementia | Mild to moderate AD |

*Mnemonic to remember the preferred AChEIs for Alzheimer's:* 
**"Grandpa Doesn't Remember"** 
**G**alantamine, **D**onepezil, **R**ivastigmine.

---

### 2. NMDA Receptor Antagonists

[[Glutamic acid|Glutamate]] is the primary excitatory neurotransmitter in the brain. However, overstimulation of NMDA-glutamate receptors leads to excessive intracellular calcium influx, triggering excitotoxicity and neuronal apoptosis.

*   **Memantine**: The prototype drug in this class. It acts as an uncompetitive NMDA receptor antagonist. It selectively blocks the pathological, continuous activation of the NMDA receptor (preventing excitotoxicity) while still permitting the physiological, transient activation required for normal learning and memory processing.
*   **Clinical Use**: Indicated for moderate-to-severe Alzheimer disease. Because its mechanism differs from AChEIs, memantine is frequently co-administered with an acetylcholinesterase inhibitor (like donepezil) to provide additive neuroprotective and symptomatic benefits.
*   **Adverse Effects**: Generally well-tolerated. Potential side effects include mild headache, dizziness, confusion, agitation, and constipation. It is renally excreted, so dosage adjustment is vital for patients with severe renal impairment.

---

### 3. Amyloid Immunotherapy

Addressing the root pathophysiology of amyloid plaques, [[monoclonal antibodies]] targeting beta-amyloid have revolutionized the treatment landscape by offering the first potential disease-modifying therapies.

*   **Aducanumab**: An intravenously administered monoclonal antibody that selectively binds to and clears beta-amyloid plaques from the brain.
*   **Clinical Use**: Approved specifically for patients with mild cognitive impairment or in the mild dementia stage of AD.
*   **Adverse Effects**: The most significant risk is amyloid-related imaging abnormalities (ARIA), which encompass localized [[cerebral edema]] (ARIA-E) and microhemorrhages (ARIA-H). These events mandate regular MRI monitoring. ARIA can be asymptomatic or present with headache, dizziness, or nausea.

---

### 4. Nootropic Agents (Cognition Enhancers)

Nootropic drugs are a diverse group of agents purported to improve cognitive function, memory, and vigilance by boosting cerebral metabolism or global cerebral blood flow. Their clinical efficacy in AD is modest or unsubstantiated, but they are often used as supportive therapy.

*   **Piracetam**: A cyclic GABA derivative that lacks GABA-like activity. It protects against cerebral hypoxia and promotes ATP conversion. Used in mild cognitive impairment and multi-infarct dementia.
*   **Citicoline**: A compound derived from choline and cytidine involved in the biosynthesis of lecithin. Claimed to improve cerebral metabolism and blood flow.
*   **Pyritinol**: Promotes glucose uptake across the Blood-Brain Barrier. Used mostly for supportive value.
*   **Dihydroergotoxine** (**Codergocrine**): A semi-synthetic ergot alkaloid with alpha-adrenergic blocking properties. Postulated to protect altered brain metabolism. 
*   **Ginkgo biloba**: A botanical extract acting as a platelet-activating factor antagonist. Believed to improve cerebral circulation and provide antioxidant benefits.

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
