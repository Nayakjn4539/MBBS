---
status: pending
tags: []
subject: Dermatology
topic: Genodermatoses
up: 248
---

# Naegeli-Franceschetti-Jadassohn Syndrome

### Overview and Genetics
Naegeli-Franceschetti-Jadassohn syndrome, also known as chromatophore nevus of Naegeli, is a rare ectodermal dysplasia characterized by distinct cutaneous, dental, and anhidrotic features. 
*   **Inheritance Pattern:** Autosomal dominant trait affecting both genders equally.
*   **Genetic Defect:** Mutations in the keratin 14 (KRT14) gene.
*   **Pathogenesis:** The mutation leads to an increased susceptibility of cells to tumor necrosis factor-alpha ([[Biological DMARDs TNF-alpha inhibitors|TNF-alpha]])–induced [[apoptosis]].
*   **Allelic Disorder:** It is allelic to another pigmentary genodermatosis known as dermatopathia pigmentosa reticularis.

---

### Clinical Features
The clinical presentation involves multiple organ systems derived from the ectoderm, presenting with a distinct lack of inflammatory prodromes seen in similar conditions.

#### Dermatological Findings
*   **Pigmentation:** Asymptomatic reticulate pigmentation (net-like) favoring the neck, flexural skin, perioral area, and periorbital area.
*   **Palms and Soles:** Diffuse keratoderma accompanied by punctiform accentuation.
*   **Dermatoglyphics:** Characteristic loss of fingerprints; patients exhibit atrophic or completely absent ridges on the fingertips. 
*   **Cysts:** May present with widespread, multiple [[milia]].

#### Appendageal and Systemic Findings
*   **Sweat Glands:** Severe hypohidrosis (reduced sweating) and abnormal vasomotor changes.
*   **Nails:** Congenital malalignment of the great toenails.
*   **Dental:** Profound dental abnormalities are a hallmark, with many patients being completely edentulous (lacking teeth).

> [!warning] Diagram Alert
> illustration showing the classic distribution of reticulate pigmentation on the neck and flexures along with an insert highlighting absent fingerprint ridges and congenital nail malalignment

---

### Differential Diagnosis
The primary differential diagnosis is [[incontinentia pigmenti]] (IP), also known as Bloch-Sulzberger syndrome. While both present with prominent pigmentary changes, their clinical courses and features are distinct.

| Clinical Feature | Naegeli-Franceschetti-Jadassohn syndrome | Incontinentia pigmenti |
| :--- | :--- | :--- |
| **Initial Inflammatory Phase** | *Absent* | Present (vesicular/bullous stage) |
| **Secondary Verrucous Phase** | *Absent* | Present |
| **Pigmentary Pattern** | Reticulate pigmentation | Whorled/Blaschkoid hyperpigmentation |
| **Dermatoglyphics** | Atrophic or absent ridges | Normal |

---

### Mnemonic for Clinical Recall
To remember the core features of **NAEGELI**, use the following mnemonic:

*   **N** - **N**o fingerprints (absent dermatoglyphics)
*   **A** - **A**bsent sweat (hypohidrosis)
*   **E** - **E**dentulous (dental abnormalities)
*   **G** - **G**enetics: KRT14 mutation (autosomal dominant trait)
*   **E** - **E**qual gender distribution
*   **L** - **L**ace-like reticulate pigmentation
*   **I** - **I**ncontinentia pigmenti mimic (but *without* vesicles or warts)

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
