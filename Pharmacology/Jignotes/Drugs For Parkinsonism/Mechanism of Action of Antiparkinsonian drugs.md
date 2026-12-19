---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Parkinsonism
up: 433
---

# Mechanism of Action of Antiparkinsonian drugs

### Pathophysiology of Parkinson's Disease
[[Parkinson's disease]] is a progressive neurodegenerative disorder characterized by the loss of dopaminergic neurons in the substantia nigra pars compacta. In a healthy [[central nervous system]], there is a delicate balance between the inhibitory effects of [[Dopamine Precursor - Levodopa|dopamine]] and the excitatory effects of [[acetylcholine]] within the striatum. The depletion of dopamine in Parkinson's disease leads to a relative overactivity of cholinergic pathways, which manifests clinically as tremors, rigidity, and bradykinesia. 

The primary pharmacological goal is to restore dopaminergic neurotransmission or antagonize the overactive cholinergic transmission.

---

### Classification & Mechanism of Action of Antiparkinsonian Drugs

#### 1. Dopamine Precursors
*   **Levodopa (L-DOPA):** Dopamine itself cannot cross the [[Blood-Brain Barrier\|blood-brain barrier]]. Levodopa is the metabolic precursor to dopamine and actively crosses the blood-brain barrier via specific amino acid transporters. Once inside the central nervous system, it is taken up by surviving dopaminergic neurons and decarboxylated by the enzyme aromatic L-amino acid decarboxylase (also known as dopa decarboxylase) into active dopamine. This directly replenishes depleted dopamine stores in the neostriatum.

#### 2. Peripheral Decarboxylase Inhibitors
*   **Examples:** Carbidopa, Benserazide.
*   **Mechanism of Action:** These drugs competitively inhibit peripheral dopa decarboxylase. Because they do not cross the blood-brain barrier, they selectively prevent the peripheral conversion of levodopa to dopamine. This increases the concentration of levodopa that reaches the brain and markedly reduces peripheral side effects such as nausea, vomiting, and [[cardiac arrhythmias]] induced by high levels of circulating dopamine.

#### 3. Dopamine Receptor Agonists
*   **Examples:** Pramipexole, Ropinirole, Rotigotine, [[Bromocriptine]], Apomorphine.
*   **Mechanism of Action:** These agents bypass presynaptic synthesis pathways and directly activate postsynaptic dopamine receptors (primarily D2 receptors and D3 receptors) in the striatum. They are particularly useful because their action does not depend on the functional integrity of degenerating dopaminergic neurons. Apomorphine is utilized as a subcutaneous rescue therapy for severe "off" episodes.

#### 4. Monoamine Oxidase B (MAO-B) Inhibitors
*   **Examples:** Selegiline, Rasagiline.
*   **Mechanism of Action:** These drugs act as selective and irreversible inhibitors of the enzyme monoamine oxidase B within the brain. MAO-B is the primary enzyme responsible for the oxidative deamination (degradation) of dopamine in the striatum. By inhibiting this breakdown, [[MAO-B inhibitors]] prolong the half-life of exogenously administered and endogenously released dopamine, enhancing its therapeutic effects.

#### 5. Catechol-O-Methyltransferase (COMT) Inhibitors
*   **Examples:** Entacapone, Tolcapone.
*   **Mechanism of Action:** These drugs inhibit the enzyme catechol-O-methyltransferase, which is responsible for the peripheral degradation of levodopa into the inactive metabolite 3-O-methyldopa. By blocking this metabolic pathway, [[COMT inhibitors]] decrease the first-pass metabolism of levodopa, thereby increasing its oral bioavailability, prolonging its plasma half-life, and allowing a more sustained transport of levodopa into the central nervous system. Tolcapone acts both peripherally and centrally, whereas Entacapone acts only in the periphery.

#### 6. Dopamine Facilitators / Antiviral Derivatives
*   **Example:** [[Amantadine]].
*   **Mechanism of Action:** Originally developed as an antiviral drug, it possesses multiple mechanisms:
    1.  **Presynaptic action:** Enhances the presynaptic synthesis and release of dopamine.
    2.  **Receptor antagonism:** Acts as a non-competitive antagonist at the NMDA receptors (a type of glutamate receptor), which is believed to be the primary mechanism behind its unique efficacy in reducing levodopa-induced dyskinesias.
    3.  **Anticholinergic action:** Blocks central cholinergic receptors to a mild degree.

#### 7. Central Anticholinergic Drugs
*   **Examples:** Trihexyphenidyl (Benzhexol), Benztropine, Biperiden.
*   **Mechanism of Action:** Act as competitive antagonists at central [[muscarinic receptors]] (specifically M1 receptors) in the striatum. They help restore the neurochemical balance by mitigating the unchecked excitatory effects of acetylcholine that arise due to dopamine depletion. They are highly effective for alleviating tremors and rigidity, and are the drugs of choice for treating drug-induced parkinsonism caused by antipsychotic drugs.

---

> [!warning] Diagram Alert
> flowchart showing the metabolic pathways of levodopa in the periphery and the brain highlighting specific sites of action of carbidopa entacapone and selegiline

---

### Summary of Drug Classes

| Drug Class | Target / Mechanism of Action | Key Clinical Examples |
| :--- | :--- | :--- |
| **Dopamine Precursors** | Replenishes central dopamine after decarboxylation | Levodopa |
| **Decarboxylase Inhibitors** | Inhibits peripheral breakdown of levodopa | Carbidopa, Benserazide |
| **Dopamine Agonists** | Directly stimulates striatal D2 receptors | Ropinirole, Pramipexole, Rotigotine |
| **MAO-B Inhibitors** | Inhibits central dopamine degradation | Selegiline, Rasagiline |
| **COMT Inhibitors** | Inhibits peripheral levodopa degradation | Entacapone, Tolcapone |
| **NMDA Antagonists** | Stimulates dopamine release, blocks glutamate | Amantadine |
| **Anticholinergics** | Blocks central muscarinic receptors | Benztropine, Trihexyphenidyl |

---

### Easy to Remember Mnemonic
To recall the major drug classes for Parkinson's disease, use the mnemonic **"DOPA"**:
*   **D** – **D**opamine agonists & **D**ecarboxylase inhibitors
*   **O** – **O**xidase inhibitors (MAO-B inhibitors) & COMT inhibitors
*   **P** – **P**recursors (Levodopa)
*   **A** – **A**nticholinergics & **A**mantadine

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
