---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 789
---

# Condyloma Acuminatum

**Definition**
Condyloma acuminatum (commonly known as an anogenital wart) is a benign papillary lesion of the squamous epithelium that affects the lower urinary tract and genital regions. It is a sexually transmitted disease that can be passed venereally to sexual partners.

**Aetiology and Pathogenesis**
*   **Causative Agent:** Induced by the [[Human papilloma virus]] (HPV).
*   **Subtypes:** It is specifically strongly associated with the low-risk HPV types, predominantly HPV 6 and HPV 11. (In contrast, high-risk types like HPV 16 and 18 are linked to anogenital cancers).

**Common Locations**
*   **Males:** The coronal sulcus of the penis, the glans penis, the foreskin (prepuce), and the perianal area.
*   **Females:** The [[vulva]], vaginal wall, [[perineum]], and cervix.
*   **Both Sexes:** The anus and perineum.

---

#### Morphological Features

**Gross Pathology**
*   Presents as solitary or, more frequently, multiple, conglomerate lesions.
*   Characterised by exophytic, soft, warty, or cauliflower-shaped masses.
*   The lesions are generally red-pink to skin-coloured papules or nodules.

**Microscopic Pathology**
The histopathological evaluation is diagnostic and classically exhibits the following features:
*   **Architecture:** Exophytic papillary projections or papillary villi comprising a central branching fibrovascular connective tissue core.
*   **Epithelial Changes:** The overlying stratified squamous epithelium shows:
    *   **Hyperkeratosis:** Thickening of the outer horny layer.
    *   **Parakeratosis:** Retention of nuclei in the stratum corneum cells.
    *   **Acanthosis:** Hyperplasia and thickening of the prickle cell layer (stratum malpighium).
*   **The Histopathologic Hallmark:** **Koilocytosis** (or koilocytic change).
    *   **Koilocytes** are virus-infected, degenerated squamous epithelial cells typically found in the upper epithelial layers.
    *   They are large, polyhedral cells featuring clear cytoplasmic vacuolisation (forming a prominent perinuclear halo or clearing).
    *   The nucleus is hyperchromatic, enlarged, irregularly wrinkled, and frequently described as a **raisinoid nucleus**.

> [!warning] Diagram Alert
> microscopic features of condyloma acuminatum showing papillary architecture with a fibrovascular core, acanthotic squamous epithelium, and prominent koilocytes with raisinoid nuclei and perinuclear halos

---

#### Variants: Giant Condyloma

A highly extensive, locally destructive variant of condyloma acuminatum is known as the **Giant condyloma**, **Buschke-Löwenstein tumour**, or **[[Verrucous carcinoma]]**.

| Feature | Description |
| :--- | :--- |
| **Growth Pattern** | Large, cauliflower-like, exophytic warty mass. Exhibits both upward (exophytic) and downward (endophytic) growth into underlying tissues. |
| **Clinical Behaviour** | Behaves as an intermediate lesion between a truly benign condyloma acuminatum and a malignant [[squamous cell carcinoma]]. It is locally destructive and prone to recurrence, but it rarely metastasises. |
| **Histology** | Essentially identical to standard condylomas (showing papillomatosis and acanthosis) but distinguished by its massive size and pushing deep margins. |

---

#### Quick Review Mnemonic 
To remember the key microscopic features of **HPV** infections like Condyloma Acuminatum, think **HPV**:
*   **H** - **H**yperkeratosis (and Parakeratosis)
*   **P** - **P**apillomatosis (Papillary architecture with a fibrovascular core)
*   **V** - **V**acuolisation (Koilocytes with perinuclear halos)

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
