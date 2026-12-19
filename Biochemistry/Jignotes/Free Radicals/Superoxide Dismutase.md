---
status: pending
tags: []
subject: Biochemistry
topic: Free Radicals
up: 650
---

# Superoxide Dismutase

### Overview of Superoxide Dismutase (SOD)

Superoxide Dismutase (SOD) is a critical metalloenzyme and non-heme protein that serves as a primary free radical scavenger in the body's antioxidant defense mechanism. It acts as the first line of defense to protect cells from the highly injurious effects of the superoxide anion ($O_2^{-\bullet}$). SOD is unique among enzymes because it is the only enzyme that takes a free radical directly as its specific substrate.

### Mechanism of Action

SOD functions as a chain-breaking antioxidant that halts the propagation of free radical damage. It catalyzes the dismutation (simultaneous oxidation and reduction) of toxic superoxide radicals into [[Hydrogen Peroxide as Disinfectant|hydrogen peroxide]] ($H_2O_2$) and molecular oxygen ($O_2$).

**Chemical Reaction:**
$O_2^{-\bullet} + O_2^{-\bullet} + 2H^+ \rightarrow H_2O_2 + O_2$

*Note:* The resulting hydrogen peroxide is still a [[reactive oxygen species]] (ROS) and must be subsequently detoxified into water and oxygen by other enzymes, such as [[catalase]] or glutathione peroxidase. 

> [!warning] Diagram Alert
> Flowchart showing the generation of superoxide radical, its conversion to hydrogen peroxide by Superoxide Dismutase, and the subsequent breakdown of hydrogen peroxide by Catalase and Glutathione Peroxidase

### Isoenzymes of Superoxide Dismutase

SOD exists in different isoenzyme forms based on its intracellular location and the specific trace elements (metals) it requires as [[prosthetic groups]] for its catalytic activity.

| Feature | Cytosolic SOD (SOD-1) | Mitochondrial SOD (SOD-2) |
| :--- | :--- | :--- |
| **Location** | [[Cytosol]] of mammalian liver, nerves, and [[Red Cells\|erythrocytes]] | [[Mitochondria]] |
| **Metal Cofactors** | [[Copper]] (Cu) and [[Zinc]] (Zn) | [[Manganese]] (Mn) |
| **Enzyme Structure** | Colorless dimeric enzyme | Distinct structural protein containing a Mn core |
| **Molecular Weight** | Approximately 32,000 Daltons | - |

> **Mnemonic for SOD Cofactors:**
> * **M**itochondrial SOD uses **M**anganese (**M&M**).
> * **C**ytosolic SOD uses **C**opper & **Z**inc (**C**u-**Z**n).

### Role in the Respiratory Burst (Phagocytosis)

During [[Phagocytosis|phagocytosis]], activated [[macrophages]] and [[Leukocyte Classification#Neutrophils|neutrophils]] intentionally generate large amounts of superoxide anions via the membrane-bound enzyme NADPH oxidase to destroy invading microorganisms. This sudden consumption of oxygen is known as the respiratory burst. 

1. NADPH oxidase converts molecular oxygen into the superoxide radical.
2. Superoxide Dismutase rapidly converts this superoxide into hydrogen peroxide ($H_2O_2$).
3. Finally, the lysosomal enzyme myeloperoxidase combines $H_2O_2$ with chloride ions to form hypochlorous acid (HOCl), which acts as a potent bactericidal agent to kill the engulfed bacteria.

### Clinical Significance & Pathology

* **[[Amyotrophic Lateral Sclerosis]] (ALS):** A specific genetic defect in the SOD gene (specifically SOD-1) leads to the accumulation of toxic free radicals, causing progressive damage to motor neurons. This condition is clinically known as Amyotrophic Lateral Sclerosis or Lou Gehrig’s disease.
* **Reperfusion Injury:** Following myocardial ischemia, the restoration of blood flow introduces an abundance of oxygen that interacts with accumulated metabolites, producing massive amounts of superoxide. A relative depletion of scavenging enzymes like SOD during the ischemic period leaves the tissues vulnerable, aggravating myocardial injury. 
* **General [[Oxidative Stress]]:** Failure of SOD to adequately clear superoxide radicals contributes to [[lipid peroxidation]] of cell membranes, DNA damage, and protein fragmentation, promoting the pathogenesis of aging, [[atherosclerosis]], and various inflammatory diseases like[[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]].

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
