---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 999
---
# Lentiform Nucleus

### Gross Appearance and Shape
The lentiform nucleus is a large, biconvex, lens-shaped or wedge-shaped mass of gray matter buried deep within the white matter of the cerebral hemisphere. Its broad, convex base is directed laterally, and its blade is directed medially. Together with the caudate nucleus, it forms the corpus striatum, an essential component of the extrapyramidal system.

> [!warning] Diagram Alert
> horizontal section of the cerebrum showing the lentiform nucleus, caudate nucleus, thalamus, and internal capsule

### Anatomical Relations
The lentiform nucleus has highly specific relations to surrounding white and gray matter tracts:
*   **Medial Relations:** It forms the lateral boundary of the [[internal capsule]]. The internal capsule completely separates the lentiform nucleus from the caudate nucleus and the thalamus. 
*   **Lateral Relations:** The lateral convex surface is related to a thin sheet of white matter called the external capsule. This capsule separates the lentiform nucleus from a thin sheet of gray matter called the claustrum.
*   **Superficial Relations:** Moving laterally from the lentiform nucleus, the sequential structures are the external capsule, claustrum, extreme capsule, and the insular cortex.

### Subdivisions of the Lentiform Nucleus
A vertical plate (thin lamina) of white matter divides the lentiform nucleus into two distinct parts: an outer [[putamen]] and an inner [[globus pallidus]]. 

*   **Putamen:** This forms the larger, darker lateral portion of the nucleus. It is structurally similar to the caudate nucleus and contains primarily small cells. Inferiorly at its anterior end, the putamen is continuous with the head of the caudate nucleus. The caudate nucleus and putamen collectively form the *neostriatum* (or simply, striatum).
*   **Globus Pallidus:** This is the smaller, lighter medial portion. It is made up of large motor cells. Its characteristic paleness is due to a very high concentration of myelinated nerve fibers passing through it. The globus pallidus is phylogenetically older and forms the *paleostriatum* (or pallidum).

| Feature | Putamen | Globus Pallidus |
| :--- | :--- | :--- |
| **Location within Nucleus** | Lateral, larger portion | Medial, smaller portion |
| **Color/Appearance** | Darker | Lighter (pale) |
| **Histological Structure** | Contains small cells | Contains large (motor) cells |
| **Nerve Fibers** | Fewer myelinated fibers | High concentration of myelinated nerve fibers |
| **Functional Grouping** | Forms the *Neostriatum* (with Caudate) | Forms the *Paleostriatum* |

*Mnemonic to remember the arrangement:*
**"Put**amen is **Put** outside, **Globus** Pallidus is **Pale** inside."

### Blood Supply
The lentiform nucleus is highly vascularized and receives its primary arterial supply from the lateral striate branches of the middle cerebral artery. These arteries ascend through the anterior perforated substance to supply the lateral surface of the nucleus. 

### Applied Anatomy and Clinical Significance
*   **Dystonia:** Lesions or degenerative diseases specifically involving the lentiform nucleus can present clinically as dystonia, which is characterized by sustained, involuntary muscle contractions causing twisting movements and abnormal postures. 
*   **Wilson's Disease (Hepatolenticular Degeneration):** In this autosomal recessive disorder of abnormal copper metabolism, copper is pathologically deposited in the lentiform nucleus (among other tissues). Neurologically, this manifests as characteristic "wing-beat" tremors, rigidity, and dysarthria.
*   **Cerebrovascular Accidents (Strokes):** Because the lentiform nucleus is supplied by the fine striate branches of the middle cerebral artery, it is a very common site for hypertensive hemorrhages. A rupture of these small vessels can compress or destroy the adjacent internal capsule, leading to contralateral hemiplegia. 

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
