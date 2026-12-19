---
status: pending
tags: []
subject: Anatomy
topic: Bone And Cartilage
up: 16
---
# Blood Supply of Bone

Bones are highly vascular, living structures with a continuous turnover of minerals. The vascular architecture of bone is specifically adapted to support hemopoiesis in the [[bone marrow]], supply nutrients to the rigid [[compact bone]], and facilitate growth and repair.

## Blood Supply of a [[Long Bone]]
The blood supply to a typical long bone is rich and is derived from four principal sources that form a rich anastomotic network.

### 1. Nutrient Artery
*   **Entry & Course:** Usually, one or two main nutrient arteries enter the diaphysis (shaft) obliquely through the nutrient foramen. 
*   **Branching:** Upon reaching the medullary cavity, the artery divides into ascending and descending branches. These branches run toward the epiphyses and terminate by anastomosing with the epiphysial arteries, metaphysial arteries, and periosteal arteries.
*   **Territory:** It primarily supplies the medullary cavity, the inner 2/3 of the cortex, and the [[metaphysis]].
*   **Direction:** The nutrient foramen is always directed *away* from the growing end of the bone. 

> **Mnemonic for Nutrient Foramen Direction:**
> *“To the elbow I go, from the knee I flee”*
> (Points towards the elbow in the upper limb, and away from the knee in the lower limb).

### 2. Periosteal Arteries
*   **Origin:** Derived from the muscular arteries surrounding the bone. They form a plexus beneath the [[periosteum]].
*   **Entry:** They enter the bone through small Volkmann's canals (perforating canals) to anastomose with capillaries in the Haversian canals.
*   **Territory:** These arteries supply the outer 1/3 of the cortex and are particularly numerous beneath muscular and ligamentous attachments.

### 3. Epiphysial Arteries
*   **Origin:** Derived from the periarticular vascular arcades (also known as the *circulus vasculosus*) located on the non-articular bony surfaces near the joints.
*   **Territory:** They enter the epiphysis through numerous vascular foramina to supply the epiphyseal region and the red marrow within its spongy bone.

### 4. Metaphysial Arteries
*   **Origin:** Arise from the neighboring systemic vessels.
*   **Course:** They pass directly into the metaphysis and reinforce the metaphysial branches of the primary nutrient artery.
*   **Pre-fusion (In Children):** Before the fusion of the epiphyseal plate, the metaphysial arteries form **hair-pin bends** (end-arteries). This unique vascular loop acts as a trap for bacteria and emboli, making the metaphysis the most common site for **osteomyelitis** in children.
*   **Post-fusion (In Adults):** After the fusion of the epiphysis, vascular communications are established between the metaphysial and epiphysial arteries, and the hair-pin end-arteries cease to exist.

> [!warning] Diagram Alert
> Cross-section and longitudinal section of a long bone showing the nutrient artery, periosteal vessels, metaphysial arteries, and epiphysial arteries forming anastomoses

### Summary of Arterial Supply in a Long Bone

| Artery Type | Origin / Source | Area of Bone Supplied | Clinical Significance |
| :--- | :--- | :--- | :--- |
| **Nutrient Artery** | Major systemic arteries | Inner 2/3 of cortex, medullary cavity, metaphysis | Main source of blood for the marrow; tearing causes delayed union in fractures. |
| **Periosteal Arteries** | Surrounding muscular arteries | Outer 1/3 of the cortex | Stripping periosteum during trauma causes death (necrosis) of the outer cortex. |
| **Epiphysial Arteries** | Periarticular vascular arcades | Epiphysis | Interruption (e.g., fracture neck of femur) causes **[[avascular necrosis]]**. |
| **Metaphysial Arteries** | Neighboring systemic vessels | Metaphysis | Hair-pin loops in children make it a prime site for **osteomyelitis**. |

## Microscopic Vascular Architecture
At the microscopic level, the flow of blood through the cortical bone in the shafts of long bones is mainly centrifugal (flowing from the inside out). 
*   **Haversian Canals (Central canals):** These run parallel to the long axis of the bone within an osteon. They contain capillaries, venules, nerve fibers, and loose connective tissue.
*   **Volkmann's Canals (Perforating canals):** These canals run obliquely or at right angles to the long axis of the bone. They connect adjacent Haversian canals to each other and to the periosteal and endosteal blood vessels.

> [!warning] Diagram Alert
> Microscopic structure of compact bone showing the osteons, Haversian canals, and transverse Volkmann's canals connecting the vascular supply

## Venous Drainage and Lymphatics
*   **Veins:** The venous drainage follows the arterial supply. In long bones, medullary sinusoids drain into a large, thin-walled **central venous sinus**, which then empties into veins that retrace the paths of the nutrient and periosteal arteries. 
*   **Lymphatics:** Lymphatic vessels accompany the periosteal plexuses. However, lymphatic vessels have not been convincingly demonstrated within the actual bone substance itself.

## Blood Supply of Other Bones
*   **Short Bones:** Supplied by numerous fine periosteal vessels that enter their non-articular surfaces to nourish the [[cancellous bone]] and medullary cavities.
*   **Flat Bones (e.g., Cranial Vault):** Supplied by numerous periosteal and mucoperiosteal vessels. The compact bone tables enclose the diploe, which contains large, thin-walled **[[diploic veins]]**.
*   **Irregular Bones (e.g., Vertebrae):** The vertebral body is supplied by anterior and posterior vessels. The vertebral arch is supplied by large vessels entering the bases of the transverse processes. The marrow of a vertebra is drained posteriorly by two large **basivertebral veins**.

---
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
