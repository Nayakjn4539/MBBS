---
status: pending
tags: []
subject: Biochemistry
topic: Heme And Hemoglobin Metabolism
up: 559
---

# Porphyria Cutanea Tarda

### Porphyria Cutanea Tarda (PCT)

Porphyria cutanea tarda (PCT) is the most common form of [[porphyria]], classified as a chronic hepatic porphyria. It arises from a defect in the heme synthesis pathway, leading to the accumulation of specific porphyrin intermediates that cause severe cutaneous photosensitivity and progressive liver damage. 

#### Enzyme Defect and Etiology
*   **Defective Enzyme:** Uroporphyrinogen decarboxylase (UROD).
*   **Accumulated Substrates:** Uroporphyrinogen I and III, which auto-oxidize into Uroporphyrin (predominantly excreted in the urine as zinc complexes).
*   **Inheritance vs. Sporadic:** 
    *   **Familial PCT:** Inherited as an autosomal dominant trait.
    *   **Sporadic PCT:** Accounts for about 80% of cases and is attributed to acquired UROD inhibitors.
*   **Aggravating/Precipitating Factors:** Clinical expression of the enzyme deficiency is heavily influenced by hepatic injury and environmental factors. Major triggers include:
    *   Iron overload (frequently associated with [[hemochromatosis]]).
    *   Excess alcohol consumption.
    *   Viral infections: [[Hepatitis C|Hepatitis C virus]] (HCV) and [[HIV  AIDS|HIV]].
    *   Estrogen therapy.
    *   Exposure to sunlight.

> [!warning] Diagram Alert
> flowchart showing the heme synthesis pathway highlighting the block at uroporphyrinogen decarboxylase leading to uroporphyrin accumulation

#### Pathophysiology
1.  **Enzyme Blockade:** A partial deficiency (often around 50%) of uroporphyrinogen decarboxylase halts the proper conversion of uroporphyrinogens to coproporphyrinogens.
2.  **Photosensitization:** The accumulating colorless uroporphyrinogens travel to the skin, where exposure to sunlight (visible light around 400-nm wavelength) oxidizes them into colored [[porphyrins]].
3.  **Tissue Damage:** These porphyrins act as photosensitizing molecules. Upon light excitation, they react with molecular oxygen to form [[reactive oxygen species]] (superoxide radicals). These radicals injure [[lysosomes]] and other subcellular organelles, releasing proteolytic enzymes that cause blistering and scarring of the skin.

#### Clinical Features
PCT typically presents in adulthood (fourth or fifth decade of life). Unlike [[acute intermittent porphyria]], patients with PCT do **not** generally suffer from acute acute neurovisceral attacks (no abdominal pain or neuropsychiatric symptoms).
*   **Dermatological Manifestations:** 
    *   Severe cutaneous photosensitivity.
    *   Vesicles and blistering skin lesions (bullae) that erupt on sun-exposed areas, classically the dorsum of the hands, forearms, and face. 
    *   Hypertrichosis (excess hair growth) and hyperpigmentation.
*   **Hepatic Manifestations:**
    *   Susceptibility to developing [[chronic liver disease]] and cirrhosis.
    *   Increased risk for developing [[hepatocellular carcinoma]].
*   **Urine Changes:** 
    *   Urine appears red to brown in natural light and glows pink to red under fluorescent light.

#### Laboratory Diagnosis
| Parameter | Findings in Porphyria Cutanea Tarda |
| :--- | :--- |
| **Urine Porphyrins** | Markedly elevated Uroporphyrin (Type I and III). |
| **Urine Precursors** | Delta-aminolevulinic acid (ALA) and [[Porphobilinogen]] (PBG) are typically normal or only slightly elevated. |
| **Serum Iron** | Frequent rise in serum iron / [[Iron Storage\|ferritin]] due to associated hepatic iron overload. |
| **Wood's Lamp Test** | Red/pink fluorescence of the urine due to high porphyrin content. |
| **Liver Biopsy** | Liver tissue exhibits strong fluorescence due to high concentrations of accumulated porphyrins. |

#### Treatment & Management
PCT is one of the most readily treated forms of porphyria.
1.  **Phlebotomy:** Repeated blood draws (venesection) to reduce hepatic iron stores, thereby relieving the inhibition on the remaining UROD enzyme.
2.  **Pharmacotherapy:** Low-dose regimens of [[Chloroquine]] or Hydroxychloroquine help form water-soluble complexes with porphyrins, promoting their excretion.
3.  **Trigger Avoidance:** Strict avoidance of alcohol, iron supplements, and estrogen. 
4.  **Sun Protection:** Protective clothing, broad-spectrum sunscreens, and systemic administration of Beta-carotene (a free-radical scavenger) to minimize photosensitivity.
5.  **Special Cases:** In patients with concurrent end-stage renal disease, administration of [[Erythropoietin]] is recommended.

#### Mnemonic for Porphyria Cutanea Tarda
**"UROD"** makes you see **R-E-D**!
*   **U** - Uroporphyrinogen decarboxylase defect & **U**roporphyrin in **U**rine
*   **R** - **R**ed/Brown urine & **R**adical (ROS) damage to skin
*   **E** - [[Estrogen]] & **E**thanol trigger it
*   **D** - **D**orsum of hands (blisters)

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
