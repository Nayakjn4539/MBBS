---
status: pending
tags: []
subject: Gynaecology
topic: Common Gynaecological Conditions
up: 143
---

# Laparoscopic chromotubation

### Laparoscopic Chromotubation (Chromopertubation)

**Definition**
Laparoscopic chromotubation is a diagnostic surgical procedure used to assess the patency of the [[fallopian tubes]]. It is widely considered the **gold standard** investigation for diagnosing tubal factor infertility. The procedure involves the transcervical injection of a coloured dye during laparoscopy to visualize its passage through the fallopian tubes into the peritoneal cavity.

**Indications**
*   **Infertility Evaluation:** To confirm tubal patency in women with infertility, particularly if [[hysterosalpingography]] (HSG) suggests tubal occlusion or is equivocal.
*   **Suspected Pelvic Pathology:** When there is a high clinical suspicion of [[endometriosis]] or pelvic adhesions (which cannot be detected by HSG).
*   **Unexplained Infertility:** To rule out subtle tubal or peritoneal factors.
*   **Post-Tubal Surgery:** To assess patency after tubal reanastomosis or reversal of [[Epilation Forceps#Sterilization|sterilization]].
*   **Intraoperative Check:** During fertility-enhancing surgeries (e.g., adhesiolysis, fimbrioplasty) to confirm success.

**Timing of Procedure**
*   **Proliferative Phase:** Ideally performed in the pre-ovulatory phase (days 6–10 of the menstrual cycle).
    *   This avoids the risk of interrupting an early pregnancy.
    *   It minimizes the risk of false blockage due to thick secretory endometrium or blood clots.

**Instruments and Agents Required**
| Component | Details |
| :--- | :--- |
| **Visualisation** | Laparoscope (10 mm or 5 mm), light source, camera system. |
| **Uterine Manipulation** | Uterine manipulator (e.g., Cohen's cannula, Rubin's cannula, or Leech Wilkinson cannula) to seal the cervix and inject dye. |
| **Dye** | **Dilute Methylene Blue** (most common) or Indigo Carmine. *Note: The dye must be sterile.* |

> [!warning] Diagram Alert
> Illustration showing the female pelvic anatomy during laparoscopy. The uterus is anteverted by a manipulator. Blue dye is seen spilling from the fimbriated ends of both fallopian tubes, confirming patency.

**Steps of the Procedure**
1.  **Anesthesia and Positioning:** The patient is placed under general anesthesia in the modified lithotomy position.
2.  **Pneumoperitoneum:** Carbon dioxide ($CO_2$) is used to distend the abdomen (pneumoperitoneum) to allow visualization.
3.  **Instrumentation:** A laparoscope is inserted through the umbilicus to visualize the pelvic organs (uterus, tubes, ovaries).
4.  **Cannulation:** A cannula (e.g., Leech Wilkinson cannula) is screwed into the cervix to create a watertight seal.
5.  **Dye Injection:** Dilute methylene blue dye is injected through the cannula into the uterine cavity.
6.  **Observation:** The surgeon observes the fallopian tubes via the laparoscope for:
    *   Filling of the tubes with blue dye.
    *   Free spill of dye from the fimbriae into the peritoneal cavity (Pouch of Douglas).

**Interpretation of Results**

*   **Bilateral Spill:** Both tubes are patent (Normal).
*   **No Spill (Bilateral/Unilateral):** Indicates tubal blockage.
    *   **Proximal Block:** The tube does not fill with dye at all (cornual block).
    *   **Distal Block:** The tube fills and distends with dye (blue sausage appearance) but does not spill. This indicates hydrosalpinx or fimbrial occlusion.
*   **Delayed Spill:** May indicate partial obstruction or peritubal adhesions.

**Advantages over Hysterosalpingography (HSG)**
*   **Direct Visualization:** Allows assessment of peritubal adhesions, endometriosis, and ovarian morphology, which HSG cannot detect.
*   **"One-Stop" Management:** Enables simultaneous therapeutic intervention (e.g., adhesiolysis, fulguration of endometriosis, fimbrioplasty) during the same anesthesia.
*   **Higher Accuracy:** Less chance of false positives due to tubal spasm compared to HSG.

**Complications**
*   **Anesthetic Risks:** Related to general anesthesia.
*   **Surgical Injury:** Risk of injury to bowel, bladder, or blood vessels (e.g., inferior epigastric vessels) during trocar insertion.
*   **Infection:** Post-operative [[pelvic inflammatory disease]] (rare with aseptic technique).
*   **Dye Reaction:** Rarely, allergic reaction to the dye. *Caution: Concentrated methylene blue can theoretically cause methemoglobinemia.*

**Comparison: HSG vs. Laparoscopic Chromotubation**

| Feature | Hysterosalpingography (HSG) | Laparoscopic Chromotubation |
| :--- | :--- | :--- |
| **Setting** | Radiology suite (Outpatient) | Operating Room (Inpatient/Day care) |
| **Anesthesia** | Usually none or NSAIDs | General Anesthesia |
| **Cost** | Lower | Higher |
| **Invasiveness** | Minimally invasive | Invasive (Surgery) |
| **Tubal Patency** | Good assessment | **Gold Standard** |
| **Peritoneal Factor** | Cannot assess adhesions/endometriosis | Excellent assessment |
| **Therapeutic Role** | Limited (tubal flushing effect) | High (adhesiolysis, drilling, etc.) |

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
