---
status: pending
tags: []
subject: Gynaecology
topic: Benign Diseases Of The Vulva
up: 207
---
# Endometriosis of Vulva

**Definition**
Endometriosis of the vulva is a rare form of **extrapelvic endometriosis** characterized by the presence of functional endometrial tissue (comprising both endometrial glands and endometrial stroma) within the vulvar tissues. It is most frequently associated with surgical scars in the perineal region.

**Etiology and Pathogenesis**
The development of vulvar endometriosis is primarily explained by two theories:
*   **Direct Implantation (Transplantation Theory):** This is the most accepted mechanism for vulvar endometriosis, particularly in cases involving scar endometriosis. Viable endometrial cells are mechanically transplanted into the surgical wound during procedures such as [[episiotomy]] repair or vaginal delivery.
*   **Lymphatic or Vascular Dissemination:** Endometrial cells may spread via lymphatic channels or blood vessels to distant sites like the vulva or inguinal region, although this is less common.

**Clinical Features**
The clinical presentation often follows a cyclical pattern correlated with the [[menstrual cycle]]:
*   **Cyclic Pain and Swelling:** Patients typically present with a painful nodule or swelling in the vulva or perineum that becomes more painful, tender, and swollen during menstruation.
*   **Palpable Mass:** A firm, tender nodule is often palpable, most commonly located in an old episiotomy scar.
*   **Skin Changes:** The overlying skin or the lesion itself may appear bluish, black, or brown due to the accumulation of old blood and hemosiderin within the tissue (similar to "powder-burn" lesions seen in pelvic endometriosis).
*   **Dyspareunia:** Pain during intercourse may occur if the lesion is located near the introitus or involves the perineal body.

**Differential Diagnosis**
*   Sebaceous cyst / [[Epidermal inclusion cyst]]
*   Bartholin's cyst or abscess
*   [[Lipoma]]
*   Fibroma
*   Metastatic tumors (rare)
*   [[Vulvar intraepithelial neoplasia]] (VIN)

**Diagnosis**
*   **Clinical History:** A high index of suspicion is required when a woman presents with cyclical pain and a mass at the site of a previous obstetric repair (episiotomy).
*   **Physical Examination:** Inspection may reveal a bluish nodule; palpation confirms tenderness and induration.
*   **Biopsy and Histopathology:** This is the gold standard for diagnosis.
    *   **Histologic Findings:** The specimen shows typical endometrial glands and stroma.
    *   **Hemosiderin:** Presence of hemosiderin-laden macrophages indicates evidence of previous hemorrhage.

> [!warning] Diagram Alert
> Histopathology slide showing endometrial glands and stroma surrounded by fibrotic tissue in a vulvar biopsy specimen

**Management**
*   **Surgical Excision:**
    *   **Wide Local Excision:** This is the treatment of choice for scar endometriosis of the vulva.
    *   The excision must be wide enough to ensure clear margins to prevent recurrence, as the lesions can be infiltrative.
*   **Medical Management:**
    *   Hormonal suppression therapy (e.g., [[combined oral contraceptives]], [[progestins]], [[danazol]], or [[GnRH agonists]]) may be used to suppress symptoms, but it is often less effective for scar endometriosis compared to pelvic endometriosis due to the fibrotic nature of the lesion.
    *   Medical therapy may be considered if surgery is contraindicated or as an adjunct.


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
