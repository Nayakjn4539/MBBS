---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 59
---

# Apocrine Glands

### Definition and Mechanism of Secretion

Apocrine glands are a specialized type of exocrine gland conventionally classified as a type of sweat gland. The histological understanding of their secretory mechanism has evolved:
*   **Classical/Previous Concept:** The traditional view holds that these glands synthesize their secretory product and accumulate it in the apical portion of the cell. This apical cell portion is then pinched off and shed along with the contents, a process termed apocrine secretion.
*   **Modern/New Concept:** Recent observations using transmission electron microscopy have demonstrated that the cells of the apocrine sweat glands actually release their vesicles via [[exocytosis]], making their true functional mechanism a form of merocrine secretion.

### Structural Morphology

The microscopic architecture of apocrine glands features a distinctive coiled and tubular appearance:
*   **Gland Type:** They are large, simple coiled tubular glands that occasionally branch.
*   **Location in Skin Layers:** The secretory portion (body) of the gland is situated deep within the reticular dermis or the underlying [[hypodermis]] (subcutaneous fat). 
*   **Secretory Coil:** 
    *   The secretory region can be up to 2 mm wide and forms a labyrinthine network of coils.
    *   They feature a very wide lumen that acts as a reservoir to store glandular secretions.
    *   The lining consists of a [[simple cuboidal epithelium]] whose apical cytoplasm projects into the glandular lumen.
    *   The secretory cells contain vacuoles, vesicles, and dense granules of varying sizes.
*   **Contractile Support:** The basal aspect of the secretory cells is in direct contact with a contractile layer of myoepithelial cells, all resting upon a thick basal lamina.
*   **Excretory Duct:** A straight duct leads away from the secretory coil. Unlike eccrine sweat glands that open directly onto the skin surface, the ducts of apocrine glands typically empty into a hair follicle (the pilary canal) just above the opening of the sebaceous ducts. In hairless regions, they may occasionally open directly onto the skin.

> [!warning] Diagram Alert
> simple coiled tubular structure of an apocrine gland showing its wide lumen deep in the hypodermis and its straight duct opening into an adjacent hair follicle

### Anatomical Distribution 

While eccrine glands are distributed across almost the entire body, standard apocrine glands are restricted to specific anatomical zones:
*   [[Axilla]] (armpits)
*   Areolae of the breast
*   Perianal region (circumanal region)
*   Periumbilical skin
*   Genital regions: Mons pubis, labia minora, [[scrotum]], and prepuce

### Modified Apocrine Glands

Several specialized glands in the human body are histological modifications of apocrine glands:
*   **Lactating mammary glands:** Produce and secrete milk.
*   **Ceruminous glands:** Located in the external acoustic meatus (ear canal), responsible for producing earwax.
*   **Ciliary glands:** Also known as the glands of Moll, located at the margins of the eyelids. 

### Functional Significance

The secretions of apocrine glands are highly viscous and protein-rich compared to the watery secretions of eccrine sweat glands.
*   **Pheromone Production:** They are primarily responsible for the production of pheromones, which are secreted as a protein-rich fluid.
*   **Body Odor:** While the secretion itself is odorless upon release, the breakdown of its organic components by normal bacterial skin flora produces characteristic body odor.

---

**Mnemonic for Apocrine Gland Locations and Modified Types:**
Think of the acronym **C-A-M-P** to remember where they hide!
*   **C**eruminous glands (Ear)
*   **A**xilla & Areola
*   **M**ammary glands & Moll (eyelid) glands
*   **P**ubic / Perianal regions

---

### Summary Table: Histological Features of Apocrine Glands

| Feature | Description |
| :--- | :--- |
| **Gland Classification** | Simple coiled tubular glands |
| **Secretory Epithelium** | Simple cuboidal epithelium |
| **Lumen Size** | Very wide (stores secretions) |
| **Surrounding Cells** | Myoepithelial cells (for contractile expulsion) |
| **Duct Termination** | Opens into the hair follicle (above the sebaceous gland) |
| **Primary Secretion Mechanism** | Classically apocrine (pinching off), but functionally merocrine (exocytosis) |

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
