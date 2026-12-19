---
status: pending
tags: []
subject: Pharmacology
topic: Skeletal Muscle Relaxants
up: 354
---

# Neuromuscular Blocking Agents - Depolarizing Agents

### Depolarizing Neuromuscular Blocking Agents

**Prototype Drug:** Succinylcholine (also known as Suxamethonium).

#### Mechanism of Action
Succinylcholine possesses a chemical structure similar to [[acetylcholine]] (ACh) and acts as an agonist at the nicotinic acetylcholine receptors (Nm receptors) located at the neuromuscular junction. 

The blockade occurs in two distinct phases:

*   **Phase I Block (Depolarizing Block):** 
    *   Unlike ACh, which is rapidly hydrolyzed by acetylcholinesterase at the synaptic cleft, succinylcholine is not destroyed by this enzyme at the endplate.
    *   It binds to the Nm receptors and causes persistent depolarization of the motor end plate.
    *   This initial depolarization manifests clinically as brief muscle fasciculations (twitching).
    *   The prolonged depolarization keeps the membrane in a refractory state, making the muscle fiber unresponsive to subsequent impulses, which results in a flaccid paralysis.
    *   *Note:* This phase is not reversed by anticholinesterases (e.g., neostigmine); in fact, these agents can enhance the block.

*   **Phase II Block (Desensitization Block):**
    *   With continuous infusion, prolonged exposure, or high doses, the nature of the blockade changes to a Phase II block.
    *   The motor end plate slowly repolarizes, but the receptor becomes desensitized to ACh.
    *   This phase functionally resembles the block produced by non-depolarizing neuromuscular blockers and can be partially reversed by cholinesterase inhibitors.

> [!warning] Diagram Alert
> flowchart showing the sequence of events from administration of succinylcholine to the development of phase I block and its transition to phase II block upon prolonged exposure

#### Pharmacokinetics
*   **Administration:** Administered via intravenous injection (IV).
*   **Onset of Action:** Very rapid onset of action (approximately 1 to 1.5 minutes).
*   **Duration of Action:** Extremely short duration (typically 5 to 8 minutes).
*   **Metabolism:** It is rapidly hydrolyzed in the blood by plasma cholinesterase (also known as pseudocholinesterase or butyrylcholinesterase).

#### Clinical Uses
*   **[[Endotracheal Intubation]]:** It is the most commonly used muscle relaxant to facilitate rapid tracheal intubation.
*   **Brief Surgical Procedures:** Utilized for short interventions like diagnostic endoscopies and orthopedic manipulations where brief muscle relaxation is required.
*   **Electroconvulsive Therapy (ECT):** Used to prevent severe muscle contractions, convulsions, and subsequent trauma (such as bone fractures) during ECT sessions.

#### Adverse Effects and Complications
*   **Muscle Fasciculations and Soreness:** The initial depolarization causes visible muscle twitching, which often leads to post-operative myalgia (muscle soreness).
*   **[[Hyperkalemia]]:** Depolarizing agents cause a rapid efflux of intracellular K+ into the extracellular fluid. This can lead to life-threatening arrhythmias or [[cardiac arrest]].
*   **Prolonged Apnea:** Occurs in patients with a genetic pseudocholinesterase deficiency or atypical enzyme variants. Due to the abnormally slow metabolic degradation of the drug, standard doses can lead to extended muscular paralysis and apnea requiring prolonged mechanical ventilation.
*   **[[Malignant Hyperthermia]]:** A potentially fatal hypermetabolic state triggered in genetically susceptible individuals, characterized by severe hyperthermia, rigidity, tachycardia, and metabolic acidosis. The risk is significantly increased when succinylcholine is used in combination with halogenated inhalational anesthetics (e.g., [[halothane]] or [[isoflurane]]). This emergency is treated with intravenous administration of dantrolene.
*   **Cardiovascular Effects:** Can cause [[bradycardia]] (due to vagal ganglionic stimulation) or [[tachycardia]] and [[Systemic hypertension|hypertension]] (due to sympathetic ganglionic stimulation). Arrhythmias can be particularly dangerous in digitalized patients.
*   **Histamine Release:** Mild release of histamine from mast cells may occur, leading to bronchospasm or hypotension, although it is less severe than with tubocurarine.

**Mnemonic to remember Succinylcholine Adverse Effects:**
**"SUCCS"**
*   **S**oreness in muscles (Myalgia)
*   **U**nexpected prolonged apnea (due to pseudocholinesterase deficiency)
*   **C**ardiovascular changes (Bradycardia or tachycardia)
*   **C**hanges in electrolytes (Hyperkalemia)
*   **S**evere fever (Malignant hyperthermia)

#### Contraindications
Because of the severe risk of hyperkalemia and massive release of intracellular potassium, succinylcholine is heavily contraindicated in patients with:
*   Extensive soft tissue trauma, crush injuries, or major burns.
*   Nerve damage or denervating conditions (e.g., paraplegia, [[hemiplegia]], Guillain-Barre syndrome).
*   Muscle diseases such as [[muscular dystrophy]] or [[myasthenia gravis]].
*   Personal or family history of malignant hyperthermia.
*   Electrolyte imbalance, specifically pre-existing hyperkalemia.

#### Important Drug Interactions

| Interacting Drug | Pharmacological Effect |
| :--- | :--- |
| **Halogenated Anesthetics** (e.g., Halothane, Isoflurane) | Sensitize the neuromuscular junction and significantly increase the risk of precipitating malignant hyperthermia when combined with depolarizing agents. |
| **Anticholinesterases** (e.g., Neostigmine, Edrophonium) | Inhibit the breakdown of ACh and enhance the Phase I depolarizing block rather than reversing it. |
| **[[Calcium Channel Blockers]]** (e.g., Verapamil) | Enhance the neuromuscular blockade produced by depolarizing agents, requiring potential dose adjustments. |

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
