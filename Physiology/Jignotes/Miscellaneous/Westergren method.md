---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1543
---

# Westergren method

### Mechanism of ESR (ESR)

*   Normally, red blood cells repel each other due to their surface negative charge (zeta potential).
*   In the presence of [[inflammation]] or disease, the body produces abnormal proteins or inflammatory proteins (such as [[fibrinogen]] and globulins).
*   These proteins neutralize the negative charge on the red blood cells, which facilitates rouleaux formation (the stacking of red cells together like a roll of coins).
*   Because the stacked cells are denser and heavier, they settle faster, leading to an increased erythrocyte sedimentation rate.

### Clinical Significance of ESR

*   ESR is a highly sensitive but non-specific disease marker that reflects the intensity of the disease.
*   It is used to detect hidden inflammatory conditions, monitor the progression of known diseases, and evaluate the response to therapy.

### The Westergren Method

*(Note: The specific procedural steps, equipment details, normal values, and specific factors altering ESR detailed below are derived from external medical literature to provide a complete exam-ready answer, as they are beyond the scope of the provided texts.)*

> [!warning] Diagram Alert
> Illustration showing the setup of a Westergren tube filled with blood, vertically mounted in a Westergren stand, highlighting the clear plasma column at the top and the packed red blood cells at the bottom after 1 hour of settling.

#### Equipment Required
*   **Westergren tube**: A thick-walled glass or plastic tube, 300 mm long, open at both ends, with an internal diameter of 2.5 mm. It is graduated from 0 at the top to 200 mm at the bottom.
*   **Westergren stand**: A leveling rack designed to hold the tubes perfectly vertical. 
*   **Anticoagulant**: 3.8% [[Sodium citrate]].

#### Procedure Steps
1.  **Collection**: Draw venous blood and mix it precisely in a ratio of 4 parts blood to 1 part 3.8% sodium citrate (e.g., 1.6 mL blood mixed with 0.4 mL citrate).
2.  **Filling**: Draw the well-mixed, anticoagulated blood into the Westergren tube exactly to the 0 mm mark.
3.  **Incubation**: Place the tube completely vertically in the Westergren stand. Ensure there are no air bubbles and leave it completely undisturbed at room temperature, away from direct sunlight or vibrations.
4.  **Reading**: Exactly at the end of one hour, measure the distance from the 0 mark to the top of the column of settling red blood cells (the clear [[Blood|blood plasma]] layer).
5.  **Reporting**: The result is expressed as millimeters per first hour (mm/hr).

### Normal Values

| Demographic Group | Normal Range (mm/hr) |
| :--- | :--- |
| Adult Males (< 50 years) | 0 - 15 |
| Adult Males (> 50 years) | 0 - 20 |
| Adult Females (< 50 years) | 0 - 20 |
| Adult Females (> 50 years) | 0 - 30 |
| Children | 0 - 10 |

### Factors Affecting ESR

#### Physiological Variations
*   **Age**: ESR slightly increases with advancing age.
*   **Sex**: Females generally have a slightly higher ESR than males due to naturally lower hematocrit levels and subtle differences in [[plasma proteins]].
*   **Pregnancy**: ESR increases significantly starting around the 3rd month and normalizes a few weeks post-partum, due to physiological increases in fibrinogen.

#### Pathological Variations

**Conditions Increasing ESR:**
*   Acute infections and chronic infections (e.g., [[tuberculosis]]).
*   [[Autoimmune diseases]] (e.g., [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]], [[systemic lupus erythematosus]]).
*   [[Tissue necrosis]] (e.g., [[Myocardial Infarction)|myocardial infarction]]).
*   [[Xeroderma Pigmentosum#Malignancies|Malignancies]] (especially [[multiple myeloma]] which causes massive spikes in abnormal proteins).
*   [[Definition and Classification of Anemia|Anemia]] (fewer red cells mean less interference with settling, accelerating the drop).

**Conditions Decreasing ESR:**
*   [[Polycythemia vera]] (an increased hematocrit significantly increases blood viscosity and crowds cells, preventing rapid settling).
*   [[Sickle cell anemia]] and [[hereditary spherocytosis]] (abnormal red cell shapes mechanically prevent proper rouleaux formation).
*   Congestive heart failure.
*   Extreme [[leukocytosis]].

### Mnemonic for High ESR Causes

**MICE**
*   **M**ultiple myeloma / Malignancy
*   **I**nflammation / Infections
*   **C**ollagen vascular diseases (Autoimmune)
*   **E**rythrocyte deficiency (Severe Anemia)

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
