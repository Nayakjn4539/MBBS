---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 956
---

# Mycobacterial Osteomyelitis

### Mycobacterial Osteomyelitis (Tuberculous Osteomyelitis)

**Pathogenesis and Overview**
*   Caused by infection with *[[Mycobacterium tuberculosis]]*.
*   The infection usually reaches the bone via haematogenous spread from a primary focus elsewhere in the body (typically the lungs). 
*   There is frequent involvement of adjacent joint spaces and the intervertebral disc.

**Morphologic Features**
*   **Gross Appearance**: The lesion presents as a localized area of bone destruction. The native bone tissue is replaced by soft, cheese-like caseous material. The infection commonly burrows through the cortex, leading to the formation of multiple discharging sinuses that open through the adjacent soft tissues and skin.
*   **Microscopic Appearance**: The bone lesions demonstrate the characteristic histological hallmarks of tuberculosis seen in other organs:
    *   A central zone of caseation necrosis.
    *   Surrounding tuberculous granulation tissue composed of epithelioid cells, [[lymphocytes]], and characteristic multinucleated Langhans giant cells.
    *   Fragments of necrotic bone scattered within the inflammatory infiltrate.

> [!warning] Diagram Alert
> histological appearance of tuberculous osteomyelitis showing epithelioid cell granulomas with central caseation necrosis surrounded by langhans giant cells and fragments of necrotic bone

### Tuberculosis of the Spine (Pott's Disease)
Pott's disease is a classic and severe manifestation of tuberculous osteomyelitis affecting the vertebral column.

*   **Site of Origin**: The infection often commences in the vertebral body.
*   **Progression**: It causes extensive bone destruction and extends to involve and destroy the adjoining intervertebral discs. 
*   **Vertebral Collapse**: The structural weakening frequently leads to compression fractures of the vertebrae.
*   **Neurological Sequelae**: The combination of vertebral collapse, displaced necrotic bone, and inflammatory exudate can compress the spinal cord, producing permanent damage and paraplegia.
*   **Abscess Formation**: 
    *   Caseous material and pus can extend from the infected lumbar vertebrae into the fascial sheaths of the psoas muscle. 
    *   This collection of purulent material is known as a psoas abscess or a lumbar cold abscess (termed "cold" because it lacks the intense heat and redness of acute pyogenic abscesses).
    *   The [[Tuberculosis of Spine (Clinical Features and Cold Abscess)#Cold Abscess|cold abscess]] may track downward, burst through the skin, and form a draining [[Secondary Skin Lesions#Sinus|sinus]].

> [!warning] Diagram Alert
> progression of pott's disease in the spine demonstrating vertebral body collapse destruction of intervertebral discs and tracking of a cold abscess along the psoas muscle sheath

### Complications
*   **Neurological Deficits**: Spinal cord compression leading to paraplegia.
*   **Joint Destruction**: Extension of the infection into adjacent articular surfaces.
*   **Secondary Disease**: Long-standing, chronic cases may be complicated by the development of secondary systemic amyloidosis.

**Mnemonic**
To remember the key features of spinal tuberculosis, use **POTT**:
*   **P** - Psoas abscess / Paraplegia 
*   **O** - Infections Of Bone (chronic, with severe bone destruction)
*   **T** - Thoracic/lumbar vertebrae (most common sites of origin)
*   **T** - Tuberculous granulation tissue (featuring caseation necrosis)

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
