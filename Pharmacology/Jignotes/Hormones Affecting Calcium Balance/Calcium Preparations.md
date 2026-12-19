---
status: pending
tags: []
subject: Pharmacology
topic: Hormones Affecting Calcium Balance
up: 331
---

# Calcium Preparations

### Overview of Calcium 

[[Calcium]] is the most abundant mineral constituent in the human body after carbon, oxygen, hydrogen, and nitrogen. An adult body contains approximately 1 to 1.5 kg of calcium, with roughly 98% stored within the bones and the remainder distributed throughout the plasma, tissues, and cells. 

> [!warning] Diagram Alert
> Flowchart illustrating the physiological distribution of calcium in the human body, detailing the exchange pathways between the bone reservoir, extracellular fluid, and intracellular compartments.

### Physiological Roles of Calcium

Calcium is biologically vital and serves numerous distinct functions across various organ systems. 

*   **Nerve and Muscle Function:** It controls the excitability of nerves and muscles and precisely regulates cell membrane permeability.
*   **Coupling Mechanisms:** Calcium ions (Ca2+) are absolute prerequisites for [[excitation-contraction coupling]] across all types of muscle fibers and excitation-secretion coupling in [[Cholinergic Drugs\|exocrine glands]] and [[Blood\|endocrine glands]].
*   **Neurotransmission:** Ca2+ facilitates the release of neurotransmitters from the presynaptic nerve endings into the [[synaptic cleft]].
*   **Signaling:** It operates as a critical intracellular messenger for various Functional Organization Of The Human Body And Control Of Internal Environment, autacoids, and transmitters.
*   **Cardiac Function:** It modulates impulse generation in the [[heart]], determining the level of automaticity and the speed of atrioventricular conduction (AV conduction). 
*   **Hemostasis:** It is an essential cofactor (Factor IV) in the coagulation of blood.
*   **Structural Integrity:** It maintains the structural framework and mineralization of bone and teeth, while also regulating cell adhesion and the integrity of [[Cell Membrane|cell membranes]].

**Mnemonic to remember the physiological roles of Calcium:**
**C** - Coagulation of blood
**A** - Automaticity and AV conduction in the heart
**L** - Linking excitation to contraction and secretion
**C** - Cell membrane integrity
**I** - Intracellular messenger
**U** - Underpinning structure (bones and teeth)
**M** - Muscle excitability and neurotransmitter release

### Hormonal Regulation of Calcium Balance

The plasma calcium level is strictly and precisely regulated to maintain metabolic homeostasis. Three primary hormones are almost exclusively devoted to regulating its [[Phosphorus#Intestinal Absorption|intestinal absorption]], exchange with bone, and [[Excretion of Drugs#Renal Excretion|renal excretion]]:

1.  **Parathormone (PTH):** Secreted in response to [[hypocalcemia]], it increases plasma Ca2+ by enhancing [[bone resorption]] (acting primarily on the osteoblast to induce RANKL), increasing renal calcium reabsorption, inhibiting [[Phosphate handling by renal tubules#Tubular Reabsorption of Phosphate|tubular reabsorption of phosphate]], and stimulating the renal synthesis of active [[Vitamin D]].
2.  **[[1,25-Dihydroxycholecalciferol|Calcitriol]] (1,25-dihydroxyvitamin D3):** The active form of Vitamin D interacts with Vitamin D receptors (VDR) in the intestine to markedly increase the efficiency of intestinal calcium absorption. 
3.  **[[Calcitonin]]:** Acts to lower elevated plasma calcium levels predominantly by inhibiting osteoclast-mediated bone resorption.

> [!warning] Diagram Alert
> Diagram showing the feedback loop mechanism of plasma calcium regulation involving the parathyroid gland (PTH release), thyroid C-cells (Calcitonin release), and kidneys (Calcitriol synthesis) acting on target organs like the gut, bones, and kidneys.

### Calcium Preparations and Therapeutic Uses

Exogenous calcium preparations are utilized in various clinical scenarios to treat acute conditions or prevent chronic demineralization.

#### Intravenous Calcium Preparations
*   **Calcium Gluconate:** 
    *   **[[Hyperkalemia]]:** Administered intravenously as an emergency treatment to stabilize the myocardium and prevent fatal arrhythmias in patients with severe hyperkalemia.
    *   **Tetany:** Given intravenously to rapidly reverse [[hypocalcemic tetany]].
*   **Calcium Hydroxide (Limewater):** Used as a 0.15% solution for [[gastric lavage]] to precipitate ingested [[fluoride]] in cases of acute fluoride poisoning.

#### Oral Calcium Salts
*   **Prophylaxis and Supplementation:** Used to correct generalized calcium deficiencies and must be administered prior to initiating bone-modifying agents like [[denosumab]] to prevent severe hypocalcemia and reduce the risk of osteonecrosis of the jaw. 

### Adverse Effects and Pharmacological Interactions

| **Factor / Drug** | **Effect on Calcium / Interaction** |
| :--- | :--- |
| **Oral Calcium Salts** | Frequently cause gastrointestinal disturbance such as [[constipation]] and abdominal discomfort. |
| **Cardiac Glycosides (e.g., [[Digoxin]])** | Extreme caution is required when administering intravenous calcium to patients on cardiac glycosides. The toxicity of digoxin is highly influenced by extracellular calcium ion concentration, and sudden increases can precipitate severe [[cardiac arrhythmias]]. |
| **[[Loop Diuretics]] (e.g., [[Furosemide]])** | Promote marked calcium excretion in the kidneys, leading to hypocalcemia. |
| **[[Thiazide Diuretics]] (e.g., [[Hydrochlorothiazide]])** | Decrease urinary calcium excretion, leading to relative [[hypercalcemia]]. This property is therapeutically exploited to treat patients with recurrent renal calcium stones. |
| **Vitamin D Analogues (e.g., Calcitriol, Alfacalcidol)** | Co-administration requires careful monitoring as it increases the risk of symptomatic hypercalcemia; therapy must be promptly stopped if plasma calcium rises abnormally. |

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
