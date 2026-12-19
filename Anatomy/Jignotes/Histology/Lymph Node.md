---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 89
---

# Lymph Node

### General Features of the Lymph Node

The lymph node is a small, kidney-shaped or oval-shaped discrete lymphatic organ that serves as a specialized filter for the [[lymph]]. 
*   **Surface Anatomy**: It features a convex outer surface and a concave depression known as the hilum.
*   **Vessel Entry/Exit**: Numerous afferent lymphatic vessels pierce the convex outer capsule to deliver lymph into the organ, whereas efferent lymphatic vessels and blood vessels (arterioles and venules) enter and exit strictly at the hilum.

> [!warning] Diagram Alert
> Cross-sectional histology of a lymph node showing the capsule, cortex, paracortex, medulla, and the directional flow of lymph through the various sinuses

---

### Histological Architecture: Stroma and Parenchyma

#### 1. Stroma (Supporting Framework)
The structural framework of the lymph node is primarily composed of connective tissue and specialized reticular networks:
*   **Capsule**: A dense irregular [[connective tissue]] layer that completely encapsulates the node.
*   **Trabeculae**: Connective tissue extensions that project from the capsule into the interior of the node, incompletely dividing the organ into smaller compartments.
*   **Reticular meshwork**: The internal scaffolding is formed by reticular connective tissues. This meshwork consists of reticular cells (which synthesize type III collagen), follicular dendritic cells, [[macrophages]], and reticular fibers. 

#### 2. Parenchyma (Functional Cellular Zones)
The functional tissue of the lymph node is divided into a darkly stained outer cortex and a lighter-staining inner medulla.

| Zone | Location | Predominant Cell Type | Key Histological Features |
| :--- | :--- | :--- | :--- |
| **Superficial Cortex** | Outer peripheral region | [[B lymphocytes]] | Contains lymphatic follicles (nodules) with pale germinal centers and a dark mantle zone. |
| **Paracortex** | Between superficial cortex and medulla | [[T lymphocytes]] | Also known as the thymus-dependent zone; contains high endothelial venules. |
| **Medulla** | Inner core region | B lymphocytes, plasma cells, macrophages | Consists of branching medullary cords separated by capillary-like medullary sinuses. |

*   **Germinal center**: The pale-staining central area of the follicle that acts as the site of B cell proliferation and maturation. During antigenic activation, B cells convert to centroblasts and then centrocytes here.
*   **Mantle zone (Corona)**: The dark ring surrounding the germinal center, containing smaller, mature resting B cells.

---

### Lymphatic Sinuses and the Flow of Lymph

The internal spaces of the lymph node are modified capillary channels called sinuses. They are lined by endothelial cells and filled with a reticular meshwork that physically traps cellular debris, antigens, and microorganisms to facilitate [[antigen presentation]]. 

**Pathway of Lymph Flow:**
1.  **Afferent lymphatic vessels**: Pierce the convex surface of the capsule.
2.  **Subcapsular sinus (Marginal sinus)**: The space located immediately beneath the capsule. This is a key identification feature under the microscope.
3.  **Trabecular sinuses (Intermediate sinuses)**: Run alongside the connective tissue trabeculae, channeling lymph from the subcapsular space down into the deeper cortex.
4.  **Medullary sinuses**: Capillary channels that separate the medullary cords in the center of the node, which eventually converge.
5.  **Efferent lymphatic vessels**: Emerge exclusively from the hilum to carry filtered lymph away from the node.

> **Mnemonic for the Flow of Lymph:**
> **A**lways **S**tudy **T**he **M**icroscopic **E**lements
> **A**fferent vessels $\rightarrow$ **S**ubcapsular sinus $\rightarrow$ **T**rabecular sinus $\rightarrow$ **M**edullary sinus $\rightarrow$ **E**fferent vessels

---

### High Endothelial Venules (HEVs)

*   **Location**: Found specifically within the deep cortex (paracortex).
*   **Histology**: Unlike standard post-capillary venules which have flat squamous endothelium, HEVs are uniquely lined by cuboidal or columnar epithelial cells.
*   **Functions**: 
    1.  Provide the primary gateway for circulating B and T lymphocytes in the bloodstream to enter the lymph node parenchyma.
    2.  Facilitate the reabsorption of water from the lymph, concentrating the lymphatic fluid.

---

### Functions of the Lymph Node

1.  **Filtration**: Physical trapping and [[phagocytosis]] of bacteria, particulate matter, and cellular debris.
2.  **Immune Activation**: Serves as a primary site for antigenic recognition and immune activation. 
3.  **Antigen presentation**: Macrophages and follicular dendritic cells present trapped antigens to activate T cells.
4.  **Antibody Production**: Provides a microenvironment for B cell activation, proliferation, and terminal differentiation into antibody-secreting plasma cells.

---

### Applied Anatomy and Clinical Correlation

*   **[[Lymphadenitis]]**: The acute or chronic inflammation of a lymph node, typically secondary to an infection in the specific body region drained by that node. It presents clinically with swollen, painful nodes and fever.
*   **[[Metastasis]]**: [[Lymph nodes]] act as mechanical traps for loose cancer cells migrating from a primary malignant tumor site via the lymphatic system. These trapped cancer cells lodge in the node, multiply, and establish secondary (metastatic) tumors.
*   **Chronic lymphocytic lymphoma**: A neoplastic condition of lymphocytes wherein the normal, distinct architectural zones of the lymph node (follicles, sinuses, cords) are diffusely effaced by malignant tumor cells.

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
