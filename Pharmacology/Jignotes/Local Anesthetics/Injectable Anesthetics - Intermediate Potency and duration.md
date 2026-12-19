---
status: pending
tags: []
subject: Pharmacology
topic: Local Anesthetics
up: 370
---

# Injectable Anesthetics - Intermediate Potency and duration

# Injectable Local Anesthetics: Intermediate Potency and Duration

Local anesthetics are agents that reversibly block the generation and conduction of nerve impulses by inhibiting voltage-gated sodium channels. Based on their duration of action and potency, injectable local anesthetics are classified into short, intermediate, and long-acting agents. 

The intermediate-acting, intermediate-potency agents belong predominantly to the amide class. They are widely used for infiltration anesthesia, nerve block, epidural anesthesia, and spinal anesthesia.

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of action of local anesthetics binding to the intracellular portion of the voltage-gated sodium channels, preventing sodium influx and action potential propagation

### Key Agents

#### 1. [[Lidocaine]] (also known as Lignocaine)
Lidocaine is the prototype amide local anesthetic and is the most widely used agent in clinical practice. It produces faster, more intense, and longer-lasting anesthesia compared to short-acting esters like Procaine.

*   **Chemistry:** Amide local anesthetic.
*   **Onset:** Rapid (within 2 to 5 minutes).
*   **Duration:** Intermediate (30 to 60 minutes plain; 60 to 120 minutes with [[epinephrine]]).
*   **Metabolism:** Extensively metabolized in the liver via [[Cytochrome P450]] enzymes (primarily CYP1A2 and CYP3A4) to active metabolites such as monoethylglycinexylidide.
*   **Clinical Uses:**
    *   Highly versatile: Used for surface anesthesia, infiltration anesthesia, nerve blocks, epidural anesthesia, spinal anesthesia, and intravenous regional anesthesia (Bier block).
    *   Also utilized intravenously as a Class IB antiarrhythmic agent for [[Ventricular Arrythmias#Ventricular Arrhythmias|ventricular arrhythmias]].
*   **Adverse Effects:**
    *   **CNS Toxicity:** Early signs include drowsiness, [[tinnitus]], dysphoria, and altered taste. Higher doses can lead to muscle twitching, convulsions, [[coma]], and respiratory arrest.
    *   **Cardiovascular Toxicity:** Hypotension and [[bradycardia]] (usually seen at high systemic concentrations).
    *   **Specific Syndrome:** Associated with transient neurological symptoms (TNS) when used for spinal anesthesia, particularly in a 5% hyperbaric solution.

#### 2. Prilocaine
Prilocaine has a pharmacological profile very similar to Lidocaine but with distinct differences in its distribution, metabolism, and side effect profile.

*   **Chemistry:** Amide local anesthetic.
*   **Onset:** Intermediate.
*   **Duration:** Intermediate.
*   **Metabolism:** Rapidly cleared; metabolized to o-toluidine.
*   **Clinical Uses:**
    *   Drug of choice for intravenous regional anesthesia (Bier block) due to its larger volume of distribution, faster clearance, and lower risk of CNS toxicity compared to Lidocaine.
    *   Often combined with Lidocaine (2.5% Prilocaine + 2.5% Lidocaine) to form EMLA (eutectic mixture of local anesthetics) for topical application on intact skin.
    *   Widely used in dental anesthesia.
*   **Adverse Effects:**
    *   Produces little to no vasodilation, so it can be used effectively without a vasoconstrictor like epinephrine.
    *   **Unique Toxicity:** The metabolite o-toluidine can cause [[methemoglobinemia]] at doses exceeding 8 mg/kg. This condition causes [[Cyanosis in newborn|cyanosis]] unresponsive to oxygen and is treated with intravenous methylene blue (1-2 mg/kg).

#### 3. Mepivacaine
Mepivacaine is another intermediate-acting amide that shares structural and clinical similarities with Lidocaine.

*   **Chemistry:** Amide local anesthetic.
*   **Onset:** Intermediate.
*   **Duration:** Intermediate (45 to 90 minutes plain).
*   **Clinical Uses:** 
    *   Used for infiltration anesthesia, nerve block, and epidural anesthesia.
    *   **Note:** It does *not* possess efficacy as a surface anesthetic (ineffective topically).
*   **Adverse Effects:**
    *   Similar to Lidocaine, but has a slightly higher therapeutic index in adults.
    *   Not recommended for obstetric anesthesia due to the risk of [[Influence of pH on Drugs#Ion Trapping|ion trapping]] in the [[fetal circulation]], leading to neonatal toxicity.

#### 4. Articaine
While fundamentally an amide, Articaine possesses a unique structural feature that alters its metabolism and shortens its half-life, making it highly valuable in specific settings.

*   **Chemistry:** Amide local anesthetic containing a thiophene ring and an additional ester linkage.
*   **Onset:** Rapid (1 to 6 minutes).
*   **Duration:** Intermediate (approximately 1 hour).
*   **Metabolism:** Broken down quickly by both plasma cholinesterase (due to the ester linkage) and hepatic enzymes.
*   **Clinical Uses:**
    *   Predominantly used for dental anesthesia and periodontal procedures in the United States. Usually formulated with epinephrine.
*   **Adverse Effects:** 
    *   Reduced risk of systemic toxicity due to its rapid dual metabolism, but carries a slightly higher risk of paresthesia following mandibular nerve blocks.

### Comparison of Intermediate Injectable Local Anesthetics

| Drug | Class | Onset | Duration of Action | Unique Clinical Features / Toxicity |
| :--- | :--- | :--- | :--- | :--- |
| **Lidocaine** | Amide | Rapid (2-5 min) | 30-60 min (plain) | Most versatile; used as antiarrhythmic; risk of TNS in spinal use |
| **Prilocaine** | Amide | Intermediate | 30-60 min | Drug of choice for Bier Block; risk of methemoglobinemia |
| **Mepivacaine** | Amide | Intermediate | 45-90 min | Ineffective topically; avoided in obstetrics (neonatal ion trapping) |
| **Articaine** | Amide (with ester link) | Rapid (1-6 min) | ~60 min | Metabolized in both plasma & liver; widely used in dentistry |

### Mnemonics for Retention

**1. Classifying Local Anesthetics (Amides vs. Esters):**
*   *Rule of "i":* All **amIdes** have **two "i"s** in their generic name (e.g., L**i**doca**i**ne, Pr**i**loca**i**ne, Mep**i**vaca**i**ne). 
*   **Esters** have only **one "i"** (e.g., Procaine, Tetracaine).

**2. Prilocaine's Unique Toxicity:**
*   "**P**rilocaine makes you **P**ale and **P**urple" (Due to Methemoglobinemia).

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
