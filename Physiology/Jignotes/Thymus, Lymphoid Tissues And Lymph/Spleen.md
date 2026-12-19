---
status: pending
tags: []
subject: Physiology
topic: Thymus, Lymphoid Tissues And Lymph
up: 457
---

# Spleen (Structure, Properties, and Functions)

### Overview and Properties
The spleen is the largest lymphoid organ in the human body. It acts primarily as a highly effective blood filter and is a major secondary lymphoid organ. It is heavily involved in clearing out old blood cells, mounting immune responses against blood-borne pathogens, and recycling essential nutrients like iron.

> [!warning] Diagram Alert
> histological structure of the spleen showing the capsule trabeculae red pulp and white pulp

### Structure of the Spleen
The structural architecture of the spleen can be broadly divided into its supporting framework and its functional tissue.

#### 1. Supporting Framework (Capsule and Stroma)
*   **Connective Tissue Capsule:** The organ is completely enveloped by a robust capsule that uniquely contains smooth muscle fibers.
*   **Trabeculae:** These are extensions of the capsule that penetrate inward, dividing the organ into interconnected compartments and providing structural support.
*   **Stroma:** The internal scaffolding consists of a network of reticular fibers and reticular cells, interspersed with numerous venous sinuses.

#### 2. Functional Tissue (Parenchyma)
The functional tissue of the spleen is collectively called the splenic pulp. It is distinctly divided into two zones based on color and function:

| Component | Key Characteristics and Cellular Composition |
| :--- | :--- |
| **White Pulp** | Appears as circular patches scattered throughout the organ. Forms the immune-active zone. |
| | Consists of a lymphoid nodule surrounding a central artery. |
| | Contains a germinal center where [[lymphocytes]] mature. |
| | **Cellular composition:** Mostly populated by [[B cells]]. The area immediately surrounding the artery (periarteriolar region) is heavily populated by [[T cells]]. However, overall, B cells slightly predominate in the spleen. |
| **Red Pulp** | Surrounds the white pulp and fills the remaining space. |
| | Rich in blood, venous sinuses, and [[macrophages]]. Acts as the primary filtration site for senescent (old) blood cells. |

### Physiological Functions
The spleen is a multi-functional organ, bridging both the hematological and immune systems:

1.  **Immune Defense:** 
    *   Acts as a major site for the production and maturation of B cells and T cells.
    *   Germinal centers facilitate lymphocyte development and the production of [[antibodies]].
    *   Resident macrophages actively engage in the [[Phagocytosis|phagocytosis]] of blood-borne pathogens and antigens.
2.  **Destruction of Old Blood Cells:**
    *   Detects and removes old, damaged, or abnormal red blood cells, [[Functions of Blood|white blood cells]], and [[platelets]].
    *   This clearance is carried out by cells of the [[mononuclear phagocyte system]] (MPS) residing in the red pulp.
3.  **Iron Recycling:**
    *   After the destruction of old [[Red Cells|erythrocytes]], macrophages extract and recycle [[iron]] from the degraded [[hemoglobin]].
    *   This iron is routed back to the bone marrow to be reutilized in new hemoglobin synthesis.
4.  **Blood Reservoir:**
    *   The spleen acts as a dynamic reservoir for blood. In mammals, sympathetic contraction of the capsular smooth muscle fibers can squeeze stored blood (especially platelets and red blood cells) into the systemic circulation during periods of severe hemorrhage or acute stress.
5.  **Hemopoiesis (Blood Cell Formation):**
    *   During intrauterine life, the spleen plays a vital role in the **hepatic stage of hemopoiesis**, generating new blood cells.
    *   While this ceases shortly after birth, the spleen retains the capability to resume blood cell production (known as **extramedullary hemopoiesis**) during severe pathological conditions where the bone marrow fails or is hyperstimulated.

### Clinical Physiology
*   **[[Spleenomegaly and Hypersplenism#Splenomegaly|Splenomegaly]]:** This is the clinical term for an enlarged spleen. Because the spleen's job is to detect abnormal cells and mount immune responses, splenomegaly is a common clinical sign of systemic infections, pathologies, or blood disorders. 
    *   Commonly seen in malignancies like [[Lymphoma|lymphomas]] and [[Leukemia|leukemias]].
    *   Markedly enlarged in chronic parasitic infections like [[malaria]] and kala azar. 
    *   The degree of enlargement and the physical consistency of the spleen provide vital clinical clues to a physician regarding the underlying disease process.

---
### Mnemonic
To easily remember the functions of the spleen, remember the word **SPLEEN**:
*   **S**torage of blood (reservoir function)
*   **P**hagocytosis of old cells and pathogens
*   **L**ymphocyte production and antibody synthesis
*   **E**rythropoiesis (fetal and extramedullary)
*   **E**xtraction and recycling of Iron
*   **N**eoplasms and infections cause it to enlarge (Splenomegaly)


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
