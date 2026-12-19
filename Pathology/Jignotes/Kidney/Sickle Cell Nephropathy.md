---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 717
---

# Sickle Cell Nephropathy

### Pathogenesis of Renal Injury

[[Sickle cell disease]] is an inherited hemoglobinopathy characterized by the presence of hemoglobin S (HbS) in the red blood cells. This occurs due to an autosomal recessive mutation involving a point mutation (A→T) in the 6th codon of the beta globin gene, resulting in the substitution of [[valine]] (hydrophobic) for [[glutamic acid]] (hydrophilic). 

The unique environment of the kidney makes it highly susceptible to damage from sickled cells:
1. **Deoxygenation and Polymerization:** Upon deoxygenation, HbS molecules undergo aggregation and polymerization, forming long needle-like fibers (tactoids) that distort the shape of the red blood cells. 
2. **Microvascular Occlusion:** These rigid, deformed sickled cells adhere to the vascular endothelium and occlude the microvasculature.
3. **Ischemic Injury:** The resulting blockage of microcirculation produces severe hypoxic injury and [[infarction]] within the renal parenchyma.

> [!warning] Diagram Alert
> flowchart illustrating the pathophysiology of sickle cell disease leading to renal microvascular occlusion and focal segmental glomerulosclerosis

### Major Renal Manifestations

#### 1. Focal Segmental Glomerulosclerosis (FSGS)
[[Sickle cell anemia]] is a major secondary cause of [[Focal segmental glomerulosclerosis]] (FSGS). 
*   **Clinical Presentation:** Patients typically develop [[proteinuria]] which can progress to full-blown [[General Medicine/Jignotes/Renal/Nephrotic Syndrome]]. If untreated, it shows poor response to steroids and progresses to [[chronic renal failure]].
*   **Microscopic Features:** 
    *   *Light Microscopy:* Shows sclerosis that is both **focal** (involving only some glomeruli) and **segmental** (involving only a portion of the affected glomerulus). 
    *   *Electron Microscopy:* Demonstrates effacement of foot processes.
    *   *Immunofluorescence:* Negative for immune complex deposits.

**Mnemonic for Secondary Causes of FSGS:**
Remember the **3 H's** and an **S** that "segmentally" destroy the kidney:
*   **H**IV infection
*   **H**eroin abuse
*   **H**ypertension
*   **S**ickle cell disease

#### 2. Renal Infarction
Sickle cell anemia is a recognized cause of [[renal infarcts]] due to the occlusion of the renal microvasculature.
*   **Gross Morphology:** The renal infarcts are typically pale (anemic) and wedge-shaped, with the base resting under the renal capsule and the apex pointing towards the renal medulla. A narrow rim of preserved renal tissue remains under the capsule due to sparing by capsular blood vessels.
*   **Microscopic Features:** The affected area shows characteristic coagulative necrosis. There are "ghost outlines" of renal tubules and glomeruli lacking intact nuclei and cytoplasmic content. The margins exhibit an inflammatory reaction that transitions from acute (neutrophilic) to [[macrophages]] and fibrous tissue.

### Summary of Renal Findings in Sickle Cell Disease

| Pathology / Feature | Microscopic / Gross Findings | Clinical Consequence |
| :--- | :--- | :--- |
| **Focal Segmental Glomerulosclerosis** | Sclerosis involving parts of some glomeruli; foot process effacement. | Proteinuria, nephrotic syndrome, progression to chronic renal failure. |
| **Renal Infarction** | Wedge-shaped pale infarcts; coagulative necrosis with ghost cells. | Costovertebral pain, loss of functional renal parenchyma. |
| **Microvascular Occlusion** | Sickled red blood cells plugging capillaries. | Hypoxic injury, contributing to infarcts and parenchymal damage. |
| **Papillary Necrosis** * | Ischemic damage specifically to the renal papillae. | Painless hematuria or microscopic hematuria. |

*(Note: While the associations with FSGS, microvascular occlusion, and renal infarcts are directly supported by the sources, the specific mention of "Papillary Necrosis" as the classical mechanism for hematuria in sickle cell trait/disease is an addition of standard external medical knowledge to provide a comprehensive academic picture, and should be independently verified.)*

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
