---
status: pending
tags: []
subject: Physiology
topic: Bone Marrow And Hemopoiesis
up: 408
---

# Cellular Architecture of Bone Marrow

Bone marrow is the primary site of hemopoiesis (formation of blood cells) after birth. The architecture is distinctly organized to maintain a life-long production of red blood cells, [[Functions of Blood|white blood cells]], and [[platelets]] from pluripotent stem cells.

#### Types of Bone Marrow
There are three distinct types of bone marrow found in the human body, characterized by their age-dependent activity and cellular composition:

1.  **Red Marrow**: The active, highly cellular marrow responsible for hemopoiesis. It is red in color due to the presence of active hemopoietic tissue and dense vascularity.
2.  **Yellow Marrow**: The inactive marrow containing fewer blood vessels and predominantly composed of adipocytes (fat cells) and fibro-fatty tissue. Under conditions of prolonged demand (e.g., chronic hemolytic anemia), it can revert to active red marrow.
3.  **White Marrow**: Found only in very old individuals, characterized by a gelatinous transformation of fat tissue into a mucoid material.

> [!warning] Diagram Alert
> structural organization of bone marrow depicting different types of cells including blast cells progenitor cells megakaryocytes and fat cells

#### Structural Components of Red Marrow
The cellular architecture of red marrow consists of a dense network of blood vessels and a specialized supportive framework.

*   **Marrow Stroma**: This is the supportive framework of the marrow, consisting primarily of a network of vascular sinuses (or sinusoidal capillaries) that originate at the endosteum from cortical capillaries and terminate in systemic collecting vessels. 
*   **Intersinus Spaces**: The actual process of hemopoiesis takes place in these spaces located between the vascular sinuses.

##### The Trilaminar Sinus Wall
The wall of the marrow sinuses is composed of three distinct layers (trilaminar structure) that separate the hemopoietic compartment from the peripheral circulation:
1.  **Endothelial cells**: These cells line the inner aspect of the sinus and serve as a crucial source of [[Cytokines|cytokines]] that profoundly influence and regulate hemopoiesis.
2.  **Thin basement membrane**: The middle supportive layer.
3.  **Adventitial reticular cells**: These are specialized [[Scleroderma|fibroblasts]] that provide structural support. They have the capability to transform into adipocytes (fat cells) and also serve as a source of cytokines.

> **Mnemonic:** To remember the layers of the trilaminar sinus wall, use **EBA** (like "Every Bone Adapts"):
> **E** - **Endothelial cells**
> **B** - **Basement membrane**
> **A** - **Adventitial reticular cells**

#### Cellular Organization within the Marrow
Different hemopoietic cells are clustered in specific patterns within the bone marrow trabeculae:
*   **Erythroid nests**: Erythrocytic precursors develop in clustered nests specifically dedicated to producing red blood cells.
*   **Bone forming cells**: Present directly between the sinusoidal capillaries.
*   **Precursor Cells**: Blast cells, progenitor cells, and megakaryocytes are distributed throughout the marrow stroma.

#### Cellular Composition and the Myeloid-Erythroid Ratio
The bone marrow contains a wide range of developing cells, including [[Haematopoetic Stem cell transplantation|stem cells]], colony-forming units (CFUs), and maturing elements.
*   **Stem cells**: Constitute only about 0.5% of the total marrow cells.
*   **Myeloid series**: The cell lines responsible for producing leukocytes (white blood cells). They constitute the majority, roughly **70–75%** of the marrow cell mass.
*   **Erythroid series**: The cell lines responsible for producing erythrocytes. They constitute about **25%** of the marrow cell mass.

The proportion of myeloid cells to erythroid cells is a critical diagnostic metric known as the **Myeloid-Erythroid ratio (M/E ratio)**. 
*   **Normal M/E ratio:** **3:1** (In contrast, the leukocyte-to-erythrocyte ratio in the peripheral blood is 1:700).

#### Comparison of Marrow Types

| Feature | Red Marrow | Yellow Marrow |
| :--- | :--- | :--- |
| **Activity** | Red in color, contains active hemopoietic tissue | Yellow in color, hemopoietically inactive |
| **Cellularity** | Highly cellular; contains all types of hemopoietic cells | Very low cellularity; contains mostly adipocytes |
| **Sites (in adults)** | Restricted to axial skeleton (vertebrae, sternum, ribs, skull, pelvic bones, clavicles) and proximal ends of humerus and femur | Found in all other bones, particularly replacing active marrow in the shafts of long bones and extremities |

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
