---
status: pending
tags: []
subject: Pharmacology
topic: Skeletal Muscle Relaxants
up: 349
---

# Nondepolarizing Neuromuscular Blocking Mechanism

### Nondepolarizing Neuromuscular Blockers (Competitive Blockers)

**Mechanism of Action**
*   **Target:** These agents act as competitive antagonists at the nicotinic acetylcholine receptors (Nm receptors) located on the motor end plate of the neuromuscular junction.
*   **Action:** They compete with endogenous [[acetylcholine]] (ACh) for binding sites on the [[nicotinic receptors]]. By occupying these sites without activating them, they prevent the opening of ligand-gated [[Ion channels and pores|sodium channels]].
*   **Result:** No end-plate potential is generated, preventing the depolarization of the muscle membrane. This results in complete flaccid paralysis of the skeletal muscle.
*   **Reversibility:** Since the blockade is competitive, it can be overcome by increasing the concentration of acetylcholine in the [[synaptic cleft]] (e.g., via the administration of anticholinesterase agents).

> [!warning] Diagram Alert
> flowchart comparing normal neuromuscular transmission with competitive nondepolarizing blockade at the motor end plate

**Sequence of Muscle Paralysis**
Paralysis follows a highly predictable, progressive pattern based on muscle size and function. Recovery occurs in the **exact reverse order** (the diaphragm recovers first).
1.  **Small, fast-response muscles:** Fingers, toes, extraocular muscles, jaw.
2.  **Muscles of the limbs, neck, and trunk:** Hands, feet, arms, legs, neck, face.
3.  **Intercostal muscles:** Weakening of respiration.
4.  **Diaphragm:** Complete respiratory paralysis and apnea.

*Mnemonic for paralysis sequence:* **S**ome **L**ittle **I**nteresting **D**rugs (Small muscles âž” Limbs âž” Intercostals âž” Diaphragm).

**Classification and Pharmacokinetics**
Nondepolarizing agents are highly polar quaternary ammonium compounds. They are poorly absorbed from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], do not cross the Blood-Brain Barrier, and must be administered via intravenous injection.

| Drug Class | Examples | Onset of Action | Duration of Action | Route of Elimination |
| :--- | :--- | :--- | :--- | :--- |
| **Long-acting** | Pancuronium, Pipecuronium, Doxacurium | 4-6 mins | 60-120 mins | Primarily kidneys (excreted unchanged) |
| **Intermediate-acting** | Vecuronium, Rocuronium, Atracurium, Cisatracurium | 2-4 mins (1-2 mins for Rocuronium) | 30-50 mins | Liver (bile) or spontaneous degradation |
| **Short-acting** | Mivacurium | 2-4 mins | 15-30 mins | Plasma cholinesterase |

**Key Pharmacological Profiles of Specific Drugs**
*   **Atracurium & Cisatracurium:** Undergo a unique pathway called Hofmann elimination (spontaneous non-enzymatic degradation in plasma). This organ-independent metabolism makes them the **drugs of choice** for patients with severe [[Acute renal failure|renal failure]] or hepatic failure. Cisatracurium is generally preferred as it forms less laudanosine (a potentially neurotoxic metabolite) and triggers less histamine release.
*   **Rocuronium:** Possesses the fastest onset of action among nondepolarizing blockers (1-2 minutes). It is frequently used as a safe alternative to succinylcholine for rapid sequence intubation.
*   **Pancuronium:** A long-acting amino steroid. It may cause [[tachycardia]] due to an inherent vagolytic (antimuscarinic) effect.

**Reversal of Nondepolarizing Blockade**
To hasten recovery and restore spontaneous breathing after a surgical procedure, the blockade is actively reversed:
*   **Anticholinesterase agents:** Drugs like neostigmine or edrophonium inhibit acetylcholinesterase, thereby increasing the availability of acetylcholine at the neuromuscular junction to outcompete the blocker.
*   **Antimuscarinic Co-administration:** Reversal agents also increase ACh at parasympathetic sites, risking severe bradycardia, bronchospasm, and salivation. Therefore, a muscarinic antagonist (like [[atropine]] or glycopyrrolate) must be given simultaneously.
*   **Sugammadex:** A novel, selective binding agent (a modified gamma-cyclodextrin). It chemically encapsulates and inactivates steroidal neuromuscular blockersâ€”specifically rocuronium and vecuroniumâ€”causing rapid dissociation from the receptor without parasympathetic side effects.

**Adverse Effects**
*   **Histamine release:** Drugs like tubocurarine (obsolete), atracurium, and mivacurium can stimulate mast cells to release histamine, leading to bronchospasm, erythema (flushing), and [[Postural Hypotension|hypotension]].
*   **Autonomic Effects:** May include ganglion blockade (leading to hypotension) or vagal blockade (leading to tachycardia).
*   **Respiratory paralysis:** An expected extension of the therapeutic mechanism; mechanical ventilation is strictly required until the drug is cleared or pharmacologically reversed.

**Significant Drug Interactions**
*   **Aminoglycoside antibiotics (e.g., Gentamicin, Neomycin):** Interfere with calcium mobilization and inhibit presynaptic ACh release. This effectively *potentiates* the neuromuscular block.
*   **Inhalational anesthetics (e.g., Isoflurane, Sevoflurane):** Exert a stabilizing action on the post-junctional membrane, which *enhances* the effects of the neuromuscular blockers (the dose of the blocker should be actively reduced).
*   **[[Calcium channel blockers]] (e.g., Verapamil):** Reduce the calcium influx necessary for ACh release, which can *exacerbate* the blockade.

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
