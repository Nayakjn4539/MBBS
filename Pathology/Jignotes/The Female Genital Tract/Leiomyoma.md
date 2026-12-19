---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 809
---


# Leiomyoma (Uterine Fibroid)

## Definition and Incidence
*   Leiomyoma (commonly referred to as a fibroid or fibromyoma) is the most common benign uterine tumour of smooth muscle origin.
*   It is often admixed with a variable amount of fibrous tissue component.
*   Approximately 20% of women above the age of 30 years harbour uterine myomas of varying sizes.

## Aetiopathogenesis
The exact underlying cause of leiomyomas is unknown, but several factors drive their growth:
*   **Hormonal Influence:** Proliferation is primarily stimulated by oestrogen. 
    *   Tumours increase in size during pregnancy and following high-dose [[oestrogen therapy]].
    *   Tumours characteristically regress following [[menopause]] or castration.
*   **Other Factors:** Human growth hormone and sterility are also implicated as possible aetiological factors.
*   **Genetic Mutations:** Approximately 70% of uterine leiomyomas demonstrate mutations in the MED12 gene. This gene encodes a component of the Mediator complex, which acts as a bridge between DNA regulatory elements (enhancers) and gene promoters.

## Clinical Features
*   The vast majority of leiomyomas are completely benign and cause no symptoms.
*   When symptomatic, patients typically present with:
    *   Abnormal uterine bleeding (most notably menorrhagia).
    *   Pain.
    *   Symptoms arising from the mechanical compression of surrounding pelvic structures.
    *   Infertility.

## Gross Morphology
Leiomyomas can be classified anatomically based on their location within the [[uterus]]:

| Tumour Location | Description |
| :--- | :--- |
| **Intramural leiomyoma** (Interstitial) | Embedded deep within the myometrium. This is the most common location. |
| **Submucosal leiomyoma** | Situated just underneath the endometrium. |
| **Subserosal leiomyoma** | Situated just beneath the uterine serosa. |

*   **Morphological Appearance:** Irrespective of their location, they frequently occur as multiple, well-circumscribed, firm, nodular, grey-white masses of variable size. 
*   **Cut Section:** Exhibits a highly characteristic **whorled pattern**.
*   **Extensions:** Subserosal and submucosal leiomyomas may develop pedicles and protrude as **pedunculated myomas**. They may also occasionally involve the cervix or the broad ligament.

> [!warning] Diagram Alert
> Cross-section of the uterus showing multiple circumscribed nodular masses in submucosal, intramural, and subserosal locations, highlighting the characteristic whorled appearance on the cut surface.

## Microscopic Features
*   The tumour is essentially composed of two tissue elements: interlacing fascicles or whorled bundles of smooth muscle cells admixed with a variable amount of connective tissue.
*   The smooth muscle cells are uniform in size and shape.
*   The cells feature abundant cytoplasm with long bipolar cytoplasmic processes.
*   The nuclei are centrally located, oval, and classically described as **cigar-shaped nuclei**.
*   **Secondary Changes:** Hyaline degeneration (hyaline change) is a commonly observed secondary change within the intersecting fascicles of the tumour.

> [!warning] Diagram Alert
> Microscopic view of a leiomyoma showing intersecting fascicles and whorled bundles of uniform smooth muscle cells with oval, cigar-shaped nuclei and areas of hyaline change.

**Mnemonic for Leiomyoma features:** **S-M-O-O-T-H**
*   **S**ubmucosal, Subserosal (locations)
*   **M**ED12 gene mutation
*   **O**estrogen stimulated
*   **O**val, cigar-shaped nuclei
*   **T**wenty percent of women over 30
*   **H**yaline change (common degeneration)

## Malignant Transformation
*   Malignant transformation of a leiomyoma into a [[leiomyosarcoma]] is exceptionally rare, occurring in less than 0.5% of cases. 
*   In fact, primary leiomyosarcomas generally arise *de novo* from the myometrium rather than undergoing malignant transformation from a pre-existing leiomyoma.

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
