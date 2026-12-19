---
status: pending
tags: []
subject: Pharmacology
topic: Local Anesthetics
up: 369
---

# Injectable Anesthetics - Low potency and short duration

### Injectable Local Anesthetics: Low Potency and Short Duration

Injectable local anesthetics classified as having low potency and short duration of action primarily belong to the ester-type local anesthetics. The two major drugs in this category are Procaine and Chloroprocaine. They act by reversibly blocking voltage-gated sodium channels, preventing the generation and conduction of nerve impulses. 

#### 1. Procaine
Procaine was the first synthetic derivative of [[cocaine]], developed in 1904 to eliminate the abuse potential and toxicities of its predecessor. 

*   **Pharmacokinetics & Metabolism:** 
    *   It is rapidly hydrolyzed and inactivated by plasma pseudocholinesterase (also known as plasma butyrylcholinesterase). 
    *   Because of this rapid breakdown in the plasma, it has a very short plasma half-life.
    *   It is metabolized into para-aminobenzoic acid (PABA).
*   **Pharmacological Properties:**
    *   *Onset of Action:* Slow (can take up to 15 minutes to establish a block).
    *   *Duration of Action:* Short (15–30 minutes).
    *   *Potency:* Low.
    *   *Tissue Penetrability:* Poor. Because it does not significantly penetrate mucous membranes, it is entirely ineffective for surface anaesthesia (topical anesthesia).
    *   *Secondary Actions:* Exhibits weak anticholinergic properties, antihistaminic properties, and neuromuscular blocking properties, though these are clinically insignificant.
*   **Clinical Uses:** Historically used for infiltration anaesthesia and nerve block anaesthesia, but it is rarely used in modern practice having been largely replaced by [[lidocaine]] and other newer agents.
*   **Adverse Effects & Interactions:**
    *   **Allergic Reactions:** As an ester, it carries a higher risk of [[Hypersensitivity#Hypersensitivity Reactions|hypersensitivity reactions]] and allergic dermatitis compared to amide anesthetics.
    *   **Drug Interactions:** The metabolite PABA is a folate precursor that competitively antagonizes the antibacterial effect of [[sulfonamides]]. 

#### 2. Chloroprocaine
Chloroprocaine is a chlorinated derivative of Procaine. 

*   **Pharmacokinetics:** 
    *   It boasts an extremely rapid metabolism by plasma cholinesterase, giving it a remarkably short plasma half-life of approximately 25 seconds. 
    *   This rapid clearance significantly reduces its potential for acute systemic toxicity.
*   **Pharmacological Properties:** Characterized by a very rapid onset of action and a very short duration of anesthetic action.
*   **Clinical Uses:** Primarily used in epidural anesthesia where a fast onset and short duration of surgical block are desired.
*   **Adverse Effects and Formulation Issues:**
    *   *Neurotoxicity (Historical):* Earlier formulations contained sodium metabisulfite as a preservative formulated at a low pH. If accidentally injected in large doses into the subarachnoid space, it caused prolonged sensory and motor block (neurotoxicity).
    *   *Muscular Back Pain:* Newer preparations eliminated sodium metabisulfite and replaced it with calcium EDTA as a preservative. While resolving the neurotoxicity issue, this formulation is associated with a higher incidence of muscular back pain following epidural anesthesia. This pain is thought to be secondary to localized tetany in the paraspinous muscles caused by the chelation of calcium ions by calcium EDTA.
    *   *Contraindications:* Due to the aforementioned issues, chloroprocaine formulations with calcium EDTA are not recommended for intrathecal administration.

#### Comparative Summary 

| Feature | Procaine | Chloroprocaine |
| :--- | :--- | :--- |
| **Chemical Linkage** | Ester | Ester |
| **Onset of Action** | Slow | Rapid |
| **Duration of Action** | 15–30 minutes | Very short |
| **Potency** | Low | Low |
| **Metabolism** | Plasma pseudocholinesterase (yields PABA) | Plasma pseudocholinesterase (t1/2 ~ 25 sec) |
| **Surface Anesthesia** | Ineffective (poor penetrability) | Ineffective |
| **Major Complications** | Antagonizes sulfonamides, allergic reactions | Muscular back pain (due to calcium EDTA), Historical neurotoxicity |

> [!warning] Diagram Alert
> flowchart showing the metabolism of ester local anesthetics by plasma pseudocholinesterase into PABA and subsequent inhibition of sulfonamide antibiotics

#### Fun & Easy Mnemonics

*   **To remember the classification of Local Anesthetics (Esters vs. Amides):**
    *   **"Amides have two 'I's in their name, Esters have only one 'I'."**
    *   *Esters (Low potency/short duration)*: Procaine, Chloroprocaine, Tetracaine, Cocaine (Notice only one "i" in the generic name before the "caine").
    *   *Amides*: L**i**doca**i**ne, Bup**i**vaca**i**ne, Pr**i**loca**i**ne (Notice the two "i"s).

*   **To remember Procaine's high-yield facts:**
    *   **P**rocaine
    *   **A**llergies (high risk for ester cross-reactivity)
    *   **B**locks Sulfa drugs (via metabolite)
    *   **A**cid metabolite = PABA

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
