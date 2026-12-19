---
status: pending
tags: []
subject: Pathology
topic: Cell Injury
up: 31
---

# Intracellular Accumulations-Pigments

### Intracellular Accumulations: Pigments

Pigments are colored substances that accumulate in various tissues and organs. They can be broadly classified into two main categories: **exogenous pigments** (coming from outside the body) and **endogenous pigments** (synthesized within the body). 

> [!warning] Diagram Alert
> flowchart showing the classification of intracellular pigments into exogenous and endogenous types with examples

#### 1. Exogenous Pigments
These are external substances that enter the body and accumulate within the cells.

*   **Carbon (Anthracotic Pigment):** This is the most common exogenous pigment. It is inhaled from the atmosphere, particularly in urban environments or coal mines, and is phagocytosed by pulmonary alveolar macrophages (also known as dust cells). Heavy accumulation leads to a black appearance of the lungs and draining lymph nodes, a condition known as anthracosis or coal worker's pneumoconiosis. 
*   **Tattooing:** In this process, pigments are injected into the dermis where they are engulfed by dermal macrophages and reside permanently without inciting a significant inflammatory response.

#### 2. Endogenous Pigments
These are naturally occurring or pathologically produced substances synthesized within the body. 

##### A. Lipofuscin (Lipochrome / Wear and Tear Pigment)
*   **Pathogenesis:** It is an insoluble pigment formed by [[lipid peroxidation]] of polyunsaturated lipids of subcellular membranes. It is considered a marker of free radical injury and aging.
*   **Morphology:** Microscopically, it appears as a finely granular, yellow-brown perinuclear pigment. 
*   **Associated Conditions:** Accumulation in aging or chronically injured cells leads to a condition called brown atrophy, most prominently seen in the liver and [[heart]]. 
*   **Special Stains:** Can be stained with Oil Red O stain and routine H&E stain.

##### B. Melanin
*   **Pathogenesis:** It is an endogenous, non-hemoglobin-derived brown-black pigment. It is normally synthesized by melanocytes and [[dendritic cells]] from the amino acid [[tyrosine]] via the tyrosinase enzyme (demonstrable via the DOPA reaction).
*   **Normal Locations:** It is normally present in the [[epidermis]], [[hair]], choroids, meninges, and [[adrenal medulla]].
*   **Associated Conditions:** 
    *   *Excess:* Seen in [[malignant melanoma]], nevi, and localized pigmentary disorders.
    *   *Deficiency:* Seen in [[albinism]] (an oculocutaneous defect).
*   **Special Stains and Markers:** It stains positively with the Masson-Fontana stain and DOPA reaction. Important [[immunohistochemistry]] (IHC) markers include HMB-45 (most specific), Melan-A, and [[Tumour Markers|S-100]] (most sensitive).

##### C. Hemosiderin
*   **Pathogenesis:** It is a hemoglobin-derived, golden yellow-to-brown granular pigment that represents large aggregates of [[Iron Storage|ferritin]] micelles. It accumulates when there is a local or systemic excess of iron.
*   **Associated Conditions:** 
    *   *Local excess:* Seen in a common bruise (hematoma) or chronic venous congestion (e.g., heart failure cells or siderophages in the lungs, and nutmeg liver).
    *   *Systemic excess:* Seen in iron overload disorders such as hemosiderosis and [[hemochromatosis]].
*   **Special Stains:** Prussian blue stain (also known as Perl's stain) is used to detect the ferric iron, turning the pigment a brilliant blue.

##### D. Bilirubin
*   **Pathogenesis:** A non-iron-containing, green-brown pigment derived from the major breakdown of the porphyrin ring of [[hemoglobin]]. 
*   **Associated Conditions:** Excess bilirubin in the blood and tissues causes [[jaundice]] (icterus). It is elevated in hemolytic anemias, biliary obstruction, and hepatocellular disease.
*   **Special Tests:** Gmelin test and Fouchet test can be used to detect bilirubin in urine.

##### E. Hematin / Malarial Pigment (Hemozoin)
*   **Pathogenesis:** Formed by the breakdown of hemoglobin by *Plasmodium* species in [[malaria]]. 
*   **Morphology:** It is a granular, brown-black, and faintly birefringent pigment. Crucially, it is iron-free.
*   **Associated Conditions:** It accumulates heavily in the [[Kupffer cells]] of the liver and the splenic macrophages, causing the organs to appear slate-gray or black.

##### F. Homogentisic Acid (Ochronosis)
*   **Pathogenesis:** A black pigment that accumulates due to an inborn error of metabolism called [[alkaptonuria]].
*   **Associated Conditions:** Deposits preferentially in cartilage, joint capsules, and ligaments, causing severe arthropathy.

> [!warning] Diagram Alert
> photomicrographs comparing the histologic appearance of hemosiderin (Prussian blue positive) versus lipofuscin (perinuclear yellow-brown) versus melanin (Masson-Fontana positive)

### Summary of Pigments and Special Stains

| Pigment Type | Source/Pathology | Histological Color | Special Stain / Reaction |
| :--- | :--- | :--- | :--- |
| **Melanin** | Melanocytes (Tyrosine derivative) | Brown-black | Masson-Fontana, DOPA reaction |
| **Hemosiderin** | Iron overload / Hemorrhage | Golden yellow-brown | Prussian Blue (Perl's stain) |
| **Lipofuscin** | Free radical injury / Aging | Yellow-brown (perinuclear) | Oil Red O, H&E |
| **Bilirubin** | Hemoglobin breakdown (Jaundice) | Green-brown | Fouchet test, Gmelin test |
| **Carbon** | Exogenous inhalation | Black | Not applicable |
| **Hemozoin** | Malaria (Plasmodium) | Brown-black (iron-free) | Birefringent (polarizing microscopy) |

**Mnemonic to remember Endogenous Pigments:**
**H**arry **L**oves **M**aking **B**reakfast
(* **H**emosiderin, **L**ipofuscin, **M**elanin, **B**ilirubin *)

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
