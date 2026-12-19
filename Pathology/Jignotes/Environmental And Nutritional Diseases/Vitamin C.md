---
status: pending
tags: []
subject: Pathology
topic: Environmental And Nutritional Diseases
up: 332
---

# Vitamin C

### Vitamin C ([[Vitamin C|Ascorbic Acid]])

Vitamin C is an essential water-soluble vitamin that humans cannot synthesize endogenously, making them entirely dependent on dietary intake. It is found abundantly in milk, fish, liver, fresh fruits, and vegetables. 

#### Physiological Functions of Vitamin C
Vitamin C plays several critical roles in cellular metabolism and tissue homeostasis:
*   **Collagen synthesis**: It accelerates hydroxylation and amidation reactions. Specifically, it activates prolyl hydroxylase and lysyl hydroxylase, enzymes required for the hydroxylation of procollagen.
*   **Iron absorption**: It promotes the absorption of nonheme [[iron]] from the gastrointestinal tract.
*   **Neurotransmitter synthesis**: It acts as a cofactor in the hydroxylation of [[Dopamine Precursor - Levodopa|dopamine]] to form [[norepinephrine]].
*   **Antioxidant function**: It acts as a scavenger of free radicals, protecting cells from oxidative damage.
*   **Immune modulation**: It modulates the immune response and stimulates host resistance to infections, a property that has been investigated in the management of sepsis.

### Vitamin C Deficiency ([[Scurvy]])

Severe deficiency of Vitamin C leads to a clinical syndrome known as Scurvy. 

**Etiology and Risk Factors**
Because of its abundance in most foods, primary dietary deficiency is rare. When it does occur, it is usually a secondary deficiency seen in specific vulnerable populations:
*   Older persons living alone with poor dietary habits.
*   Individuals with chronic alcoholism.
*   Infants fed exclusively on artificial diets deficient in Vitamin C.

#### Pathogenesis
The fundamental defect in Vitamin C deficiency is the impaired synthesis of normal [[Alveolar-Capillary Membrane|collagen]]. Poorly cross-linked collagen leads to a lack of tensile strength in connective tissues, weak blood vessel walls, and defective osteoid matrix formation by [[osteoblasts]]. 

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of hemorrhages in Vitamin C deficiency, starting from defective collagen synthesis to weakened vascular walls, leading to purpura, ecchymoses, and joint hemorrhages

#### Clinical and Pathological Manifestations
The manifestations of Scurvy are widespread and primarily reflect the breakdown of connective tissue and vascular fragility.

1.  **Hemorrhagic Diathesis**:
    *   Marked tendency to bleed due to poor vascular support.
    *   Manifests in the skin as petechiae, [[Hemorrhagic Disorders|ecchymoses]], and a highly characteristic perifollicular hyperkeratotic papular rash with hemorrhages.
    *   Bleeding can occur in deeper spaces, leading to subperiosteal hemorrhages and bleeding into joint spaces.
    *   Rarely, patients can suffer from life-threatening subarachnoid hemorrhages and intracerebral hemorrhages.
2.  **Skeletal Changes (Primarily in Children)**:
    *   Occurs mostly in growing children due to deranged formation of osteoid matrix.
    *   The cartilaginous matrix is normal, but there is inadequate or defective osteoid formation. *Note: This differentiates it from [[Rickets]], where the primary defect is in mineralization or calcification.*
    *   Results in weak scorbutic bone, bowing of the legs, and an abnormal depression of the sternum with outward projection of the rib ends.
3.  **Oral and Gingival Lesions**:
    *   Patients develop inflamed, swollen, and bleeding gums.
    *   There is an increased incidence of periodontal infections and poor dental support.
4.  **Other Features**:
    *   **Delayed [[Wound Healing and Tissue repair\|wound healing]]**: Due to the inability of [[Scleroderma|fibroblasts]] to produce mature collagen.
    *   **[[Definition and Classification of Anemia|Anemia]]**: Caused jointly by chronic blood loss from hemorrhages and secondary impairment in iron absorption.
    *   Fatigue and joint effusion.

> [!warning] Diagram Alert
> Flowchart showing the pathogenesis of skeletal changes in Vitamin C deficiency: Normal cartilaginous matrix -> Inadequate osteoid formation -> Cartilaginous overgrowth -> Weak scorbutic bone and skeletal deformities

### Summary of Vitamin C 

| Function of Vitamin C | Pathologic Consequence of Deficiency |
| :--- | :--- |
| Promotes collagen synthesis | Delayed wound healing, weak [[blood vessels]], bleeding gums |
| Supports vascular integrity | Petechiae, ecchymoses, perifollicular hemorrhages, subperiosteal hemorrhages |
| Promotes osteoid formation | Weak scorbutic bone, bow legs, rib deformities (in children) |
| Facilitates iron absorption | Microcytic anemia |

> **Mnemonic for Scurvy: SCURVY**
> **S**wollen, bleeding gums
> **C**ollagen synthesis defect
> **U**nder-formed osteoid (bone defects)
> **R**ed spots (petechiae and perifollicular hemorrhages)
> **V**ascular fragility
> **Y**ields anemia and delayed wound healing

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
