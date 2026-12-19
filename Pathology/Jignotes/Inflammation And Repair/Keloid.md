---
status: pending
tags: []
subject: Pathology
topic: Inflammation And Repair
up: 67
---

# Keloid

### Definition
A keloid is an abnormal, progressive fibrous overgrowth of tissue representing an aberrant [[Wound Healing and Tissue repair\|wound healing]] response. It is characterized by the excessive deposition of [[Alveolar-Capillary Membrane|collagen]] in the dermis following a cutaneous injury.

### Etiology and Pathogenesis
*   **Triggers:** Develops secondary to skin trauma such as burns, surgical incisions, vaccinations, or insect bites.
*   **Genetic Predisposition:** Found significantly more often in individuals of African descent (Blacks).
*   **Mechanism:** Represents a severe defect in [[tissue repair]] where the regulatory mechanisms of the [[Pathogenesis of Atherosclerosis|extracellular matrix]] (ECM) production are lost, leading to exuberant and uncontrolled collagen synthesis.

### Morphology
> [!warning] Diagram Alert
> Gross and microscopic appearance of a Keloid showing a raised pink scar with claw-like extensions and thick collagen bundles

**Gross Appearance:**
*   Presents as a firm, smooth, pink, raised patch.
*   **Key Feature:** Extends widely beyond the borders of the original wound through tumour-like projections known as claw-like processes (keloid-claw).
*   Often described as cosmetically disfiguring and can be painful or pruritic.

**Microscopic Appearance:**
*   Composed of thick, homogeneous, eosinophilic, and hyalinised bands of collagen.
*   These thick bands are admixed with thin collagenous fibres and large, active [[Scleroderma|fibroblasts]].
*   The collagen bundles are arranged in a haphazard, disorganized pattern.
*   The overlying [[epidermis]] may be thinned, and the underlying adnexal structures (like hair follicles and sweat glands) are typically atrophic or completely destroyed.

### Special Stains
*   **Masson's trichrome stain:** Used to highlight the abundant collagen bundles, which typically stain blue to delineate the excessive fibrosis. 

### Clinical Course
*   **Progression:** Unlike normal scars, it is progressive and does not regress spontaneously.
*   **Recurrence:** Surgical excision of a keloid is notoriously difficult and is frequently followed by an aggressive recurrence.

### Keloid vs. Hypertrophic Scar
It is crucial to distinguish a keloid from a [[hypertrophic scar]], as both represent excessive scarring but behave differently.

| Feature | Keloid | Hypertrophic Scar |
| :--- | :--- | :--- |
| **Boundary** | Extends and crosses beyond the original wound margins (claw-like) | Confined to the borders of the initial wound margins |
| **Natural History** | Progressive, does not regress spontaneously | Often undergoes spontaneous regression over time |
| **Recurrence** | High rate of recurrence following surgical excision | Rarely recurs after surgical excision |
| **Microscopy (Collagen)** | Thick, hyalinised, haphazardly arranged collagen bundles | Thin, more orderly arranged collagen fibres |
| **Genetic Predisposition** | Strong (more common in Blacks) | Less pronounced |

### Mnemonic
Remember the defining characteristics of a Keloid with the mnemonic **CLAW**:
*   **C**rosses the original wound margins.
*   **L**arge active fibroblasts and thick collagen bands.
*   **A**frican descent (higher genetic predisposition).
*   **W**orse after surgery (high recurrence rate).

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
