---
status: pending
tags: []
subject: Physiology
topic: The Cell And Its Functions
up: 26
---

### Locomotion of Cells

The movement of cells within the human body is essential for survival, defense, and normal physiological function. Cellular locomotion is primarily categorized into three major types: **muscle contraction**, **ameboid locomotion**, and **ciliary movement**. 

#### 1. Muscle Contraction
Muscle contraction is the most obvious and abundant type of movement in the body, as muscle tissue constitutes almost 50% of the total body mass.
*   **Mechanism:** Driven by the sliding of [[actin]] and [[myosin]] filaments.
*   **Types of Muscle:** 
    *   [[Physiological Anatomy of Skeletal Muscle|Skeletal muscle]] (voluntary movement)
    *   [[Cardiac muscle]] (heart pumping)
    *   Smooth muscle (involuntary movements of organs like the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] and [[blood vessels]])

#### 2. Ameboid Locomotion
Ameboid locomotion is the movement of an entire cell in relation to its surroundings, resembling the crawling movement of an ameba. 

*   **Mechanism of Action:** 
    *   The cell initiates movement by forming a pseudopodium (a "false foot" or cellular extension) that projects away from the cell body.
    *   The pseudopodium attaches to the surrounding [[Pathogenesis of Atherosclerosis|extracellular matrix]] or tissue.
    *   The remainder of the cell is pulled forward toward the point of attachment.
    *   This continuous cycle is driven by the dynamic assembly and disassembly of contractile proteins, primarily through actin polymerization.
    *   Requires continuous expenditure of [[Adenosine Triphosphate|ATP]] to power the movement.
*   **Trigger:** Ameboid movement is frequently initiated by chemotaxis, where cells move along a chemical concentration gradient toward (or away from) a specific substance (e.g., bacterial toxins or inflammatory mediators).
*   **Key Cells Utilizing Ameboid Movement:**
    *   **White blood cells:** Especially [[Leukocyte Classification#Neutrophils|neutrophils]] and [[macrophages]], which migrate into tissues to engulf and destroy invading bacteria (via [[Phagocytosis|phagocytosis]]).
    *   **Fibroblasts:** Migrate into damaged areas to repair tissues and heal wounds.
    *   **Embryonic cells:** Migrate extensively during the development of the fetus.

> [!warning] Diagram Alert
> mechanism of ameboid locomotion showing pseudopodium extension actin polymerization and cellular attachment

#### 3. Ciliary Movement
Ciliary movement is a rapid, whip-like beating of cilia (hair-like projections) found on the surface of specialized [[Simple diffusion|epithelial cells]].

*   **Structure of a Cilium:**
    *   Composed of a central core of [[microtubules]] arranged in a highly conserved **"9 + 2" pattern** (nine doublets of microtubules arranged in a circle around two central single microtubules).
    *   Contains the motor protein dynein, which has ATPase activity.
    *   Anchored to the cell by a basal body and rootlet complex.
*   **Mechanism of Action:**
    *   The dynein arms crawl along adjacent microtubules, causing them to slide past one another.
    *   Because the microtubules are anchored at the base, the sliding motion causes the entire cilium to bend.
    *   Features a fast, forceful **forward stroke** (power stroke) and a slower **backward stroke** (recovery stroke).
*   **Locations and Functions:**
    *   **Respiratory tract:** Cilia beat continuously to move mucus and trapped particulate matter/pathogens upward toward the pharynx to be swallowed or coughed out (the mucociliary escalator).
    *   **[[Fallopian tubes]] (uterine tubes):** Move the ovum from the ovary toward the uterine cavity.
    *   **Spermatozoa:** While technically a flagellum, the tail of a sperm uses the exact same microtubule-dynein motor mechanism to propel the sperm forward.

> **Mnemonic:** To remember where ciliary movement is crucial, think **Cilia Move R-F-S**:
> **R**espiratory tract
> **F**allopian tubes
> **S**permatozoa

#### Clinical Correlate: Kartagener Syndrome
Also known as primary ciliary dyskinesia or immotile cilia syndrome, this is a genetic disorder caused by the structural absence of dynein arms in the cilia. 
*   **Symptoms:** 
    *   Frequent respiratory infections (due to failed clearance of mucus by the respiratory epithelium).
    *   Male infertility (due to immotile spermatozoa).
    *   Female subfertility or ectopic pregnancies (due to defective ciliary action in the fallopian tubes).

> [!warning] Diagram Alert
> cross section of a normal cilium highlighting the 9 plus 2 microtubule arrangement and dynein arms compared to a defective cilium in kartagener syndrome

#### Comparison of Cellular Locomotion

| Feature | Ameboid Locomotion | Ciliary Movement |
| :--- | :--- | :--- |
| **Primary Motor Proteins** | Actin and myosin | Microtubules and dynein |
| **Type of Movement** | Whole cell crawls through tissues | Whip-like beating moves fluid/objects over the cell surface |
| **Energy Source** | ATP | ATP |
| **Key Examples** | Macrophages, neutrophils, fibroblasts | Respiratory epithelium, fallopian tubes |
| **Pathology Example** | Impaired chemotaxis (e.g., Leukocyte adhesion deficiency) | Kartagener syndrome |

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
