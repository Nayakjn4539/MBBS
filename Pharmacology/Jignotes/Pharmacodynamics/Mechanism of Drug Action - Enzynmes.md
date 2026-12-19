---
status: pending
tags: []
subject: Pharmacology
topic: Pharmacodynamics
up: 29
---

# Mechanism of Drug Action - Enzynmes

### Mechanism of Drug Action: Enzymes

[[Enzyme|Enzymes]] serve as one of the most critical targets for drug action in Pharmacodynamics. Almost all biological reactions are carried out under catalytic influence of enzymes. Drugs can modulate [[Enzyme regulation\|enzyme activity]] to alter the rate of physiological functions, leading to therapeutic effects. Because drugs cannot impart completely new functions to a cell, they primarily act by inhibiting, or rarely activating, these existing biochemical pathways.

#### 1. Modes of Enzyme-Mediated Drug Action
Drugs can interact with enzymes in several distinct ways. The most clinically significant interaction is [[Mechanism of Drug Action - Enzynmes|enzyme inhibition]], but drugs may also act as false substrates or enzyme inducers.

*   **Enzyme Inhibition:** The drug decreases the catalytic activity of the enzyme. This can be non-selective (e.g., heavy metals denaturing proteins) or selective (targeting specific metabolic pathways).
*   **False Substrate:** The drug mimics the natural substrate and undergoes chemical transformation by the enzyme to form an abnormal metabolite (a dysfunctional product) that disrupts normal cellular function.
*   **Enzyme Induction:** A drug increases the synthesis of enzyme protein, thereby increasing the overall metabolic capacity (e.g., microsomal enzymes induced by [[Phenobarbitone]]). This does not alter the intrinsic properties of the enzyme itself.
*   **Enzyme Reactivation:** A drug restores the function of an inactivated enzyme (e.g., Pralidoxime restoring Acetylcholinesterase following [[organophosphate poisoning]]).

---

#### 2. Types of Selective Enzyme Inhibition
Selective enzyme inhibition is a high-yield exam topic and is subdivided based on [[Michaelis-Menten theory|enzyme kinetics]] and binding sites.

##### A. Competitive Inhibition (Equilibrium Type)
In [[competitive inhibition]], the drug is structurally similar to the endogenous substrate. It competes directly for the catalytic binding site (or [[active site]]) of the enzyme.
*   **Binding:** Reversible.
*   **Effect of Substrate:** The block can be overcome by increasing the concentration of the natural substrate (surmountable inhibition). 
*   **Enzyme Kinetics:** 
    *   **Km (Michaelis constant):** Increases (affinity appears decreased because more substrate is needed to achieve half-maximal velocity).
    *   **Vmax (Maximum velocity):** Remains unchanged (if enough substrate is added, maximum velocity can still be reached).
*   **Examples:** 
    *   Neostigmine competing with [[Acetylcholine]] for Acetylcholinesterase.
    *   Allopurinol competing with Hypoxanthine for Xanthine oxidase.

##### B. Non-Competitive Inhibition
In [[non-competitive inhibition]], the drug binds to an allosteric site (a site other than the active site) or forms strong covalent bonds with the enzyme, changing its structural conformation.
*   **Binding:** Usually irreversible or slowly reversible.
*   **Effect of Substrate:** Cannot be overcome by adding more of the normal substrate (insurmountable inhibition).
*   **Enzyme Kinetics:**
    *   **Vmax:** Decreases (the total number of functional enzyme molecules is effectively reduced).
    *   **Km:** Remains the same (the affinity of the remaining functional enzymes for the substrate is unaltered).
*   **Examples:**
    *   [[Aspirin#Aspirin|Aspirin]] covalently and irreversibly inhibiting Cyclooxygenase ([[Cyclooxygenase Inhibitors|COX]]).
    *   [[Omeprazole]] irreversibly inhibiting the H+/K+ ATPase pump ([[Proton Pump Inhibitors|Proton pump]]).

> [!warning] Diagram Alert
> flowchart showing competitive vs non-competitive enzyme inhibition mechanisms and their comparative effects on the Michaelis-Menten kinetic graph specifically Km and Vmax

---

#### 3. High-Yield Clinical Examples of Drugs Acting on Enzymes

| Drug | Target Enzyme | Clinical Application |
| :--- | :--- | :--- |
| **Allopurinol** | Xanthine oxidase | [[Gout and Hyperuricemia\|Gout]] (decreases [[Uric Acid Synthesis Inhibitors\|uric acid]] synthesis) |
| **[[Acetazolamide]]** | Carbonic anhydrase | [[Glaucoma]], [[Acute mountain sickness]] |
| **[[Enalapril]]** / **[[Captopril]]** | Angiotensin-converting enzyme (ACE) | [[Cardiovascular Diseases\|Hypertension]], [[Heart failure]] |
| **Aspirin** / **NSAIDs** | Cyclooxygenase (COX) | [[Inflammation]], Pain, [[Fever]] |
| **[[Methotrexate]]** | Dihydrofolate reductase (DHFR) |[[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]], Cancer chemotherapy |
| **[[HMG-CoA Reductase Inhibitors\|Statins]]** (e.g., [[Atorvastatin]]) | [[HMG-CoA reductase]] | [[Hyperlipidemia]] (decreases [[cholesterol]] synthesis) |
| **Sildenafil** | Phosphodiesterase-5 (PDE-5) | [[Erectile dysfunction]], [[Pulmonary hypertension]] |
| **Selegiline** | Monoamine oxidase (MAO-B) | [[Parkinson's disease]] |
| **Methyldopa** | Dopa decarboxylase (acts as false substrate) | [[Hypertension in pregnancy]] (forms alpha-methylnorepinephrine) |

---

#### 4. Easy to Remember Mnemonic

To remember the major Enzyme Inhibitors and their corresponding targets, remember the phrase: **"A S C A M"** (Always Study Chemistry And Medicine)

*   **A** - **Allopurinol** inhibits Xanthine oxidase
*   **S** - **Statins** inhibit HMG-CoA reductase
*   **C** - **Captopril** inhibits Angiotensin-converting enzyme
*   **A** - **Aspirin** inhibits Cyclooxygenase
*   **M** - **Methotrexate** inhibits Dihydrofolate reductase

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
