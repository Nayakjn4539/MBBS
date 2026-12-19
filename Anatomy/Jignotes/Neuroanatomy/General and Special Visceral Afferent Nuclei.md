---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 973
---
# General and Special Visceral Afferent Nuclei

The general visceral afferent (GVA) and special visceral afferent (SVA) functional columns are uniquely represented by a single, shared anatomical structure in the brainstem: the [[nucleus of tractus solitarius]]. This elongated nucleus is situated within the medulla oblongata, spanning across both its closed (lower) and open (upper) parts. 

> [!warning] Diagram Alert
> transverse section of the medulla oblongata showing the anatomical location of the nucleus of tractus solitarius

#### General Visceral Afferent (GVA) Component
The GVA functional column is responsible for carrying general sensory information from the internal organs, glands, and blood vessels to the central nervous system. The central processes of these sensory fibers terminate in the **lower part** of the nucleus of the solitary tract. 

The lower part of this nucleus receives general visceral sensations via two primary cranial nerves:
*   **[[Glossopharyngeal nerve]] (CN IX):** Conveys general sensations from the tonsils, pharynx, posterior one-third of the tongue, as well as baroreceptor and chemoreceptor inputs from the carotid sinus and carotid body.
*   **[[Vagus nerve]] (CN X):** Transmits general sensory information from the larynx, trachea, esophagus, and the vast majority of the thoracic and abdominal viscera.

#### Special Visceral Afferent (SVA) Component
The SVA functional column is exclusively dedicated to carrying the special sensation of taste. The central processes of these specific sensory fibers relay in the **upper part** (also known as the gustatory nucleus) of the nucleus of the solitary tract.

The upper part of this nucleus receives taste sensations via three cranial nerves:
*   **[[Facial nerve]] (CN VII):** Carries taste sensations from the palate and the anterior two-thirds of the tongue, excluding the circumvallate papillae.
*   **Glossopharyngeal nerve (CN IX):** Conveys taste sensations from the posterior one-third of the tongue, which includes the circumvallate papillae.
*   **Vagus nerve (CN X):** Transmits taste sensations from the posteriormost segment of the tongue and the epiglottis.

#### Summary of Afferent Visceral Columns

| Functional Column | Type of Sensation | Target Region in Nucleus | Cranial Nerves Involved |
| :--- | :--- | :--- | :--- |
| **Special Visceral Afferent (SVA)** | Taste (Gustation) | Upper part of Nucleus Tractus Solitarius | CN VII, CN IX, CN X |
| **General Visceral Afferent (GVA)** | General sensations from viscera, carotid body/sinus | Lower part of Nucleus Tractus Solitarius | CN IX, CN X |

#### Mnemonic for Taste Sensation (SVA)
To easily remember the cranial nerves that carry the special visceral afferent sensation of taste to the nucleus of the tractus solitarius, remember the age at which a child starts to truly appreciate complex flavors:
***"At 7, 9, and 10, taste is a perfect 10!"***
*(CN VII, CN IX, CN X)*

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
