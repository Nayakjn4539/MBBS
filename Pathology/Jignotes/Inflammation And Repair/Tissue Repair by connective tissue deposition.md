---
status: pending
tags: []
subject: Pathology
topic: Inflammation And Repair
up: 61
---

### [[Tissue Repair]] by Connective Tissue Deposition

When tissue injury is severe or chronic, or when it involves permanent cells (e.g., neurons, cardiac myocytes) that lack the capacity to regenerate, the body resorts to repair by connective tissue deposition. This process replaces injured parenchymal cells with connective tissue, ultimately leading to the formation of a stable fibrous scar. 

#### Core Steps in Scar Formation
The reparative response is a highly orchestrated sequence of events involving multiple cell types and [[Pathogenesis of Atherosclerosis|extracellular matrix]] components.

**Mnemonic:** To remember the chronological steps of scar formation, use:
**I** **A**lways **G**et **C**ollagen **R**eady
*   **I**nflammation
*   **A**ngiogenesis
*   **G**ranulation tissue formation
*   **C**onnective tissue deposition
*   **R**emodeling

**1. [[Inflammation]]**
*   Following the initial injury and [[hemostasis]] (blood clot formation), acute inflammation rapidly ensues to clear necrotic debris and offending microbes. 
*   [[Leukocyte Classification#Neutrophils|Neutrophils]] arrive first, followed by [[macrophages]]. 
*   A critical transition occurs when classically activated macrophages (M1) are replaced by alternatively activated macrophages (M2). These M2 macrophages are essential for terminating the inflammatory response and secreting growth factors that initiate repair.

**2. [[Angiogenesis]]**
*   The formation of new blood vessels from pre-existing ones is required to supply oxygen and nutrients to the healing wound.
*   Driven primarily by vascular endothelial growth factor (VEGF) and fibroblast growth factors (FGF) secreted by macrophages and damaged tissues.
*   The newly formed vessels are highly permeable ("leaky"), which contributes to the [[edema]] typically seen in healing wounds.

**3. Formation of Granulation Tissue**
*   This is the histologic hallmark of early tissue repair. 
*   Grossly, it appears as soft, pink, granular tissue (like the tissue seen beneath a scab).
*   Microscopically, it is characterized by the proliferation of [[Scleroderma|fibroblasts]] and delicate, newly formed capillaries enmeshed in a loose extracellular matrix containing inflammatory cells.

> [!warning] Diagram Alert
> sequence of wound healing from initial blood clot to granulation tissue and final fibrous scar

**4. Deposition of Connective Tissue ([[Fibrosis]])**
*   Driven by cytokines, most notably transforming growth factor-beta (TGF-β), fibroblasts migrate into the granulation tissue and proliferate.
*   These fibroblasts begin to synthesize large amounts of extracellular matrix proteins, primarily [[Alveolar-Capillary Membrane|collagen]]. 
*   As collagen deposition increases, the number of proliferating fibroblasts and new [[blood vessels]] begins to decrease.

**5. Tissue Remodeling**
*   The initial, relatively weak type III collagen laid down in the granulation tissue is gradually degraded and replaced by stronger type I collagen.
*   This degradation is mediated by matrix metalloproteinases (MMPs), which require zinc as a necessary cofactor. 
*   Over weeks to months, the dense collagen becomes highly cross-linked, and the tissue becomes avascular and pale, resulting in a mature [[Secondary Skin Lesions#Scar|scar]].

#### Models of Cutaneous Wound Healing
Skin wounds serve as the classic clinical model for understanding connective tissue deposition. Healing is broadly classified into two categories based on the nature of the wound:

| Feature | Healing by Primary Intention (Primary Union) | Healing by Secondary Intention (Secondary Union) |
| :--- | :--- | :--- |
| **Wound Characteristics** | Clean, uninfected, apposed margins (e.g., surgical incision). | Large, open wounds, extensive tissue loss, infarction, or ulceration. |
| **Tissue Loss** | Minimal | Extensive |
| **Granulation Tissue** | Scant amount formed | Abundant amount fills the large tissue gap |
| **Wound Contraction** | Minimal to none | Prominent; mediated by myofibroblasts to physically close the gap |
| **Outcome** | Small, neat, linear scar | Large, irregular scar with potential for functional impairment |

#### Abnormalities in Tissue Repair
Defects in the normal progression of connective tissue deposition can lead to significant clinical complications:

*   **Wound Dehiscence:** The physical rupture of a wound, most commonly seen after abdominal surgeries due to increased abdominal pressure (e.g., coughing, vomiting) or inadequate collagen synthesis.
*   **[[Hypertrophic Scar]]:** Characterized by the excessive accumulation of collagen that results in a raised scar, but it strictly remains *within* the original boundaries of the wound.
*   **[[Keloid]]:** An aberrant healing response where excessive scar tissue grows *beyond* the boundaries of the original wound, forming a prominent, tumor-like mass. This is due to an overproduction of type III collagen and type I collagen and is more common in individuals of African descent.
*   **Contracture:** An exaggeration of the normal wound contraction process, leading to significant deformities and restriction of joint movement. Commonly seen following severe burn injuries.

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
