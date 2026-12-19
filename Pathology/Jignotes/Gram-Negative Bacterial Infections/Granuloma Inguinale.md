---
status: pending
tags: []
subject: Pathology
topic: Gram-Negative Bacterial Infections
up: 285
---

# Granuloma Inguinale


**Overview of Granuloma Inguinale**
Granuloma inguinale is a progressively destructive, chronic bacterial infection primarily affecting the anogenital region. It is classified as a sexually transmitted infection (STI) and is endemic in certain tropical and subtropical regions, such as parts of India, Papua New Guinea, central Australia, and southern Africa.

**Causative Organism**
The disease is caused by *Klebsiella granulomatis* (previously known as *Calymmatobacterium granulomatis*). It is a Gram-negative, pleomorphic, obligate intracellular bacillus. 

**Clinical Presentation**
*   **Initial Lesions:** The infection typically begins as a painless, firm subcutaneous nodule that eventually breaks down and ulcerates.
*   **Ulcer Characteristics:** The resulting ulcers are classically described as "beefy-red" and highly vascular. Because of the prominent and friable granulation tissue, the lesions bleed easily on contact. The ulcers are characteristically painless unless secondarily infected.
*   **Lymphadenopathy:** Unlike many other genital ulcer diseases (such as chancroid or syphilis), true regional lymphadenopathy is characteristically absent. However, subcutaneous spread of the infection can lead to groin swellings known as "pseudobuboes," which can eventually ulcerate.

**Histopathology and Microscopic Diagnosis**
Because *K. granulomatis* is extremely difficult to culture in a routine laboratory, the diagnosis of granuloma inguinale relies heavily on direct microscopic visualization of the organism from tissue.
*   **Diagnostic Hallmark (Donovan Bodies):** A tissue crush preparation or a biopsy is evaluated for the presence of **Donovan bodies**. These are deeply basophilic, bipolar-staining bacterial inclusions (often described as having a "safety-pin" appearance) located within the cystic vacuoles of large mononuclear macrophages (histiocytes).
*   **Tissue Changes:** The epidermal margins of the ulcers often display marked pseudoepitheliomatous hyperplasia (a benign, reactive overgrowth of the epidermis that can closely mimic squamous cell carcinoma). The underlying dermis contains a dense inflammatory infiltrate composed mainly of macrophages, plasma cells, and neutrophils.
*   **Special Stains:** Donovan bodies are not well visualized with standard Hematoxylin and Eosin (H&E) stains. The preferred stains to highlight these intracellular organisms include Giemsa, Wright, Leishman, or Warthin-Starry silver stains.

**Differential Diagnosis**
Granuloma inguinale must be distinguished from other STIs that cause genital ulcers:
*   **Syphilis (Primary):** Caused by *Treponema pallidum*. Presents with a painless, indurated chancre with a clean base and painless, rubbery lymphadenopathy.
*   **Chancroid:** Caused by *Haemophilus ducreyi*. Presents with painful, ragged, purulent ulcers and painful suppurative lymphadenopathy (buboes).
*   **Genital Herpes:** Caused by Herpes Simplex Virus (HSV). Presents with painful, multiple vesicles and shallow ulcers accompanied by tender lymphadenopathy.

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
