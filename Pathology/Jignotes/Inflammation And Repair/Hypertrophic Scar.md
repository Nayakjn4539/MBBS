---
status: pending
tags: []
subject: Pathology
topic: Inflammation And Repair
up: 66
---

# Hypertrophic Scar

## Definition and Basic Concept
A hypertrophic scar is an abnormality of [[Wound Healing and Tissue repair\|wound healing]] and [[tissue repair]] characterized by the excessive production and deposition of [[Alveolar-Capillary Membrane|collagen]] in the healing wound bed. 
* Unlike normal scar tissue, it represents an exaggerated fibrotic healing response.
* The most defining feature of a hypertrophic scar is that the excess tissue remains **strictly localized to the boundaries of the original wound** (in stark contrast to a [[keloid]]).

## Etiopathogenesis
* Arises due to a physiological imbalance between collagen synthesis and collagen degradation during the remodeling phase of wound healing.
* It is a frequent complication following deep tissue injuries, particularly burn injuries, surgical incisions, or trauma.
* Normally, early granulation tissue contains abundant type III collagen. During tissue remodeling, this is replaced by the much stronger type I collagen via the enzyme collagenase (which requires zinc as a crucial cofactor). In hypertrophic scarring, the continuous and excessive deposition of collagen leads to an elevated, dense scar.

> [!warning] Diagram Alert
> Illustration comparing the gross clinical appearance and microscopic collagen bundle arrangement of a normal scar, a hypertrophic scar, and a keloid

## Clinical and Morphological Features
* **Gross Appearance:** It presents as a raised, firm, erythematous, and sometimes painful or pruritic fibrous plaque or nodule directly over the original injury site.
* **Microscopic Appearance:** Composed of thin, well-organized, and orderly arranged collagen bundles that are aligned parallel to the surface of the [[epidermis]]. 
* **Histochemical Staining:** The abundant collagen within the scar can be highlighted using Masson's trichrome stain, which classically stains the collagenous connective tissue a deep blue color.

## Hypertrophic Scar vs. Keloid
A classic, highly examinable topic is differentiating a hypertrophic scar from a keloid. Both represent excessive [[fibrosis]] and abnormal healing, but their clinical behavior, genetic associations, and morphology differ significantly.

| Feature | Hypertrophic Scar | Keloid |
| :--- | :--- | :--- |
| **Extent of Growth** | **Confined** strictly to the original wound margins. | **Out of proportion**, extending beyond original wound margins (frequently forms claw-like projections). |
| **Microscopic Architecture** | Thin, orderly, and parallel bundles of collagen. | Thick, disorganized, and haphazard bundles of collagen. |
| **Spontaneous Regression** | Often **present** (may regress slowly over time). | **Absent** (rarely regress spontaneously). |
| **Genetic Predisposition** | No strong racial predilection. | High genetic predisposition (significantly more common in individuals of African descent). |
| **Post-Surgical Recurrence** | Less common after surgical excision. | Extremely high rate of recurrence after surgical excision. |

## Mnemonic
To easily remember the defining growth patterns of both abnormal scars during exams:
* **H**ypertrophic scar = **H**alts at the boundary.
* **K**eloid = **K**eeps growing (crosses the boundary).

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
