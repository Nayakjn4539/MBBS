---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 265
---

# Development of Vagina

### Embryological Origins of the Vagina
The development of the [[vagina]] is a complex process characterized by a **dual embryological origin**. It is formed by the fusion of structures derived from two distinct germ layers:
1.  **Upper portion:** Derived from the mesoderm of the uterovaginal canal (formed by the fusion of the paired paramesonephric ducts or Müllerian ducts).
2.  **Lower portion:** Derived from the endoderm of the urogenital sinus.

### Sequential Steps in Vaginal Development

**1. Contact and Induction**
*   The caudal tip of the solid uterovaginal canal descends and comes into direct contact with the dorsal wall of the phallic part of the urogenital sinus.
*   This physical contact induces the endodermal lining of the urogenital sinus to proliferate rapidly.

**2. Formation of the Sinovaginal Bulbs**
*   The stimulated endodermal cells of the urogenital sinus grow outward to form two distinct solid evaginations known as the sinovaginal bulbs.
*   These bulbs proliferate and fuse together, forming a single solid mass of tissue.

**3. Formation of the Vaginal Plate**
*   The fused sinovaginal bulbs create a solid core of endodermal cells called the vaginal plate. 
*   The vaginal plate elongates cranially, pushing the uterovaginal canal upwards and completely separating the future [[uterus]] from the urogenital sinus.
*   The uppermost portion of the vaginal plate, which lies closest to the developing cervix, integrates mesodermal cells from the uterovaginal canal. 

**4. Canalization of the Vagina**
*   By the 5th month of fetal development, the solid vaginal plate undergoes central cellular desquamation and apoptosis.
*   This process, known as **canalization**, begins at the caudal end and proceeds cranially, hollowing out the solid plate to form the vaginal lumen.
*   The wing-like expansions around the cervix, known as the vaginal fornices, are formed during this canalization process and are of mesodermal origin. 

**5. Formation of the Hymen**
*   The [[hymen]] develops at the anatomical junction where the caudal end of the canalized vaginal plate meets the urogenital sinus (which ultimately forms the vaginal vestibule).
*   The hymen is initially a solid membrane lined by endoderm on both its superior and inferior surfaces. It usually ruptures or becomes perforated before birth to allow the passage of secretions.

> [!warning] Diagram Alert
> sequence showing the uterovaginal canal meeting the urogenital sinus, formation of sinovaginal bulbs, solid vaginal plate, and subsequent canalization to form the vaginal lumen

### Molecular Regulation
The differentiation and boundary formation of the female reproductive tract are strictly regulated by specific genetic expressions:
*   **PAX2 gene:** Expressed by the coelomic-derived paramesonephric ducts along their entire length (influencing the upper vagina, cervix, and uterus).
*   **FOXA1 gene:** Expressed specifically by the endoderm-derived vaginal plate and the urogenital sinus. The transition of expression between these two genes maps the exact junctional boundary within the endocervical canal.

### Summary of Vaginal Origins

| Vaginal Segment | Embryological Precursor | Germ Layer | Genetic Marker |
| :--- | :--- | :--- | :--- |
| **Upper Vagina & Fornices** | Uterovaginal canal (fused paramesonephric ducts) | Mesoderm | PAX2 gene |
| **Lower Vagina** | Sinovaginal bulbs / Vaginal plate | Endoderm | FOXA1 gene |
| **Vestibule & Hymen** | Urogenital sinus | Endoderm | FOXA1 gene |

> **Mnemonic for Vaginal Origin:**
> **"MUM's LOUd Vagina"**
> **M**esoderm = **U**pper **M**üllerian
> **L**ower = **O**riginates from **U**rogenital sinus

### Congenital Anomalies of the Vagina

Deviations from the normal embryological timeline can result in various structural anomalies:

*   **Vaginal Agenesis:** Complete or partial absence of the vagina. This occurs due to the failure of the vaginal plate to develop or canalize. It is highly associated with absent or rudimentary uterine development, a condition classified as **[[Mayer-Rokitansky-Küster-Hauser syndrome]]** (MRKH syndrome).
*   **Duplicated Vagina:** Usually presents alongside a completely duplicated uterus (**didelphys uterus**). It is caused by the failure of the two paramesonephric ducts or the sinovaginal bulbs to fuse in the midline.
*   **Septate Vagina:** 
    *   *Longitudinal septum:* Arises from incomplete fusion of the sinovaginal bulbs.
    *   *Transverse septum:* Results from incomplete canalization of the vaginal plate or a failure of the paramesonephric ducts to seamlessly connect with the urogenital sinus. It can cause primary amenorrhea and haematocolpos (blood trapped in the vagina) at puberty.
*   **Imperforate Hymen:** Occurs when the central portion of the hymen fails to degenerate before birth. Like a transverse septum, it physically blocks the vaginal outflow tract and presents at menarche with cyclical pelvic pain and haematocolpos.
*   **Vaginal Fistulae:** Abnormal anatomical communications between the vagina and surrounding structures.
    *   **[[Rectovaginal fistula]]:** Connection between the vagina and rectum due to defective formation of the urorectal septum.
    *   **Vesicovaginal fistula:** Connection between the vagina and the urinary bladder.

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
