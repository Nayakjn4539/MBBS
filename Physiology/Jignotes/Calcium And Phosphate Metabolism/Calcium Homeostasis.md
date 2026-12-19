---
status: pending
tags: []
subject: Physiology
topic: Calcium And Phosphate Metabolism
up: 936
---

# Calcium Homeostasis

### Overview of Calcium Distribution & Normal Levels
- The total body [[calcium]] in a young adult is approximately 1100 g.
- **Distribution:**
  - **99%** is stored in the skeleton and teeth as [[hydroxyapatite crystals]].
  - **1%** is found in the [[Chemical acid-base buffer systems|intracellular fluid]] (ICF).
  - **0.1%** is present in the [[extracellular fluid]] (ECF).
- **Normal serum calcium level:** Maintained within a very narrow range of ~10 mg/dL (2.5 mM or 5 mEq/L).

### Forms of Calcium in Plasma
Calcium in the plasma exists in three distinct fractions. Only the free, ionized form is physiologically active.

| Form of Calcium | Percentage | Description |
| :--- | :--- | :--- |
| **Ionized calcium (Free)** | ~50% | The physiologically active form; vital for all cellular and extracellular functions. |
| **Protein-bound calcium** | ~40% | Bound predominantly to [[albumin]]; serves as an inert reserve. |
| **Complexed calcium** | ~10% | Bound to diffusible anions such as [[phosphate]], [[citrate]], and sulfate. |

### Functions of Calcium
- **Structural:** Major component of [[bone formation]] and teeth.
- **Electrical stimulus-response coupling:** Triggers [[Mechanism of Skeletal Muscle Contraction|muscle contraction]] and neurotransmitter release from presynaptic terminals.
- **Enzymatic & Signaling:** Acts as a vital second messenger in intracellular signaling and hormone-response coupling.
- **Other functions:** Essential for blood coagulation (acts as a clotting factor), [[Cell life cycle|cell division]], and growth.

### Calcium Homeostasis: The Organs Involved
Homeostasis of calcium is maintained by the dynamic interplay of three major target organs, which dictate the net influx and efflux of calcium:
1. **[[Right-Sided Heart Failure#Gastrointestinal Tract|Gastrointestinal tract]] (Intestines):** Site of dietary calcium absorption. On an average diet of 1000 mg/day, about 200 mg is net absorbed into the ECF, and 800 mg is excreted in feces.
2. **Bone:** Acts as the major calcium reservoir. Calcium is continuously deposited (via [[osteoblasts]]) and resorbed (via [[osteoclasts]]).
3. **Kidneys:** Filter and reabsorb calcium. They adjust urinary calcium excretion (typically matching the net intestinal absorption of ~200 mg/day) to maintain overall balance.

> [!warning] Diagram Alert
> Flowchart illustrating the exchange of the extracellular calcium pool between the gastrointestinal tract, bone, and kidneys

### Hormonal Regulation of Calcium Homeostasis
The balance of calcium is tightly regulated by three primary hormones:

#### 1. [[Parathyroid Hormone]] (PTH)
- **Source:** Secreted by the [[chief cells]] of the [[parathyroid glands]].
- **Stimulus:** Secreted in response to **[[hypocalcemia]]** (low plasma ionized calcium), which is detected by the calcium-sensing receptor (CaSR) on the parathyroid cells.
- **Functions:** *Acts to increase plasma calcium levels.*
  - **Bone:** Stimulates [[bone resorption]] (activates osteoclasts) to release calcium and phosphate into the bloodstream.
  - **Kidneys:** Increases calcium reabsorption in the distal tubule and thick ascending limb; decreases renal phosphate reabsorption (causing phosphaturia).
  - **Enzymatic Activation:** Stimulates the enzyme 1Î±-hydroxylase in the kidneys to increase the production of [[Vitamins (Fat Soluble - A, D, E, K)|calcitriol]] (active Vitamin D).

#### 2. [[1,25-Dihydroxycholecalciferol]] (Calcitriol / Active Vitamin D)
- **Source:** Synthesized from vitamin D3 via successive hydroxylations in the liver (forming 25-hydroxycholecalciferol) and kidneys (forming the active 1,25-dihydroxycholecalciferol).
- **Functions:** *Acts to increase plasma calcium and phosphate levels.*
  - **Intestine:** Its primary and most powerful action is to increase the absorption of dietary calcium. It does this by upregulating apical calcium channels (TRPV6), intracellular binding proteins (calbindin-D9K), and basolateral efflux pumps (PMCA1b and NCX1).
  - **Bone:** Facilitates the action of PTH to enhance bone resorption.
  - **Kidneys:** Synergizes with PTH to enhance renal reabsorption of calcium and phosphate.

#### 3. [[Calcitonin]]
- **Source:** Secreted by the [[parafollicular cells]] (C-cells) of the [[thyroid gland]].
- **Stimulus:** Secreted in response to **[[hypercalcemia]]** (high plasma calcium).
- **Functions:** *Acts to decrease plasma calcium levels.*
  - Rapidly and directly inhibits osteoclast activity, thereby suppressing bone resorption.
  - *Note:* In adult humans, its day-to-day physiological role is relatively minor compared to PTH and Vitamin D, but it is useful therapeutically in conditions of excessive bone turnover (e.g., [[Paget's Disease of Bone|Paget's disease]] and [[osteoporosis]]).

### Factors Affecting Ionized Calcium Levels
The ratio of active ionized calcium to inactive protein-bound calcium can be significantly altered by changes in blood pH and protein levels:
- **Acid-base balance:**
  - **Acidemia (low pH):** Excess H+ ions compete with calcium for binding sites on albumin. This *increases* the free ionized calcium fraction.
  - **Alkalemia (high pH):** Fewer H+ ions are bound to albumin, freeing up more sites for calcium to bind. This *decreases* the free ionized calcium fraction and can rapidly precipitate [[hypocalcemic tetany]] (e.g., during hyperventilation).
- **Plasma albumin concentration:**
  - **[[Plasma Proteins|Hypoalbuminemia]]:** Decreases the total serum calcium level but usually does not significantly affect the biologically active ionized fraction. 

*Mnemonic to remember the Acid-Base effect on Calcium:*
**"Alkalosis Alights (lowers) Active Calcium"** 

### Applied Physiology: Dysfunctions in Homeostasis

#### Hypocalcemia
- **Definition:** Low ionized plasma calcium.
- **Pathophysiology:** Decreases the threshold potential of excitable cells, shifting it closer to the resting membrane potential. This leads to a marked increase in neuromuscular excitability.
- **Clinical Features:**
  - **Hypocalcemic tetany:** Spontaneous, spastic skeletal muscle contractions.
  - **Chvostek's sign:** Tapping the facial nerve in front of the ear causes facial muscle twitching on that side.
  - **Trousseau's sign (Carpopedal spasm):** Inflation of a blood pressure cuff above systolic pressure causes carpal spasm (flexion of wrist and thumb).
  - **Laryngospasm:** Severe muscle spasms of the larynx that can cause fatal airway obstruction.

#### Hypercalcemia
- **Definition:** High ionized plasma calcium.
- **Pathophysiology:** Depresses neuromuscular excitability and decreases cell membrane permeability to sodium.
- **Clinical Features:** Muscle weakness, depressed deep tendon reflexes, lethargy, constipation, polyuria, and potential [[cardiac arrhythmias]]. Chronic hypercalcemia (especially with hyperphosphatemia) can lead to metastatic calcifications in blood vessels and soft tissues.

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
