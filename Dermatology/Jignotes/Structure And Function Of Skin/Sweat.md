---
status: pending
tags: []
subject: Dermatology
topic: Structure And Function Of Skin
up: 6
---

# Sweat

### Eccrine Sweat Glands

#### Distribution and Location
*   **Widespread distribution:** Eccrine sweat glands are distributed all over the body surface, with a density of 150 to 350 duct openings per square centimeter.
*   **Areas of maximum density:** Palms, soles, and axillae.
*   **Areas of absence:** The vermilion border of the lips, nail beds, labia minora, glans penis, and the inner aspect of the prepuce.

#### Anatomical Structure
> [!warning] Diagram Alert
> cross section of the skin showing the distinct depth and ductal pathways of eccrine versus apocrine sweat glands
The eccrine sweat gland is a simple tubular structure composed of a secretory coil and a duct system:
1.  **Secretory Coil (Acinar Portion):** 
    *   Located at the interface of the dermis and subcutaneous fat (or deep dermis). 
    *   It is composed of an inner layer of [[Simple diffusion|epithelial cells]] and an outer layer of flattened myoepithelial cells. 
    *   The secretory epithelium contains two cell types: large, pale, glycogen-rich clear cells (which initiate sweat formation) and smaller, darker-staining dark cells (which actively reabsorb sodium).
2.  **Intradermal Duct:** 
    *   A straight duct consisting of a double layer of cuboidal epithelial cells.
    *   Lined by a distinctive eosinophilic cuticle on its luminal side.
3.  **Intraepidermal Duct (Acrosyringium):** 
    *   Extends from the base of the rete ridges to the skin surface in a spiral course. 
    *   Composed of a single layer of inner luminal cells and two to three layers of outer cells.

#### Physiology and Composition of Sweat
*   **Sweat Production:** The secretory portion produces a precursor sweat that is isotonic with [[Blood|blood plasma]].
*   **Electrolyte Modification:** As the fluid travels through the duct, [[aldosterone]] acts on the ductal epithelium to stimulate the resorption of [[sodium]] in partial exchange for [[potassium]].
*   **Osmolarity:** The duct is relatively impermeable to water, resulting in the excretion of a hypotonic sweat solution.
*   **Composition:** Contains sodium, chloride, [[phosphorus]], [[magnesium]], iodide, sulfate, [[iron]], zinc, [[amino acids]], and [[Protein|proteins]]. It has a specific gravity of 1.005 and a pH ranging from 4.5 to 5.5.
*   **Thermoregulation:** The major function is heat dissipation via evaporation. Evaporating one liter of sweat removes 585 kilocalories of heat. An increase in body temperature of just 0.01Â°C stimulates the Adrenal Gland to induce sweating.
*   **Emotional Sweating:** Eccrine sweat glands on the palms, soles, forehead, and axillae also respond selectively to emotional stimuli, fear, and anxiety.

#### Innervation
*   Regulated by the [[Autonomic Nervous System|sympathetic nervous system]] via postganglionic cholinergic fibers (utilizing [[acetylcholine]] as the primary neurotransmitter).

### Apocrine Sweat Glands

#### Distribution and Location
*   Unlike eccrine glands, apocrine sweat glands are restricted to specific anatomical sites: axillae, areolae, periumbilical region, [[perineum]], circumanal areas, prepuce, scrotum, mons pubis, and labia minora.
*   They remain small and nonfunctional until puberty, after which they enlarge significantly under hormonal influence.

#### Anatomical Structure
1.  **Secretory Portion:** 
    *   Located deeply in the lower dermis.
    *   Lined by a single layer of pale-staining columnar secretory cells whose apices project into the lumen.
    *   Surrounded by contractile myoepithelial cells, a PAS-positive basement membrane, and a network of type III [[Alveolar-Capillary Membrane|collagen]] and elastic fibers.
2.  **Excretory Duct:** 
    *   Composed of two layers of cuboidal cells.
    *   Instead of opening directly onto the skin surface, the duct empties directly into the infundibulum of the hair follicle, above the opening of the sebaceous duct.

#### Physiology and Composition of Sweat
*   **Secretion Mechanism:** Historically described as "decapitation secretion" (where the apex of the cell is pinched off), though the exact mode (merocrine, apocrine, holocrine) remains debated.
*   **Composition:** Secretes a milky white fluid containing [[Protein\|protein]], [[Carbohydrates\|carbohydrate]], [[ammonia]], [[Lipids|lipid]], and iron. 
*   **Odor Formation:** Apocrine sweat is completely odorless upon secretion. It becomes odoriferous only after interacting with cutaneous bacteria that break it down into short-chain [[fatty acids]] and ammonia.
*   **Function:** While it serves sexual and protective functions in other mammals, apocrine secretion serves no known physiological function in humans. Excretion is episodic, though glandular secretion itself is continuous.

#### Innervation
*   Regulated by the sympathetic nervous system via postganglionic adrenergic fibers and circulating [[catecholamines]].
*   Vasoactive intestinal polypeptide may also stimulate apocrine secretion.

### Modified Apocrine Glands
Certain specialized glands in the body are anatomically and physiologically classified as modified apocrine glands:
*   **Moll's glands:** Located in the eyelids.
*   **Ceruminous glands:** Located in the external ear canal, producing cerumen (earwax).
*   **Mammary glands:** Located in the breasts, responsible for lactation.

### Comparative Summary of Sweat Glands

| Feature | Eccrine Sweat Glands | Apocrine Sweat Glands |
| :--- | :--- | :--- |
| **Primary Function** | [[Thermoregulation]] (cooling via evaporation) | Scent production (no known vital function in humans) |
| **Distribution** | All over the body (max on palms/soles) | Restricted (axillae, groin, areolae, perineum) |
| **Duct Termination** | Directly onto the skin surface | Into the hair follicle (infundibulum) |
| **Type of Secretion** | Merocrine (exocytosis, intact cell borders) | Apocrine (apical decapitation) |
| **Composition** | Watery, hypotonic (electrolytes, amino acids) | Milky, viscous (lipids, proteins, carbohydrates) |
| **Odor** | Odorless | Odorless initially; malodorous after bacterial breakdown |
| **Innervation** | Sympathetic cholinergic | Sympathetic adrenergic |
| **Onset of Function** | Active from birth | Active after puberty |

> **Mnemonic for Sweat Glands:**
> **E**ccrine: **E**verywhere, **E**vaporates heat, **E**mpties directly on skin.
> **A**pocrine: **A**xilla/**A**reola, **A**dolescence (puberty), **A**dmires **A**drenaline (Adrenergic), **A**ttaches to hair follicles.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
