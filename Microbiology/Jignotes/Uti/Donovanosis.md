---
status: pending
tags: []
subject: Microbiology
topic: Uti
up: 601
---


# Donovanosis (Granuloma Inguinale)

### Overview and Etiology
*   **Causative Agent:** [[Granuloma Inguinale|Klebsiella granulomatis]] (formerly known as Calymmatobacterium granulomatis). It shares 98% gene homology with other *Klebsiella* species.
*   **Disease:** Donovanosis is commonly referred to as granuloma inguinale. 
*   **Nature:** It is a chronic, progressively destructive sexually transmitted disease.
*   **Incubation Period:** Highly variable, ranging from 1 to 12 weeks, with an average of about 50 days. 

### Clinical Manifestations
*   **Initial Lesion:** The infection starts as a painless papule.
*   **Ulceration:** The papule subsequently becomes a beefy red ulcer that bleeds readily when touched. 
*   **Site of Infection:** Genitals are affected in 90% of patients. Common sites include the prepuce, frenum, and glans in men, and the labia minora in women.
*   **Lymph Node Involvement:** True lymph node involvement is rare. However, pseudobubos may be seen in the inguinal region in about 10% of cases due to a localized subcutaneous abscess.
*   **Pain:** The ulcers and pseudobubos are characteristically painless.

> [!warning] Diagram Alert
> clinical photograph of a beefy red and painless genital ulcer characteristic of donovanosis

### Laboratory Diagnosis
The clinical appearance of the lesion provides a strong presumptive diagnosis, which is confirmed through laboratory testing.

*   **Specimen Collection:** A swab should be rolled firmly over an ulcer previously cleaned with a dry swab to remove debris. Alternatively, a piece of granulation tissue crushed and spread between two slides can be used.
*   **Direct Microscopy:** Smears can be examined after staining with a rapid Giemsa stain or Wright's stain.
*   **Donovan bodies**: This is the hallmark pathognomonic finding. These appear as large cyst-like [[macrophages]] filled with deeply stained capsulated [[Bacterial Classification#Gram-Negative Bacilli|Gram-negative bacilli]] having a characteristic safety-pin (bipolar) appearance. These cysts eventually rupture releasing the bacilli, which are non-motile.
*   **Culture:** Klebsiella granulomatis is highly fastidious and cannot be grown on routine bacteriological media; they can be grown on egg yolk medium and on HEp-2 cell lines.
*   **Molecular Methods:** A [[Recombinant DNA technology and polymerase chain reaction|polymerase chain reaction]] assay detecting unique base changes in the *phoE* gene has been developed to differentiate Klebsiella granulomatis from other *Klebsiella* species. A genital ulcer multiplex PCR is also available for simultaneous detection of donovanosis, [[syphilis]], [[chancroid]], [[lymphogranuloma venereum]], and [[genital herpes]].

> [!warning] Diagram Alert
> microscopic view of donovan bodies showing cyst like macrophages filled with bipolar stained safety pin appearing capsulated bacilli

### Differential Diagnosis of Genital Ulcers
To easily distinguish Donovanosis from other common STIs causing genital ulcers:

| Disease | Causative Agent | Ulcer Characteristic | Lymph Node Involvement |
| :--- | :--- | :--- | :--- |
| **Donovanosis** | *Klebsiella granulomatis* | Painless, beefy red, bleeds easily | Painless pseudobubos |
| **Chancroid** | *Hemophilus ducreyi* | Painful ulcer | Painful bubos |
| **Syphilis** | *[[Treponema pallidum]]* | Painless ulcer (Chancre) | Painless bubos |
| **Lymphogranuloma venereum** | *[[Chlamydia trachomatis]]* | Painless ulcer | Painful bubos |

### Treatment
*   **Drug of Choice:** Oral [[Azithromycin]] is the primary treatment for Donovanosis.

### Mnemonic for Donovanosis
**Donovan's BEEFY PET MACAQUE**
*   **BEEFY**: **Beefy** red ulcer
*   **P**: **P**ainless ulcer & **P**seudobubos
*   **E**: **E**gg yolk medium (for culture)
*   **T**: **T**hick capsule (capsulated bacilli)
*   **MACAQUE**: **Mac**rophages containing Donovan bodies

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
