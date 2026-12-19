---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Alzheimers Disease
up: 443
---

# Mechanism of Action of Antialzheimer Disease

### Mechanism of Action of Anti-Alzheimer's Disease Drugs

The pharmacological management of [[Alzheimer's disease]] is primarily palliative, aiming to provide symptomatic relief and modestly slow the rate of cognitive decline. The currently approved therapeutic agents do not cure the underlying neurodegenerative process. The drugs are broadly classified based on their targeted pathophysiological mechanisms.

> [!warning] Diagram Alert
> flowchart showing the normal synaptic transmission of acetylcholine and glutamate compared to the mechanisms of acetylcholinesterase inhibitors and nmda receptor antagonists

#### 1. Acetylcholinesterase Inhibitors (AChEIs)
A prominent feature of Alzheimer's disease is the progressive loss of cortical neurons, particularly the cholinergic neurons in the basal forebrain, leading to a deficiency in cholinergic transmission which correlates with memory loss. 

*   **Core Mechanism:** These drugs reversibly inhibit the enzyme acetylcholinesterase (AChE) within the [[central nervous system]] (CNS).
*   **Result:** By preventing the hydrolysis of the [[Neurotransmitter Exocytosis|neurotransmitter]] [[acetylcholine]] (ACh), they increase its concentration and duration of action in the [[synaptic cleft]], thereby enhancing cholinergic transmission at the remaining functional neurons.

**Specific Agents and Variations in Mechanism:**
*   **Donepezil:** A noncompetitive, highly selective inhibitor of acetylcholinesterase in the CNS. It has a long half-life, allowing for once-daily dosing.
*   **Rivastigmine:** A noncompetitive, slowly reversible (pseudo-irreversible) inhibitor that targets both acetylcholinesterase and butyrylcholinesterase (BuChE). It is uniquely hydrolyzed by AChE to a carbamylate metabolite and does not undergo significant [[cytochrome P450]] metabolism, reducing the risk of [[drug interactions]].
*   **Galantamine:** A competitive, reversible inhibitor of acetylcholinesterase. Uniquely, it also acts as a positive allosteric modulator at nicotinic acetylcholine receptors in the CNS, which may further augment the action of acetylcholine.

#### 2. NMDA Receptor Antagonists
Another pathophysiological mechanism implicated in Alzheimer's disease is excitotoxicity, which results from the overstimulation of the N-methyl-d-aspartate receptor (NMDA) by the excitatory amino acid glutamate.

*   **Core Mechanism:** **Memantine** acts as an uncompetitive (use-dependent) NMDA receptor antagonist with low to moderate affinity.
*   **Result:** It blocks the pathological, sustained activation of the NMDA receptor that leads to excessive calcium influx into the neuron. By limiting this pathological intracellular calcium accumulation, it prevents neuronal excitotoxicity and cell death while still permitting the physiological, transient activation of the receptor necessary for learning and [[memory consolidation]].

#### 3. Amyloid Immunotherapy / [[Monoclonal Antibodies]]
A distinguishing hallmark of Alzheimer's disease is the accumulation of senile plaques primarily composed of beta-amyloid ($A\beta$) peptides.

*   **Core Mechanism:** Agents such as **Aducanumab** (along with newer agents like **Lecanemab** and **Donanemab**) are intravenous monoclonal antibodies directed against the beta-amyloid protein.
*   **Result:** They bind to and facilitate the clearance of amyloid plaques from the brain tissue via the immune system, aiming to alter the underlying disease progression rather than just treating symptoms. 

#### Summary Table of Anti-Alzheimer's Drugs

| Drug Class | Examples | Mechanism of Action | Clinical Application |
| :--- | :--- | :--- | :--- |
| **Acetylcholinesterase Inhibitors** | Donepezil, Rivastigmine, Galantamine | Inhibits acetylcholinesterase $\rightarrow$ $\uparrow$ acetylcholine in synapses | Mild to moderate Alzheimer's disease (Donepezil up to severe) |
| **NMDA Receptor Antagonists** | Memantine | Uncompetitive blockade of NMDA receptors $\rightarrow$ limits toxic calcium influx | Moderate to severe Alzheimer's disease |
| **Monoclonal Antibodies** | Aducanumab | Binds and clears beta-amyloid plaques | Early Alzheimer's disease or mild cognitive impairment |

#### Easy to Remember Mnemonic
To easily recall the primary drugs used for the management of Alzheimer's disease:
**"Grandpa Doesn't Remember Much"**
*   **G** = **Galantamine**
*   **D** = **Donepezil**
*   **R** = **Rivastigmine**
*   **M** = **Memantine**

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
