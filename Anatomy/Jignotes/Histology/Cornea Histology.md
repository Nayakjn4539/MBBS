---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 154
---

# Cornea Histology

### Overview of the Cornea

The [[cornea]] is the anterior, transparent, and avascular part of the outermost coat of the eyeball. It is convex forward, colorless, and continuous with the [[sclera]] at the sclerocorneal junction or [[Limbus]]. Its primary functions are light refraction and protection. Because of its avascular nature, the cornea relies on diffusion for nutrition and is immunologically privileged. 

> [!warning] Diagram Alert
> cross section of the cornea showing its five distinct histological layers from anterior to posterior

### Histological Layers of the Cornea

Histologically, the cornea consists of five distinct layers from anterior to posterior:

#### 1. Corneal Epithelium
*   **Epithelium Type:** Lined by nonkeratinized [[stratified squamous epithelium]]. 
*   **Structure:** The deepest cells are low columnar with round/ovoid nuclei, whereas superficial cells are flat and disc-shaped with pyknotic nuclei. 
*   **Surface Specializations:** The superficial layer exhibits [[microvilli]] on its external surface, which trap and hold the tear film to keep the surface moist.
*   **Regeneration:** It regenerates rapidly (within 7 days). Stem cells responsible for regenerating the corneal epithelium are located at the corneoscleral limbus.
*   **Innervation:** Richly supplied with [[free nerve endings]] derived from the ophthalmic division of trigeminal nerve, making the cornea extremely sensitive to touch and pain. 

#### 2. Bowman's Membrane (Anterior Limiting Lamina)
*   **Structure:** A homogenous, acellular lamina measuring 8–10 µm in thickness, upon which the corneal epithelium rests. 
*   **Composition:** Consists of randomly oriented collagen fibrils. 
*   **Clinical Significance:** It acts as a barrier against infection. Unlike the epithelium, Bowman's membrane cannot regenerate; any damage heals with an opaque corneal scar that may impair vision.

#### 3. Corneal Stroma (Substantia Propria)
*   **Thickness:** Constitutes approximately 90% of the total corneal thickness.
*   **Composition:** Made up of parallel lamellae of type I collagen fibrils embedded in a ground substance rich in proteoglycans (sulfated glycosaminoglycans).
*   **Orthogonal Array:** The collagen fibers in each lamella are parallel to each other but run perpendicular to the fibers in adjacent lamellae. This precise, highly ordered geometric arrangement is called an orthogonal array and is essential for corneal transparency.
*   **Cells:** Contains flattened, star-shaped fibroblasts known as keratocytes or corneal corpuscles located between the lamellae.

#### 4. Descemet's Membrane (Posterior Limiting Lamina)
*   **Structure:** A thin, homogenous, and highly refractile [[basement membrane]] for the underlying endothelium. 
*   **Staining:** Intensely positive to Periodic acid–Schiff (PAS) staining, displaying a bright magenta color.
*   **Extensions:** Peripheral fibers extend beneath the sclera to form a meshwork known as the pectinate ligament. Some fibers also extend into the ciliary muscle to help maintain corneal curvature.
*   **Regeneration:** Unlike Bowman's membrane, Descemet's membrane has the capacity to regenerate.

#### 5. Corneal Endothelium
*   **Structure:** A single layer of [[simple squamous epithelium]] (or low cuboidal cells) that forms the posterior surface of the cornea.
*   **Function:** Forms a barrier and actively maintains the dehydrated state of the corneal stroma by pumping excess fluid out, which is necessary to maintain transparency. 

### Mnemonic for the Layers of the Cornea

To easily remember the 5 layers from anterior to posterior, use the **ABCDE** mnemonic:
*   **A**nterior Epithelium
*   **B**owman's Membrane
*   **C**orneal Stroma
*   **D**escemet's Membrane
*   **E**ndothelium

### Summary of Corneal Layers

| Layer | Key Cell/Fiber Type | Distinguishing Features & Function |
| :--- | :--- | :--- |
| **Corneal Epithelium** | Nonkeratinized stratified squamous cells | Contains microvilli and free nerve endings; regenerates rapidly via limbal stem cells. |
| **Bowman's Membrane** | Randomly oriented collagen | Acellular barrier; does not regenerate (forms scars). |
| **Corneal Stroma** | Type I collagen, Keratocytes | 90% of thickness; orthogonal array ensures transparency. |
| **Descemet's Membrane** | Homogenous basement membrane | PAS-positive; can regenerate; peripheral extensions form pectinate ligament. |
| **Corneal Endothelium** | Simple squamous/cuboidal cells | Lines the posterior surface; maintains stromal dehydration. |

### Applied Clinical Anatomy

*   **Corneal Transplantation (Keratoplasty):** Because the cornea is an avascular structure, corneal grafts are highly successful and are not immunologically rejected by the host.
*   **Corneal Opacity:** Any disruption to the precise orthogonal array of the stroma (such as swelling/edema) or scarring of Bowman's membrane leads to a loss of transparency and results in corneal opacity.
*   **Corneal Abrasion:** A traumatic injury resulting in the loss of the surface epithelial layer.
*   **Corneal Neovascularization:** An abnormal ingrowth of [[blood vessels]] from the limbal vascular plexus into the avascular cornea, typically caused by corneal hypoxia (lack of oxygen).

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
