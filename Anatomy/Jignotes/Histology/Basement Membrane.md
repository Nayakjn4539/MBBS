---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 55
---

# Basement Membrane

### Overview of the Basement Membrane

The basement membrane is a specialized, thin sheet of extracellular matrix that forms a structural boundary between the overlying epithelium (or endothelium) and the underlying [[connective tissue]]. It acts as a critical interface for structural support, cellular signaling, and selective filtration.

> [!warning] Diagram Alert
> structural layers of the basement membrane showing the basal lamina, reticular lamina, and anchoring collagen fibrils

### Microscopic Appearance and Staining

- **Light Microscopy:** The basement membrane is generally poorly visualized using routine H&E staining (Hematoxylin and Eosin). However, because it is rich in [[glycoproteins]] and carbohydrates, it stains a vivid magenta color when exposed to PAS staining (Periodic acid–Schiff).
- **Electron Microscopy:** Ultrastructural analysis resolves the basement membrane into two distinct layers: the superficial basal lamina and the deeper reticular lamina.

### Structural Composition and Layers

The structure is a highly organized, bipartite molecular scaffold.

| Layer                    | Origin                              | Principal Components                                                                           | Key Features                                                                                                                                                                                                                                    |
| :----------------------- | :---------------------------------- | :--------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Basal Lamina**     | Synthesized by epithelial cells | Type IV collagen, laminin, entactin, proteoglycans (e.g., heparan sulfate) | Historically divided into a superficial lamina lucida and a deeper lamina densa. Current EM consensus suggests the lamina lucida is a preparation artifact (cell shrinkage), making the lamina densa the true structural layer. |
| **Reticular Lamina** | Synthesized by fibroblasts      | Reticular fibers (type III collagen)                                                   | Lies adjacent to the connective tissue. Integrates the epithelial layer with the underlying stroma.                                                                                                                                         |

**Anchoring Mechanism:** The basal lamina is physically tethered to the reticular lamina via anchoring fibrils made of type VII collagen. On the apical side, the basal lamina connects to the epithelial cells via hemidesmosomes which utilize integrins.

> **Mnemonic for Basement Membrane Collagens:**
> _"4 on the Floor, 7 Secures the Door"_
>
> - **Type IV**: Forms the "Floor" (basal lamina).
> - **Type VII**: "Secures the door" by acting as anchoring fibrils connecting to the connective tissue.

### Physiological Functions

1.  **Structural Support & Anchorage:** Provides a stable foundation for epithelial cells and restricts them from slipping into the underlying connective tissue.
2.  **Selective Permeability Barrier:** Functions as a highly selective biological sieve. Due to its anionic (negatively charged) proteoglycans, it repels large negatively charged proteins. This is critically demonstrated in the glomerular filtration barrier of the [[kidneys]].
3.  **Tissue Regeneration and Repair:** Acts as an architectural scaffold during wound healing. In the [[peripheral nervous system]], it provides a guiding track for regenerating axons following nerve injury.
4.  **Cellular Signaling and Regulation:** Interacts with cell surface receptors to regulate cell polarity, proliferation, differentiation, and [[apoptosis]].

### Clinical Pathology and Correlates

Abnormalities in the components of the basement membrane are implicated in several severe systemic and local diseases:

- **Alport's Syndrome**: A genetic mutation affecting the synthesis of type IV collagen chains. This results in a defective glomerular basement membrane, presenting clinically with [[hematuria]], progressive renal failure, and sensorineural hearing loss.
- **Goodpasture's Syndrome**: An autoimmune disease where the body produces autoantibodies directed against the specific non-collagenous domain of type IV collagen. This triggers destructive inflammation in the kidneys ([[glomerulonephritis]]) and lungs (pulmonary hemorrhage).
- **[[Bullous Pemphigoid]]**: An autoimmune blistering skin disease. Antibodies target hemidesmosomes (specifically BPAG1 and BPAG2 / type XVII collagen), separating the [[epidermis]] from the basal lamina and causing tense subepidermal bullae.
- **[[Diabetes Mellitus]]**: Chronic hyperglycemia causes non-enzymatic glycosylation of basement membrane proteins, leading to a profound, pathological thickening of the membrane (e.g., [[diabetic nephropathy]] and [[diabetic retinopathy]]). Paradoxically, despite being thicker, the membrane becomes highly leaky and dysfunctional.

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
