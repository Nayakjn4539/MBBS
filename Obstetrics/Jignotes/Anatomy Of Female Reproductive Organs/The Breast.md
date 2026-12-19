---
status: pending
tags: []
subject: Obstetrics
topic: Anatomy Of Female Reproductive Organs
up: 9
---

# The Breast

### Anatomy of the Breast

#### Overview and Function
The breasts are bilateral, large, modified [[sebaceous glands]] that sit on the anterior chest wall. In females, they constitute vital accessory reproductive organs whose primary function is the production and delivery of milk during [[Physiology of Lactation|lactation]] following childbirth. During the childbearing years, a normal non-lactating breast typically weighs between 200 and 300 gm.

#### Anatomical Location and Extent
While the overall shape and volume of the breast vary significantly among different women and throughout the different stages of life, the size of the anatomical base of the breast remains fairly constant.
*   **Vertical Extent:** The base of the breast extends vertically from the level of the second rib down to the sixth rib.
*   **Horizontal Extent:** It sits primarily along the midclavicular line.
*   **Deep Relations:** The breast lies within the subcutaneous tissue. It rests upon the fascial layer covering the pectoralis major muscle, and its deeper extensions can lie over the serratus anterior muscle and the external oblique muscle.
*   **Axillary Tail of Spence:** This is a distinct lateral projection of glandular breast tissue that extends outward and upward toward the axilla. It resides in the axillary fossa and sometimes projects deep to the deep fascia.

> **Mnemonic:** 
> To remember the three major muscles that the breast rests upon, use the mnemonic **P.S.E.** (Please Support Everywhere):
> **P** = Pectoralis major muscle
> **S** = Serratus anterior muscle
> **E** = External oblique muscle

#### Surface Anatomy and Structural Components
*   **Areola:** A circular, pigmented area of skin located near the center of the breast, measuring approximately 2.5 cm in diameter. 
*   **Montgomery glands:** Found scattered around the periphery of the areola, these are hypertrophic accessory sebaceous glands that enlarge during pregnancy and can also secrete small amounts of milk. Their primary role is to lubricate and protect the areolar skin.
*   **Nipple:** A highly vascular, muscular projection situated at the very center of the areola. It is covered by pigmented skin and is rich in unstriated muscles, which contract to make the nipple erectile. It accommodates the terminal openings of about 15 to 20 lactiferous ducts.
*   **Subcutaneous fat:** The entire glandular network of the breast is embedded in a thick envelope of adipose tissue. Importantly, this subcutaneous fat is entirely absent directly beneath the nipple and the areola, allowing direct connection of the ducts to the surface.

> [!warning] Diagram Alert
> cross-sectional view of the adult female breast highlighting the internal lactiferous ducts, nipple, areola, subcutaneous fat layers, and the underlying pectoralis major muscle

#### Physiological Changes During Pregnancy
The breast undergoes extensive physiological adaptations to prepare for lactation:
1.  **Early Symptoms:** In the early weeks of pregnancy, women frequently experience breast tenderness and paresthesias.
2.  **Vascular and Size Changes:** After the second month, the breasts visibly increase in size, and a delicate network of venous plexuses becomes apparent just beneath the skin.
3.  **Areolar and Nipple Changes:** The nipple becomes considerably larger, more deeply pigmented, and more erectile. The areola similarly broadens and deepens in pigmentation. The Montgomery glands become markedly hypertrophied.
4.  **Secretions:** After the first few months, a thick, yellowish precursor to breast milk known as [[colostrum]] can often be expressed from the nipples through gentle massage.
5.  **Skin Changes:** Rapid and extensive increase in breast volume may cause dermal tearing, leading to the development of striae gravidarum (stretch marks). 
6.  **Pathological Enlargement:** Rarely, the enlargement becomes pathologically massive—a condition termed gigantomastia—which may ultimately necessitate postpartum surgical reduction.

#### Clinical Evaluation of the Breast
Proper anatomical knowledge is essential for a thorough clinical breast examination.
*   **Topographical Boundaries:** The examination must cover the area from the midsternum medially to the posterior axillary line laterally, and from the costal margin inferiorly up to the clavicle superiorly.
*   **Technique:** The examiner should use the flat pads of the middle three fingers. 
*   **Inclusions:** It is absolutely critical to palpate the axillary tail of Spence and the regional axillary lymph nodes, as breast tissue extends into the axillary fossa.

| Anatomical Component | Location / Feature | Clinical Significance |
| :--- | :--- | :--- |
| **Breast Base** | Extends from the 2nd to 6th rib | Provides a consistent anatomical boundary for examination despite varying breast shapes. |
| **Axillary tail of Spence** | Lateral projection into the axilla | Must be carefully palpated during exams as it contains glandular tissue capable of harboring pathology. |
| **Nipple** | Contains 15–20 lactiferous ducts | Central exit point for milk; contractility driven by underlying unstriated muscles. |
| **Montgomery glands** | Periphery of the areola | Enlarged sebaceous glands that lubricate the areola, becoming highly prominent during pregnancy. |
| **Subcutaneous fat** | Surrounds the entire glandular matrix | Determines overall breast volume; is notably absent directly beneath the nipple and areola. |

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
