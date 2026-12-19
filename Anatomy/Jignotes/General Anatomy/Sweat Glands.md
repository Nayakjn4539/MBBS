---
status: pending
tags: []
subject: Anatomy
topic: General Anatomy
up: 4
---

# Sweat Glands

Sweat glands are specialized exocrine glands distributed widely across the integumentary system that produce [[sweat]] or perspiration. They develop as a solid downgrowth from the [[epidermis]] into the underlying [[dermis]] around the 20th week of intrauterine life, which later canalizes. The lower end becomes highly coiled to form the secretory portion, while the straight upper end forms the duct.

Based on their structure, location, and mechanism of secretion, sweat glands are classified into two primary types: eccrine sweat glands and apocrine sweat glands.

> [!warning] Diagram Alert
> A cross-sectional diagram of the skin showing the structure and location of both an eccrine sweat gland opening onto the epidermal surface and an apocrine sweat gland opening into a hair follicle

#### 1. Eccrine Sweat Glands (Typical Sweat Glands)
These are typical [[merocrine glands]] that play a major role in the regulation of body temperature (thermoregulation). They also enhance the grip and sensory perception of the palms and soles.

*   **Type:** Simple coiled tubular glands.
*   **Distribution:** Found all over the body surface, except on the lips and [[external genitalia]]. They are most numerous in the palms, soles, forehead, [[scalp]], and axillae.
*   **Structure:** Divided into two distinct parts:
    1.  **Duct (Excretory Part):**
        *   Long and narrower than the secretory portion, running through the dermis to open onto the surface of the epidermis via a funnel-shaped orifice called the sweat pore. 
        *   It spirals tightly as it passes through the thick stratum corneum.
        *   Lined by [[stratified cuboidal epithelium]] (two or more layers of cuboidal cells).
        *   *Lacks* myoepithelial cells.
    2.  **Body (Secretory Part):**
        *   Located deep in the dermis or [[hypodermis]].
        *   Lined by a single layer of [[simple cuboidal epithelium]] resting on a basal lamina.
        *   Consists of three specific cell types:
            *   **Clear cells:** Rest on the basal lamina and are separated by intercellular canaliculi. They are responsible for the secretion of water and electrolytes.
            *   **Dark cells:** Rest on the apical surface of the clear cells and stain darkly due to abundant rough endoplasmic reticulum. They secrete proteins (like defensins and cathelicidin) via [[exocytosis]] (merocrine secretion).
            *   **Myoepithelial cells:** Contractile cells containing actin filaments, located between the secretory cells and the basal lamina. Their contraction helps in the rapid ejection of sweat.

#### 2. Apocrine Sweat Glands (Atypical Sweat Glands)
These are larger, specialized glands that produce a viscous, protein-rich secretion that includes pheromones.

*   **Type:** Simple coiled tubular glands (occasionally branched) with very wide lumens that store glandular secretions.
*   **Distribution:** Restricted to specific areas: the [[axilla]], areola and nipple of the mammary gland, circumanal region, and mons pubis. 
*   **Ducts:** Unlike eccrine glands, apocrine ducts do not open directly onto the skin surface. Instead, they open into a hair follicle, just above the level of the [[sebaceous glands]].
*   **Structure & Lining:** The secretory portion is located deep in the dermis or hypodermis and is lined by simple cuboidal epithelium, surrounded by myoepithelial cells and a basal lamina. 
*   **Mode of Secretion:** 
    *   *Historical Concept:* It was previously believed that the apical portion of the cell pinched off during secretion (apocrine secretion).
    *   *Modern Concept:* Transmission electron microscopy has proven that these cells actually utilize merocrine secretion (via exocytosis), despite retaining their historical name.
*   **Modified Apocrine Glands:**
    *   **Ceruminous glands:** Located in the external acoustic meatus (ear canal), producing earwax.
    *   **Ciliary glands of Moll:** Located at the margins of the eyelids.

> **Mnemonic for Apocrine Gland Locations:**
> **A**pocrine glands are found in the **A**xilla, **A**reola, **A**nal region, and **A**ppendages (modified into ceruminous/ciliary glands).

#### Autonomic Control
Sweat glands are regulated by the [[autonomic nervous system]]. Autonomic nerves innervating the skin stimulate the contraction of the myoepithelial cells, increasing the ejection of glandular secretions onto the skin or into the hair follicles.

### Comparison of Sweat Glands

| Feature | Eccrine Sweat Glands | Apocrine Sweat Glands |
| :--- | :--- | :--- |
| **Distribution** | Found over almost the entire body. | Restricted to axilla, areola, perianal region, external genitalia. |
| **Duct Termination** | Opens directly onto the surface of the epidermis via a sweat pore. | Opens into a hair follicle. |
| **Size & Lumen** | Smaller gland with a narrower lumen. | Larger gland with a very wide lumen for storing secretions. |
| **Secretion Type** | Thin, watery fluid rich in electrolytes (for thermoregulation). | Viscous, protein-rich fluid containing pheromones. |
| **Onset of Function** | Begin functioning soon after birth. | Become fully functional at puberty. |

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
