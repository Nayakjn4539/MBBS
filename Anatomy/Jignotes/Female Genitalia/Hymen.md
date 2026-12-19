---
status: pending
tags: []
subject: Anatomy
topic: Female Genitalia
up: 737
---

# Hymen

The **hymen** is a thin, annular fold of mucous membrane that partially closes the lower end of the [[Vagina]] (vaginal orifice or introitus) in a virgin. It is an important structural component of the female external genitalia, situated within the pudendal cleft.

#### Gross Anatomy and Morphology
*   **Location:** It is located in the posterior part of the Vestibule of the vagina, which is the space enclosed between the two labia minora.
*   **Morphological States:**
    *   **In Virgins:** The hymen partially covers the vaginal orifice. Its shape can vary significantly (e.g., annular, crescentic, cribriform, or septate).
    *   **In Married Women / Post-Coitus:** The hymen typically ruptures, leaving behind small, rounded, and irregular elevations of tissue around the vaginal margin. These remnant tags are anatomically referred to as **carunculae hymenales**. 

> [!warning] Diagram Alert
> diagram of the female external genitalia highlighting the vestibule, vaginal orifice, hymen, and surrounding structures

#### Anatomical Relations
*   **Vestibule:** Forms the physical boundary between the external vestibule and the internal vaginal canal.
*   **Glandular Openings:** The ducts of the greater vestibular glands, or Bartholin's glands, open into the vestibule in the groove located strictly between the hymen and the labia minora. 
    *   *Mnemonic:* Remember the clock face! Bartholin's gland ducts open at the **5 and 7 o'clock positions** relative to the hymenal ring.

#### Embryology and Development
The hymen is formed during the canalization of the vaginal plate. 
*   **Origin:** It develops at the junction where the lower end of the vaginal plate meets the definitive Urogenital sinus. 
*   **Tissue Lineage:** Formed as a partial septum, both the superior and inferior surfaces of the hymen are lined entirely by **endoderm**.
*   **Developmental Source:** Derived from the Müllerian eminence (sinus tubercle).

**Table: Embryological Homologues of the Hymen**

| Embryonic Structure | Female Derivative | Male Homologue |
| :--- | :--- | :--- |
| Müllerian eminence (Sinus tubercle) | **Hymen** | Seminal colliculus |
| Urogenital sinus | Vestibule | Urethra (excluding glans) |

#### Clinical and Medicolegal Anatomy
*   **Medicolegal Importance:** The hymen is routinely examined in medicolegal cases (such as suspected assault or rape) to assess signs of recent or past rupture, which is traditionally evaluated to confirm virginity.
*   **Imperforate Hymen:** A congenital anomaly where the hymen completely occludes the vaginal orifice. 
    *   *Clinical Presentation:* It remains asymptomatic until puberty. Once menstruation begins, the menstrual blood cannot escape and accumulates in the vagina (forming a condition called hematocolpos) or backs up into the uterus (hematometra). 
    *   *Symptoms:* Primary amenorrhea accompanied by cyclic, cramping lower abdominal pain and a bulging, bluish membrane visible at the introitus.
*   **Absent Hymen:** Complete absence of the hymen is rare but can be associated with vaginal agenesis in conditions like **Mayer-Rokitansky-Küster-Hauser (MRKH) syndrome** (often associated with renal agenesis).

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
