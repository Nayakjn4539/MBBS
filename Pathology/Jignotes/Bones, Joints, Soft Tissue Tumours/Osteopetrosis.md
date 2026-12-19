---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 947
---

# Osteopetrosis

Osteopetrosis, also known in pathology as Marble bone disease, is a distinct bone disorder characterized by profound structural abnormalities in the bone and marrow cavity. Because it directly alters the marrow architecture, performing a bone marrow biopsy is a specifically indicated investigation when this bone disorder is clinically suspected. 

#### Pathological and Microscopic Features
The definitive diagnosis of osteopetrosis relies heavily on the microscopic evaluation of the bone structure. The disease dramatically distorts the normal skeletal architecture:
*   **Thickened Bone:** The bony trabeculae are markedly thick.
*   **Obliterated Marrow Cavity:** Due to the severe thickening of the bone, there is a severe reduction in the marrow space.
*   **Cartilage Retention:** Abnormally retained cartilaginous plates are prominently observed within the trabecular bone. 
*   **Cellular Profile:** Despite the massive overgrowth of bone, numerous [[osteoclasts]] are characteristically present along the endosteal surface.

> [!warning] Diagram Alert
> Microscopic comparative view of normal lamellar bone architecture versus osteopetrosis, highlighting thickened bony trabeculae, retained cartilaginous plates, and numerous osteoclasts lining the endosteal surface alongside a severely compressed marrow space

#### Comparative Pathology: Normal Bone vs. Osteopetrosis
To better understand the pathology of osteopetrosis, it is helpful to contrast its features directly with normal bone marrow histology.

| Feature | Normal Bone Architecture | Osteopetrosis |
| :--- | :--- | :--- |
| **Bony trabeculae** | Thin, irregular lamellar bone | Markedly thick |
| **Marrow space** | Wide, interconnecting spaces containing healthy bone marrow | Severe reduction in space |
| **Matrix Composition** | Mature bone matrix showing [[osteocytes]] within lacunae | Abnormal retention of cartilaginous plates in trabecular bone |
| **Endosteal surface** | Lined primarily by [[osteoblasts]] and osteocytes | Abundant, numerous osteoclasts are present |

#### Diagnostic Workup
*   **Bone marrow biopsy:** While radiological imaging may suggest increased bone density, a bone marrow biopsy (typically a trephine biopsy) is indicated to assess the cellularity and architectural distortion caused by the bone disorder.
*   The biopsy will yield the classic triad of thick trabeculae, cartilaginous cores, and reduced marrow spaces confirming the diagnosis of osteopetrosis.

#### Mnemonic for Osteopetrosis
To easily remember the core histological features of osteopetrosis, use the mnemonic **THICK**:
*   **T**hick bony trabeculae.
*   **H**igh number of osteoclasts on the endosteal surface.
*   **I**ndication for bone marrow biopsy.
*   **C**artilaginous plates retained in the bone.
*   **K**aput/Killed marrow space (severe reduction).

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
