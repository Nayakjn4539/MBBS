---
status: pending
tags: []
subject: Pediatrics
topic: Micronutrients In Health And Disease
up: 89
---

# Fluorosis

**Etiology and Epidemiology**
*   **Definition**: Fluorosis is a condition caused by the excessive ingestion and accumulation of [[fluoride]] in the body, primarily affecting the teeth and bones.
*   **Source of Exposure**: Typically results from high levels of fluoride naturally occurring in the drinking water source or subsoil water. Toxic effects generally appear when the fluoride intake exceeds 10 mg/L.
*   **Endemic Regions**: It is highly prevalent in specific geographic areas where subsoil water contains excessive fluoride, such as the Indian subcontinent, China, and parts of Southern Africa.
*   **Pathogenesis**: The fluoride content in the body's hard tissues is directly proportional to the amount absorbed from the diet. The excess fluoride disrupts normal mineralization processes, leading to structural anomalies in both enamel and bone matrix.

**Clinical Features**
The manifestations of fluorosis can be broadly divided into dental and skeletal involvement.

*   **Dental Fluorosis**:
    *   Occurs due to excessive fluoride ingestion during the period of tooth formation.
    *   Manifests as environmental enamel hypoplasia or hypomineralisation.
    *   Characterized by the mottling of teeth, displaying opaque white patches, yellow-brown discoloration, or severe pitting depending on the severity.
*   **Skeletal Fluorosis**:
    *   Usually presents in school-going children and adults with prolonged exposure.
    *   Presents with pronounced bony deformities that often clinically mimic [[Rickets|rickets]].
    *   Patients complain of widespread pain in limbs, joints, and the spine.
    *   In endemic areas, a strong family history or history of similar cases within the community is highly suggestive.

> [!warning] Diagram Alert
> Flowchart depicting the progression of chronic fluoride toxicity from drinking water ingestion to the development of dental mottling and osteosclerosis

**Radiological and Laboratory Findings**
*   **Radiography**: 
    *   X-rays of the long bones typically reveal osteosclerosis (increased bone density), which contrasts with the osteopenia seen in standard rickets.
    *   Another hallmark feature is the calcification of ligaments.
*   **Biochemistry**: 
    *   Serum levels of [[alkaline phosphatase]] may be elevated.
    *   Serum [[parathyroid hormone]] (PTH) levels may also be raised, indicating secondary changes in bone metabolism.

**Differential Diagnosis**
*   **Rickets**: While skeletal fluorosis mimics rickets clinically (presenting with bony deformities and bowing in children), the radiological finding of osteosclerosis differentiates it from the decreased bone density (osteopenia) typical of vitamin D deficiency rickets.

| Feature | Dental Fluorosis | Skeletal Fluorosis |
| :--- | :--- | :--- |
| **Primary Tissue Affected** | Enamel and dentine | Bones and ligaments |
| **Clinical Presentation** | Mottling of teeth, discoloration, pitting | Bony deformities, joint pain, spinal pain |
| **Key Radiographic Sign** | N/A | Osteosclerosis, calcification of ligaments |
| **Biochemical Markers** | Normal | Elevated alkaline phosphatase, elevated PTH |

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
