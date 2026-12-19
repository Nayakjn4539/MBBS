---
status: pending
tags: []
subject: Physiology
topic: Functional Organization Of The Human Body And Control Of Internal Environment
up: 2
---

# Extracellular fluid

### Extracellular Fluid (ECF) and the Internal Environment

The extracellular fluid (ECF) makes up the fluid environment outside the cells. It is often referred to as the milieu interieur or internal environment, a concept first introduced by the French physiologist Claude Bernard. The physiological processes acting to maintain constant, stable conditions within this fluid compartment are collectively known as Functional Organization Of The Human Body And Control Of Internal Environment, a term later coined by Walter Cannon.

All cells of the human body live in this "internal sea" of extracellular fluid. Normal cellular function, survival, and proliferation depend entirely on the precise regulation of the ECF's volume, composition, temperature, and osmolality.

> [!warning] Diagram Alert
> Distribution of total body water into intracellular and extracellular compartments

#### Fluid Compartments and Distribution
In an average healthy young adult male, water constitutes approximately 60% of the total body weight. This [[total body water]] is distributed into two main functional compartments:
*   **Intracellular fluid (ICF):** The fluid contained inside the cells, comprising about 40% of the body weight (approx. 28 liters in a 70 kg adult).
*   **Extracellular fluid (ECF):** The fluid outside the cells, comprising about 20% of the body weight (approx. 14 liters).

The extracellular fluid is continuously exchanged and is further subdivided into:
1.  **[[Extracellular fluid|Interstitial fluid]]:** The fluid bathing and directly surrounding the tissue cells, accounting for approximately 15% of body weight (about 11 liters).
2.  **Blood plasma:** The fluid portion of the blood within the vascular system, accounting for approximately 5% of body weight (about 3 liters).
3.  **Transcellular fluid:** A very small, specialized fraction of ECF consisting of [[cerebrospinal fluid]], synovial fluid, intraocular fluid, and fluids in the pleural, pericardial, and peritoneal spaces.

#### Composition of the Extracellular Fluid
The chemical composition of the extracellular fluid roughly resembles that of primordial seawater. It differs drastically from the intracellular fluid due to the selective permeability of the [[cell membrane]] and the presence of active transport mechanisms like the [[sodium-potassium pump]]. 

*Mnemonic:* A cell is like a **"banana in the ocean"** - it is full of **Potassium** ($K^+$) and **Proteins** on the inside, floating in a salty sea of **Sodium** ($Na^+$) and **Chloride** ($Cl^-$) on the outside!

| Component | Extracellular Fluid (ECF) | Intracellular Fluid (ICF) |
| :--- | :--- | :--- |
| **Major Cations** | Highly concentrated in [[Sodium]] ($Na^+$) and [[Calcium]] ($Ca^{2+}$) | Highly concentrated in [[Potassium]] ($K^+$) and [[Magnesium]] ($Mg^{2+}$) |
| **Major Anions** | Chloride ($Cl^-$), [[Bicarbonate Buffer\|Bicarbonate]] ($HCO_3^-$) | Phosphates, intracellular [[Protein\|Proteins]] |
| **Nutrients** | Rich in oxygen, [[glucose]], [[fatty acids]], [[amino acids]] | Maintained at lower free levels (rapidly utilized) |
| **Waste Products** | Accumulates carbon dioxide, urea, [[Uric Acid Synthesis Inhibitors\|uric acid]], [[Routine urine analysis\|creatinine]] | Generated here and expelled to the ECF |

*Note: These steep concentration gradients across the cell membrane are critical for maintaining the [[resting membrane potential]] and for the generation of [[Action Potential|action potentials]] in excitable tissues like nerve and muscle fibers.*

#### Transport and Mixing of Extracellular Fluid
The extracellular fluid is kept perfectly mixed and is transported throughout the body in two continuous stages:
1.  **Vascular Phase:** Movement of blood plasma rapidly through the entire [[Omega-3 Fatty Acid#Cardiovascular System|cardiovascular system]] via the pumping action of the heart.
2.  **Tissue Phase:** Movement of fluid between the blood capillaries and the intercellular spaces.

As blood passes through the capillaries, continuous exchange occurs between the plasma and the interstitial fluid. Because capillary walls are highly permeable to most dissolved molecules (except large plasma proteins), this exchange is driven by rapid diffusion and [[Starling forces]] (hydrostatic and oncotic pressures). This ensures that oxygen and nutrients are delivered directly to the cells while metabolic waste products are quickly cleared.

> [!warning] Diagram Alert
> Flow of fluid between plasma and interstitial space across the capillary bed

#### Organ System Contributions to the Internal Environment
The constancy of the extracellular fluid is maintained by the integrated and highly coordinated actions of various organ systems:
*   **[[Examination of the Newborn#Respiratory System|Respiratory System]]:** Takes up oxygen from the alveoli into the blood and eliminates carbon dioxideâ€”the most abundant metabolic waste productâ€”from the ECF.
*   **[[Right-Sided Heart Failure#Gastrointestinal Tract|Gastrointestinal Tract]]:** Digests and absorbs nutrients (e.g., [[carbohydrates]], fatty acids, amino acids) and water into the ECF to replenish consumed fuel.
*   **Liver and Metabolic Organs:** Converts absorbed nutrients into usable forms, synthesizes [[plasma proteins]], and performs detoxification of ingested drugs, chemicals, and toxins, excreting them into the [[bile]].
*   **Kidneys:** Filter the blood plasma to excrete metabolic waste products (e.g., urea, creatinine, uric acid) while precisely reabsorbing needed substances. The kidneys are the master regulators of ECF volume, osmolality, acid-base balance, and electrolyte composition.
*   **[[Examination of the Newborn#Nervous System|Nervous System]] and Endocrine System:** Act as the master control systems regulating the other organs. The nervous system manages rapid sensory and motor responses, while the endocrine system utilizes Functional Organization Of The Human Body And Control Of Internal Environment (e.g., [[aldosterone]], [[Antidiuretic Hormone\|vasopressin]], [[insulin]]) to regulate cellular metabolism, fluid volume, and electrolyte adjustments.

If one or more of these functional systems lose their ability to contribute to homeostasis, the balance of the extracellular fluid becomes severely deranged. Under these conditions, all cells of the body suffer; extreme dysfunction leads to death, while moderate dysfunction clinically manifests as sickness and disease.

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
