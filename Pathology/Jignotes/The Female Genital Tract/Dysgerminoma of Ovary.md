---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 822
---

# Dysgerminoma of Ovary

**Overview**
*   A malignant Germ Cell Tumour of the Ovary.
*   It is the exact female morphological counterpart to the Seminoma of the Testis.
*   Despite being a malignant Neoplasm, it is highly **radiosensitive** and generally carries an excellent Prognosis.

**Epidemiology and Clinical Features**
*   **Age group:** Most commonly affects young adult women and adolescents (typically peak incidence is between **20-30 years** of age).
*   **Presentation:** Usually presents as a rapidly growing but painless Ovarian Mass, leading to pelvic enlargement or abdominal distension.
*   **Laterality:** Mostly unilateral, but it can present bilaterally in a small percentage of cases.

**Morphologic Features**

*Gross Pathology*
*   Forms a **large, solid tumour** that can attain a massive size.
*   The cut surface typically has a distinct **cut potato appearance** (fleshy, homogeneous, and solid without significant cysts). 

*Microscopic Pathology*
> [!warning] Diagram Alert
> microscopic features of dysgerminoma showing large uniform polygonal cells in nests separated by fibrous septa prominently infiltrated by lymphocytes
*   **Tumour Cells:**
    *   Arranged in solid sheets, cords, or nodules.
    *   Composed of **large, uniform, polygonal cells**.
    *   Cytoplasm is clear to lightly eosinophilic.
    *   Nuclei are large, centrally placed, and often feature a prominent Perinuclear Halo and one or two prominent nucleoli.
*   **Stroma:**
    *   The tumour cells are divided into distinct lobules by delicate, intersecting **Fibrous Septa**.
    *   A diagnostic hallmark feature is that these septa are prominently infiltrated by mature **[[Lymphocytes]]** (and occasionally Plasma Cells).

**[[Tumour Markers]] (Immunohistochemistry)**
Understanding the Tumour Markers is critical for differentiating Dysgerminoma from other malignant masses like Yolk Sac Tumour or Embryonal Carcinoma.

| Marker | Status | Diagnostic Significance |
| :--- | :--- | :--- |
| **Placental Alkaline Phosphatase (PLAP)** | Positive | Classic marker for dysgerminomas and seminomas. |
| **Oct 3/4** | Positive | Indicates pluripotency of germ cells. |
| **Nanog** | Positive | Confirms germ cell origin. |
| **c-kit (CD117)** | Positive | Stem cell factor receptor present on these cells. |
| **[[Lactate Dehydrogenase]] (LDH)** | Elevated | Nonspecific marker but frequently raised in the serum. |
| **[[Human Chorionic Gonadotropin]] (hCG)** | Positive | Can be positive if isolated Syncytiotrophoblasts are present in the tumour. |
| **[[Alpha Fetoprotein\|Alpha-Fetoprotein]] (AFP)** | **Negative** | **ALWAYS negative** (This critically helps to rule out a Yolk Sac Tumour). |

**Mnemonic to remember Tumour Markers:**
*Mnemonic: **"CHOP N' PLAP"***
*   **C** = c-kit (CD117)
*   **H** = Human Chorionic Gonadotropin (hCG)
*   **O** = Oct 3/4
*   **P** = Placental Alkaline Phosphatase (PLAP)
*   **N** = Nanog
*(Remember: Alpha-Fetoprotein or AFP is ALWAYS absent! "A" is for Absent).*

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
