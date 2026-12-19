---
status: pending
tags: []
subject: Pathology
topic: Peripheral Nerves And Skeletal Muscles
up: 1008
---

# Duchenne Muscular Dystrophy

### Duchenne Muscular Dystrophy (DMD)

Duchenne Muscular Dystrophy (DMD) is an inherited, progressive primary muscle disease that typically presents in early childhood. It is the most severe and common form of [[muscular dystrophy]] and is classified anatomically as a disease affecting the muscle of the motor unit.

#### Genetics and Inheritance
*   **Inheritance Pattern:** Follows an X-linked recessive inheritance pattern (predominantly affecting males).
*   **Genetic Defect:** Caused by a mutation resulting in a dystrophin defect.

*Mnemonic for X-Linked Recessive Disorders (including DMD):*
**L**ady **H**ardinge **C**ollege **G**irls **D**on't **C**are **A**bout **F**oolish **W**ords
*   **L** = Lesch Nyhan syndrome
*   **H** = [[Hemophilia A]] & B / Hunter's disease
*   **C** = [[Color blindness]]
*   **G** = [[Glucose-6-Phosphate dehydrogenase Deficiency|G6PD deficiency]]
*   **D** = **Duchenne muscular dystrophy**
*   **C** = [[Chronic Granulomatous Disease]]
*   **A** = [[Bruton Agammaglobulinemia|Agammaglobulinemia]]
*   **F** = [[Lysosomal Storage Diseases|Fabry's disease]] / [[Genetic Disorders|Fragile X syndrome]]
*   **W** = [[Wiskott Aldrich syndrome]]

#### Morphological and Histopathological Features
The pathological hallmarks of Duchenne Muscular Dystrophy reflect continuous muscle injury and failed repair mechanisms. 

*   **Muscle Fiber Damage:** Widespread muscle fibre necrosis accompanied by concurrent regenerative activity.
*   **Hypercontracted Fibers:** A highly characteristic finding is the presence of enlarged, rounded hyaline fibres that exhibit a complete loss of cross-striations. These are specifically termed hypercontracted fibres.
*   **Tissue Replacement:** Over time, the dead muscle cells are not adequately completely regenerated and are instead replaced by interstitial fibrosis and adipose tissue (fatty infiltration).

> [!warning] Diagram Alert
> Histological illustration comparing normal skeletal muscle to DMD, highlighting muscle fiber necrosis, variation in fiber size, hypercontracted hyaline fibers, and extensive replacement by adipose tissue and interstitial fibrosis

#### Laboratory Diagnosis and Findings

| Diagnostic Parameter | Typical Findings in DMD |
| :--- | :--- |
| **Antenatal Diagnosis** | Identification of the underlying dystrophin defect can be achieved early utilizing [[recombinant DNA technology]]. |
| **Serum CK ([[Creatine Kinase]])** | Levels progressively *decline* in later stages of the disease as the active muscle tissue is systematically replaced by adipose tissue and fibrous tissue. |

#### Differential Diagnosis: DMD vs. BMD
While both Duchenne Muscular Dystrophy and [[Becker Muscular Dystrophy]] (BMD) share an X-linked recessive inheritance and involve dystrophin anomalies, they present with morphological differences:
*   The prominently enlarged, rounded hyaline fibres (or hypercontracted fibres) so characteristic of DMD are a **rare finding** in cases of Becker Muscular Dystrophy.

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
