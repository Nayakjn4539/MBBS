---
status: pending
tags: []
subject: Physiology
topic: Thymus, Lymphoid Tissues And Lymph
up: 456
---

# Lymph Node

### Overview of [[Lymph Nodes]]
Lymph nodes are small, encapsulated lymphoid organs located strategically along the pathway of lymphatic vessels. They are considered secondary lymphoid organs where [[lymphocytes]] reside, mature, and interact with antigens. They are typically found in grouped clusters in specific regions of the body, most notably in the neck (cervical), submandibular region, axilla (armpit), and inguinal regions (groin). 

> [!warning] Diagram Alert
> anatomical structure of a normal lymph node showing capsule, cortex with follicles, paracortex, medulla, and the pathway of lymph flow

### Anatomical Structure of a Lymph Node
The architecture of a lymph node is highly organized to maximize the interaction between [[lymph]], [[Antigen Presenting Cells|antigen-presenting cells]], and lymphocytes. It is divided into an outer protective layer, an outer structural framework, and distinct internal functional zones.

#### 1. Capsule and Stroma
*   **Capsule**: A dense connective tissue layer enclosing the lymph node. It is penetrated by multiple **afferent lymphatics** that bring lymph into the node. 
*   **Trabeculae**: Connective tissue extensions from the capsule that plunge inward into the stroma of the node, providing structural support and guiding lymph flow.
*   **Stroma**: The internal framework composed of **reticular lymphoid tissue**.

#### 2. Cortex (Outer Region)
*   Contains **lymphatic nodules** (or **follicles**) with distinctly visible **germinal centers**.
*   The central pale area of the follicle represents the actively dividing germinal center, while the slightly darker surrounding area represents the **[[B Lymphocytes|B cell]]** zone.

#### 3. Paracortex (Middle Region)
*   The zone situated directly between the outer cortex and the inner medulla.
*   This is predominantly the **T cell** area of the lymph node. 

#### 4. Medulla (Inner Region)
*   The innermost portion consisting of **medullary cords**â€”strands of [[lymphoid cells]] that primarily contain plasma cells and lymphocytes.
*   Contains a meshwork of **medullary sinuses** lined by **[[tissue macrophages]]**.

| Zone of Lymph Node | Primary Cellular Inhabitants | Key Features |
| :--- | :--- | :--- |
| **Cortex** | [[B cells]] | Contains lymphatic follicles and germinal centers. |
| **Paracortex** | [[T cells]] | Junctional zone between cortex and medulla. |
| **Medulla** | Plasma cells, [[Macrophages]] | Contains medullary cords and medullary sinuses. |

> **Mnemonic for Lymph Node Zones:**
> * **C**ortex = **C**enters (Germinal) = B **C**ells
> * **P**aracortex = **T** cells (Alphabetically close: P, Q, R, S, T)
> * **M**edulla = **M**acrophages & Plasma cells

### Circulation of Lymph (Pathway of Flow)
Lymph nodes are the only lymphoid organs that have both afferent and efferent lymphatic vessels, allowing them to act as in-line filters. 
The unidirectional flow of lymph travels sequentially through the following structures:
1.  **Afferent lymphatics**: Pierce the outer capsule to bring lymph into the node.
2.  **Subcapsular sinus**: The first space the lymph enters immediately beneath the capsule.
3.  **Cortical sinuses** and **Trabecular sinuses**: Lymph flows inward alongside the trabeculae.
4.  **Medullary sinuses**: A meshwork lined by macrophages where foreign particles are trapped.
5.  **Efferent lymphatics**: Lymph exits the node at the concave depression called the **hilus**, eventually returning to the venous blood circulation.

### Functions of the Lymph Node
*   **Filtration of Lymph**: Acting as strict biological filters, lymph nodes trap particulate matter, microorganisms, and foreign debris before they can enter the systemic circulation.
*   **Phagocytosis and Immune Defense**: The sinuses are heavily lined with **mononuclear phagocytes** (specifically tissue macrophages) that actively engulf and destroy bacteria and pathogenic organisms.
*   **Lymphocyte Processing and Proliferation**: The germinal centers within the cortex assist in the processing, maturation, and proliferation of lymphocytes during an active immune response. 

### Applied Physiology: Lymphadenopathy
*   **Definition**: Lymphadenopathy refers to the abnormal enlargement of lymph nodes.
*   **Pathophysiology**: During active [[Hospital Infection Control|infection]] or [[inflammation]], specific lymph nodes draining the affected site enlarge due to the rapid proliferation of immune cells and the trapping of pathogens. 
*   **Clinical Significance**: The location of the enlarged lymph node provides a strong clinical clue to the physician regarding the origin site of an infection. 
    *   *Example*: Enlarged **submandibular lymph glands** frequently indicate an infection originating in the throat.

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
