---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Immunity
up: 495
---
# Primary and Secondary Lymphoid Organs

### Primary Lymphoid Organs

Primary lymphoid organs (also known as central lymphoid organs) are the major sites of lymphopoiesis, where lymphocytes are generated, develop, and mature into immunocompetent cells. In these organs, lymphocytes acquire their specific antigen receptors and learn to differentiate between self and non-self antigens (immune tolerance) without the presence of actual foreign antigens.

#### 1. Bone Marrow
The bone marrow is the primary site for all hemopoiesis (blood cell formation) and the maturation of [[B lymphocytes]]. 
*   **Types:**
    *   **Red Marrow:** Active, highly cellular marrow found primarily in the axial skeleton (vertebrae, sternum, ribs, skull) and the ends of long bones in adults. It contains hematopoietic stem cells and is the actual site of blood cell generation.
    *   **Yellow Marrow:** Inactive marrow mostly composed of adipocytes (fat cells), replacing red marrow in the shafts of long bones as a person ages.
*   **Functions:**
    *   Generation of both myeloid stem cells and lymphoid stem cells.
    *   Complete maturation of B lymphocytes (B for Bone Marrow).
    *   Production of T cell precursors which later migrate to the [[thymus]] for maturation.

#### 2. Thymus
The thymus is a bi-lobed organ located in the superior mediastinum. It is highly active and prominent at birth and during childhood (weighing 30-40 grams at puberty) but undergoes progressive fatty degeneration and atrophy in adults. 

> [!warning] Diagram Alert
> Histological structure of Thymus showing Lobules, Cortex, Medulla, and Hassall's corpuscles

*   **Structure:**
    *   **Capsule and Septa:** Divide the lobes into numerous smaller lobules.
    *   **Thymic Cortex:** The outer, darker region tightly packed with rapidly dividing, immature thymocytes (T cells) and supported by cortical epitheliocytes (thymic nurse cells) that form a partial blood-thymic barrier. 
    *   **Thymic Medulla:** The inner, lighter region containing mature [[T lymphocytes]] and characteristic whorls of epithelial cells known as Hassall's corpuscles.
*   **Functions:**
    *   Maturation and processing of T lymphocytes (T for Thymus). 
    *   Elimination of auto-reactive T cells (negative selection) by [[macrophages]] to prevent autoimmune reactions.

---

### Secondary Lymphoid Organs

Secondary lymphoid organs (peripheral lymphoid organs) are the sites where mature, immunocompetent lymphocytes reside, encounter foreign antigens, and initiate specific immune responses. These organs are strategically located across the body to filter circulating bodily fluids ([[lymph]] and [[blood]]).

#### 1. [[Lymph Nodes]]
Small, bean-shaped encapsulated organs situated along the pathways of lymphatic vessels (e.g., cervical, axillary, and inguinal regions). They serve as in-line filters for lymph.

> [!warning] Diagram Alert
> Structure of a Lymph Node showing Cortex, Paracortex, Medulla, and flow of lymph from afferent to efferent lymphatics

*   **Structure & Zones:**
    *   **Outer Cortex:** The **B cell area**. Contains lymphatic nodules or follicles. Upon antigen stimulation, these follicles develop central pale areas called germinal centers where B cells actively proliferate.
    *   **Paracortex:** The inner cortex or **T cell area**. It forms the junction between the cortex and medulla.
    *   **Medulla:** Consists of medullary cords populated by plasma cells (which secrete antibodies) and macrophages, along with medullary sinuses.
*   **Functions:**
    *   Filter lymph to remove bacteria and foreign matter via [[Phagocytosis|phagocytosis]].
    *   Site of antigen presentation and activation of B and T cells.
    *   *Clinical Note:* Enlargement of lymph nodes (lymphadenopathy) is a key clinical indicator of local infection or malignancies.

#### 2. [[Spleen]]
The spleen is the largest lymphoid organ in the body, located in the left upper quadrant of the abdomen. Unlike lymph nodes, the spleen filters **blood**, not lymph.

*   **Structure:**
    *   **White Pulp:** The immunologically active lymphoid tissue. It is composed of the periarterial lymphatic sheaths (PALS) which are primarily populated by T lymphocytes, and lymphoid follicles containing B lymphocytes (forming Malpighian corpuscles).
    *   **Red Pulp:** A highly vascular network consisting of venous sinuses and splenic cords. 
*   **Functions:**
    *   Filters blood, trapping blood-borne antigens.
    *   Destruction of old, senescent red blood cells (extravascular hemolysis) and recycling of iron by splenic macrophages.
    *   Acts as a blood reservoir.
    *   *Clinical Note:* Enlargement (splenomegaly) occurs in chronic infections (e.g., malaria) and certain leukemias/lymphomas.

#### 3. Mucosa-Associated Lymphoid Tissue (MALT)
MALT consists of aggregations of unencapsulated or partially encapsulated lymphoid tissue found in the sub-mucosal layers of the respiratory, gastrointestinal, and urogenital tracts. It accounts for a massive portion of the body's total lymphoid tissue.
*   **Major Components:**
    *   **Gut-Associated Lymphoid Tissue (GALT):** Includes Peyer's patches in the ileum of the small intestine and lymphoid nodules in the vermiform appendix.
    *   **Tonsils:** (Palatine, lingual, and pharyngeal/adenoids) forming a protective ring around the oropharynx.
    *   **Bronchus-Associated Lymphoid Tissue (BALT):** Found in the respiratory tract.
*   **Functions:**
    *   Provides local [[B Cells#Mucosal Immunity|mucosal immunity]] against pathogens attempting to enter via epithelial surfaces.
    *   Nodular areas primarily consist of B cells, while diffuse inter-nodular areas consist of T cells.

---

### Summary Comparison Table

| Feature | Primary Lymphoid Organs | Secondary Lymphoid Organs |
| :--- | :--- | :--- |
| **Synonym** | Central lymphoid organs | Peripheral lymphoid organs |
| **Examples** | Bone marrow, Thymus | Lymph nodes, Spleen, MALT (Tonsils, Peyer's patches) |
| **Primary Function** | Lymphocyte generation, maturation, and tolerance training. | Lymphocyte activation, proliferation, and execution of the immune response. |
| **Presence of Foreign Antigens** | Typically sequestered from foreign antigens (e.g., blood-thymic barrier). | Actively exposed to trap and process foreign antigens. |
| **Response to Infection** | Do not drastically change in size during acute infections. | Become enlarged and highly active (e.g., lymphadenopathy, splenomegaly). |

---

### Mnemonic

💡 **Mnemonic to remember Lymphoid Organs:**
Think of the immune system as an Army:
*   **Primary Organs = "Basic Training"**
    *   **B** for **Bone Marrow** (Where **B** cells train)
    *   **T** for **Thymus** (Where **T** cells train)
*   **Secondary Organs = "Battlefields"**
    *   Where the trained soldiers actually fight the enemy: **Spleen**, **Lymph Nodes**, **MALT/Tonsils**.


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
