---
status: pending
tags: []
subject: Anatomy
topic: General Anatomy
up: 3
---

# Hair

### Development and Embryology
Hair and its associated structures are classified as appendages of the [[skin]]. Embryologically, hairs are derived from the surface ectoderm, which undergoes modification and downward growth into the underlying mesenchyme to form the hair follicles. In humans, having finer and fewer hairs compared to lower animals is an evolutionary adaptation that enhances the sensory capabilities of the skin. 

### Structural Components of Hair
Hair consists of heavily keratinized cells and is considered a modified extension of the stratum corneum of the [[epidermis]]. The macroscopic and microscopic anatomy of a hair is divided into several distinct parts:

*   **Hair shaft**: The visible portion of the hair that projects above the surface of the skin.
*   **Hair root**: The portion of the hair embedded within the skin and entirely enclosed by the hair follicle.
*   **Hair bulb**: The lower, expanded terminal end of the hair root.
*   **Hair papilla** (or dermal papilla): A highly vascularized tuft of the [[dermis]] that invaginates into the base of the hair bulb, providing vital nutrients.
*   **Hair follicle**: A specialized dermo-epidermal sheath that completely surrounds and protects the hair root.

> [!warning] Diagram Alert
> Longitudinal and transverse section of a hair follicle showing the hair shaft root bulb dermal papilla and the concentric layers of the inner and outer root sheaths

### Histology of the Hair Follicle
The wall of the hair follicle is composed of three primary layers from the inside out:

**1. Inner root sheath**
A multilayered cellular coat covering the deep part of the hair, consisting of three concentric layers:
*   **Henle's layer** (*Stratum epitheliale pallidum*): The outermost layer of the inner sheath, consisting of a single layer of cuboidal cells with flattened nuclei. 
*   **Huxley's layer**: A double layer of flattened cells containing prominently large, eosinophilic trichohyalin granules.
*   **Cuticle**: Formed by squamous cells that cover the outer free surface of the hair shaft.

**2. Outer root sheath**
This layer is directly continuous with the stratum spinosum of the epidermis. It consists of round nucleated cells. It is separated from the surrounding dermal connective tissue sheath by a prominent basal lamina known as the thick glassy membrane.

**3. Dermal connective tissue sheath**
The outermost layer composed of connective tissue derived from the dermis. 

**Hair matrix and Pigmentation**
*   **Matrix cells**: Found surrounding the hair bulb and dermal papilla, these rapidly dividing cells are derived from the follicular bulge and provide a continuous supply of cells for hair growth.
*   **Melanocytes**: Scattered among the matrix cells, they are responsible for synthesizing [[melanin]] and transferring it to the developing hair cells to give hair its color. 

### Types of Hair
Based on thickness and length, hairs are classified into two broad categories:
*   **Terminal hairs**: Long, coarse, and heavily pigmented hairs (e.g., scalp hair, eyebrows, pubic hair).
*   **Vellus hairs**: Short, fine, and unpigmented (or lightly pigmented) "peach fuzz" hairs covering much of the body.

### The Hair Growth Cycle
Hair growth is not continuous but occurs in a highly regulated cyclical pattern. 

| Phase | Description | Clinical Notes |
| :--- | :--- | :--- |
| **Anagen** | The active phase of new hair development and growth. | In the scalp, more than 80% of hairs are in this phase, which lasts for a very long time. |
| **Catagen** | The transitional period when active hair growth completely stops. | The follicle shrinks and detaches from the dermal papilla. |
| **Telogen** | The resting phase leading to hair loss because of follicular atrophy. | The scalp has a relatively short telogen phase compared to other body regions. |

**Mnemonic to remember the hair cycle:**
* **A**ction (**A**nagen - active growth)
* **C**eases (**C**atagen - transition/stopping)
* **T**hen falls (**T**elogen - resting/shedding)

### Associated Structures
*   **Arrector pili muscle**: A bundle of smooth muscle associated with the hair follicle. Autonomic sympathetic stimulation causes its contraction, leading to piloerection ("goosebumps").
*   **[[Sebaceous glands]]**: These exocrine glands empty their oily secretions (sebum) into the upper portion of the hair follicle to lubricate the hair and skin.
*   **Apocrine sweat glands**: In specific regions (like the axilla), the ducts of these glands open directly into the hair follicle just above the level of the sebaceous ducts.
*   **[[Sensory receptors]]**: Specialized nerve endings, such as Merkel discs, act as mechanoreceptors and are abundantly found wrapping around hair follicles.

### Clinical Anatomy and Pathology

*   **Alopecia**: The general medical term for loss of hair.
*   **[[Alopecia areata]]** (Spot baldness): An autoimmune condition where hairs are lost in localized small areas of the body. The affected area lacks scarring, scaling, or redness. A pathognomonic diagnostic feature is the presence of short, broken **exclamation mark hairs** at the periphery of the bald patch.
*   **[[Hirsutism]]**: Excessive, abnormal growth of terminal hair in a male-like pattern in females, frequently occurring in conditions like adrenogenital syndrome.
*   **Furuncle** (Boil): A localized bacterial infection and suppuration involving a hair follicle and its associated sebaceous gland. 
*   **Systemic Disease Manifestations in Hair**:
    *   *Malnutrition*: Hairs characteristically become thin, dry, and sparse.
    *   *[[Physiology/Jignotes/Thyroid Gland/Hypothyroidism|Hypothyroidism]]*: Hairs typically become coarse, dry, and brittle.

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
