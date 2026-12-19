---
status: pending
tags: []
subject: Pharmacology
topic: Skeletal Muscle Relaxants
up: 352
---

# Neuromuscular Blocking Agents - Intermediate Acting Depolarizing Blockers

### Neuromuscular Blocking Agents: Conceptual Overview and Classification

In clinical pharmacology, it is crucial to clarify a common conceptual overlap: **there are no intermediate-acting depolarizing blockers in current clinical use.** 

Neuromuscular blocking agents (NMBAs) are broadly divided into two major classes based on their mechanism of action at the neuromuscular junction:
1. **Depolarizing Blockers**: The only clinically used agent is Succinylcholine (Suxamethonium), which is strictly **short-acting** (5–8 minutes).
2. **Nondepolarizing Blockers** (Competitive Blockers): These are further subdivided by duration of action into short, intermediate, and long-acting agents. The **intermediate-acting** category belongs entirely to this nondepolarizing group.

To comprehensively address the context of the query, the high-yield principles for both **Intermediate-Acting Nondepolarizing Blockers** and the prototypical **Depolarizing Blocker** are detailed below.

> [!warning] Diagram Alert
> flowchart illustrating the classification of neuromuscular blocking agents into depolarizing and nondepolarizing classes, further branched by duration of action

---

### Intermediate-Acting Nondepolarizing Blockers

These agents act as competitive antagonists at the nicotinic acetylcholine receptors (Nm receptors) on the motor end plate. By preventing [[acetylcholine]] from binding, they block membrane depolarization, resulting in a flaccid paralysis. They are widely used as adjuvants in general anaesthesia to provide skeletal muscle relaxation.

#### 1. Key Drugs and Pharmacokinetics
*   **Vecuronium**: 
    *   An aminosteroid derivative with minimal [[Effects of Alcohol#Cardiovascular Effects|cardiovascular effects]].
    *   Lacks histamine release and ganglionic blockade.
    *   Primarily eliminated via biliary excretion.
*   **Rocuronium**:
    *   Characterized by a very rapid onset of action (1–2 minutes).
    *   Serves as a safe alternative to Succinylcholine for rapid sequence intubation.
    *   Eliminated predominantly by the liver.
*   **Atracurium**:
    *   A benzylisoquinoline derivative.
    *   Undergoes organ-independent elimination via **Hofmann elimination** (spontaneous non-enzymatic degradation in plasma) and hydrolysis by non-specific plasma esterases.
    *   Ideal choice for patients with [[Acute renal failure|renal failure]] or hepatic failure.
    *   Produces an active metabolite, laudanosine, which can accumulate and cause CNS toxicity or [[seizures]] if infused for prolonged periods.
    *   Causes dose-dependent histamine release (can trigger bronchospasm or [[Postural Hypotension|hypotension]]).
*   **Cisatracurium**:
    *   An isomer of Atracurium with higher potency.
    *   Also undergoes Hofmann elimination but produces significantly less histamine release and less laudanosine.

*Mnemonic to remember Intermediate-Acting Nondepolarizing Blockers:*
**"Intermediate VARC"**
*   **V**ecuronium
*   **A**tracurium
*   **R**ocuronium
*   **C**isatracurium

#### 2. Reversal of Nondepolarizing Blockade
Because these drugs are competitive antagonists, their effects can be overcome by increasing the concentration of acetylcholine in the [[synaptic cleft]].
*   **Acetylcholinesterase inhibitors**: Drugs like Neostigmine or Edrophonium prevent the breakdown of acetylcholine. They are always co-administered with an antimuscarinic agent (e.g., [[Atropine]] or Glycopyrrolate) to prevent profound [[bradycardia]] and excessive secretions.
*   **Sugammadex**: A modified gamma-cyclodextrin that selectively encapsulates and inactivates steroidal NMBAs, providing extremely rapid reversal for Rocuronium and Vecuronium.

---

### Depolarizing Blockers: The Short-Acting Prototype

Succinylcholine is an acetylcholine analogue that binds to the [[nicotinic receptors]] and acts as an agonist, causing a persistent end-plate depolarization. Because it is not readily broken down by synaptic acetylcholinesterase, the motor end plate remains depolarized and becomes unresponsive to subsequent impulses.

#### 1. Phases of Blockade
*   **Phase I Block**: Initial depolarization leads to transient muscle fasciculations (twitches), rapidly followed by flaccid paralysis. This block **cannot** be reversed by acetylcholinesterase inhibitors; in fact, they may worsen it.
*   **Phase II Block**: With prolonged infusion or high doses, the membrane slowly repolarizes but remains desensitized to acetylcholine, clinically resembling a nondepolarizing block.

#### 2. Pharmacokinetics
*   Extremely short duration of action (5–8 minutes).
*   Rapidly hydrolyzed in the plasma by pseudocholinesterase (butyrylcholinesterase).
*   *Clinical Correlation:* Patients with a genetic pseudocholinesterase deficiency will experience prolonged apnea and paralysis following administration.

#### 3. Important Adverse Effects
Succinylcholine is highly effective for rapid intubation but carries a heavy side-effect profile:
*   **[[Hyperkalemia]]**: Depolarization causes massive potassium efflux from muscle cells. It is life-threatening in patients with massive burns, massive tissue trauma, or severe [[Demyelinating Neuropathies|neuropathy]].
*   **[[Malignant Hyperthermia]]**: A rare, life-threatening hypermetabolic state triggered in genetically susceptible individuals (often related to a mutation in the ryanodine receptor). Manifests as severe muscle rigidity, extreme [[hyperthermia]], and [[metabolic acidosis]]. Treated promptly with Dantrolene.
*   **Postoperative myalgia**: Muscle soreness secondary to the initial fasciculations.
*   **Increased Pressures**: Causes transient elevations in intraocular pressure, intragastric pressure, and intracranial pressure.
*   **Histamine release**: Can cause flushing and bronchospasm.

*Mnemonic for Succinylcholine Adverse Effects:*
**"SHAMP"**
*   **S**oreness (Postoperative myalgia)
*   **H**yperkalemia / **H**istamine release
*   **A**pnea (in pseudocholinesterase deficiency)
*   **M**alignant hyperthermia
*   **P**ressure increases (Intraocular, Intracranial, Intragastric)

---

### Comparative Properties of NMBAs

| Feature | Depolarizing Blockers (Succinylcholine) | Nondepolarizing Blockers (Intermediate) |
| :--- | :--- | :--- |
| **Initial Fasciculations** | Present | Absent |
| **Type of Paralysis** | Spastic (briefly), then flaccid | Flaccid |
| **Reversal by Neostigmine** | Worsens block (Phase I) | Antagonizes block (reverses paralysis) |
| **Duration of Action** | Short (5–8 minutes) | Intermediate (20–50 minutes) |
| **Onset of Action** | Very rapid (1–1.5 mins) | Slower (2–4 mins), except Rocuronium |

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
