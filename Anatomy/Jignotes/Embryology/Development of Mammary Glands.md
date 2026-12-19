---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 195
---

# Development of Mammary Glands

The mammary glands are highly modified apocrine sweat glands that provide nourishment to the newborn. Their development begins early in embryonic life and involves a complex interplay between different germ layers, completing its final structural maturation only during puberty and pregnancy in females.

#### Embryological Origins
*   **Parenchyma (Glandular Tissue):** Derived entirely from the surface ectoderm.
*   **Stroma (Connective Tissue and Fat):** Derived from the underlying mesoderm or [[mesenchyme]].

---

### Chronological Stages of Development

**1. Formation of the Mammary Ridge (7th Week)**
*   Around the 7th week of intrauterine life, bilateral band-like thickenings of the surface ectoderm appear. 
*   These thickenings form the mammary ridges, also known as the milk lines or lines of Schultz. 
*   The milk lines extend from the base of the [[axilla]] (root of the upper limb) down to the inguinal region (root of the lower limb) on both sides of the embryo.
*   In humans, the vast majority of this ridge disappears shortly after its formation, persisting only in the pectoral region of the thorax.

> [!warning] Diagram Alert
> timeline flowchart showing the progression of the mammary ridge from a continuous axillo-inguinal line to a localized pectoral thickening

**2. Formation of the Primary Bud**
*   In the persisting thoracic segment of the milk line, the thickened epidermal cells project downward, invading the underlying [[dermis]] to form a primary bud.

**3. Formation of Secondary Buds and Lactiferous Ducts**
*   From the primary bud, 16 to 20 solid cellular outgrowths (known as secondary buds) sprout and grow deeper into the underlying mesoderm.
*   These solid cords eventually undergo canalization (hollowing out). 
*   The proximal portion of each outgrowth becomes a lactiferous duct, while the distal terminal parts proliferate to form the secretory [[alveoli]].

**4. Development of the Nipple**
*   Initially, the newly formed lactiferous ducts open into a shallow epithelial depression or pit.
*   Near the time of birth (or shortly after), the underlying mesoderm proliferates rapidly, pushing the floor of this pit outward. 
*   This elevation above the skin surface forms the definitive nipple.

---

### Postnatal and Pubertal Changes
While the basic ductal framework is laid down in utero, the mammary glands remain rudimentary in males throughout life. In females, significant developmental milestones occur later:
*   **At Puberty:** Under the influence of [[estrogen]] from the ovaries, the lactiferous ducts elongate and branch extensively. There is also a massive accumulation of [[adipose tissue]] within the interlobular stroma.
*   **During Pregnancy:** The development of the secretory alveoli is powerfully stimulated by [[progesterone]] and [[prolactin]] (secreted by the hypophysis cerebri / anterior pituitary).

---

### Developmental Anomalies of the Mammary Gland

Abnormalities occur when the mammary ridge fails to regress properly or when the developmental sequence is halted. 

*Mnemonic to remember Breast Anomalies:* **"P**lenty **P**eople **A**lways **A**sk **G**ynecologists **I**nstead"
(**P**olymastia, **P**olythelia, **A**mastia, **A**thelia, **G**ynecomastia, **I**nverted nipple)

| Condition | Description | Clinical Significance / Embryological Basis |
| :--- | :--- | :--- |
| **Amastia** | Total absence of the mammary gland (one or both sides). | Complete failure of the mammary ridge to develop or survive in the pectoral region. |
| **Athelia** | Absence of the nipple. | Failure of the epithelial pit to evert or form. |
| **Polymastia** | Presence of accessory mammary glands (supernumerary breasts). | Arises from remnants of the milk line that failed to regress. Can occur in the neck, axilla, cheeks, femoral triangle, or vulva. |
| **Polythelia** | Presence of supernumerary nipples. | Often found anywhere along the embryonic milk line; may remain rudimentary. |
| **Inverted Nipple (Crater Nipple)** | The nipple fails to elevate above the skin surface. | The lactiferous ducts continue to open into the original embryonic pit. Causes significant difficulty in suckling for the infant. |
| **Macromastia / Micromastia** | Abnormally large or abnormally small breasts. | Due to altered hormonal sensitivity or connective tissue response. |
| **[[Gynecomastia]]** | Enlargement of the male breast. | The male breast develops similarly to a normal female breast and may even secrete milk. Characteristically seen in Klinefelter's syndrome. |

> [!warning] Diagram Alert
> human torso showing the anatomical path of the embryonic milk line from the axilla to the groin, highlighting common sites for polythelia and polymastia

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
