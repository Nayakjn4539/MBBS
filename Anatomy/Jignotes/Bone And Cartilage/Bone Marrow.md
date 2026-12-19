---
status: pending
tags: []
subject: Anatomy
topic: Bone And Cartilage
up: 13
---

# Bone Marrow

### General Characteristics of Bone Marrow
Bone marrow is a soft, pulpy tissue found within the medullary cavity of long bones, the interstitial spaces of spongy bone (cancellous bone), and even within the larger Haversian canals of lamellar bone. It is a highly vascularized and highly cellular connective tissue that functions as the primary site for haemopoiesis (blood cell production) and fat storage. 

> [!warning] Diagram Alert
> Histological section of red and yellow bone marrow showing haemopoietic islands, adipocytes, and vascular sinusoids

### Structural Organization
The bone marrow is functionally and structurally divided into two main compartments enclosed within a bony framework and separated from bone by a thin layer of endosteal cells.

#### 1. Vascular Compartment
*   **Arterial Supply:** Branches of the nutrient artery ramify within the bone marrow, forming thin-walled arterioles.
*   **Vascular sinusoids:** The arterioles open into a network of large, thin-walled vascular sinusoids.
*   **Venous Drainage:** The vascular sinusoids drain into disproportionately large central veins, which ultimately exit the bone.
*   *Note on Lymphatics:* Lymphatic vessels are notably absent from the bone marrow, though small patches of lymphoid tissue may be present.

#### 2. Extravascular Compartment (The Stroma)
The extravascular compartment contains the haemopoietic cells supported by a structural framework known as the stroma.
*   **Reticular network:** The stroma is composed of a delicate meshwork of fine type III collagen (reticulin fibres). 
*   **Reticular cells:** Highly branched, specialized fibroblast-like cells derived from embryonic mesenchyme that secrete the reticulin fibres. They also control the differentiation and proliferation of haemopoietic cells.
*   **[[Macrophages]]:** Attached to the extracellular matrix, these phagocytic cells actively consume cellular debris, such as the extruded nuclei of erythroblasts and remnants of megakaryocytes.

### Types of Bone Marrow
Depending on the age of the individual and the specific bone, bone marrow exists in two primary forms: Red bone marrow and Yellow bone marrow.

| Feature | Red Bone Marrow | Yellow Bone Marrow |
| :--- | :--- | :--- |
| **Color** | Red (due to high concentration of erythrocytes and hemoglobin) | Yellow (due to accumulation of fat droplets) |
| **Primary Function** | Active haemopoiesis (production of RBCs, WBCs, and platelets). | Fat storage; acts as a reserve that can reactivate into red marrow if needed. |
| **Cellular Composition** | Densely packed haemopoietic cells of different lineages. | Predominantly unilocular adipocytes supported by connective tissue. |
| **Age Distribution** | Widespread throughout all bones in the fetus and newborn. | Gradually replaces red marrow as age advances. |
| **Locations in Adults** | Cancellous ends of long bones, [[sternum]], [[ribs]], iliac crest, vertebrae, and skull bones. | Shafts (diaphysis) of long bones. |

> **Mnemonic for Locations of Red Marrow in Adults:**
> **S**ome **H**appy **I**ndividuals **V**ery **R**arely **S**igh
> **S**ternum, **H**ead (Skull bones), **I**liac crest, **V**ertebrae, **R**ibs, **S**pongy ends of long bones.

### Functions of Bone Marrow
1.  **Haemopoiesis:** Production of red blood cells, granular white blood cells, and [[platelets]].
2.  **Phagocytosis:** Reticuloendothelial cells and macrophages engulf dead cells, debris, and foreign antigens, contributing to the immune response.
3.  **Storage:** Serves as a major storage site for lipids (in yellow bone marrow).
4.  **Osteogenesis Support:** The stroma provides osteoprogenitor cells essential for bone remodeling and repair.

### Clinical Anatomy
*   **Bone Marrow Biopsy:** A clinical procedure used to evaluate haematological disorders (such as [[leukemia]] or anemia). The sample is most commonly aspirated from the iliac crest or the manubrium sterni, as these sites retain active red bone marrow throughout life and are easily accessible.
*   **Osteomyelitis:** An infection and inflammation of the bone and bone marrow, typically caused by pyogenic bacteria or emboli trapped in the hair-pin bends of metaphysial arteries in growing children.
*   **[[Avascular Necrosis]]:** Bone and bone marrow death resulting from interrupted blood supply (ischemia), often following specific fractures or joint dislocations.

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
