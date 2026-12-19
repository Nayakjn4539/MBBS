---
status: pending
tags: []
subject: Physiology
topic: Female Reproductive System
up: 1021
---

# Oogenesis

Oogenesis is the process of development and maturation of the female gamete, the ovum, from the primordial germ cells known as oogonia. This complex process begins during fetal life, halts, and spans across the entire reproductive lifespan of a female, culminating only upon [[fertilization]].

### Timeline and Quantity of Germ Cells
The number of germ cells in the ovary changes drastically throughout a female's life due to continuous atresia (cell death). 
*   **Fetal Life (5th month):** Maximum number of germ cells; approximately 7 million oogonia are formed.
*   **At Birth:** Around 2 million primary oocytes remain.
*   **At Puberty:** Only about 300,000 (3 lakh) ova are present.
*   **Reproductive Lifespan:** Only 400 to 500 ova will actually mature and be released during a woman's reproductive years.

---

### Stages of Oogenesis

The process of oogenesis is uniquely characterized by mitotic multiplication followed by two meiotic divisions that experience significant biological arrests.

#### 1. Fetal Life (Mitosis and First Arrest)
*   During intrauterine life, under the influence of [[human chorionic gonadotropin]] (HCG), primordial germ cells undergo [[mitosis]] to produce oogonia (diploid, 2n).
*   Oogonia enlarge and differentiate into the primary oocyte (diploid, 2n).
*   The primary oocyte begins the first meiotic division (Meiosis I) but **arrests at prophase I** (specifically the diplotene stage). 
*   This arrest is maintained throughout childhood and continues until the onset of puberty and subsequent [[ovulation]] cycles.

#### 2. Just Before Ovulation (Completion of Meiosis I)
*   Right before ovulation, the surge of [[luteinizing hormone]] (LH) stimulates the resumption of Meiosis I.
*   The primary oocyte completes its first meiotic division, resulting in an unequal division of cytoplasm. 
*   This produces one large secondary oocyte (haploid, n) and one small, non-functional first polar body (haploid, n).

#### 3. At Ovulation (Second Arrest)
*   The newly formed secondary oocyte immediately begins the second meiotic division (Meiosis II).
*   However, it **arrests at metaphase II**.
*   The secondary oocyte is ovulated in this arrested state. If it is not fertilized, it will eventually be destroyed by calpain (a calcium-dependent cysteine protease) and shed during menstruation.

#### 4. After Fertilization (Completion of Meiosis II)
*   The second meiotic division is completed **only if fertilization occurs**.
*   The entry of the sperm into the secondary oocyte triggers the completion of Meiosis II.
*   This final division yields the mature ovum (haploid, n) and the second polar body (haploid, n).

> [!warning] Diagram Alert
> Flowchart of oogenesis from oogonia to mature ovum showing mitotic and meiotic divisions, chromosomal numbers (2n vs n), and the formation of the first and second polar bodies

---

### Summary of Chromosomal Content and Cell Types

| Stage of Development | Cell Type | Chromosomal Number | Meiotic Phase / Arrest Status |
| :--- | :--- | :--- | :--- |
| **Fetal Life** | Oogonia | Diploid (2n) | Mitotic division |
| **Fetal Life to Puberty** | Primary oocyte | Diploid (2n) | **Arrested in Prophase I** |
| **Prior to Ovulation** | Secondary oocyte & First polar body | Haploid (n) | Meiosis I completed |
| **At Ovulation** | Secondary oocyte | Haploid (n) | **Arrested in Metaphase II** |
| **Post-Fertilization** | Mature Ovum & Second polar body | Haploid (n) | Meiosis II completed |

---

### 🧠 Easy-to-Remember Mnemonics

**Mnemonic for the Meiotic Arrests in Oogenesis:**
**"P**rimary **P**repares, **S**econdary **M**eets"
*   **P**rimary oocyte arrests in **P**rophase I (Prepares for years until puberty).
*   **S**econdary oocyte arrests in **M**etaphase II (**M**eets the sperm here).

**Mnemonic for Germ Cell Quantities:**
**"7-2-3-4"**
*   **7** million at 5th month of fetal life.
*   **2** million at birth.
*   **3**00,000 at puberty.
*   **4**00 (to 500) ovulated in a lifetime.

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
