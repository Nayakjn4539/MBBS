---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 980
---

# Pseudogout

### Pseudogout (Calcium Pyrophosphate Deposition Disease)

#### Overview and Synovial Fluid Findings
Pseudogout is a crystal-induced arthropathy that presents with joint inflammation and must be accurately identified through microscopic analysis. 
*   **Crystal Composition:** The condition is associated with the deposition of calcium pyrophosphate dihydrate (CPPD) crystals within the joint space.
*   **Diagnostic Hallmark:** The definitive diagnosis is established through the cytological examination of synovial fluid aspirated from the affected joint.
*   **Crystal Morphology:** Microscopic examination of the synovial fluid reveals characteristic rhomboid-shaped crystals.
*   **Optical Properties:** Under polarized light microscopy, these crystals present as positively birefringent crystals.

> [!warning] Diagram Alert
> Flowchart comparing the synovial fluid microscopy findings between Pseudogout and Gout, highlighting crystal shape and birefringence under polarized light

#### Differential Diagnosis: Pseudogout vs. Gout
It is highly important to distinguish pseudogout from gout, as their acute clinical presentations are virtually identical, yet their underlying etiologies and microscopic hallmarks are exact opposites.

| Feature | Pseudogout | Gout |
| :--- | :--- | :--- |
| **Crystal Shape** | Rhomboid-shaped crystals | Needle-shaped crystals |
| **Birefringence** | Positively birefringent crystals | Negatively birefringent crystals |
| **Crystal Composition** | Calcium pyrophosphate dihydrate | Monosodium urate *(Note: Urate composition is not in sources, please independently verify)* |

> **Mnemonic for Crystal Properties:**
> Remember the **P** rule for **P**seudogout:
> **P**seudogout = **P**ositively birefringent = **P**yrophosphate (calcium) = **P**udgy (Rhomboid) shape!
> *(Conversely, Gout has **N**egative birefringence and a **N**eedle shape)*.

#### Additional Clinical Context
*(Note: The following detailed information regarding the pathogenesis, specific joints affected, and systemic associations of Pseudogout is not from the provided sources and you may want to independently verify that information).*

*   **Common Sites:** The [[X-ray findings for lower limb#Knee Joint|knee joint]] is the most frequently affected site in acute attacks of pseudogout, whereas gout classically attacks the first metatarsophalangeal joint (podagra).
*   **Pathogenesis:** The condition is driven by the abnormal accumulation of inorganic pyrophosphate in the articular cartilage, which complexes with calcium to form CPPD crystals. This is frequently visible on X-rays as chondrocalcinosis (linear calcification of the cartilage).
*   **Systemic Associations:** While often idiopathic and related to aging or joint trauma, secondary causes should be suspected in younger patients. These are often remembered by the "4 Hs": [[Hyperparathyroidism]], [[Hemochromatosis]], [[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]], and [[Hypomagnesemia]].
*   **Clinical Presentation:** Patients typically experience an acute, painful, erythematous, and swollen joint (acute monoarthritis). However, it can also manifest as a chronic progressive polyarthropathy that heavily mimics [[osteoarthritis]] or [[Pathology/Jignotes/Bones, Joints, Soft Tissue Tumours/Rheumatoid Arthritis]].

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
