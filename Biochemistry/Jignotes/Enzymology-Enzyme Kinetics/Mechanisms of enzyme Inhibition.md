---
status: pending
tags: []
subject: Biochemistry
topic: Enzymology-Enzyme Kinetics
up: 118
---

# Mechanisms of enzyme Inhibition

### Overview of [[Enzymes#Enzyme Inhibition|Enzyme Inhibition]]
Enzyme inhibition refers to the process by which a substance (the inhibitor) binds to an [[Enzyme|enzyme]] and decreases its catalytic activity. Inhibitors can regulate normal physiological pathways or act as [[Hyperlipidemia#Pharmacological Agents|pharmacological agents]] and[[Poison]]]. Inhibitors are broadly classified into reversible inhibitors and irreversible inhibitors based on the nature of their binding to the enzyme.

> [!warning] Diagram Alert
> Flowchart classifying enzyme inhibition into Reversible (Competitive, Non-competitive, Uncompetitive) and Irreversible (Group-specific, Suicide inhibition)

---

### 1. Reversible Inhibition
In reversible inhibition, the inhibitor binds non-covalently to the enzyme, and the inhibition can be completely reversed if the inhibitor is removed. 

#### A. [[Competitive Inhibition]]
*   **Mechanism:** The inhibitor is a structural analogue of the substrate and competes directly for the same [[active site]] on the free enzyme.
*   **Enzyme-Substrate Interaction:** Forms an enzyme-inhibitor complex (EI), preventing the binding of the substrate.
*   **Kinetics:** 
    *   **Vmax (Maximum Velocity):** Remains unchanged. High concentrations of the substrate can outcompete the inhibitor and reach the same maximal velocity.
    *   **[[Michaelis-Menten theory|Km]] (Michaelis-Menten Constant):** Is increased (indicating apparent decreased [[Michaelis-Menten theory\|enzyme affinity]] for the substrate).
*   **Lineweaver-Burk Plot (Double Reciprocal Plot):** The lines representing the uninhibited and inhibited reactions intersect at the y-axis (since 1/Vmax is unchanged). The x-intercept (-1/Km) moves closer to zero.

> **Mnemonic:** **K**ompetitive increases **K**m, while **Vmax** stays to the **Max** (unchanged).

*   **Clinical Examples:**
    *   **[[Methotrexate]]:** Structurally resembles [[Folate|folate]] and competitively inhibits dihydrofolate reductase, used in cancer chemotherapy.
    *   **[[HMG-CoA Reductase Inhibitors\|Statins]] (e.g., [[Lovastatin]]):** Compete with [[HMG-CoA reductase|HMG-CoA]] for HMG-CoA reductase, inhibiting cholesterol biosynthesis.
    *   **[[Effects of Alcohol|Ethanol]]:** Competes with methanol for alcohol dehydrogenase, utilized as an antidote in [[Alcohol - Acute and Chronic\|methanol poisoning]].
    *   **[[Sulfonamides]]:** Compete with para-aminobenzoic acid (PABA) for bacterial folate synthesis.

#### B. [[Non-competitive Inhibition]]
*   **Mechanism:** The inhibitor has no structural resemblance to the substrate and binds to a distinct allosteric site (or other secondary site).
*   **Enzyme-Substrate Interaction:** It can bind to both the free enzyme (forming EI) and the enzyme-substrate complex (forming EIS). Substrate binding is not prevented, but the catalytic function is blocked.
*   **Kinetics:**
    *   **Vmax:** Decreased, because the effective concentration of functional enzyme is reduced. 
    *   **Km:** Remains unchanged, as the affinity of the enzyme for the substrate is unaffected.
*   **Lineweaver-Burk Plot:** The lines intersect at the x-axis (since -1/Km is unchanged). The y-intercept (1/Vmax) moves away from zero.

> **Mnemonic:** **N**on-competitive has **N**o effect on **Km**, but Vmax goes dow**N**.

*   **Clinical Examples:**
    *   **[[Cyanide Poisoning|Cyanide]]:** Inhibits cytochrome C oxidase (Complex IV of the [[electron transport chain]]).
    *   **[[Fluoride]]:** Inhibits enolase in [[glycolysis]] (used in blood collection tubes to prevent glucose consumption by RBCs).
    *   **Iodoacetate:** Inhibits glyceraldehyde-3-phosphate dehydrogenase.

#### C. [[Uncompetitive Inhibition]]
*   **Mechanism:** The inhibitor binds *only* to the enzyme-substrate complex (ES) and not to the free enzyme. 
*   **Kinetics:** Both Vmax and Km are decreased.
*   **Lineweaver-Burk Plot:** Generates parallel lines on the double reciprocal plot, meaning both the x-intercept and y-intercept shift.
*   **Clinical Examples:**
    *   **[[Phenylalanine]]:** Uncompetitively inhibits placental [[alkaline phosphatase]].

> [!warning] Diagram Alert
> Lineweaver-Burk plots side-by-side comparing Competitive (intersect on y-axis), Non-competitive (intersect on x-axis), and Uncompetitive (parallel lines) enzyme inhibitions

---

### 2. Irreversible Inhibition
In irreversible inhibition, the inhibitor binds covalently (or with extremely high affinity) to the enzyme, causing permanent inactivation. The enzyme cannot be restored to its active state without synthesizing new enzyme molecules.

#### A. Group-Specific Inhibitors
These inhibitors react with specific R-groups (side chains) of amino acid residues at the active site.
*   **Heavy metals (e.g., Lead, Mercury):** Bind covalently to sulfhydryl (-SH) groups of various enzymes. [[Dimercaprol]] (British Anti-Lewisite or BAL) is used as an antidote because it contains -SH groups that outcompete the heavy metal ions.
*   **Diisopropyl fluorophosphate (DFP):** A nerve gas that irreversibly binds to the serine residue at the active site of acetylcholine esterase, leading to paralysis.

#### B. [[Suicide Inhibition]] (Mechanism-Based Inactivation)
*   **Mechanism:** The inhibitor is relatively unreactive until it binds to the enzyme's active site acting as a substrate analogue. The enzyme catalyzes the first few steps of the reaction, which transforms the inhibitor into a highly reactive intermediate. This newly formed species then covalently and irreversibly binds to the enzyme, permanently disabling it.
*   **Clinical Examples:**
    *   **Allopurinol:** Treats gout by binding to xanthine oxidase. The enzyme oxidizes it into alloxanthine, which then remains tightly bound, permanently inactivating the enzyme.
    *   **[[Aspirin#Aspirin|Aspirin]]:** Irreversibly acetylates the active site of cyclooxygenase (COX), preventing prostaglandin synthesis.
    *   **Difluoromethylornithine (DFMO):** Acts as a suicide inhibitor of ornithine decarboxylase, used in the treatment of African trypanosomiasis.

---

### 3. [[Allosteric Regulation]] and [[Feedback Inhibition]]

#### Feedback Inhibition (End-Product Inhibition)
*   **Mechanism:** The end product of a metabolic pathway accumulates and acts as an inhibitor of an enzyme that catalyzes an early, rate-limiting step in its own synthesis pathway.
*   **Function:** Prevents the unwanted accumulation of the product and maintains optimal intracellular concentrations. 
*   **Example:** [[Heme]] suppresses the activity of [[ALA synthase]] to regulate its own synthesis.

#### Allosteric Inhibition
*   **Mechanism:** Allosteric inhibitors (negative modulators) bind to a specialized allosteric site (distinct from the active site) and induce unfavorable conformational changes that decrease the affinity of the enzyme for its substrate.
*   **Kinetics:** [[Allosteric enzymes]] typically do not follow classical Michaelis-Menten kinetics. Instead of a hyperbolic curve, they yield a sigmoidal (S-shaped) saturation curve when initial velocity is plotted against substrate concentration.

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
